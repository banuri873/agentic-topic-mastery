"""Connection helpers that pin `search_path` — required on Neon's pooled endpoint.

**The failure this exists to prevent.** All DSNs point at Neon's pooler (`...-pooler...`), and the
pooler hands out sessions with an **empty `search_path`**. Every unqualified table name then fails:

    SELECT count(*) FROM store   →  UndefinedTable: relation "store" does not exist
    CREATE TABLE IF NOT EXISTS … →  InvalidSchemaName: no schema has been selected to create in

The same DSN with `-pooler` removed reports `'"$user", public'` and works, so this is a property of
the pooled endpoint, not of the database. It can appear mid-deployment with no code change, taking the
whole app down: `ensure_schema()`, `list_courses()`, LangGraph's store and checkpointer all use bare
table names.

**Why a post-connect `SET` and not a connection parameter.** Neon's pooler rejects the libpq route
outright — `options=-c search_path=public` fails the connection with *"unsupported startup parameter in
options: search_path"*. `SET search_path TO public` after connecting is accepted and is what both
helpers below do.

Use `connect()` for one-off psycopg connections and pass `configure_connection` as a
`ConnectionPool(configure=…)` hook so every pooled connection is pinned as it is handed out — including
ones the pool re-establishes after Neon drops an idle backend.
"""
from __future__ import annotations

from typing import Any

import psycopg

from backend.settings import settings

# Schema every table in this app lives in. Kept as a constant so the pin is stated in one place.
SEARCH_PATH = "public"
_SET_SEARCH_PATH = f"SET search_path TO {SEARCH_PATH}"


def configure_connection(conn: psycopg.Connection) -> None:
    """Pin `search_path` on a pooled connection. Wire in as `ConnectionPool(configure=…)`.

    Runs on every connection the pool opens, so a reconnect after an idle drop is pinned too. Commits
    when the connection is not autocommit, because the pool hands the connection over afterwards and
    an open transaction would otherwise carry into the caller's work.
    """
    conn.execute(_SET_SEARCH_PATH)
    if not conn.autocommit:
        conn.commit()


def connect(dsn: str | None = None, **kwargs: Any) -> psycopg.Connection:
    """A psycopg connection with `search_path` already pinned.

    Drop-in for `psycopg.connect(settings.agent_dsn)`; defaults to that same DSN.
    """
    conn = psycopg.connect(dsn or settings.agent_dsn, **kwargs)
    try:
        conn.execute(_SET_SEARCH_PATH)
        if not conn.autocommit:
            conn.commit()
    except Exception:
        conn.close()
        raise
    return conn
