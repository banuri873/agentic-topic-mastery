"""Read-only rubric endpoint — serves the in-memory rubric for the viewer (FastAPI router)."""
from __future__ import annotations

from fastapi import APIRouter

from backend.domain.rubric_seed import CATEGORY_MIN
from backend.memory import app_store, load_rubric

router = APIRouter(prefix="/api/rubric")


@router.get("")
def get_rubric():
    """The global rubric: the checkpoints + per-(scope, category) minimum points."""
    rubric = load_rubric(app_store())
    return {
        "category_min": CATEGORY_MIN,
        "checkpoints": rubric["checkpoints"],
    }
