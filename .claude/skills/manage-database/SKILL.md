---
name: manage-database
description: >-
  Safely inspect and maintain this app's Postgres (Neon) — schema, pgvector, and data. Use when the
  user says "check/apply the schema", "inspect the database", "enable pgvector", "back up the DB",
  "who has logged in / list users", "list runs / gate decisions", "how much content is ingested",
  "reset the memory", or asks anything operational about the database. Read-only inspection is always
  safe; any destructive action requires an explicit confirm + a backup first.
---

# Manage the database (Neon Postgres + pgvector)

One place for schema and data operations. The DSN is `settings.postgres_store_dsn` (env
`POSTGRES_STORE_DSN`); operational tables use `settings.agent_dsn` (falls back to the same DSN).
Working dir: `agentic-mcq-generation-workflow/`; activate `.venv` + `export PYTHONPATH=.` first.

**Golden rule:** inspection/read queries freely; **never** run a destructive statement (DROP,
DELETE, TRUNCATE, re-ingest with `--replace`, reset) without (a) stating exactly what it will remove,
(b) getting an explicit "yes", and (c) taking a `pg_dump` backup first.

## The tables (what lives where)
- **Operational** (`backend/agent/storage.py`, idempotent DDL in `ensure_schema()`):
  `agent_runs` (run registry incl. `user_email`), `agent_step_events` (SSE replay log),
  `users` (SSO audit: email, name, picture, is_admin, last_login), `gate_decisions` (who
  approved/rejected at each gate).
- **LangGraph checkpointer** (created by `PostgresSaver.setup()`): `checkpoints`,
  `checkpoint_blobs`, `checkpoint_writes`, `checkpoint_migrations` — resumable run state. Don't
  hand-edit.
- **Long-term memory store** (`backend/memory.py`, LangGraph `PostgresStore`): tables `store` +
  `store_vectors`. Logical namespaces (key → value):
  `("content", course, session)` chunks (embedded), `("outcomes", course, session)`,
  `("source", course, session)`, `("rubric_checkpoints",)`, `("rubric_config",)`, `("feedback",)`
  learned rules (embedded in semantic/hybrid mode).

## Procedure

### Apply / verify schema (idempotent, safe)
```bash
python -c "from backend.agent.storage import ensure_schema; ensure_schema(); print('schema OK')"
psql "$POSTGRES_STORE_DSN" -c "CREATE EXTENSION IF NOT EXISTS vector;" -c "\dt"
```
(`ensure_schema()` also runs automatically at API boot via `warm_agent()`.)

### Inspect (read-only)
```bash
DSN="$POSTGRES_STORE_DSN"
psql "$DSN" -c "SELECT email,name,is_admin,last_login FROM users ORDER BY last_login DESC;"
psql "$DSN" -c "SELECT run_id,course,session,workflow,status,user_email,started_at FROM agent_runs ORDER BY started_at DESC LIMIT 20;"
psql "$DSN" -c "SELECT run_id,user_email,decided_at FROM gate_decisions ORDER BY id DESC LIMIT 20;"
# content ingested per course/session (memory store):
psql "$DSN" -c "SELECT prefix, count(*) FROM store GROUP BY prefix ORDER BY 1 LIMIT 40;"
```
Prefer the Python helpers where they exist: `list_runs()`, `get_run_owner()` (storage.py);
`load_rubric()`, `top_feedback_rules()` (memory.py).

### Back up (before anything destructive)
```bash
pg_dump "$POSTGRES_STORE_DSN" -Fc -f backup_$(date +%F).dump    # pass the date in; don't rely on now()
```

### Feedback-rule maintenance (learned memory)
```bash
python -m backend.agent.memory_admin backfill --dry-run   # embed existing rules (then without --dry-run)
python -m backend.agent.memory_admin fold --dry-run       # merge paraphrase-duplicate rules
```

### Destructive (guarded — confirm + backup first)
- Re-ingest a session's content: `python -m backend.ingestion.cli --tree … --replace` (clears+re-embeds).
- Reset a namespace: delete via the memory helpers, never raw SQL on `store`/`store_vectors`.

## Verify
- `\dt` lists all expected tables; `SELECT extname FROM pg_extension WHERE extname='vector';` → present.
- Inspection queries return sane counts; no destructive step ran without a confirm + backup.

## Notes / gotchas
- Neon drops idle connections — the app's pool sets `check` + `max_idle=120`; ad-hoc `psql` is fine.
- The DSN contains a password (git-ignored `.env`) — never paste it into committed files or logs.
- `store.prefix` is the dot-joined namespace; filter with `LIKE 'content.%'` etc.
