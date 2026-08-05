"""Verification for the catalog import — SC1 through SC4, plus the SC9 "no vectors" assertion.

Five independent checks, deliberately redundant, because a single count check is exactly what let
`exam_sections` slip through: the count that was compared had itself been computed by the same blind
walk, so it agreed with a wrong parse. Redundancy only helps when the checks fail differently:

1. **Key-path parity** (`keypaths.assert_no_drift`) — shape, not counts. A new nesting level fails here.
2. **Count reconciliation** — parsed entities vs figures measured independently from the raw JSON.
3. **DB parity** — rows actually in Postgres vs the parse that produced them.
4. **Referential + coverage** — no orphans, no unit without a session unless it is ASSESSMENT.
5. **Embedding absence** — `store_vectors` gained nothing outside `feedback` / `interview_bank`.

Run standalone: `python -m backend.catalog.reconcile [--dir gen-ai-course-data] [--skip-db]`.
"""
from __future__ import annotations

import argparse
import glob
import json
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from backend.catalog.keypaths import assert_no_drift, census, unknown_paths
from backend.catalog.parse_export import ParsedCourse, parse_export_file
from backend.db import connect as db_connect

# Frozen expectations for the 2026-07-29 export. Every number here was measured directly from the raw
# JSON by a walk independent of parse_export.py — that independence is the whole point.
EXPECTED: dict[str, Any] = {
    "courses": 3,
    "topics": 28,
    "units": 340,
    "unit_types": {"LEARNING_SET": 148, "QUIZ": 60, "PRACTICE": 67, "QUESTION_SET": 41,
                   "ASSESSMENT": 24},
    "sessions": 71,
    "sessions_per_course": {"intro_to_generative_ai": 24, "ai_for_finance": 19,
                            "building_llm_applications": 28},
    # All 71 sessions carry SOME reading material; 5 carry only a stub (13-250 chars). The "66" the
    # plan quotes is the substantive set, so both numbers are asserted rather than conflated.
    "sessions_with_any_reading_material": 71,
    "sessions_with_substantive_reading_material": 66,
    "substantive_reading_material_chars": 1000,
    "content_items": 6951,
    "content_items_by_source_path": {"contents": 3255, "exam_sections": 3696},
    "learning_resources": 166,
    "learning_resources_with_text": 94,
    # THE regression check: more than half the bank hides one level deeper than `contents[]`.
    "questions": 6785,
    "questions_by_source_path": {"contents": 3089, "exam_sections": 3696},
    "questions_by_unit_type": {"QUIZ": 1961, "PRACTICE": 1026, "ASSESSMENT": 3696,
                               "QUESTION_SET": 102},
    "questions_by_object_type": {"OBJECTIVE_QUESTIONS": 6715, "CODING_QUESTIONS": 70},
    "options": 23705,
    "test_cases": 602,
    "solutions": 102,
    "exams": 151,
    "exams_by_source_path": {"unit": 127, "exam_sections": 24},
    "exams_pool_gt_served": 85,
    "exams_with_stated_count": 151,
    "sources_by_type": {"reading_material": 94, "transcript": 44, "slides": 89},
    "raw_question_tags": 7826,
    "raw_unit_tags": 248,
    # 8,074 raw tags → 5,247 kept. The filter is aggressive on purpose: concepts become the planner's
    # `suggested_outcomes`, so they are read by the LLM. Dropped are per-question ids
    # (`agent_mode_006`), pipeline enums (`MOCK_TEST_EVALUATION`, `NA`) and question-form debris; the
    # rest is humanised (`understanding_llm_limitations` → `Understanding LLM Limitations`).
    "tags_kept": 5247,
    # Stored is lower than parsed BY DESIGN: catalog_unit_concept_tags is UNIQUE on
    # (unit_id, kind, value, tag_source), and one concept legitimately tags many questions of a unit.
    # Exact duplicates collapse; no distinct tag is lost, which the round-trip check verifies directly.
    "tags_stored_distinct": 5103,
    "tags_by_kind": {"concept": 4763, "bloom": 484},
    "bloom_vocabulary": {"REMEMBER", "UNDERSTAND", "APPLY", "ANALYZE", "EVALUATE", "CREATE"},
    "questions_difficulty_set": 116,
    "presigned_transcript_urls": 44,
}

# Namespaces that legitimately hold vectors: the only two with a `store.search(query=...)` caller
# (`memory.py:375,523,620` for feedback; `memory.py:739` → `mock_interview.py:415` for the bank).
ALLOWED_VECTOR_PREFIXES = ("feedback", "interview_bank")

# Pre-existing embedded namespaces that this spec does NOT create and does not clean up. Reported so
# they stay visible rather than being silently tolerated:
#   `content.*`            — stale markdown chunks for the 3 replaced courses; Layer B clears them.
#   `rejected_questions.*` — 12 embedded rows with NO code reference anywhere in backend/ (grepped).
#                            Dead data from an abandoned feature; harmless but pure cost.
KNOWN_LEGACY_VECTOR_PREFIXES = ("content", "rejected_questions")


@dataclass
class Check:
    name: str
    expected: Any
    actual: Any

    @property
    def ok(self) -> bool:
        return self.expected == self.actual

    def line(self) -> str:
        flag = "PASS" if self.ok else "FAIL"
        if self.ok:
            return f"  [{flag}] {self.name}: {_fmt(self.actual)}"
        return f"  [{flag}] {self.name}: got {_fmt(self.actual)}, expected {_fmt(self.expected)}"


def _fmt(value: Any) -> str:
    if isinstance(value, dict):
        return "{" + ", ".join(f"{k}={v}" for k, v in sorted(value.items())) + "}"
    if isinstance(value, (set, frozenset)):
        return "{" + ", ".join(sorted(str(v) for v in value)) + "}"
    return str(value)


# ── check 1: key-path parity ─────────────────────────────────────────────────────

def check_key_paths(files: list[Path]) -> list[Check]:
    total: Counter[str] = Counter()
    for path in files:
        total += census(json.loads(path.read_text(encoding="utf-8")))
    unknown = unknown_paths(total)
    checks = [Check("key paths unknown to keypaths.py", set(), unknown)]
    try:
        assert_no_drift(total)
        checks.append(Check("export shape matches frozen census", True, True))
    except AssertionError:
        checks.append(Check("export shape matches frozen census", True, False))
    return checks


# ── check 2: parsed-entity counts ────────────────────────────────────────────────

def check_parse_counts(parsed: list[ParsedCourse], files: list[Path]) -> list[Check]:
    questions = [q for p in parsed for q in p.questions]
    units = [u for p in parsed for u in p.units]
    sessions = [s for p in parsed for s in p.sessions]
    exams = [e for p in parsed for e in p.exams]
    sources = [s for p in parsed for s in p.sources]
    tags = [t for p in parsed for t in p.tags]
    contents = [c for p in parsed for c in p.content_items]

    reading_chars: Counter[str] = Counter()
    for source in sources:
        if source.source_type == "reading_material":
            reading_chars[source.session_id] += len(source.text or "")
    threshold = EXPECTED["substantive_reading_material_chars"]

    # Counted straight off the raw JSON, NOT off the parsed entities, so a parser bug cannot make this
    # agree with itself.
    raw_qt = raw_ut = raw_transcripts = 0
    for path in files:
        for course in json.loads(path.read_text(encoding="utf-8")):
            for topic in course.get("topics") or []:
                for unit in topic.get("units") or []:
                    raw_qt += len(unit.get("question_tags") or [])
                    raw_ut += len(unit.get("unit_tags") or [])
                    for content in unit.get("contents") or []:
                        if (content.get("session_transcript") or "").strip():
                            raw_transcripts += 1

    return [
        Check("courses", EXPECTED["courses"], len(parsed)),
        Check("topics", EXPECTED["topics"], sum(len(p.topics) for p in parsed)),
        Check("units", EXPECTED["units"], len(units)),
        Check("units by unit_type", EXPECTED["unit_types"],
              dict(Counter(u.unit_type for u in units))),
        Check("sessions (derived blocks)", EXPECTED["sessions"], len(sessions)),
        Check("sessions per course", EXPECTED["sessions_per_course"],
              {p.course.course_slug: len(p.sessions) for p in parsed}),
        Check("sessions with any reading material",
              EXPECTED["sessions_with_any_reading_material"],
              sum(1 for s in sessions if s.has_reading_material)),
        Check(f"sessions with >={threshold} chars reading material",
              EXPECTED["sessions_with_substantive_reading_material"],
              sum(1 for s in sessions if reading_chars.get(s.session_id, 0) >= threshold)),
        Check("content_items", EXPECTED["content_items"], len(contents)),
        Check("content_items by source_path", EXPECTED["content_items_by_source_path"],
              dict(Counter(c.source_path for c in contents))),
        Check("learning resources", EXPECTED["learning_resources"],
              sum(1 for c in contents if c.object_type == "LEARNING_RESOURCE")),
        Check("questions", EXPECTED["questions"], len(questions)),
        Check("questions by source_path", EXPECTED["questions_by_source_path"],
              dict(Counter(q.source_path for q in questions))),
        Check("questions by unit_type", EXPECTED["questions_by_unit_type"],
              dict(Counter(q.unit_type for q in questions))),
        Check("questions by object_type", EXPECTED["questions_by_object_type"],
              dict(Counter(q.object_type for q in questions))),
        Check("options", EXPECTED["options"], sum(len(q.options or []) for q in questions)),
        Check("test_cases", EXPECTED["test_cases"], sum(len(q.test_cases or []) for q in questions)),
        Check("solutions", EXPECTED["solutions"], sum(len(q.solutions or []) for q in questions)),
        Check("questions with difficulty", EXPECTED["questions_difficulty_set"],
              sum(1 for q in questions if q.difficulty)),
        Check("exams", EXPECTED["exams"], len(exams)),
        Check("exams by source_path", EXPECTED["exams_by_source_path"],
              dict(Counter(e.source_path for e in exams))),
        Check("exams with a parsed stated_question_count", EXPECTED["exams_with_stated_count"],
              sum(1 for e in exams if e.stated_question_count)),
        Check("exams where pool > served", EXPECTED["exams_pool_gt_served"],
              sum(1 for e in exams
                  if e.stated_question_count and e.pool_size > e.stated_question_count)),
        Check("sources by type", EXPECTED["sources_by_type"],
              dict(Counter(s.source_type for s in sources))),
        Check("transcript sources == presigned URLs in JSON", raw_transcripts,
              sum(1 for s in sources if s.source_type == "transcript")),
        Check("raw question_tags in JSON", EXPECTED["raw_question_tags"], raw_qt),
        Check("raw unit_tags in JSON", EXPECTED["raw_unit_tags"], raw_ut),
        Check("tags kept after junk filter", EXPECTED["tags_kept"], len(tags)),
        Check("tags by kind", EXPECTED["tags_by_kind"], dict(Counter(t.kind for t in tags))),
        Check("bloom values within the app vocabulary", set(),
              {t.value for t in tags if t.kind == "bloom"} - EXPECTED["bloom_vocabulary"]),
        Check("every question has a non-empty stem", EXPECTED["questions"],
              sum(1 for q in questions if (q.stem or "").strip())),
        Check("every unit without a session is ASSESSMENT", {"ASSESSMENT"} if units else set(),
              {u.unit_type for u in units if not u.session_id}),
        Check("parse warnings", 0, sum(len(p.warnings) for p in parsed)),
    ]


# ── check 3: round-trip + text fidelity (SC3 / SC4) ──────────────────────────────

def _check_round_trip(cur: Any, parsed: list[ParsedCourse]) -> list[Check]:
    """Prove the DB still holds the export byte-for-byte, not merely the right number of rows.

    A count check cannot catch a column mapped to the wrong field or text truncated on write, so:

    * **Question `raw`** — every stored blob must equal the source `contents[]` dict exactly, compared
      on the `(unit_id, question_id)` natural key. This is the round-trip proof for all 6,785.
    * **Reading-material text** — stored length must equal source length. Markdown is the one field a
      driver could silently truncate, and it is the field generation actually grounds on.
    """
    checks: list[Check] = []

    source_raw = {(q.unit_id, q.question_id): q.raw for p in parsed for q in p.questions}
    cur.execute("SELECT unit_id::text, question_id::text, raw FROM catalog_bank_questions")
    mismatched: list[str] = []
    seen = 0
    for unit_id, question_id, raw in cur.fetchall():
        seen += 1
        expected = source_raw.get((unit_id, question_id))
        if expected is None or raw != expected:
            mismatched.append(f"{unit_id}/{question_id}")
    checks.append(Check("db question raw round-trips exactly", 0, len(mismatched)))
    checks.append(Check("db question rows compared", len(source_raw), seen))

    source_text = {
        (s.session_id, s.unit_id, s.source_order): (s.text or "")
        for p in parsed for s in p.sources if s.source_type == "reading_material"
    }
    cur.execute("""SELECT session_id::text, unit_id::text, source_order, length(text)
                   FROM catalog_session_sources WHERE source_type = 'reading_material'""")
    truncated: list[str] = []
    for session_id, unit_id, order, stored_len in cur.fetchall():
        expected = source_text.get((session_id, unit_id, order))
        if expected is None or stored_len != len(expected):
            truncated.append(f"{session_id}/{order}: stored={stored_len} source="
                             f"{len(expected) if expected is not None else 'MISSING'}")
    checks.append(Check("db reading-material text length matches source", 0, len(truncated)))
    if truncated:
        for line in truncated[:5]:
            print(f"  [detail] {line}")
    return checks


# ── checks 3-5: the database ─────────────────────────────────────────────────────

def check_db(parsed: list[ParsedCourse]) -> list[Check]:
    """Rows in Postgres vs the parse that produced them, plus referential and vector checks."""
    expected_rows = {
        "catalog_courses": len(parsed),
        "catalog_topics": sum(len(p.topics) for p in parsed),
        "catalog_sessions": sum(len(p.sessions) for p in parsed),
        "catalog_units": sum(len(p.units) for p in parsed),
        "catalog_content_items": sum(len(p.content_items) for p in parsed),
        "catalog_session_sources": sum(len(p.sources) for p in parsed),
        "catalog_exams": sum(len(p.exams) for p in parsed),
        "catalog_bank_questions": sum(len(p.questions) for p in parsed),
        # Distinct, not parsed: the table's UNIQUE key collapses repeats of one concept within a unit.
        "catalog_unit_concept_tags": sum(
            len({(t.unit_id, t.kind, t.value, t.tag_source) for t in p.tags}) for p in parsed
        ),
    }
    checks: list[Check] = []
    with db_connect() as conn, conn.cursor() as cur:
        for table, expected in expected_rows.items():
            cur.execute(f"SELECT count(*) FROM {table}")           # noqa: S608 - fixed table names
            checks.append(Check(f"db rows {table}", expected, cur.fetchone()[0]))

        cur.execute("SELECT unit_type, source_path, count(*) FROM catalog_bank_questions "
                    "GROUP BY 1,2 ORDER BY 1,2")
        by_pair = {f"{r[0]}/{r[1]}": r[2] for r in cur.fetchall()}
        checks.append(Check("db ASSESSMENT questions via exam_sections", 3696,
                            by_pair.get("ASSESSMENT/exam_sections", 0)))

        cur.execute("SELECT count(*) FROM catalog_units u WHERE u.unit_type='ASSESSMENT' "
                    "AND NOT EXISTS (SELECT 1 FROM catalog_bank_questions q WHERE q.unit_id=u.unit_id)")
        checks.append(Check("db ASSESSMENT units with no questions", 0, cur.fetchone()[0]))

        cur.execute("SELECT count(*) FROM catalog_bank_questions q "
                    "LEFT JOIN catalog_units u USING (unit_id) WHERE u.unit_id IS NULL")
        checks.append(Check("db orphan questions (no unit)", 0, cur.fetchone()[0]))

        cur.execute("SELECT count(*) FROM catalog_units "
                    "WHERE session_id IS NULL AND unit_type <> 'ASSESSMENT'")
        checks.append(Check("db non-ASSESSMENT units with no session", 0, cur.fetchone()[0]))

        cur.execute("SELECT count(*) FROM catalog_units WHERE unit_name IS NULL AND resolved_name IS NULL")
        checks.append(Check("db units with no name at all", 0, cur.fetchone()[0]))

        cur.execute("SELECT count(*) FROM catalog_session_sources "
                    "WHERE source_type='reading_material' AND coalesce(text,'')=''")
        checks.append(Check("db reading_material rows with empty text", 0, cur.fetchone()[0]))

        checks.extend(_check_round_trip(cur, parsed))

        # No distinct tag may be missing — proves the 60 collapsed rows were exact duplicates and not
        # a UNIQUE key silently swallowing real data.
        parsed_keys = {(t.unit_id, t.kind, t.value, t.tag_source) for p in parsed for t in p.tags}
        cur.execute("SELECT unit_id::text, kind, value, tag_source FROM catalog_unit_concept_tags")
        stored_keys = {(r[0], r[1], r[2], r[3]) for r in cur.fetchall()}
        checks.append(Check("db distinct tags missing vs parse", set(), parsed_keys - stored_keys))

        # SC9: this import creates no vectors. The catalog namespaces are the ones it writes; the
        # `content.*` chunks belong to Layer B and must be unembedded once it has run.
        cur.execute("""SELECT split_part(s.prefix,'.',1) ns, count(*)
                       FROM store_vectors v JOIN store s USING (prefix, key)
                       GROUP BY 1""")
        vectors_by_ns = dict(cur.fetchall())
        checks.append(Check("db embedded content chunks (0 once Layer B has run)", 0,
                            vectors_by_ns.get("content", 0)))
        unexpected = (set(vectors_by_ns)
                      - set(ALLOWED_VECTOR_PREFIXES) - set(KNOWN_LEGACY_VECTOR_PREFIXES))
        checks.append(Check("db unexpected embedded namespaces", set(), unexpected))
        legacy = {ns: n for ns, n in vectors_by_ns.items()
                  if ns in KNOWN_LEGACY_VECTOR_PREFIXES and n}
        if legacy:
            print(f"  [note] legacy embedded namespaces still present: {_fmt(legacy)}"
                  f" — 'content' clears with Layer B; 'rejected_questions' has no code reference")
    return checks


# ── driver ───────────────────────────────────────────────────────────────────────

def run(data_dir: str, *, skip_db: bool = False) -> bool:
    files = sorted(Path(p) for p in glob.glob(str(Path(data_dir) / "*.json")))
    if not files:
        raise SystemExit(f"no course JSON found in {data_dir}")
    parsed = [pc for f in files for pc in parse_export_file(f)]

    groups: list[tuple[str, list[Check]]] = [
        ("1. key-path parity (shape)", check_key_paths(files)),
        ("2. count reconciliation (source)", check_parse_counts(parsed, files)),
    ]
    if not skip_db:
        groups.append(("3-5. database parity, referential integrity, embedding absence",
                       check_db(parsed)))

    failed = 0
    for title, checks in groups:
        print(f"\n{title}")
        for check in checks:
            print(check.line())
            failed += 0 if check.ok else 1

    total = sum(len(c) for _, c in groups)
    print(f"\n{'=' * 72}")
    print(f"{total - failed}/{total} checks passed" + ("" if not failed else f" — {failed} FAILED"))
    return failed == 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Verify the catalog import against the source export.")
    ap.add_argument("--dir", default="gen-ai-course-data", help="directory of course JSON files")
    ap.add_argument("--skip-db", action="store_true", help="source-side checks only (no DB needed)")
    args = ap.parse_args(argv)
    return 0 if run(args.dir, skip_db=args.skip_db) else 1


if __name__ == "__main__":
    raise SystemExit(main())
