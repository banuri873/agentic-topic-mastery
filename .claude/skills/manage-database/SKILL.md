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
  `("content", course, session)` chunks, `("outcomes", course, session)`,
  `("source", course, session)`, `("rubric_checkpoints",)`, `("rubric_config",)`, `("feedback",)`
  learned rules (embedded in semantic/hybrid mode), `("interview_bank", course, topic)` (embedded).
- **Course catalog** (`backend/catalog/schema.py`, `ensure_catalog_schema()`): 11 `catalog_*` tables —
  `catalog_courses/topics/sessions/units/content_items/session_sources/exams/bank_questions/`
  `question_assets/unit_concept_tags/import_runs`. The relational mirror of the portal export
  (course → topics → sessions → units), with production ordering and every source artifact.

**Which namespaces hold vectors, and why it matters.** Only two are ever searched by meaning —
`("feedback",)` (`memory.py:375,523,620`) and `("interview_bank", …)` (`memory.py:739` →
`mock_interview.py:415`). Everything else is fetched by identifier, so embedding it costs an API call
per item and produces rows no code path can read. `("content", …)` chunks are written `embed=False`
for exactly this reason: `get_session()`, their only reader, is never called. A `rejected_questions.*`
namespace also holds ~12 vectors with no code reference at all — dead data from an abandoned feature.

## Procedure

### Apply / verify schema (idempotent, safe)
```bash
python -c "from backend.agent.storage import ensure_schema; ensure_schema(); print('schema OK')"
python -m backend.catalog.schema        # the catalog_* tables
psql "$POSTGRES_STORE_DSN" -c "CREATE EXTENSION IF NOT EXISTS vector;" -c "\dt"
```
(`ensure_schema()` also runs automatically at API boot via `warm_agent()`.)

### Import / verify the course catalog
```bash
python -m backend.catalog.importer --dry-run          # parse + print all 71 derived sessions, no writes
python -m backend.catalog.importer                    # full replace per course (see the guard below)
python -m backend.catalog.importer --skip-layer-b     # catalog tables only; leaves the KV store alone
python -m backend.catalog.reconcile --skip-db         # source-side checks only (no DB needed)
python -m backend.catalog.reconcile                   # all 56 checks incl. DB parity + round-trip
```
`--skip-layer-b` is the non-destructive mode: Layer A only touches `catalog_*` tables. **Layer B is
destructive** — it clears `content`/`outcomes`/`source` for the replaced course slugs (including the
retired `introduction_to_*` names) and rewrites them. It never touches feedback, the rubric, the
interview bank or run history, and proves it: `importer.protected_snapshot()` is compared before and
after, and the run fails if any protected count moves.

Expected counts for the 2026-07-29 export: 3 courses · 28 topics · **71 sessions** · 340 units ·
**6,785 questions (3,696 of them under `exam_sections`, not `contents`)** · 151 exams · 227 sources.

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
- Reset a namespace: delete via the memory helpers, never raw SQL on `store`/`store_vectors`
  (`clear_session_content` for one session, `clear_course` for a whole course slug — both go through
  `store.delete`, so the matching `store_vectors` rows go with them).
- Replace a course from the export: `python -m backend.catalog.importer` (Layer B). State the row counts
  it will remove first — query them with the "what would Layer B delete" snippet below.

```sql
-- what a Layer B replace would remove, per course slug
SELECT split_part(prefix,'.',1) AS ns, split_part(prefix,'.',2) AS course, count(*)
  FROM store WHERE split_part(prefix,'.',1) IN ('content','outcomes','source')
 GROUP BY 1,2 ORDER BY 2,1;
```

## Verify
- `\dt` lists all expected tables; `SELECT extname FROM pg_extension WHERE extname='vector';` → present.
- Inspection queries return sane counts; no destructive step ran without a confirm + backup.
- `python -m backend.catalog.reconcile` → all checks pass. The load-bearing ones:
  ```sql
  -- the regression that motivated the whole verification suite: half the bank lives one level deeper
  SELECT unit_type, source_path, count(*) FROM catalog_bank_questions GROUP BY 1,2;
  --   expect ('ASSESSMENT','exam_sections', 3696)
  SELECT count(*) FROM catalog_units WHERE session_id IS NULL AND unit_type <> 'ASSESSMENT';  -- 0
  SELECT count(*) FROM catalog_units WHERE unit_name IS NULL AND resolved_name IS NULL;        -- 0
  -- no vectors outside the two namespaces that are actually searched
  SELECT split_part(s.prefix,'.',1), count(*) FROM store_vectors v JOIN store s USING (prefix,key)
   GROUP BY 1;   -- expect only feedback + interview_bank
  -- the prior-sessions query later specs depend on
  SELECT display_title, seq_order FROM catalog_sessions
   WHERE topic_id = :topic AND seq_order < :n ORDER BY seq_order;
  ```

## Notes / gotchas
- Neon drops idle connections — the app's pool sets `check` + `max_idle=120`; ad-hoc `psql` is fine.
- The DSN contains a password (git-ignored `.env`) — never paste it into committed files or logs.
  **`set -a && . ./.env` echoes it into the terminal** — read it via `backend.settings` instead and
  pass it as an argument, never print it.
- `store.prefix` is the dot-joined namespace; filter with `LIKE 'content.%'` etc.
- **`search_path` is empty on the pooled endpoint.** Connect via `backend.db.connect()` (or a pool
  built by `make_neon_pool`, which sets `configure=configure_connection`). A raw
  `psycopg.connect(dsn)` to `...-pooler...` gets `search_path=''`, and then *every* unqualified name
  fails — `SELECT … FROM store` → `UndefinedTable`, `CREATE TABLE …` → `InvalidSchemaName`. This can
  take the whole app down with no code change. The libpq route (`options=-c search_path=public`) is
  **rejected** by Neon's pooler; a post-connect `SET search_path TO public` is what works.
- **`pg_dump` 16 cannot dump this database** (server is PG 18 → "server version mismatch"). Either
  install `postgresql-client-18` or take a logical backup of the irreplaceable rows:
  ```bash
  python -c "
  import gzip, json; from backend.db import connect
  with connect() as c, c.cursor() as cur, gzip.open('backup_store.jsonl.gz','wt') as fh:
      cur.execute('SELECT prefix,key,value FROM store ORDER BY prefix,key')
      for p,k,v in cur: fh.write(json.dumps({'prefix':p,'key':k,'value':v})+chr(10))"
  ```
- Presigned S3 URLs in the export (transcripts, coding assets) expire ~7 days after it is generated,
  and are signed for **GET only** — a `HEAD` returns 403 regardless of expiry. `httpx` logs the full
  signed URL at INFO, so call `transcripts.quiet_http_logging()` before fetching.
