"""Cost & latency aggregation for a run, from durable provenance.

`_cost_stats(provenance)` aggregates per-stage calls/tokens plus the parallelism saving (wall-clock
vs one-at-a-time) from `provenance.get_provenance` records; `run.get_result` surfaces it as each run's
cost/latency. The per-session manager-review HTML was dropped in Feature 5.4 — per-session detail now
lives in LangSmith traces and the architecture doc (`.claude/plan/06-classroom-quiz-flow.html`).
"""
from __future__ import annotations

from typing import Dict, List, Optional


def _parse_iso(s: str) -> Optional[float]:
    """ISO8601 → epoch seconds (best-effort; None on failure)."""
    if not s:
        return None
    try:
        from datetime import datetime
        return datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()
    except Exception:
        return None


def _cost_stats(provenance: List[dict]) -> dict:
    """Aggregate per-stage calls/tokens + the latency-reduction estimate from provenance entries.

    `sequential_ms` = Σ per-call durations (one-at-a-time baseline). `wall_ms` = elapsed from the
    first call's start to the last call's end. `saved_pct` = how much wall-clock parallelism saved.
    """
    from backend.settings import settings
    per_stage: Dict[str, dict] = {}
    tot_in = tot_out = seq_ms = 0
    ivals: List[tuple] = []   # (start, end) per call, for the busy-interval union
    for p in provenance:
        st = p.get("stage", "?")
        d = per_stage.setdefault(st, {"calls": 0, "in": 0, "out": 0, "ms": 0})
        d["calls"] += 1
        d["in"] += int(p.get("input_tokens", 0) or 0)
        d["out"] += int(p.get("output_tokens", 0) or 0)
        dur = int(p.get("duration_ms", 0) or 0)
        d["ms"] += dur
        seq_ms += dur
        tot_in += int(p.get("input_tokens", 0) or 0)
        tot_out += int(p.get("output_tokens", 0) or 0)
        t0 = _parse_iso(p.get("started_at", ""))
        if t0 is not None and dur > 0:
            ivals.append((t0, t0 + dur / 1000.0))

    # `busy_ms` = wall time during which at least one model call was running (merge overlapping
    # intervals). Comparing it to `seq_ms` (one-at-a-time) isolates the parallelism saving on the
    # LLM work, excluding non-model gaps (DB writes, human gates, export). `span_ms` is the whole run.
    ivals.sort()
    merged: List[list] = []
    for s, e in ivals:
        if merged and s <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], e)
        else:
            merged.append([s, e])
    busy_ms = int(sum(e - s for s, e in merged) * 1000)
    span_ms = int((ivals[-1][1] - ivals[0][0]) * 1000) if ivals else seq_ms
    saved_pct = round((1 - busy_ms / seq_ms) * 100) if seq_ms > 0 and busy_ms < seq_ms else 0
    est_cost = (tot_in / 1_000_000) * settings.price_input_per_m + (tot_out / 1_000_000) * settings.price_output_per_m
    return {
        "per_stage": per_stage, "tot_in": tot_in, "tot_out": tot_out,
        "tot_tokens": tot_in + tot_out, "seq_ms": seq_ms, "busy_ms": busy_ms,
        "span_ms": span_ms, "wall_ms": busy_ms,  # wall_ms kept for back-compat
        "saved_pct": saved_pct, "est_cost": est_cost, "calls": len(provenance),
    }
