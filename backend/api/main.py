"""FastAPI app for the content library + agentic generation API.

Replaces the Flask app (`backend/api/app.py`, removed at cutover). Run:
    uvicorn backend.api.main:app --port 5001                       # single process (dev)
    gunicorn -k uvicorn.workers.UvicornWorker -w 4 backend.api.main:app   # prod (many API workers)
    python -m backend.worker                                       # run-worker(s) (RUN_BACKEND=redis)

The `lifespan` startup warms the store pool + agent graph/checkpointer ONCE (same as the old
`create_app(warm=…)`), so the first request isn't a cold init. Endpoints are sync `def` and run in
Starlette's threadpool, so the sync store/DB/LLM layers — and the self-evolving learning system — are
reused unchanged. SSO auth (OIDC) is enforced only when configured (`settings.auth_active`).
"""
from __future__ import annotations

import logging
import os
from contextlib import asynccontextmanager

import anyio.to_thread
from fastapi import Depends, FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from starlette.middleware.sessions import SessionMiddleware

from backend.api.agent import router as agent_router
from backend.api.auth import require_user, router as auth_router
from backend.api.catalog import router as catalog_router
from backend.api.content import router as content_router
from backend.api.feedback import router as feedback_router
from backend.api.rubric import router as rubric_router
from backend.api.schemas import ApiError
from backend.settings import settings

logging.basicConfig(level=os.environ.get("LOG_LEVEL", "INFO"),
                    format="%(asctime)s %(levelname)s %(name)s: %(message)s")

# Sync `def` endpoints occupy Starlette's AnyIO threadpool. Lift the default cap (40) so concurrent
# DB/LLM calls don't queue behind each other — keeps the API responsive under load (perf goal).
_THREADPOOL_TOKENS = int(os.environ.get("API_THREADPOOL_TOKENS", "80") or "80")


@asynccontextmanager
async def lifespan(app: FastAPI):
    from backend.agent.graph import warm_agent
    from backend.memory import app_store

    anyio.to_thread.current_default_thread_limiter().total_tokens = _THREADPOOL_TOKENS
    app_store()
    warm_agent()  # init_tracing + ensure_schema + ensure_rubric_checkpoints + reconcile_stalled + build_graph
    yield


app = FastAPI(title="Agentic MCQ Generation API", version="1.0.0", lifespan=lifespan)

# Session cookie (signs the SSO session; also holds the OIDC login state). same_site="lax" is
# required so the cookie survives the top-level redirect back from Google; https_only in prod only.
app.add_middleware(SessionMiddleware, secret_key=settings.session_secret,
                   https_only=settings.is_prod, same_site="lax")

# Auth is mandatory, so CORS is always credentialed against a specific origin (browsers forbid
# "*" + credentials).
app.add_middleware(CORSMiddleware, allow_origins=[settings.frontend_origin],
                   allow_credentials=True, allow_methods=["*"], allow_headers=["*"])


@app.exception_handler(ApiError)
async def _api_error_handler(request: Request, exc: ApiError) -> JSONResponse:
    """Preserve the Flask `{error, code}` + status contract the frontend's api.js parser expects."""
    return JSONResponse({"error": exc.message, "code": exc.code}, status_code=exc.status)


@app.middleware("http")
async def _limit_upload_size(request: Request, call_next):
    """Reject oversized uploads by Content-Length BEFORE the body is read (OOM guard — audit #6).
    Must be middleware: an in-endpoint check runs only after FastAPI has already parsed the body."""
    if request.method == "POST" and request.url.path == "/api/content/upload":
        try:
            clen = int(request.headers.get("content-length") or 0)
        except (TypeError, ValueError):
            clen = 0
        if clen > settings.max_upload_mb * 1024 * 1024:
            return JSONResponse(
                {"error": f"upload too large (max {settings.max_upload_mb} MB)", "code": "file_too_large"},
                status_code=413)
    return await call_next(request)


# Auth routes are public (login/callback/me/logout). The data + agent routers are guarded by the
# require_user dependency, which always enforces a valid SSO session (auth is mandatory).
app.include_router(auth_router)
_guard = [Depends(require_user)]
app.include_router(content_router, dependencies=_guard)
app.include_router(catalog_router, dependencies=_guard)
app.include_router(rubric_router, dependencies=_guard)
app.include_router(feedback_router, dependencies=_guard)
app.include_router(agent_router, dependencies=_guard)


@app.get("/api/health")
def health():
    """Liveness — always cheap, never touches external deps."""
    return {"status": "ok"}


@app.get("/api/ready")
def ready():
    """Readiness — pings the store (and Redis when in redis mode) so a load balancer can gate traffic."""
    checks = {"store": False, "redis": None}
    try:
        from backend.memory import app_store
        app_store()
        checks["store"] = True
    except Exception as exc:
        checks["store_error"] = str(exc)
    if settings.run_backend == "redis":
        try:
            from backend.agent.coordinator import get_coordinator
            checks["redis"] = bool(get_coordinator()._r.ping())  # type: ignore[attr-defined]
        except Exception as exc:
            checks["redis"] = False
            checks["redis_error"] = str(exc)
    ok = checks["store"] and (checks["redis"] is not False)
    return JSONResponse({"ready": ok, **checks}, status_code=200 if ok else 503)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("backend.api.main:app", host="0.0.0.0", port=5001,
                reload=os.environ.get("FASTAPI_RELOAD", "").strip().lower() in ("1", "true", "yes", "on"))
