"""Operational tables for agent runs (separate from the memory store).

`runs` records each generation run; `step_events` is the append-only progress log that powers SSE
replay. Created on the agent DSN (`settings.agent_dsn`, which falls back to the memory store DSN).
LangGraph's own checkpoint tables are created separately by `PostgresSaver.setup()`.
"""
from __future__ import annotations

import json
import logging
import time

from backend.db import connect as db_connect
from backend.settings import settings

_log = logging.getLogger(__name__)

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
-- Auth/audit: the signed-in user who started the run (NULL for pre-auth rows).
ALTER TABLE agent_runs ADD COLUMN IF NOT EXISTS user_email TEXT;

CREATE TABLE IF NOT EXISTS agent_step_events (
    id          BIGSERIAL PRIMARY KEY,
    run_id      TEXT NOT NULL,
    node        TEXT NOT NULL,
    level       TEXT NOT NULL DEFAULT 'info',
    payload     JSONB NOT NULL DEFAULT '{}',
    ts          TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS agent_step_events_run_idx ON agent_step_events(run_id, id);

-- Auth: one row per person who has signed in (SSO). Upserted on every login; `is_admin` is
-- reserved for future role gating (access is domain-only today). Kept separate from the memory
-- store so it's queryable as plain operational data.
CREATE TABLE IF NOT EXISTS users (
    email      TEXT PRIMARY KEY,
    name       TEXT NOT NULL DEFAULT '',
    picture    TEXT,
    is_admin   BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    last_login TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- Audit: who approved/rejected at each human gate. One row per resume (raw decision payload).
-- Kept OUT of agent_step_events on purpose — that table drives SSE replay and its payloads are
-- parsed by the frontend, so audit rows would confuse the stream.
CREATE TABLE IF NOT EXISTS gate_decisions (
    id         BIGSERIAL PRIMARY KEY,
    run_id     TEXT NOT NULL,
    user_email TEXT,
    decisions  JSONB NOT NULL DEFAULT '{}',
    decided_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS gate_decisions_run_idx ON gate_decisions(run_id, id);
"""


def ensure_schema() -> None:
    with db_connect() as conn:
        with conn.cursor() as cur:
            cur.execute(_DDL)
        conn.commit()


def record_run(run_id: str, course: str, session: str, status: str,
               workflow: str = "classroom_quiz", user_email: str | None = None) -> None:
    with db_connect() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """INSERT INTO agent_runs (run_id, course, session, status, workflow, user_email)
                   VALUES (%s, %s, %s, %s, %s, %s)
                   ON CONFLICT (run_id) DO UPDATE SET status = EXCLUDED.status""",
                (run_id, course, session, status, workflow, user_email),
            )
        conn.commit()


def upsert_user(email: str, name: str = "", picture: str | None = None,
                is_admin: bool = False) -> bool:
    """Record a signed-in user on every login; returns their stored `is_admin` flag. Sets
    `created_at` once, bumps `last_login`, and syncs `is_admin` from config each login (admin status
    is driven by ADMIN_EMAILS). COALESCE keeps an existing picture if a login omits it."""
    with db_connect() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """INSERT INTO users (email, name, picture, is_admin, last_login)
                   VALUES (%s, %s, %s, %s, now())
                   ON CONFLICT (email) DO UPDATE
                     SET name = EXCLUDED.name,
                         picture = COALESCE(EXCLUDED.picture, users.picture),
                         is_admin = EXCLUDED.is_admin,
                         last_login = now()
                   RETURNING is_admin""",
                (email, name, picture, is_admin),
            )
            stored = bool(cur.fetchone()[0])
        conn.commit()
    return stored


def get_run_owner(run_id: str) -> str | None:
    """The email of the user who started a run (None for legacy/pre-auth runs). Used to authorize
    per-user access to a specific run."""
    try:
        with db_connect() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT user_email FROM agent_runs WHERE run_id = %s", (run_id,))
                row = cur.fetchone()
                return row[0] if row else None
    except Exception:
        return None


def record_gate_decision(run_id: str, user_email: str | None, decisions) -> None:
    """Audit who approved/rejected at a human gate (one row per resume). Best-effort — an audit
    write must never block the run, so failures are swallowed."""
    try:
        with db_connect() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO gate_decisions (run_id, user_email, decisions) VALUES (%s, %s, %s)",
                    (run_id, user_email, json.dumps(decisions)),
                )
            conn.commit()
    except Exception:
        pass


def list_runs(limit: int = 50, course: str | None = None, session: str | None = None,
              user_email: str | None = None) -> list[dict]:
    """Past runs, newest first (optionally filtered by course/session/owner) — powers the History
    view. Pass `user_email` to scope to one owner (non-admin users see only their own runs)."""
    where, params = [], []
    if course:
        where.append("course = %s"); params.append(course)
    if session:
        where.append("session = %s"); params.append(session)
    if user_email:
        where.append("user_email = %s"); params.append(user_email)
    clause = (" WHERE " + " AND ".join(where)) if where else ""
    params.append(limit)
    cols = ["run_id", "course", "session", "status", "started_at", "finished_at", "workflow", "user_email"]
    sql = ("SELECT run_id, course, session, status, started_at, finished_at, workflow, user_email "
           f"FROM agent_runs{clause} ORDER BY started_at DESC LIMIT %s")
    # Retry transient connect/DNS blips (Neon) so History doesn't hard-fail on a momentary drop.
    last_exc = None
    for attempt in range(3):
        try:
            with db_connect() as conn, conn.cursor() as cur:
                cur.execute(sql, params)
                return [
                    {c: (v.isoformat() if hasattr(v, "isoformat") else v) for c, v in zip(cols, row)}
                    for row in cur.fetchall()
                ]
        except Exception as exc:
            last_exc = exc
            _log.warning("list_runs attempt %d/3 failed (%s) — retrying", attempt + 1, type(exc).__name__)
            time.sleep(0.4)
    raise last_exc


def get_run_status(run_id: str) -> str | None:
    """The durable status of a run (running | awaiting_human | done | error | paused | dismissed),
    or None if unknown. Used by the redis SSE loop to decide when to close a cross-process stream."""
    try:
        with db_connect() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT status FROM agent_runs WHERE run_id = %s", (run_id,))
                row = cur.fetchone()
                return row[0] if row else None
    except Exception:
        return None


def set_run_status(run_id: str, status: str, *, finished: bool = False) -> None:
    with db_connect() as conn:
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
        with db_connect() as conn:
            with conn.cursor() as cur:
                cur.execute("UPDATE agent_runs SET status = 'stalled' WHERE status = 'running'")
                n = cur.rowcount
            conn.commit()
        return n or 0
    except Exception:
        return 0
