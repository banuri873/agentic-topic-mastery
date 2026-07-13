"""Bounded parallelism for independent LLM calls (Feature 5.1).

`pmap` runs `fn` over `items` on a small thread pool and returns the results **in input order**.
LLM calls are network I/O, so threads (not processes) give the latency win without touching the
GIL-bound work. A task that raises is caught and its slot becomes `None` — every call site here
already degrades gracefully on a missing/empty result, so one failed item never aborts the wave.
"""
from __future__ import annotations

import logging
from concurrent.futures import ThreadPoolExecutor
from typing import Any, Callable, List, Sequence, TypeVar

from backend.settings import settings

_log = logging.getLogger(__name__)

T = TypeVar("T")
R = TypeVar("R")


def pmap(fn: Callable[[T], R], items: Sequence[T], *, max_workers: int | None = None) -> List[R]:
    """Map `fn` over `items` concurrently, preserving order. Per-item exceptions → None."""
    items = list(items)
    if not items:
        return []
    workers = max(1, min(max_workers or settings.llm_max_concurrency, len(items)))
    if workers == 1:
        out: List[Any] = []
        for i, it in enumerate(items):
            try:
                out.append(fn(it))
            except Exception as exc:
                _log.warning("pmap item %d failed (→ None): %s", i, exc)
                out.append(None)
        return out

    results: List[Any] = [None] * len(items)
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futures = {ex.submit(fn, it): i for i, it in enumerate(items)}
        for fut, i in futures.items():
            try:
                results[i] = fut.result()
            except Exception as exc:
                _log.warning("pmap item %d failed (→ None): %s", i, exc)
                results[i] = None
    return results
