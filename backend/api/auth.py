"""SSO authentication (OIDC, e.g. Google Workspace) — app-level via Authlib.

Flow: the browser hits `/api/auth/login` → redirect to the IdP → IdP calls back `/api/auth/callback`
→ we verify the account (optional domain restriction) and store `{email, name}` in a signed,
HttpOnly **session cookie** (Starlette `SessionMiddleware`). Because it's a same-origin cookie, the
SSE `/api/agent/stream` endpoint is authenticated automatically (EventSource can't send an
Authorization header — this is exactly why cookie/SSO was chosen).

Auth is ENFORCED only when OIDC client credentials are configured (`settings.auth_active`). With them
blank the `require_user` dependency is a no-op, so the CLI, local dev, and the test harness keep
working with zero configuration and the self-learning engine is reachable without an IdP.
"""
from __future__ import annotations

import logging
from typing import Any, Optional

from authlib.integrations.starlette_client import OAuth
from fastapi import APIRouter, Request
from fastapi.responses import RedirectResponse

from backend.api.schemas import ApiError
from backend.settings import settings

_log = logging.getLogger(__name__)

router = APIRouter(prefix="/api/auth")

_oauth = OAuth()
if settings.auth_active:
    _oauth.register(
        name="sso",
        server_metadata_url=settings.oidc_metadata_url,
        client_id=settings.oidc_client_id,
        client_secret=settings.oidc_client_secret,
        client_kwargs={"scope": "openid email profile"},
    )


def require_user(request: Request) -> Optional[dict]:
    """FastAPI dependency guarding protected routes. No-op when auth is disabled."""
    if not settings.auth_active:
        return None
    user = request.session.get("user")
    if not user:
        raise ApiError("authentication required", "unauthenticated", 401)
    return user


@router.get("/login")
async def login(request: Request):
    if not settings.auth_active:
        return RedirectResponse(settings.frontend_origin)   # auth off → nothing to log into
    redirect_uri = f"{settings.public_base_url.rstrip('/')}/api/auth/callback"
    return await _oauth.sso.authorize_redirect(request, redirect_uri)


@router.get("/callback")
async def callback(request: Request):
    if not settings.auth_active:
        return RedirectResponse(settings.frontend_origin)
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
    request.session["user"] = {"email": email, "name": info.get("name") or email}
    return RedirectResponse(settings.frontend_origin)


@router.post("/logout")
async def logout(request: Request):
    request.session.pop("user", None)
    return {"ok": True}


@router.get("/me")
async def me(request: Request):
    """Current signed-in user (for the frontend to decide login state). 401 when required + absent."""
    if not settings.auth_active:
        return {"authenticated": True, "auth": "disabled"}
    user = request.session.get("user")
    if not user:
        raise ApiError("authentication required", "unauthenticated", 401)
    return {"authenticated": True, "user": user}
