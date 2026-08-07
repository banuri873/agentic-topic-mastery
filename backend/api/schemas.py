"""Shared API types for the FastAPI app.

`ApiError` preserves the Flask app's `{"error": …, "code": …}` + HTTP-status contract exactly, so the
frontend's `api.js` error parser (`j()`, reads `body.error` / `body.code`) is unchanged after the
migration. Request bodies are permissive Pydantic models (all fields optional with defaults) so the
lenient `request.get_json(silent=True) or {}` behavior is kept and the ORIGINAL hand-rolled
validation (with its specific messages/codes) still runs in the routers — rather than FastAPI's
default 422 shape, which the frontend doesn't understand.
"""
from __future__ import annotations

from typing import Any, List

from pydantic import BaseModel


class ApiError(Exception):
    """Raised by routers; mapped to a JSON `{error, code}` response by the handler in main.py."""

    def __init__(self, message: str, code: str, status: int):
        super().__init__(message)
        self.message = message
        self.code = code
        self.status = status


class RunBody(BaseModel):
    course: str = ""
    session: str = ""
    workflow: str = "classroom_quiz"
    target_outcome_count: Any = 0        # kept Any → replicate int(... or 0) + its exact error
    custom_split: bool = False
    force_refresh: bool = False          # content_audit: bypass the docs/evidence cache this run
    sessions: List[Any] = []
    module_name: str = ""
    topic_name: str = ""


class ResumeBody(BaseModel):
    decisions: Any = []                  # list (question gates) OR dict (outcome/split gates)


class ImproveBody(BaseModel):
    question: Any = None
    feedback: str = ""
    gate: str = ""
