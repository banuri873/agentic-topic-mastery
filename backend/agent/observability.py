"""LangSmith tracing wiring (Feature 5.1).

LangChain auto-traces every LLM/chain call to LangSmith when the `LANGCHAIN_*` env vars are set.
pydantic-settings only fills the `settings` object from `.env`, not `os.environ`, so we export those
vars here, once, before any LLM call. Call `init_tracing()` at each entrypoint (API warm-up + CLI).

To enable: in `agentic-mcq-generation-workflow/.env` set
    LANGSMITH_TRACING=true
    LANGSMITH_API_KEY=lsv2_pt_...
    LANGSMITH_PROJECT=agentic-mcq-workflow
(blank key / LANGSMITH_TRACING=false → tracing off, this is a silent no-op).
"""
from __future__ import annotations

import os

from backend.settings import settings

_DONE = False


def init_tracing() -> bool:
    """Turn on LangSmith tracing if configured. Idempotent. Returns True iff tracing is active."""
    global _DONE
    if _DONE:
        return os.environ.get("LANGCHAIN_TRACING_V2") == "true"
    _DONE = True

    if not settings.langsmith_tracing or not settings.langsmith_api_key.strip():
        return False

    os.environ["LANGCHAIN_TRACING_V2"] = "true"
    os.environ["LANGCHAIN_API_KEY"] = settings.langsmith_api_key.strip()
    os.environ["LANGCHAIN_PROJECT"] = settings.langsmith_project or "agentic-mcq-workflow"
    os.environ.setdefault("LANGCHAIN_ENDPOINT", "https://api.smith.langchain.com")
    print(f"[observability] LangSmith tracing → project '{os.environ['LANGCHAIN_PROJECT']}'")
    return True
