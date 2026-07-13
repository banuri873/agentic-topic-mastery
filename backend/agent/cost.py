"""Real spend from OpenRouter (Feature 5.2).

OpenRouter's `GET /api/v1/auth/key` returns the key's cumulative `usage` (USD spent) + `limit` /
`limit_remaining`. We use it two ways:
  • a live **balance** for the header badge (`key_usage()`), and
  • the **exact cost of one run** = `usage` snapshot AFTER − BEFORE the run (`snapshot()` diff).

The API key is read server-side only and never returned to the browser. All calls are wrapped so a
network blip can never break a run or the UI — they just degrade to `None`.
"""
from __future__ import annotations

import threading
import time
import urllib.request
import json
from typing import Any, Dict, Optional

from backend.settings import settings

_URL = "https://openrouter.ai/api/v1/auth/key"
_LOCK = threading.Lock()
_CACHE: Dict[str, Any] = {"at": 0.0, "data": None}
_CACHE_TTL = 5.0   # seconds — avoid hammering the endpoint from the badge poll

# Live USD→INR exchange rate (Feature 5.4 follow-up). Cached for hours — FX moves slowly — and
# degrades to the configured fixed rate on any failure, so the cost display tracks the real rupee
# value without a human editing .env, and an FX outage can never break a run or the UI.
_FX_LOCK = threading.Lock()
_FX_CACHE: Dict[str, Any] = {"at": 0.0, "rate": None}


def key_usage(*, force: bool = False) -> Optional[Dict[str, Any]]:
    """Live key usage/balance, or None on any failure. Cached ~5s."""
    # Under the proxy provider, OpenRouter's /auth/key balance diff is meaningless (no OpenRouter
    # spend) → return None so cost degrades to the token-price estimate instead of a misleading ₹0.
    if settings.llm_provider != "openrouter":
        return None
    key = (settings.openrouter_api_key or "").strip()
    if not key:
        return None
    now = time.time()
    with _LOCK:
        if not force and _CACHE["data"] is not None and (now - _CACHE["at"]) < _CACHE_TTL:
            return _CACHE["data"]
    try:
        req = urllib.request.Request(_URL, headers={"Authorization": f"Bearer {key}"})
        with urllib.request.urlopen(req, timeout=8) as resp:
            raw = json.load(resp).get("data", {})
        data = {
            "usage": float(raw.get("usage", 0) or 0),
            "limit": raw.get("limit"),
            "limit_remaining": raw.get("limit_remaining"),
            "usage_daily": raw.get("usage_daily"),
            "usage_weekly": raw.get("usage_weekly"),
            "usage_monthly": raw.get("usage_monthly"),
        }
        with _LOCK:
            _CACHE["at"], _CACHE["data"] = now, data
        return data
    except Exception:
        return None


def snapshot() -> Optional[float]:
    """Current cumulative `usage` (USD), or None if unavailable. Forces a fresh read."""
    data = key_usage(force=True)
    return data["usage"] if data else None


def run_cost(before: Optional[float], after: Optional[float]) -> Optional[float]:
    """Exact USD a run cost = after − before (clamped ≥0). None if either snapshot is missing."""
    if before is None or after is None:
        return None
    return max(0.0, round(after - before, 6))


def usd_to_inr_rate() -> float:
    """Live USD→INR rate, cached ~6h; falls back to the configured fixed rate on any failure.

    The ₹ figures in the cost report/badge are exact-USD × this rate, so this keeps them current
    against the real (drifting) rupee value with no manual .env edits. Disable via FX_LIVE=false to
    pin the fixed `settings.usd_to_inr`. Never raises — a bad/blocked FX call just returns the
    fallback, so it can't break a run or the UI."""
    fallback = settings.usd_to_inr
    if not settings.fx_live:
        return fallback
    now = time.time()
    with _FX_LOCK:
        if _FX_CACHE["rate"] is not None and (now - _FX_CACHE["at"]) < settings.fx_cache_ttl_seconds:
            return _FX_CACHE["rate"]
    try:
        req = urllib.request.Request(settings.fx_api_url, headers={"User-Agent": "agentic-mcq/1.0"})
        with urllib.request.urlopen(req, timeout=8) as resp:
            rate = float(json.load(resp).get("rates", {}).get("INR"))
        if not (50.0 < rate < 200.0):   # sanity-guard against garbage/placeholder responses
            return fallback
        with _FX_LOCK:
            _FX_CACHE["at"], _FX_CACHE["rate"] = now, rate
        return rate
    except Exception:
        return fallback
