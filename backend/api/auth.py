"""SSO authentication (OIDC, e.g. Google Workspace) — app-level via Authlib.

Flow: the browser hits `/api/auth/login` → redirect to the IdP → IdP calls back `/api/auth/callback`
→ we verify the account (domain-restricted to `oidc_allowed_domain`), upsert the user for audit, and
store `{email, name, picture, is_admin}` in a signed, HttpOnly **session cookie** (Starlette
`SessionMiddleware`). Because it's a same-origin cookie, the SSE `/api/agent/stream` endpoint is
authenticated automatically (EventSource can't send an Authorization header — this is exactly why
cookie/SSO was chosen).

Auth is ALWAYS mandatory: `require_user` rejects any request without a valid session, and the app
fails fast at boot if OIDC creds are missing (`settings.require_auth_ready`). CLI ingestion and tests
are unaffected — they never go through HTTP.
"""
from __future__ import annotations

import logging
from typing import Any

from authlib.integrations.starlette_client import OAuth
from fastapi import APIRouter, Request
from fastapi.responses import RedirectResponse

from backend.agent.storage import upsert_user
from backend.api.schemas import ApiError
from backend.settings import settings

_log = logging.getLogger(__name__)

router = APIRouter(prefix="/api/auth")

# Mandatory auth: refuse to import a half-configured auth layer.
settings.require_auth_ready()

_oauth = OAuth()
_oauth.register(
    name="sso",
    server_metadata_url=settings.oidc_metadata_url,
    client_id=settings.oidc_client_id,
    client_secret=settings.oidc_client_secret,
    client_kwargs={"scope": "openid email profile"},
)


def require_user(request: Request) -> dict:
    """FastAPI dependency guarding protected routes — always enforces a valid session."""
    user = request.session.get("user")
    if not user:
        raise ApiError("authentication required", "unauthenticated", 401)
    return user


@router.get("/login")
async def login(request: Request):
    redirect_uri = f"{settings.public_base_url.rstrip('/')}/api/auth/callback"
    return await _oauth.sso.authorize_redirect(request, redirect_uri)


@router.get("/callback")
async def callback(request: Request):
    try:
        token = await _oauth.sso.authorize_access_token(request)
    except Exception as exc:
        _log.warning("OIDC callback failed: %s", exc)
        raise ApiError("sign-in failed", "auth_failed", 401)
    info: dict[str, Any] = token.get("userinfo") or {}
    email = (info.get("email") or "").lower()
    domain = settings.oidc_allowed_domain.strip().lower()
    if domain and not email.endswith("@" + domain):
        raise ApiError(f"access restricted to @{domain} accounts", "auth_forbidden", 403)
    name = info.get("name") or email
    picture = info.get("picture")
    is_admin = settings.is_admin(email)            # admin status is driven by ADMIN_EMAILS
    upsert_user(email, name, picture, is_admin)    # audit: record/refresh on every login
    request.session["user"] = {"email": email, "name": name, "picture": picture, "is_admin": is_admin}
    return RedirectResponse(settings.frontend_origin)


@router.post("/logout")
async def logout(request: Request):
    request.session.pop("user", None)
    return {"ok": True}


@router.get("/me")
async def me(request: Request):
    """Current signed-in user (for the frontend to decide login state). 401 when absent."""
    user = request.session.get("user")
    if not user:
        raise ApiError("authentication required", "unauthenticated", 401)
    return {"authenticated": True, "user": user}
