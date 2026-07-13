"""Optional curriculum enrichment from Gen-AI-Course-Curriculum.xlsx.

Sheet `courses-curriculum` has columns: Course | Prerequisite Sessions | Session Title |
KeyTakeAways | Outline | Tools | Version. The `Course` cell is filled only on a course's
first row, so it is forward-filled down. This is **enrichment only** — any failure is logged
and ingestion proceeds with heading-derived outcomes.
"""
from __future__ import annotations

import logging
import re
from pathlib import Path

from backend.ingestion.parse import slugify

logger = logging.getLogger(__name__)

# (course_slug, session_slug) -> {"session_title", "module", "outcomes"}
CurriculumMap = dict[tuple[str, str], dict]


def _split_outcomes(raw: str) -> list[str]:
    parts = re.split(r"[\n•]|\s-\s|^- ", raw)
    return [p.strip(" -\t") for p in parts if p and p.strip(" -\t")]


def parse_curriculum(path: str | Path) -> CurriculumMap:
    out: CurriculumMap = {}
    try:
        import openpyxl

        wb = openpyxl.load_workbook(path, data_only=True)
        ws = wb["courses-curriculum"]
    except Exception as exc:  # missing file / sheet / openpyxl — non-fatal
        logger.warning("curriculum parse skipped (%s): %s", path, exc)
        return out

    rows = list(ws.iter_rows(values_only=True))
    if not rows:
        return out
    header = [str(c).strip() if c is not None else "" for c in rows[0]]
    col = {name: i for i, name in enumerate(header)}
    c_course = col.get("Course", 0)
    c_title = col.get("Session Title", 2)
    c_takeaways = col.get("KeyTakeAways")
    c_outline = col.get("Outline")

    def cell(row: tuple, idx: int | None) -> str:
        if idx is None or idx >= len(row) or row[idx] is None:
            return ""
        return str(row[idx]).strip()

    current_course = ""
    for row in rows[1:]:
        if cell(row, c_course):
            current_course = cell(row, c_course)
        title = cell(row, c_title)
        if not current_course or not title:
            continue
        outcomes: list[str] = []
        for idx in (c_takeaways, c_outline):
            text = cell(row, idx)
            if text:
                outcomes.extend(_split_outcomes(text))
        key = (slugify(current_course), slugify(title))
        out[key] = {
            "session_title": title,
            "module": current_course,
            "outcomes": outcomes[:12],
        }
    logger.info("curriculum: parsed %d sessions", len(out))
    return out
