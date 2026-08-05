"""Frozen key-path census of the course export — the SC1 drift guard.

`exam_sections` taught this lesson: an earlier census walked only `contents[]`, so a whole nesting
level went unnoticed and **3,696 of 6,785 questions — more than half — were invisible**. A count check
did not catch it, because the counts it compared were both computed from the same blind walk.

The fix is structural: enumerate every leaf key path in the source JSON and fail the moment one
appears that this codebase has never seen. A future export that adds a nesting level then breaks a
test instead of silently dropping data.

`EXPECTED_PATHS` is the census of the 2026-07-29 export (168 paths). Counts are recorded alongside for
reference, but only the *path set* is asserted — a re-export legitimately changes counts, never
silently changes shape.

Paths use `[]` for a list hop and `.` for a dict hop, so `[].topics[].units[].exam_sections[].contents[].question_id`
is the path that used to be missed. A trailing `[]` or `{}` marks a container observed empty.
"""
from __future__ import annotations

from collections import Counter
from typing import Any

# Leaf key path -> number of occurrences in the 2026-07-29 export (3 course JSONs).
EXPECTED_COUNTS: dict[str, int] = {
    "[].course_category": 3,
    "[].course_id": 3,
    "[].course_title": 3,
    "[].course_version_id": 3,
    "[].description": 3,
    "[].duration_in_sec": 3,
    "[].hierarchy_source": 3,
    "[].metadata": 3,
    "[].multimedia_format": 3,
    "[].multimedia_url": 3,
    "[].order": 3,
    "[].thumbnail_url": 3,
    "[].topics[].duration_in_sec": 28,
    "[].topics[].order": 28,
    "[].topics[].topic_id": 28,
    "[].topics[].topic_name": 28,
    "[].topics[].units[].contents[]": 7,
    "[].topics[].units[].contents[].answer.answer": 14,
    "[].topics[].units[].contents[].answer.answer_matching_type": 14,
    "[].topics[].units[].contents[].answer.blank_no": 14,
    "[].topics[].units[].contents[].answer.display_answer_content": 14,
    "[].topics[].units[].contents[].answer.display_answer_content_type": 14,
    "[].topics[].units[].contents[].answer.evaluation_type": 14,
    "[].topics[].units[].contents[].answer.is_space_sensitive": 14,
    "[].topics[].units[].contents[].answer_explanation.content": 2973,
    "[].topics[].units[].contents[].answer_explanation.content_type": 2973,
    "[].topics[].units[].contents[].codes[].code_content": 32,
    "[].topics[].units[].contents[].codes[].code_id": 32,
    "[].topics[].units[].contents[].codes[].default_code": 32,
    "[].topics[].units[].contents[].codes[].language": 32,
    "[].topics[].units[].contents[].content": 3183,
    "[].topics[].units[].contents[].content_language": 166,
    "[].topics[].units[].contents[].content_order": 3255,
    "[].topics[].units[].contents[].content_type": 3183,
    "[].topics[].units[].contents[].difficulty": 3089,
    "[].topics[].units[].contents[].learning_resource_id": 166,
    "[].topics[].units[].contents[].learning_resource_type": 166,
    "[].topics[].units[].contents[].metadata": 46,
    "[].topics[].units[].contents[].multimedia_format": 72,
    "[].topics[].units[].contents[].multimedia_url": 72,
    "[].topics[].units[].contents[].object_type": 3255,
    "[].topics[].units[].contents[].options[].content": 10909,
    "[].topics[].units[].contents[].options[].content_type": 10909,
    "[].topics[].units[].contents[].options[].is_correct": 10909,
    "[].topics[].units[].contents[].options[].metadata": 10909,
    "[].topics[].units[].contents[].options[].multimedia[]": 10909,
    "[].topics[].units[].contents[].options[].option_id": 10909,
    "[].topics[].units[].contents[].options[].order": 10909,
    "[].topics[].units[].contents[].platform": 72,
    "[].topics[].units[].contents[].question_id": 3089,
    "[].topics[].units[].contents[].question_type": 3089,
    "[].topics[].units[].contents[].scoring.correct_answer_score": 14,
    "[].topics[].units[].contents[].scoring.is_partial_scoring_enabled": 14,
    "[].topics[].units[].contents[].scoring.max_repeat_count": 14,
    "[].topics[].units[].contents[].scoring.options_ordering_type": 14,
    "[].topics[].units[].contents[].scoring.skip_enable_time": 14,
    "[].topics[].units[].contents[].scoring.skip_enabled": 14,
    "[].topics[].units[].contents[].scoring.time_limit": 14,
    "[].topics[].units[].contents[].scoring.wrong_answer_score": 14,
    "[].topics[].units[].contents[].session_id": 72,
    "[].topics[].units[].contents[].session_name": 72,
    "[].topics[].units[].contents[].session_transcript": 72,
    "[].topics[].units[].contents[].short_text": 3089,
    "[].topics[].units[].contents[].slides[]": 77,
    "[].topics[].units[].contents[].slides[].order": 89,
    "[].topics[].units[].contents[].slides[].slide_type": 89,
    "[].topics[].units[].contents[].slides[].slide_url": 89,
    "[].topics[].units[].contents[].slides[].title": 89,
    "[].topics[].units[].contents[].solutions[].boilerplate_code_s3_url": 70,
    "[].topics[].units[].contents[].solutions[].description_content": 70,
    "[].topics[].units[].contents[].solutions[].description_content_type": 70,
    "[].topics[].units[].contents[].solutions[].evaluation_prompt": 102,
    "[].topics[].units[].contents[].solutions[].order": 70,
    "[].topics[].units[].contents[].solutions[].service_enum": 102,
    "[].topics[].units[].contents[].solutions[].session_display_id": 70,
    "[].topics[].units[].contents[].solutions[].solution_answer": 102,
    "[].topics[].units[].contents[].solutions[].solution_answer_url": 102,
    "[].topics[].units[].contents[].solutions[].title_content": 70,
    "[].topics[].units[].contents[].solutions[].title_content_type": 70,
    "[].topics[].units[].contents[].solutions[].tool_type": 32,
    "[].topics[].units[].contents[].student_boilerplate_code_s3_url": 70,
    "[].topics[].units[].contents[].test_cases[].display_text": 602,
    "[].topics[].units[].contents[].test_cases[].test_case_enum": 602,
    "[].topics[].units[].contents[].test_cases[].test_case_id": 602,
    "[].topics[].units[].contents[].test_cases[].weightage": 602,
    "[].topics[].units[].contents[].thumbnail_url": 72,
    "[].topics[].units[].contents[].title": 166,
    "[].topics[].units[].contents[].total_duration": 72,
    "[].topics[].units[].contents[].unit_id": 166,
    "[].topics[].units[].contents[].unit_title": 166,
    "[].topics[].units[].duration_in_sec": 340,
    "[].topics[].units[].exam_details.description": 127,
    "[].topics[].units[].exam_details.duration": 127,
    "[].topics[].units[].exam_details.enable_attempt_review": 127,
    "[].topics[].units[].exam_details.enable_discussions": 127,
    "[].topics[].units[].exam_details.exam_content_type": 127,
    "[].topics[].units[].exam_details.exam_id": 127,
    "[].topics[].units[].exam_details.exam_view_mode": 127,
    "[].topics[].units[].exam_details.instructions_metadata": 127,
    "[].topics[].units[].exam_details.metadata": 127,
    "[].topics[].units[].exam_details.no_of_attempts": 127,
    "[].topics[].units[].exam_details.question_jumbling": 127,
    "[].topics[].units[].exam_details.questions_picking_type": 127,
    "[].topics[].units[].exam_details.scoring.answer_seen_scoring_mode": 127,
    "[].topics[].units[].exam_details.scoring.min_score_to_pass": 127,
    "[].topics[].units[].exam_details.scoring.show_score": 127,
    "[].topics[].units[].exam_details.scoring.total_max_score": 127,
    "[].topics[].units[].exam_details.scoring.total_scoring_mode": 127,
    "[].topics[].units[].exam_details.scoring.user_response_scoring_mode": 127,
    "[].topics[].units[].exam_details.send_hints": 127,
    "[].topics[].units[].exam_details.send_solutions": 127,
    "[].topics[].units[].exam_details.time_gap_between_attempts": 127,
    "[].topics[].units[].exam_details.title": 127,
    "[].topics[].units[].exam_sections[].contents[].answer_explanation.content": 3696,
    "[].topics[].units[].exam_sections[].contents[].answer_explanation.content_type": 3696,
    "[].topics[].units[].exam_sections[].contents[].content": 3696,
    "[].topics[].units[].exam_sections[].contents[].content_order": 3696,
    "[].topics[].units[].exam_sections[].contents[].content_type": 3696,
    "[].topics[].units[].exam_sections[].contents[].difficulty": 3696,
    "[].topics[].units[].exam_sections[].contents[].object_type": 3696,
    "[].topics[].units[].exam_sections[].contents[].options[].content": 12796,
    "[].topics[].units[].exam_sections[].contents[].options[].content_type": 12796,
    "[].topics[].units[].exam_sections[].contents[].options[].is_correct": 12796,
    "[].topics[].units[].exam_sections[].contents[].options[].metadata": 12796,
    "[].topics[].units[].exam_sections[].contents[].options[].multimedia[]": 12796,
    "[].topics[].units[].exam_sections[].contents[].options[].option_id": 12796,
    "[].topics[].units[].exam_sections[].contents[].options[].order": 12796,
    "[].topics[].units[].exam_sections[].contents[].question_id": 3696,
    "[].topics[].units[].exam_sections[].contents[].question_type": 3696,
    "[].topics[].units[].exam_sections[].contents[].short_text": 3696,
    "[].topics[].units[].exam_sections[].description": 24,
    "[].topics[].units[].exam_sections[].exam_details.description": 24,
    "[].topics[].units[].exam_sections[].exam_details.duration": 24,
    "[].topics[].units[].exam_sections[].exam_details.enable_attempt_review": 24,
    "[].topics[].units[].exam_sections[].exam_details.enable_discussions": 24,
    "[].topics[].units[].exam_sections[].exam_details.exam_content_type": 24,
    "[].topics[].units[].exam_sections[].exam_details.exam_id": 24,
    "[].topics[].units[].exam_sections[].exam_details.exam_view_mode": 24,
    "[].topics[].units[].exam_sections[].exam_details.instructions_metadata": 24,
    "[].topics[].units[].exam_sections[].exam_details.metadata": 24,
    "[].topics[].units[].exam_sections[].exam_details.no_of_attempts": 24,
    "[].topics[].units[].exam_sections[].exam_details.question_jumbling": 24,
    "[].topics[].units[].exam_sections[].exam_details.questions_picking_type": 24,
    "[].topics[].units[].exam_sections[].exam_details.scoring.answer_seen_scoring_mode": 24,
    "[].topics[].units[].exam_sections[].exam_details.scoring.min_score_to_pass": 24,
    "[].topics[].units[].exam_sections[].exam_details.scoring.show_score": 24,
    "[].topics[].units[].exam_sections[].exam_details.scoring.total_max_score": 24,
    "[].topics[].units[].exam_sections[].exam_details.scoring.total_scoring_mode": 24,
    "[].topics[].units[].exam_sections[].exam_details.scoring.user_response_scoring_mode": 24,
    "[].topics[].units[].exam_sections[].exam_details.send_hints": 24,
    "[].topics[].units[].exam_sections[].exam_details.send_solutions": 24,
    "[].topics[].units[].exam_sections[].exam_details.time_gap_between_attempts": 24,
    "[].topics[].units[].exam_sections[].exam_details.title": 24,
    "[].topics[].units[].exam_sections[].exam_id": 24,
    "[].topics[].units[].exam_sections[].order": 24,
    "[].topics[].units[].exam_sections[].title": 24,
    "[].topics[].units[].linked_to_units[]": 340,
    "[].topics[].units[].order": 340,
    "[].topics[].units[].question_tags[]": 177,
    "[].topics[].units[].question_tags[].tag_name_enum": 7826,
    "[].topics[].units[].question_tags[].tag_type": 7826,
    "[].topics[].units[].unit_id": 340,
    "[].topics[].units[].unit_name": 340,
    "[].topics[].units[].unit_tags[]": 92,
    "[].topics[].units[].unit_tags[].order": 248,
    "[].topics[].units[].unit_tags[].tag": 248,
    "[].topics[].units[].unit_tags[].tag_type": 248,
    "[].topics[].units[].unit_type": 340,
}

EXPECTED_PATHS: frozenset[str] = frozenset(EXPECTED_COUNTS)

# Paths deliberately NOT persisted. Empty by design: every entity is stored with a `raw JSONB` column
# holding its verbatim dict (children excluded, since those become their own rows), so there is
# nothing to exempt. An entry here must come with a reason — "we chose to drop this", never "we
# forgot it".
IGNORED_PATHS: frozenset[str] = frozenset()


def census(obj: Any, prefix: str = "") -> Counter[str]:
    """Recursively count every leaf key path in a parsed JSON document.

    The single source of truth for "what shape is this file" — used by the drift guard and by
    reconcile.py, so the two can never disagree about what was walked.
    """
    out: Counter[str] = Counter()

    def walk(node: Any, path: str) -> None:
        if isinstance(node, dict):
            if not node:
                out[path + "{}"] += 1
            for key, value in node.items():
                walk(value, f"{path}.{key}" if path else key)
        elif isinstance(node, list):
            if not node:
                out[path + "[]"] += 1
            for value in node:
                walk(value, path + "[]")
        else:
            out[path] += 1

    walk(obj, prefix)
    return out


def unknown_paths(observed: Counter[str] | frozenset[str] | set[str]) -> set[str]:
    """Observed paths this codebase has never seen — i.e. potential silent data loss."""
    return set(observed) - EXPECTED_PATHS - IGNORED_PATHS


def missing_paths(observed: Counter[str] | frozenset[str] | set[str]) -> set[str]:
    """Expected paths absent from this export — a field the portal dropped."""
    return EXPECTED_PATHS - set(observed) - IGNORED_PATHS


def assert_no_drift(observed: Counter[str]) -> None:
    """Raise if the export's shape differs from the frozen census.

    Both directions matter. An unknown path may be unpersisted data; a missing path may mean a
    downstream assumption no longer holds.
    """
    unknown = unknown_paths(observed)
    missing = missing_paths(observed)
    if unknown or missing:
        parts = []
        if unknown:
            parts.append(
                f"{len(unknown)} UNKNOWN path(s) — these may not be persisted:\n  "
                + "\n  ".join(sorted(unknown))
            )
        if missing:
            parts.append(
                f"{len(missing)} path(s) MISSING vs the frozen census:\n  "
                + "\n  ".join(sorted(missing))
            )
        raise AssertionError(
            "export shape drifted from backend/catalog/keypaths.py.\n"
            + "\n\n".join(parts)
            + "\n\nIf the change is expected, update EXPECTED_COUNTS and re-run the count "
              "reconciliation — do not simply widen IGNORED_PATHS."
        )
