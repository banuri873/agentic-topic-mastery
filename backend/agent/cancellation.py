"""Cooperative run-cancellation primitives (Feature 10 / cooperative stop).

A tiny module so both the driver (`run.py`) and the long in-node loops (`nodes.py`, `practice.py`,
`module.py`, `rubric.py`, `variants.py`) share ONE stop signal without an import cycle.

The stop signal now lives in the Coordinator (`backend.agent.coordinator`) — in-process in "memory"
mode (a dict, identical to the old `_STOP`) or a Redis key in "redis" mode, so a reviewer's pause/
cancel reaches the run even when it executes in a different worker process. `check_stop()` keeps its
exact signature, so no node code changes. It raises `RunStopped` at a safe point, which aborts the
current super-step BEFORE LangGraph commits it → a **pause** resumes cleanly by re-running that node,
a **cancel** is dropped. `get_coordinator` is imported lazily to keep this module import-cycle-free.
"""
from __future__ import annotations


class RunStopped(Exception):
    """Raised inside a node when a reviewer pause/cancel was requested, to bail at a safe point."""

    def __init__(self, run_id: str, intent: str):
        super().__init__(f"run {run_id} stopped ({intent})")
        self.run_id = run_id
        self.intent = intent


def check_stop(run_id: str) -> None:
    """Raise RunStopped if a stop was requested for this run. Call at safe points in long nodes."""
    from backend.agent.coordinator import get_coordinator   # lazy → no import cycle at load time
    intent = get_coordinator().get_stop(run_id)
    if intent:
        raise RunStopped(run_id, intent)
