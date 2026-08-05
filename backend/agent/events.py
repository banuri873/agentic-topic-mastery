"""Run progress events: live delivery (via the Coordinator) + durable replay (Postgres).

`emit(run_id, node, payload, level)` — its signature is unchanged, so no node code changes — does two
things: (1) hands the event to the Coordinator for LIVE fan-out (in-process queues, or Redis pub/sub
across workers), and (2) appends it to the durable `agent_step_events` log via a background batch
writer. The SSE endpoint replays the durable/in-memory history then tails the live feed through the
same Coordinator. A `None`/`__end__` sentinel marks the stream end (handled inside the Coordinator).
"""
from __future__ import annotations

import json
import logging
import queue
import threading
from typing import Any, Dict, List, Optional

from psycopg_pool import ConnectionPool

from backend.agent.coordinator import get_coordinator
from backend.memory import make_neon_pool
from backend.db import connect as db_connect
from backend.settings import settings

_log = logging.getLogger(__name__)

# A pooled writer for durable events (reused connection ≈ 5-20ms/write vs a fresh TLS handshake).
_POOL: ConnectionPool | None = None
_POOL_LOCK = threading.Lock()


def _pool() -> ConnectionPool:
    global _POOL
    if _POOL is None:
        with _POOL_LOCK:
            if _POOL is None:
                _POOL = make_neon_pool(settings.agent_dsn, max_size=8, kwargs={"autocommit": True})
    return _POOL


# Durable-event writes run on a single background thread so the ~300ms Neon round-trip never blocks
# the LLM worker that called emit(). Live delivery is handled synchronously by the Coordinator.
_WRITE_Q: "queue.Queue[Optional[tuple]]" = queue.Queue()
_WRITER_STARTED = False


def _writer_loop() -> None:
    while True:
        item = _WRITE_Q.get()
        if item is None:
            _WRITE_Q.task_done()
            continue
        batch = [item]
        while len(batch) < 100:        # opportunistically coalesce whatever else is waiting
            try:
                nxt = _WRITE_Q.get_nowait()
            except queue.Empty:
                break
            if nxt is None:
                _WRITE_Q.task_done()
                break
            batch.append(nxt)
        try:
            with _pool().connection() as conn:
                conn.cursor().executemany(
                    "INSERT INTO agent_step_events (run_id, node, level, payload) VALUES (%s,%s,%s,%s)",
                    batch,
                )
        except Exception:
            _log.warning("agent_step_events batch write failed — %d event(s) dropped", len(batch))
        finally:
            for _ in batch:
                _WRITE_Q.task_done()


def _ensure_writer() -> None:
    global _WRITER_STARTED
    if not _WRITER_STARTED:
        with _POOL_LOCK:
            if not _WRITER_STARTED:
                threading.Thread(target=_writer_loop, daemon=True).start()
                _WRITER_STARTED = True


def flush_events(timeout: float = 10.0) -> None:
    """Wait (bounded) for queued durable writes to flush — call before reading load_history / report.

    Bounded on purpose: runs INSIDE export nodes on the run's driver; a wedged writer must not hang
    the whole run. Waits on the queue's own `all_tasks_done` with a deadline (what join() uses)."""
    import time
    deadline = time.monotonic() + max(0.0, timeout)
    try:
        with _WRITE_Q.all_tasks_done:
            while _WRITE_Q.unfinished_tasks:
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    break
                _WRITE_Q.all_tasks_done.wait(remaining)
    except Exception:
        pass


def _persist(run_id: str, node: str, level: str, payload: Dict[str, Any]) -> None:
    # Non-blocking: hand the row to the background writer and return immediately.
    try:
        _ensure_writer()
        _WRITE_Q.put((run_id, node, level, json.dumps(payload)))
    except Exception:
        pass


def emit(run_id: str, node: str, payload: Dict[str, Any], level: str = "info") -> None:
    """Publish a progress event: live (Coordinator) + durable (background Postgres writer)."""
    event = {"node": node, "level": level, "payload": payload}
    try:
        get_coordinator().publish(run_id, event)
    except Exception:
        pass   # telemetry must never break a run; durable copy below still records it
    _persist(run_id, node, level, payload)


def load_history(run_id: str) -> List[Dict[str, Any]]:
    """Persisted events for a run (for SSE replay when the in-memory/live buffer is gone)."""
    try:
        with db_connect() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "SELECT node, level, payload FROM agent_step_events "
                    "WHERE run_id = %s ORDER BY id",
                    (run_id,),
                )
                return [{"node": n, "level": lv, "payload": pl} for n, lv, pl in cur.fetchall()]
    except Exception:
        return []
