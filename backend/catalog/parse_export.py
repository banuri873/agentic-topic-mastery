"""Pure transform: the nested portal export → flat catalog entities. No DB, no network.

Kept side-effect free so the whole shape can be asserted against the real 26MB export in tests before
anything touches Postgres — which is how the `exam_sections` class of bug gets caught early.

Three things here are load-bearing and non-obvious:

**Questions live at two depths.** `unit.contents[]` holds QUIZ/PRACTICE/QUESTION_SET questions (3,089)
and `unit.exam_sections[].contents[]` holds the Module Quiz questions (3,696). Reading only the first
loses more than half the bank, so `_iter_contents()` is the single place that walks both and stamps
every row with `source_path` — making the two-location fact visible in SQL rather than buried here.

**A session is derived, not given.** `linked_to_units` is empty on all 340 units and title matching is
unreliable (`Part2` vs `Part 2`, `Power Up` vs `Power-Up`), so a session is a *learning block*: run of
LEARNING_SET units plus the quiz/practice units that follow, ordered by `unit.order`. Adjacency is
reliable where titles are not.

**`learning_resource_id` does not identify a source.** 18 ids appear twice in one unit: one row is the
reading material (`content` markdown), the other the video session carrying `session_transcript`. They
are different artifacts sharing an id, so sources are keyed by `(source_type, source_order)` and a
single content row can yield several `SessionSource`s.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterator

from backend.ingestion.parse import humanize_title, slugify

# ── unit_type semantics ──────────────────────────────────────────────────────────
LEARNING_TYPES = frozenset({"LEARNING_SET"})
# The assessments that hang off a session. Not used to *close* a block — a session normally has
# several of them — but named because reconciliation reports per type.
SESSION_ASSESSMENT_TYPES = frozenset({"QUIZ", "PRACTICE", "QUESTION_SET"})
# The Module Quiz belongs to the TOPIC (a whole module), not to any single session.
TOPIC_LEVEL_TYPES = frozenset({"ASSESSMENT"})

QUESTION_OBJECT_TYPES = frozenset({"OBJECTIVE_QUESTIONS", "CODING_QUESTIONS"})

_READING_SUFFIX = re.compile(r"\s*\|\s*reading\s*material\s*$", re.I)
_QUESTION_COUNT = re.compile(r"Number of Questions[^0-9]{0,40}?(\d+)", re.I)

# ── tag normalisation ────────────────────────────────────────────────────────────
# The portal's Bloom vocabulary is inconsistent; map it onto the six levels the app already uses in
# `Question.bloom_level` so a future Bloom target can compare like with like.
_BLOOM_ALIASES = {
    "REMEMBER": "REMEMBER", "REMEMBERING": "REMEMBER", "KNOWLEDGE": "REMEMBER",
    "UNDERSTAND": "UNDERSTAND", "UNDERSTANDING": "UNDERSTAND", "COMPREHENSION": "UNDERSTAND",
    "APPLY": "APPLY", "APPLYING": "APPLY", "APPLICATION": "APPLY",
    "ANALYZE": "ANALYZE", "ANALYZING": "ANALYZE", "ANALYSIS": "ANALYZE", "ANALYSE": "ANALYZE",
    "EVALUATE": "EVALUATE", "EVALUATING": "EVALUATE", "EVALUATION": "EVALUATE",
    "CREATE": "CREATE", "CREATING": "CREATE", "SYNTHESIS": "CREATE",
}
# Authoring artefacts, not concepts — question slugs and engagement markers. `raw_value` is kept on
# every row so a wrong call here is reversible without re-importing.
_JUNK_PATTERNS = (
    re.compile(r"^q\d+([_\-]|$)", re.I),
    re.compile(r"_tf_(true|false)$", re.I),
    re.compile(r"_fill$", re.I),
    # Any trailing number is a per-QUESTION identifier, not a concept: `agent_mode_006`,
    # `gamma_ai_008`, `observability_definition_001`. 1,580 rows matched this — measured, not guessed.
    # They are the single largest source of junk and would otherwise be handed to the generator as
    # "learning outcomes", which is worse than the heading fallback they replace.
    re.compile(r"[_\-]v?\d+$", re.I),
)
_JUNK_EXACT = {
    "icebreaker question", "session warm-up", "session warmup", "learner engagement",
    "excitement_check", "excitement check", "na", "n/a", "none", "test", "mock_test_evaluation",
}
# SCREAMING_SNAKE values are pipeline enums (`MOCK_TEST_EVALUATION`), never concept labels. Bare
# all-caps single words are NOT excluded — `RAGAS`, `RAG`, `LLM` are real subject matter, and the
# underscore is what distinguishes an enum from an acronym.
_ENUM_LIKE = re.compile(r"^[A-Z][A-Z0-9]*(_[A-Z0-9]+)+$")
# `understanding_llm_limitations` — a real concept, just slugified. Humanised for readability.
_SLUG_LIKE = re.compile(r"^[a-z0-9]+(_[a-z0-9]+)+$")

# Per-question authoring debris embedded INSIDE otherwise-good labels: `AI Agent Architecture Q6`,
# `AI Agent Components Truefalse 001 Revised`. These are stripped rather than dropped, because the
# surrounding words are a genuine concept — deleting the tag would throw away real signal.
# Deliberately narrow: `Q6`/`001` and question-form words only. Bare 1-2 digit numbers are NOT
# stripped, so `GPT 4`, `Python 3` and `Top 5 Tools` survive intact.
_TAG_DEBRIS = re.compile(
    r"\b(?:q\d+|\d{3,}|true\s*false|truefalse|fill\s*blank|fillblank|fib|mcq|revised|enhanced)\b",
    re.I,
)


# ── entities ─────────────────────────────────────────────────────────────────────

@dataclass
class Course:
    course_id: str
    course_slug: str
    course_title: str
    description: str | None
    duration_in_sec: int | None
    hierarchy_source: str | None
    course_category: str | None
    course_version_id: str | None
    source_file: str
    raw: dict


@dataclass
class Topic:
    topic_id: str
    course_id: str
    topic_name: str | None
    topic_order: int | None
    seq_order: int
    raw: dict


@dataclass
class Session:
    session_id: str
    course_id: str
    topic_id: str
    session_slug: str
    display_title: str
    seq_order: int
    unit_ids: list[str]
    has_reading_material: bool = False
    has_transcript: bool = False
    has_slides: bool = False


@dataclass
class Unit:
    unit_id: str
    course_id: str
    topic_id: str
    session_id: str | None
    unit_name: str | None
    resolved_name: str | None      # verbatim xlsx cell, filled by the importer's sequence join
    display_name: str | None       # what the UI shows: unit_name, else the cleaned xlsx name
    unit_type: str
    unit_order: int | None
    seq_order: int                 # topic-relative, from the JSON `order` the portal renders
    duration_in_sec: int | None
    in_prod_sequence: bool
    question_count: int
    raw: dict
    prod_seq_order: int | None = None   # xlsx row sequence; audit only, see schema.py


@dataclass
class ContentItem:
    unit_id: str
    session_id: str | None
    object_type: str
    question_id: str | None
    learning_resource_id: str | None
    content_order: int | None
    source_path: str
    exam_section_id: str | None
    raw: dict


@dataclass
class SessionSource:
    session_id: str
    unit_id: str
    learning_resource_id: str | None
    source_type: str
    source_order: int
    title: str | None
    text: str | None
    url: str | None
    token_count: int | None
    fetch_status: str | None
    raw: dict


@dataclass
class Exam:
    exam_id: str
    unit_id: str
    session_id: str | None
    unit_type: str
    title: str | None
    description: str | None
    exam_content_type: str | None
    questions_picking_type: str | None
    duration_sec: int | None
    total_max_score: float | None
    min_score_to_pass: float | None
    stated_question_count: int | None
    pool_size: int
    source_path: str
    raw: dict


@dataclass
class BankQuestion:
    question_id: str
    course_id: str
    topic_id: str
    unit_id: str
    session_id: str | None
    exam_id: str | None
    unit_type: str
    object_type: str
    source_path: str
    question_type: str | None
    content_type: str | None
    difficulty: str | None
    content_order: int | None
    short_text: str | None
    stem: str | None
    options: list | None
    answer: Any
    explanation: str | None
    codes: list | None
    test_cases: list | None
    solutions: list | None
    scoring: dict | None
    metadata: Any
    raw: dict


@dataclass
class ConceptTag:
    unit_id: str
    session_id: str | None
    kind: str
    value: str
    raw_value: str
    tag_source: str


@dataclass
class ParsedCourse:
    course: Course
    topics: list[Topic] = field(default_factory=list)
    sessions: list[Session] = field(default_factory=list)
    units: list[Unit] = field(default_factory=list)
    content_items: list[ContentItem] = field(default_factory=list)
    sources: list[SessionSource] = field(default_factory=list)
    exams: list[Exam] = field(default_factory=list)
    questions: list[BankQuestion] = field(default_factory=list)
    tags: list[ConceptTag] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    def counts(self) -> dict[str, int]:
        return {
            "topics": len(self.topics), "sessions": len(self.sessions), "units": len(self.units),
            "content_items": len(self.content_items), "sources": len(self.sources),
            "exams": len(self.exams), "questions": len(self.questions), "tags": len(self.tags),
        }


# ── helpers ──────────────────────────────────────────────────────────────────────

def _without(d: dict, *keys: str) -> dict:
    """A shallow copy minus the recursive children, which become their own rows.

    Keeps `raw` a faithful record of *this* entity without duplicating the whole 8MB subtree into
    every ancestor.
    """
    return {k: v for k, v in d.items() if k not in keys}


def strip_reading_suffix(name: str) -> str:
    return _READING_SUFFIX.sub("", name or "").strip()


def parse_stated_question_count(instructions_metadata: str | None) -> int | None:
    """Pull the served question count out of the instructions blob.

    `instructions_metadata` is a JSON *string* holding HTML bullets — `'{"default": ["<b>Number of
    Questions:</b> 15", …]}'`. 85 of 151 exams serve fewer questions than they store (a Module Quiz
    keeps a pool of 151 and serves 15), so this number, not the pool size, is the real target. All 151
    in the current export parse; anything unparseable returns None rather than guessing.
    """
    if not instructions_metadata:
        return None
    match = _QUESTION_COUNT.search(instructions_metadata)
    return int(match.group(1)) if match else None


def normalise_tag(raw_value: str) -> tuple[str, str] | None:
    """`raw_value` → `(kind, value)` where kind is 'bloom' or 'concept'; None drops it as junk.

    Concepts become the planner's `suggested_outcomes`, so they are read by the LLM: a surviving
    `agent_mode_006` is actively harmful, and a surviving `understanding_llm_limitations` reads badly.
    Slug-shaped concepts are therefore humanised via `humanize_title()` (acronym-aware, so
    `understanding_llm_limitations` → `Understanding LLM Limitations` rather than `Llm`).
    `raw_value` is stored alongside, so this is reversible without re-importing.
    """
    value = (raw_value or "").strip()
    if not value:
        return None
    bloom = _BLOOM_ALIASES.get(value.upper().replace(" ", "_"))
    if bloom:
        return ("bloom", bloom)
    if (value.lower() in _JUNK_EXACT
            or _ENUM_LIKE.match(value)
            or any(p.search(value) for p in _JUNK_PATTERNS)):
        return None
    if _SLUG_LIKE.match(value):
        value = humanize_title(value)
    value = _strip_tag_debris(value)
    # A label that was nothing but debris (`Q6`, `001 Revised`) carries no concept at all.
    if len(value) < 3:
        return None
    return ("concept", value)


def _strip_tag_debris(value: str) -> str:
    """Remove per-question authoring debris, keeping the concept: `AI Ethics Q3 Definition` →
    `AI Ethics Definition`."""
    cleaned = _TAG_DEBRIS.sub(" ", value)
    return re.sub(r"\s{2,}", " ", cleaned).strip(" -–—:,")


def _iter_contents(unit: dict) -> Iterator[tuple[dict, str, str | None]]:
    """Every content row of a unit as `(content, source_path, exam_section_id)`.

    The ONLY walker of unit contents. `exam_sections[].contents[]` is where the 3,696 Module Quiz
    questions live — an earlier census walked just `contents[]` and missed them, so both depths are
    yielded from one place that cannot be half-used.
    """
    for content in unit.get("contents") or []:
        yield content, "contents", None
    for section in unit.get("exam_sections") or []:
        section_id = section.get("exam_id")
        for content in section.get("contents") or []:
            yield content, "exam_sections", section_id


def _sorted_units(units: list[dict]) -> list[dict]:
    """`unit.order` has duplicates and gaps in two courses, so tie-break on unit_id for stability.

    Without the tie-break the derived blocks — and therefore session ids — would shift between runs on
    equal `order` values, breaking idempotency (SC7).
    """
    return sorted(units, key=lambda u: ((u.get("order") if u.get("order") is not None else 1 << 30),
                                        str(u.get("unit_id"))))


# ── block derivation ─────────────────────────────────────────────────────────────

def derive_blocks(units: list[dict]) -> list[list[dict]]:
    """Group a topic's units into learning blocks (sessions).

    Over units sorted by `(order, unit_id)`, a block is a run of LEARNING_SET units followed by the
    assessment units that belong to them. A new block therefore starts at the first LEARNING_SET that
    appears *after* an assessment unit — not at the first assessment itself, because one session
    normally carries several (the common shape is 2 LEARNING_SET + QUIZ + PRACTICE + QUESTION_SET).
    Closing on the first assessment split those into separate sessions and produced 173 blocks instead
    of 71; the boundary is the return to teaching content.

    ASSESSMENT is excluded — the Module Quiz covers a whole topic, so it hangs off the topic with
    `session_id = NULL`. Any other unit_type joins the open block rather than being dropped.
    """
    blocks: list[list[dict]] = []
    open_block: list[dict] | None = None
    saw_assessment = False       # has the open block already collected its quiz/practice units?
    for unit in _sorted_units(units):
        unit_type = unit.get("unit_type")
        if unit_type in TOPIC_LEVEL_TYPES:
            continue
        if unit_type in LEARNING_TYPES:
            if open_block is None or saw_assessment:
                open_block = []
                blocks.append(open_block)
                saw_assessment = False
            open_block.append(unit)
        else:
            if open_block is None:   # a stray quiz with no teaching before it still gets a session
                open_block = []
                blocks.append(open_block)
            open_block.append(unit)
            saw_assessment = True
    return blocks


def block_display_title(block: list[dict]) -> str:
    """The session's human name: the first unit that is not a bare '| Reading Material' entry.

    Reading-material units are named `'<Session> | Reading Material'`, so preferring a non-suffixed
    name yields the session title; if every unit is suffixed, the suffix is stripped from the first.
    """
    for unit in block:
        name = (unit.get("unit_name") or "").strip()
        if name and not _READING_SUFFIX.search(name):
            return name
    for unit in block:
        name = strip_reading_suffix(unit.get("unit_name") or "")
        if name:
            return name
    return "Untitled session"


# ── source extraction ────────────────────────────────────────────────────────────

def _sources_from_learning_resource(
    content: dict, session_id: str, unit_id: str, order_base: int,
) -> list[SessionSource]:
    """Turn one LEARNING_RESOURCE row into its selectable sources.

    One row can yield several: markdown reading material, a transcript URL, and N slide decks. This is
    why sources are keyed by `(source_type, source_order)` rather than by `learning_resource_id` —
    which is not unique anyway.
    """
    out: list[SessionSource] = []
    lr_id = content.get("learning_resource_id")
    title = content.get("title")

    text = content.get("content")
    if isinstance(text, str) and text.strip():
        out.append(SessionSource(
            session_id=session_id, unit_id=unit_id, learning_resource_id=lr_id,
            source_type="reading_material", source_order=order_base, title=title,
            text=text, url=None, token_count=None, fetch_status="ok", raw=content,
        ))

    transcript_url = content.get("session_transcript")
    if isinstance(transcript_url, str) and transcript_url.strip():
        # Presigned S3, X-Amz-Expires=604800 → dead ~7 days after export. `transcripts.py` fills
        # `text` at import time; storing the URL alone would leave a link that expires.
        out.append(SessionSource(
            session_id=session_id, unit_id=unit_id, learning_resource_id=lr_id,
            source_type="transcript", source_order=order_base, title=content.get("session_name") or title,
            text=None, url=transcript_url, token_count=None, fetch_status="not_fetched", raw=content,
        ))

    for slide in content.get("slides") or []:
        # Google Slides /pubembed — no extractable text, so URL + metadata only until Spec 4 adds
        # extraction. Stored per deck so a slide is individually selectable.
        out.append(SessionSource(
            session_id=session_id, unit_id=unit_id, learning_resource_id=lr_id,
            source_type="slides", source_order=int(slide.get("order") or 0),
            title=slide.get("title") or title, text=None, url=slide.get("slide_url"),
            token_count=None, fetch_status=None, raw=slide,
        ))
    return out


# ── the parse ────────────────────────────────────────────────────────────────────

def parse_course(course_doc: dict, *, source_file: str, course_slug: str | None = None) -> ParsedCourse:
    """One course dict → all its catalog entities."""
    course_id = course_doc["course_id"]
    title = course_doc.get("course_title") or ""
    slug = course_slug or slugify(title)
    parsed = ParsedCourse(course=Course(
        course_id=course_id,
        course_slug=slug,
        course_title=title,
        description=course_doc.get("description"),
        duration_in_sec=course_doc.get("duration_in_sec"),
        hierarchy_source=course_doc.get("hierarchy_source"),
        course_category=course_doc.get("course_category"),
        course_version_id=course_doc.get("course_version_id"),
        source_file=source_file,
        raw=_without(course_doc, "topics"),
    ))

    used_slugs: set[str] = set()
    topic_docs = sorted(course_doc.get("topics") or [],
                        key=lambda t: ((t.get("order") if t.get("order") is not None else 1 << 30),
                                       str(t.get("topic_id"))))

    for topic_seq, topic_doc in enumerate(topic_docs, start=1):
        topic_id = topic_doc["topic_id"]
        parsed.topics.append(Topic(
            topic_id=topic_id, course_id=course_id, topic_name=topic_doc.get("topic_name"),
            topic_order=topic_doc.get("order"), seq_order=topic_seq,
            raw=_without(topic_doc, "units"),
        ))

        unit_docs = topic_doc.get("units") or []
        blocks = derive_blocks(unit_docs)

        # unit_id → its session, so units/questions/sources can all be stamped consistently.
        unit_to_session: dict[str, str] = {}
        for block_seq, block in enumerate(blocks, start=1):
            session_id = block[0]["unit_id"]          # a real portal id, not a synthetic counter
            display_title = block_display_title(block)
            base_slug = slugify(display_title) or f"session_{block_seq}"
            slug_candidate = base_slug
            suffix = 2
            while slug_candidate in used_slugs:        # 'Coding Practice' occurs twice per course
                slug_candidate = f"{base_slug}_{suffix}"
                suffix += 1
            used_slugs.add(slug_candidate)
            parsed.sessions.append(Session(
                session_id=session_id, course_id=course_id, topic_id=topic_id,
                session_slug=slug_candidate, display_title=display_title,
                seq_order=block_seq, unit_ids=[u["unit_id"] for u in block],
            ))
            for unit in block:
                unit_to_session[unit["unit_id"]] = session_id

        for unit_seq, unit_doc in enumerate(_sorted_units(unit_docs), start=1):
            unit_id = unit_doc["unit_id"]
            unit_type = unit_doc.get("unit_type") or "UNKNOWN"
            session_id = unit_to_session.get(unit_id)   # None for ASSESSMENT → belongs to the topic
            question_total = 0

            for content, source_path, exam_section_id in _iter_contents(unit_doc):
                object_type = content.get("object_type") or "UNKNOWN"
                parsed.content_items.append(ContentItem(
                    unit_id=unit_id, session_id=session_id, object_type=object_type,
                    question_id=content.get("question_id"),
                    learning_resource_id=content.get("learning_resource_id"),
                    content_order=content.get("content_order"), source_path=source_path,
                    exam_section_id=exam_section_id, raw=content,
                ))

                if object_type in QUESTION_OBJECT_TYPES:
                    question_total += 1
                    explanation = (content.get("answer_explanation") or {}).get("content")
                    parsed.questions.append(BankQuestion(
                        question_id=content["question_id"], course_id=course_id, topic_id=topic_id,
                        unit_id=unit_id, session_id=session_id, exam_id=exam_section_id,
                        unit_type=unit_type, object_type=object_type, source_path=source_path,
                        question_type=content.get("question_type"),
                        content_type=content.get("content_type"),
                        difficulty=content.get("difficulty"),
                        content_order=content.get("content_order"),
                        short_text=content.get("short_text"), stem=content.get("content"),
                        options=content.get("options"), answer=content.get("answer"),
                        explanation=explanation, codes=content.get("codes"),
                        test_cases=content.get("test_cases"), solutions=content.get("solutions"),
                        scoring=content.get("scoring"), metadata=content.get("metadata"),
                        raw=content,
                    ))
                elif object_type == "LEARNING_RESOURCE" and session_id:
                    parsed.sources.extend(_sources_from_learning_resource(
                        content, session_id, unit_id, order_base=content.get("content_order") or 0,
                    ))
                elif object_type == "LEARNING_RESOURCE":
                    # Would be silently dropped otherwise — surface it instead.
                    parsed.warnings.append(
                        f"learning resource in unit {unit_id} ({unit_type}) has no session; "
                        f"source not attached"
                    )

            # exam config: 127 sit on the unit, 24 inside exam_sections (the Module Quizzes)
            for exam in _iter_exams(unit_doc, unit_id, session_id, unit_type):
                parsed.exams.append(exam)

            for tag_doc in unit_doc.get("question_tags") or []:
                _append_tag(parsed, unit_id, session_id, tag_doc.get("tag_name_enum"), "question_tags")
            for tag_doc in unit_doc.get("unit_tags") or []:
                _append_tag(parsed, unit_id, session_id, tag_doc.get("tag"), "unit_tags")

            parsed.units.append(Unit(
                unit_id=unit_id, course_id=course_id, topic_id=topic_id, session_id=session_id,
                unit_name=unit_doc.get("unit_name"), resolved_name=None,
                display_name=(unit_doc.get("unit_name") or None),   # xlsx fills this in the importer
                unit_type=unit_type, unit_order=unit_doc.get("order"), seq_order=unit_seq,
                duration_in_sec=unit_doc.get("duration_in_sec"), in_prod_sequence=True,
                question_count=question_total,
                raw=_without(unit_doc, "contents", "exam_sections"),
            ))

    _renumber_sources(parsed)
    _mark_session_flags(parsed)
    return parsed


def _iter_exams(unit_doc: dict, unit_id: str, session_id: str | None, unit_type: str) -> Iterator[Exam]:
    """Exam configs from both places they hide, with `pool_size` counted from the rows present."""
    unit_level = unit_doc.get("exam_details")
    if unit_level:
        pool = sum(1 for c in (unit_doc.get("contents") or [])
                   if (c.get("object_type") in QUESTION_OBJECT_TYPES))
        yield _exam_from_details(unit_level, unit_id, session_id, unit_type, pool, "unit", extra={})

    for section in unit_doc.get("exam_sections") or []:
        details = section.get("exam_details")
        if not details:
            continue
        pool = sum(1 for c in (section.get("contents") or [])
                   if (c.get("object_type") in QUESTION_OBJECT_TYPES))
        yield _exam_from_details(
            details, unit_id, session_id, unit_type, pool, "exam_sections",
            # the section's own title/order/description live outside exam_details — keep them
            extra={"exam_section": _without(section, "contents")},
        )


def _exam_from_details(details: dict, unit_id: str, session_id: str | None, unit_type: str,
                       pool_size: int, source_path: str, extra: dict) -> Exam:
    scoring = details.get("scoring") or {}
    return Exam(
        exam_id=details["exam_id"], unit_id=unit_id, session_id=session_id, unit_type=unit_type,
        title=details.get("title"), description=details.get("description"),
        exam_content_type=details.get("exam_content_type"),
        questions_picking_type=details.get("questions_picking_type"),
        duration_sec=details.get("duration"),
        total_max_score=scoring.get("total_max_score"),
        min_score_to_pass=scoring.get("min_score_to_pass"),
        stated_question_count=parse_stated_question_count(details.get("instructions_metadata")),
        pool_size=pool_size, source_path=source_path, raw={**details, **extra},
    )


def _append_tag(parsed: ParsedCourse, unit_id: str, session_id: str | None,
                raw_value: str | None, tag_source: str) -> None:
    normalised = normalise_tag(raw_value or "")
    if normalised is None:
        return
    kind, value = normalised
    parsed.tags.append(ConceptTag(
        unit_id=unit_id, session_id=session_id, kind=kind, value=value,
        raw_value=raw_value or "", tag_source=tag_source,
    ))


def _renumber_sources(parsed: ParsedCourse) -> None:
    """Make `source_order` dense and unique within each `(session, unit, source_type)`.

    The payload's own ordering cannot be used as the key. A unit with two LEARNING_RESOURCE rows
    sharing a `learning_resource_id` — the reading-material row and the video row — may carry a slide
    deck on each, and both slide lists start at `order: 1`, so `(session, unit, 'slides', 1)` collides.
    The original value stays in `raw`, so nothing is lost by renumbering; only the key changes.

    Sorting by the current value first keeps the authored sequence, with insertion order breaking ties.
    """
    grouped: dict[tuple[str, str, str], list[SessionSource]] = {}
    for source in parsed.sources:
        grouped.setdefault((source.session_id, source.unit_id, source.source_type), []).append(source)
    for group in grouped.values():
        for index, source in enumerate(sorted(group, key=lambda s: s.source_order)):
            source.source_order = index


def _mark_session_flags(parsed: ParsedCourse) -> None:
    """Set has_reading_material / has_transcript / has_slides so the UI cascade needs no subquery."""
    by_session: dict[str, set[str]] = {}
    for source in parsed.sources:
        by_session.setdefault(source.session_id, set()).add(source.source_type)
    for session in parsed.sessions:
        kinds = by_session.get(session.session_id, set())
        session.has_reading_material = "reading_material" in kinds
        session.has_transcript = "transcript" in kinds
        session.has_slides = "slides" in kinds


def parse_export_file(path: str | Path, *, course_slug: str | None = None) -> list[ParsedCourse]:
    """Parse one export file. The top level is a LIST of courses (one per file in practice)."""
    path = Path(path)
    doc = json.loads(path.read_text(encoding="utf-8"))
    courses = doc if isinstance(doc, list) else [doc]
    return [parse_course(c, source_file=path.name, course_slug=course_slug) for c in courses]
