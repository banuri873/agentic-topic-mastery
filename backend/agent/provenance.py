"""Durable per-run provenance — one record per LLM call, for the manager-review report.

Every prompt the pipeline sends to the model is recorded to the `("provenance", run_id)` store
(not embedded), so `report.py` can rebuild a complete "what prompt fired at which stage" trace for
any run — live or long after, and across a recovery/restart (Feature 4.1). Recording is
**fire-and-forget**: a failure to record never breaks the run.

Use `traced(...)` to wrap an LLM call so the filled prompt + timing + a short output summary are
captured in one line; or call `record_prompt`/`record_result` directly (e.g. around a streamed call).
"""
from __future__ import annotations

import threading
import time
from datetime import datetime, timezone
from typing import Any, Callable, List, Optional

from backend.memory import app_store

# Per-run sequence counters (resume-safe: re-initialised from the store on first use after a restart).
_LOCK = threading.Lock()
_SEQ: dict[str, int] = {}
# In-flight rows kept in memory so record_result can rewrite without a (large) store.get round-trip.
_PENDING: dict[str, dict] = {}


def _ns(run_id: str) -> tuple[str, str]:
    return ("provenance", run_id)


def _next_seq(run_id: str, store) -> int:
    with _LOCK:
        if run_id not in _SEQ:
            try:
                _SEQ[run_id] = len(store.search(_ns(run_id), limit=10000))
            except Exception:
                _SEQ[run_id] = 0
        seq = _SEQ[run_id]
        _SEQ[run_id] = seq + 1
        return seq


def record_prompt(run_id: str, stage: str, prompt_name: str, filled: str, *, model: str = "") -> int:
    """Append a provenance entry for one LLM call; returns its seq (or -1 if recording failed)."""
    try:
        store = app_store()
        seq = _next_seq(run_id, store)
        row = {
            "seq": seq,
            "stage": stage,
            "prompt_name": prompt_name,
            "filled": filled,
            "model": model,
            "started_at": datetime.now(timezone.utc).isoformat(),
            "duration_ms": None,
            "input_tokens": 0,
            "output_tokens": 0,
            "output_summary": "",
            "_t0": time.time(),
        }
        _PENDING[f"{run_id}:{seq}"] = row
        store.put(_ns(run_id), f"{seq:04d}", row, index=False)
        return seq
    except Exception:
        return -1


def record_result(run_id: str, seq: int, output_summary: str = "",
                  *, input_tokens: int = 0, output_tokens: int = 0) -> None:
    """Patch a recorded call with its duration, token usage + a short output summary. No-op on failure."""
    if seq < 0:
        return
    try:
        store = app_store()
        # Use the in-memory row from record_prompt → no large store.get round-trip.
        v = _PENDING.pop(f"{run_id}:{seq}", None)
        if v is None:
            item = store.get(_ns(run_id), f"{seq:04d}")
            v = dict(item.value) if item is not None else None
        if v is None:
            return
        t0 = v.pop("_t0", None)
        if t0:
            v["duration_ms"] = int((time.time() - float(t0)) * 1000)
        v["input_tokens"] = int(input_tokens or 0)
        v["output_tokens"] = int(output_tokens or 0)
        v["output_summary"] = (output_summary or "")[:600]
        store.put(_ns(run_id), f"{seq:04d}", v, index=False)
    except Exception:
        pass


def _sum_usage(cb: Any) -> tuple[int, int]:
    """Sum input/output tokens across models from a UsageMetadataCallbackHandler."""
    inp = out = 0
    try:
        for usage in (cb.usage_metadata or {}).values():
            inp += int(usage.get("input_tokens", 0) or 0)
            out += int(usage.get("output_tokens", 0) or 0)
    except Exception:
        pass
    return inp, out


def make_usage_cb() -> Any:
    """A fresh per-call token counter (passed via config={'callbacks':[cb]}). None if unavailable."""
    try:
        from langchain_core.callbacks import UsageMetadataCallbackHandler
        return UsageMetadataCallbackHandler()
    except Exception:
        return None


def traced(
    run_id: str, stage: str, prompt_name: str, filled: str,
    fn: Callable[[str, dict], Any], *, model: str = "", summarize: Optional[Callable[[Any], str]] = None,
) -> Any:
    """Record `filled`, run `fn(filled, config)`, record duration+tokens+summary, return the output.

    `fn` receives a RunnableConfig carrying a token-usage callback and MUST forward it to the model
    call (e.g. `lambda p, cfg: get_llm().invoke(p, config=cfg)`), so cost is captured for the report.
    `fn` still runs even if recording fails.
    """
    seq = record_prompt(run_id, stage, prompt_name, filled, model=model)
    cb = make_usage_cb()
    cfg = {"callbacks": [cb]} if cb is not None else {}
    out = fn(filled, cfg)
    try:
        summary = summarize(out) if summarize else str(out)
    except Exception:
        summary = ""
    inp, outp = _sum_usage(cb) if cb is not None else (0, 0)
    record_result(run_id, seq, summary, input_tokens=inp, output_tokens=outp)
    return out


def get_provenance(run_id: str) -> List[dict]:
    """All recorded calls for a run, ordered by seq. Empty list on any error."""
    try:
        store = app_store()
        ns = _ns(run_id)
        items = [it.value for it in store.search(ns, limit=10000) if tuple(it.namespace) == ns]
        return sorted(items, key=lambda v: v.get("seq", 0))
    except Exception:
        return []
