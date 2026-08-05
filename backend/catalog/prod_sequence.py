"""`Course-prod-sequence.xlsx` → production order and the names the JSON is missing.

The xlsx contributes exactly two things, and joins **by unit id, never by name or type**:

* **Order** — the sequence sessions are actually taught in.
* **Names** — all 60 QUIZ and all 24 ASSESSMENT units have `unit_name: null` in the JSON. The xlsx is
  the only place "Classroom Quiz A" is distinguished from "Classroom Quiz B", or a Module Quiz named
  at all. It names exactly 84 units, matching 60 + 24.

**Its type columns are not trustworthy and are ignored.** Cross-checked by unit id: the Building LLM
sheet's `Type` column matches Module Quiz 10/10 by id but **0/10** by label (it has no `ASSESSMENT`
value at all), and AI For Finance's `Slot type` claims `PRACTICE` on 27 rows the JSON calls `QUIZ`.
`unit_type` therefore always comes from the JSON.

The three sheets store the id three different ways, so one unified extractor handles all of them:
**take a bare UUID cell; failing that, take `s_id` from any URL in the row.** Measured coverage —
Building LLM 123/123 bare, Intro 129/138 bare, AI For Finance 101/101 via `s_id`. The 9 id-less rows
are all `Mock Interview`, for which no unit exists.

Like `backend/ingestion/curriculum.py`, this is enrichment: a missing file, renamed sheet or broken row
is logged and degrades, never aborts the import. Losing the order is recoverable; losing the data is
not.
"""
from __future__ import annotations

import logging
import re
from dataclasses import dataclass, field
from pathlib import Path

logger = logging.getLogger(__name__)

_UUID = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$", re.I)
_S_ID = re.compile(r"[?&]s_id=([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})", re.I)

# Sheet name → course slug. Keyed on the literal sheet names, typo included ("Intrddocution"),
# because that is what the file actually contains; renaming it upstream should surface as a warning
# rather than a silent mis-join.
SHEET_TO_COURSE: dict[str, str] = {
    "Intrddocution to Generative AI": "intro_to_generative_ai",
    "Building LLM Application": "building_llm_applications",
    "AI For Finance": "ai_for_finance",
}

_NAME_HEADERS = ("session name", "unit name", "topic name")

# The xlsx is hand-maintained, so the 84 names it supplies contain typos: 'Module Quizz' (10 rows),
# 'Classroom Quiz-A', 'MCQ Pratice'. These strings become UI labels, so a cleaned form is derived for
# display — while `SequenceEntry.resolved_name` keeps the cell verbatim, so nothing is rewritten in the
# only record of these names.
_NAME_ALIASES = {
    "module quizz": "Module Quiz",
    "module quiz": "Module Quiz",
    "classroom quiz-a": "Classroom Quiz A",
    "classroom quiz-b": "Classroom Quiz B",
    "mcq pratice": "MCQ Practice",
    "mcq practice": "MCQ Practice",
}


def canonical_unit_name(name: str | None) -> str | None:
    """Display form of an xlsx name, correcting the known typos. Unrecognised names pass through."""
    if not name:
        return None
    return _NAME_ALIASES.get(name.strip().lower(), name.strip())


@dataclass
class SequenceEntry:
    unit_id: str
    seq_order: int
    resolved_name: str | None
    sheet: str
    row_number: int


@dataclass
class ProdSequence:
    """Per-course id→entry maps, plus what could not be joined."""
    by_course: dict[str, dict[str, SequenceEntry]] = field(default_factory=dict)
    warnings: list[str] = field(default_factory=list)
    rows_without_id: dict[str, list[str]] = field(default_factory=dict)

    def entry(self, course_slug: str, unit_id: str) -> SequenceEntry | None:
        return self.by_course.get(course_slug, {}).get(unit_id)

    def unit_ids(self, course_slug: str) -> set[str]:
        return set(self.by_course.get(course_slug, {}))


def _cell_text(value: object) -> str:
    return "" if value is None else str(value).strip()


def extract_unit_id(row: tuple) -> str | None:
    """The row's unit id: a bare UUID cell, else `s_id` from any URL. None if neither is present."""
    for value in row:
        text = _cell_text(value)
        if _UUID.match(text):
            return text.lower()
    for value in row:
        match = _S_ID.search(_cell_text(value))
        if match:
            return match.group(1).lower()
    return None


def _name_column(header: list[str]) -> int | None:
    """Index of the column holding the human session name.

    Prefers an explicit 'Session Name'; AI For Finance also has a 'Topic Name' column, so the order of
    `_NAME_HEADERS` matters — the session name is the one that names a unit.
    """
    lowered = [h.strip().lower() for h in header]
    for wanted in _NAME_HEADERS:
        if wanted in lowered:
            return lowered.index(wanted)
    return None


def parse_prod_sequence(path: str | Path) -> ProdSequence:
    """Read every known sheet. Any single-sheet failure is recorded and skipped."""
    result = ProdSequence()
    try:
        import openpyxl

        workbook = openpyxl.load_workbook(path, read_only=True, data_only=True)
    except Exception as exc:                       # missing file / openpyxl / corrupt workbook
        result.warnings.append(f"prod sequence unavailable ({path}): {exc}")
        logger.warning("prod sequence parse skipped (%s): %s", path, exc)
        return result

    for sheet_name, course_slug in SHEET_TO_COURSE.items():
        if sheet_name not in workbook.sheetnames:
            result.warnings.append(
                f"sheet '{sheet_name}' missing from {path} — {course_slug} keeps JSON order only"
            )
            continue
        try:
            entries, missing = _parse_sheet(workbook[sheet_name], sheet_name)
        except Exception as exc:                   # a malformed sheet must not kill the other two
            result.warnings.append(f"sheet '{sheet_name}' failed to parse: {exc}")
            logger.warning("sheet %s failed: %s", sheet_name, exc)
            continue
        result.by_course[course_slug] = entries
        if missing:
            result.rows_without_id[sheet_name] = missing
        logger.info("prod sequence: %s → %d units (%d rows without an id)",
                    course_slug, len(entries), len(missing))

    for extra in set(workbook.sheetnames) - set(SHEET_TO_COURSE):
        result.warnings.append(f"unmapped sheet '{extra}' ignored — add it to SHEET_TO_COURSE")
    return result


def _parse_sheet(worksheet, sheet_name: str) -> tuple[dict[str, SequenceEntry], list[str]]:
    rows = list(worksheet.iter_rows(values_only=True))
    if not rows:
        return {}, []
    header = [_cell_text(c) for c in rows[0]]
    name_idx = _name_column(header)

    entries: dict[str, SequenceEntry] = {}
    without_id: list[str] = []
    seq = 0
    for row_number, row in enumerate(rows[1:], start=2):
        if not any(_cell_text(c) for c in row):
            continue                                # blank spacer row
        unit_id = extract_unit_id(row)
        name = _cell_text(row[name_idx]) if name_idx is not None and name_idx < len(row) else ""
        if not name:                                # fall back to the first prose-looking cell
            name = next((t for t in (_cell_text(c) for c in row)
                         if t and not _UUID.match(t) and "://" not in t), "")
        if unit_id is None:
            without_id.append(name or f"row {row_number}")
            continue
        seq += 1
        if unit_id in entries:
            # Same unit listed twice: keep the first position, do not renumber the sequence.
            continue
        entries[unit_id] = SequenceEntry(
            unit_id=unit_id, seq_order=seq, resolved_name=name or None,
            sheet=sheet_name, row_number=row_number,
        )
    return entries, without_id


if __name__ == "__main__":   # python -m backend.catalog.prod_sequence
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    sequence = parse_prod_sequence("gen-ai-course-data/Course-prod-sequence.xlsx")
    for course, entries in sequence.by_course.items():
        named = sum(1 for e in entries.values() if e.resolved_name)
        print(f"{course:<28} units={len(entries):>4} named={named:>4}")
    for sheet, rows in sequence.rows_without_id.items():
        print(f"rows without an id in '{sheet}': {len(rows)} → {sorted(set(rows))}")
    for warning in sequence.warnings:
        print("WARNING:", warning)
