"""Operational tables for agent runs (separate from the memory store).

`runs` records each generation run; `step_events` is the append-only progress log that powers SSE
replay. Created on the agent DSN (`settings.agent_dsn`, which falls back to the memory store DSN).
LangGraph's own checkpoint tables are created separately by `PostgresSaver.setup()`.
"""
from __future__ import annotations

import psycopg

from backend.settings import settings

_DDL = """
CREATE TABLE IF NOT EXISTS agent_runs (
    run_id      TEXT PRIMARY KEY,
    course      TEXT NOT NULL,
    session     TEXT NOT NULL,
    status      TEXT NOT NULL,
    started_at  TIMESTAMPTZ NOT NULL DEFAULT now(),
    finished_at TIMESTAMPTZ
);
-- Feature 8: which product workflow produced the run ("classroom_quiz" | "mcq_practice").
-- ADD COLUMN IF NOT EXISTS so existing DBs backfill old rows to the classroom default.
ALTER TABLE agent_runs ADD COLUMN IF NOT EXISTS workflow TEXT NOT NULL DEFAULT 'classroom_quiz';

CREATE TABLE IF NOT EXISTS agent_step_events (
    id          BIGSERIAL PRIMARY KEY,
    run_id      TEXT NOT NULL,
    node        TEXT NOT NULL,
    level       TEXT NOT NULL DEFAULT 'info',
    payload     JSONB NOT NULL DEFAULT '{}',
    ts          TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS agent_step_events_run_idx ON agent_step_events(run_id, id);
"""


def ensure_schema() -> None:
    with psycopg.connect(settings.agent_dsn) as conn:
        with conn.cursor() as cur:
            cur.execute(_DDL)
        conn.commit()


def record_run(run_id: str, course: str, session: str, status: str,
               workflow: str = "classroom_quiz") -> None:
    with psycopg.connect(settings.agent_dsn) as conn:
        with conn.cursor() as cur:
            cur.execute(
                """INSERT INTO agent_runs (run_id, course, session, status, workflow)
                   VALUES (%s, %s, %s, %s, %s)
                   ON CONFLICT (run_id) DO UPDATE SET status = EXCLUDED.status""",
                (run_id, course, session, status, workflow),
            )
        conn.commit()


def list_runs(limit: int = 50, course: str | None = None, session: str | None = None) -> list[dict]:
    """Past runs, newest first (optionally filtered by course/session) — powers the History view."""
    where, params = [], []
    if course:
        where.append("course = %s"); params.append(course)
    if session:
        where.append("session = %s"); params.append(session)
    clause = (" WHERE " + " AND ".join(where)) if where else ""
    params.append(limit)
    with psycopg.connect(settings.agent_dsn) as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT run_id, course, session, status, started_at, finished_at, workflow "
                f"FROM agent_runs{clause} ORDER BY started_at DESC LIMIT %s",
                params,
            )
            cols = ["run_id", "course", "session", "status", "started_at", "finished_at", "workflow"]
            return [
                {c: (v.isoformat() if hasattr(v, "isoformat") else v) for c, v in zip(cols, row)}
                for row in cur.fetchall()
            ]


def get_run_status(run_id: str) -> str | None:
    """The durable status of a run (running | awaiting_human | done | error | paused | dismissed),
    or None if unknown. Used by the redis SSE loop to decide when to close a cross-process stream."""
    try:
        with psycopg.connect(settings.agent_dsn) as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT status FROM agent_runs WHERE run_id = %s", (run_id,))
                row = cur.fetchone()
                return row[0] if row else None
    except Exception:
        return None


def set_run_status(run_id: str, status: str, *, finished: bool = False) -> None:
    with psycopg.connect(settings.agent_dsn) as conn:
        with conn.cursor() as cur:
            cur.execute(
                "UPDATE agent_runs SET status = %s, finished_at = "
                + ("now()" if finished else "finished_at")
                + " WHERE run_id = %s",
                (status, run_id),
            )
        conn.commit()


def reconcile_stalled() -> int:
    """Mark orphaned runs as 'stalled' at startup (Feature 5.2).

    A live driver thread cannot survive a process restart, so any row still 'running' when the server
    boots is orphaned — its thread is gone, it makes no LLM calls, and it costs nothing. Relabel it
    'stalled' so History stops showing a misleading 'running'. ('awaiting_human' rows are legitimately
    parked at a checkpoint and are left as-is.) Returns the number reconciled.
    """
    try:
        with psycopg.connect(settings.agent_dsn) as conn:
            with conn.cursor() as cur:
                cur.execute("UPDATE agent_runs SET status = 'stalled' WHERE status = 'running'")
                n = cur.rowcount
            conn.commit()
        return n or 0
    except Exception:
        return 0
