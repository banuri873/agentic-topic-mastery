---
name: run-dev-stack
description: >-
  Start and verify the whole app locally — the FastAPI backend (uvicorn :5001) + the Vite React
  frontend (:5173) — the reliable way. Use when the user says "run the app", "start the
  app/stack/servers", "boot the backend and frontend", "how do I run this", "the app won't start",
  or wants to bring the local dev environment up (optionally ingesting reading material first).
  Supersedes the stale README (which says Flask / :5000 — it's FastAPI / :5001 now).
---

# Run the dev stack (FastAPI :5001 + Vite React :5173)

Bring the app up locally and confirm it actually works. The backend is **FastAPI** (not Flask,
despite the README) served by **uvicorn on :5001**; the frontend is **Vite on :5173** and proxies
`/api` → `:5001`, so the browser sees one origin (session cookie + SSE work). Auth is **mandatory**
— the backend refuses to boot without OIDC creds in `.env`.

Working dir for everything: `agentic-mcq-generation-workflow/`.

## Preconditions (check first, fix if missing)
- `.venv` exists and deps installed: `. .venv/bin/activate && pip install -r requirements.txt`.
- Frontend deps: `cd frontend && npm install` (once).
- `.env` has, at minimum: `POSTGRES_STORE_DSN`, the LLM keys (`OPENROUTER_API_KEY` /
  `EMBEDDING_API_KEY`, or the proxy via `LLM_PROVIDER=proxy` + `OPENAI_API_KEY`), and the **auth**
  block (`OIDC_CLIENT_ID`, `OIDC_CLIENT_SECRET`, `SESSION_SECRET`, `OIDC_ALLOWED_DOMAIN`,
  `PUBLIC_BASE_URL=http://localhost:5173`, `FRONTEND_ORIGIN=http://localhost:5173`). Without the two
  OIDC values the backend fails fast with a clear RuntimeError — that is expected, not a bug.

## Procedure

### 1. (Optional, one-time) ingest reading material into memory
```bash
. .venv/bin/activate && export PYTHONPATH=.
python -m backend.ingestion.cli --tree reading_materials/ \
    --curriculum docs/Gen-AI-Course-Curriculum.xlsx      # add --dry-run to preview counts
```
Idempotent (content-hash keyed). Only needed on a fresh DB or after adding materials.

### 2. Start the backend (:5001), background, logging to logs/
```bash
. .venv/bin/activate && export PYTHONPATH=.
uvicorn backend.api.main:app --port 5001 > logs/api.log 2>&1 &
```
Poll until ready (don't declare up until these pass):
```bash
curl -s http://localhost:5001/api/health           # {"status":"ok"}
curl -s http://localhost:5001/api/ready            # {"ready":true,"store":true,...}
```
If it exited instantly, read `logs/api.log` — a missing `OIDC_CLIENT_ID/SECRET` is the usual cause.

### 3. Start the frontend (:5173), background
```bash
cd frontend && npm run dev > ../logs/frontend.log 2>&1 &
```
Verify it's up and the proxy reaches the backend:
```bash
curl -s -o /dev/null -w "%{http_code}\n" http://localhost:5173            # 200
curl -s http://localhost:5173/api/health                                  # {"status":"ok"} (via proxy)
```

### 4. Open the app
`http://localhost:5173` → you'll be bounced to `/login` → "Sign in with Google" (@nxtwave.co.in).

## Verify (the stack is genuinely working)
- `/api/health` and `/api/ready` both 200.
- `curl http://localhost:5173/api/health` returns ok (proves the proxy → backend link).
- Logged in, the sidebar course dropdown lists courses (proves DB + auth + frontend end-to-end).

## Stop / restart
```bash
pkill -f "uvicorn backend.api.main:app"   # stop backend
pkill -f "vite"                            # stop frontend
```
Restart backend after any backend code or `.env` change (settings + `@lru_cache`d LLM builders load
at boot). The frontend hot-reloads via Vite HMR — no restart needed for frontend edits.

## Notes / gotchas
- **Ports:** backend 5001, frontend 5173. The README's Flask/:5000 instructions are outdated.
- **Dev auth cookie:** keep `PUBLIC_BASE_URL` + `FRONTEND_ORIGIN` = `http://localhost:5173` so the
  whole OIDC round-trip goes through the Vite proxy and the session cookie is same-origin. If the
  Google redirect URI isn't `http://localhost:5173/api/auth/callback`, login silently fails.
- **Redis/workers:** default `RUN_BACKEND=memory` (in-process) needs no Redis/worker. Only start
  `python -m backend.worker` when `RUN_BACKEND=redis`.
- **Logs** live in `logs/` (git-ignored). `tail -f logs/api.log` to watch a run.
