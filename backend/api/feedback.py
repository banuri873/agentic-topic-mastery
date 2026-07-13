"""Read-only feedback-rules endpoint — serves what the system has learned, for transparency.

FastAPI router. Returns the active (non-superseded) learned authoring rules with their metadata
(hit_count, source, category, checkpoint_ref, aliases) so the UI can show how each lesson was
reinforced over time.
"""
from __future__ import annotations

from fastapi import APIRouter

from backend.memory import app_store, list_feedback_rules

router = APIRouter(prefix="/api/feedback-rules")


@router.get("")
def get_feedback_rules():
    """All learned feedback rules with metadata, ranked by hit_count (empty list if none yet)."""
    return {"feedback_rules": list_feedback_rules(app_store())}
