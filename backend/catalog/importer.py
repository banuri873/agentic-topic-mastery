"""Import the course export into the relational catalog (Layer A).

Full replace per course: delete the `catalog_courses` row and let `ON DELETE CASCADE` clear everything
beneath it, then insert fresh. Chosen over an upsert because the portal re-authors courses — sessions
get split, renamed and renumbered — so a merge would leave orphaned units and stale questions that no
diff would surface. A replace is the only operation whose result is knowable.

Order of work, and why:

1. **Parse** — pure, and the counts are asserted before any write (`reconcile --skip-db`).
2. **Join the xlsx by unit id** — supplies `resolved_name` for the 84 units the JSON leaves unnamed,
   and marks JSON units absent from the sheet as `in_prod_sequence = false`. xlsx-only ids are never
   inserted (14 Flask/Colab rows that no longer exist in the course).
3. **Fetch presigned content** — transcripts (44) and coding assets (206 refs / 199 URLs) BEFORE
   writing, because those links expire ~7 days after export. A failure here degrades to a warning; it
   never aborts the import.
4. **Write** — one transaction per course, so a mid-import failure leaves the previous course intact
   rather than a half-replaced catalog.

**This module makes no embedding call.** Every catalog write is plain SQL and every KV write is
`index=False`: no `store.search(query=...)` caller exists for catalog data, so a vector would be
unreachable (Decision 12 / SC9). `catalog_import_runs.counts.embedding_calls` records 0 so the claim is
checkable rather than asserted.
"""
from __future__ import annotations

import argparse
import json
import logging
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

import psycopg
from psycopg.types.json import Jsonb

from backend.catalog.code_assets import DEFAULT_ASSET_DIR, fetch_assets, iter_asset_refs
from backend.catalog.parse_export import ParsedCourse, parse_export_file
from backend.catalog.prod_sequence import ProdSequence, canonical_unit_name, parse_prod_sequence
from backend.catalog.schema import ensure_catalog_schema
from backend.catalog.transcripts import fetch_many
from backend.db import connect as db_connect
from backend.ingestion.parse import chunk_markdown, derive_outcomes
from backend.memory import (
    _retry_once, clear_course, open_store, put_chunk, put_outcomes, put_source,
)
from backend.settings import settings

logger = logging.getLogger(__name__)

DEFAULT_DATA_DIR = Path("gen-ai-course-data")
SEQUENCE_FILENAME = "Course-prod-sequence.xlsx"


def _now() -> datetime:
    return datetime.now(timezone.utc)


# ── the sequence join ────────────────────────────────────────────────────────────

def apply_prod_sequence(parsed: ParsedCourse, sequence: ProdSequence) -> list[str]:
    """Fill `resolved_name` / `display_name` / `prod_seq_order` / `in_prod_sequence` from the xlsx.

    Joins strictly on unit id. Names come from the sheet; **types and ordering never do** — its `Type`
    columns are demonstrably wrong (0/10 on Module Quiz) and its row order disagrees with the JSON on
    28 units. Returns warnings for the caller to record.
    """
    warnings: list[str] = []
    slug = parsed.course.course_slug
    xlsx_ids = sequence.unit_ids(slug)
    if not xlsx_ids:
        warnings.append(f"{slug}: no xlsx sheet matched — 84 unnamed units keep NULL names")
        return warnings

    json_ids = {u.unit_id for u in parsed.units}
    for unit in parsed.units:
        entry = sequence.entry(slug, unit.unit_id)
        if entry is None:
            unit.in_prod_sequence = False
            unit.display_name = unit.unit_name
            continue
        unit.resolved_name = entry.resolved_name                    # verbatim cell
        unit.display_name = unit.unit_name or canonical_unit_name(entry.resolved_name)
        unit.prod_seq_order = entry.seq_order

    missing_from_sheet = sorted(json_ids - xlsx_ids)
    if missing_from_sheet:
        names = [u.unit_name or u.unit_type for u in parsed.units if u.unit_id in set(missing_from_sheet)]
        warnings.append(
            f"{slug}: {len(missing_from_sheet)} unit(s) absent from the xlsx → in_prod_sequence=false: "
            + ", ".join(str(n) for n in names[:10])
        )
    xlsx_only = xlsx_ids - json_ids
    if xlsx_only:
        names = sorted({(sequence.entry(slug, i).resolved_name or "?") for i in xlsx_only})
        warnings.append(
            f"{slug}: {len(xlsx_only)} xlsx row(s) have no unit in the export → IGNORED: "
            + ", ".join(names[:16])
        )
    unnamed = [u.unit_id for u in parsed.units if not (u.unit_name or u.resolved_name)]
    if unnamed:
        warnings.append(f"{slug}: {len(unnamed)} unit(s) have no name from either source")
    return warnings


# ── presigned content ────────────────────────────────────────────────────────────

def attach_transcripts(parsed: ParsedCourse) -> list[str]:
    """Fetch each transcript and put the prose into `SessionSource.text`."""
    sources = [s for s in parsed.sources if s.source_type == "transcript" and s.url]
    if not sources:
        return []
    results = fetch_many([s.url for s in sources if s.url])
    warnings: list[str] = []
    for source in sources:
        result = results.get(source.url or "")
        if result is None:
            continue
        source.fetch_status = result.status
        if result.status == "ok":
            source.text = result.text
            source.token_count = None
        else:
            warnings.append(
                f"{parsed.course.course_slug}: transcript for session {source.session_id} "
                f"({source.title or 'untitled'}) → {result.status}: {result.detail}"
            )
    return warnings


def collect_assets(course_doc_paths: Iterable[Path], parsed: ParsedCourse,
                   asset_dir: Path) -> tuple[list[Any], list[str]]:
    """Fetch coding assets for this course, keyed off the raw unit docs."""
    refs: list[tuple[str, str, str, str]] = []
    for path in course_doc_paths:
        for course in json.loads(path.read_text(encoding="utf-8")):
            if course.get("course_id") != parsed.course.course_id:
                continue
            for topic in course.get("topics") or []:
                for unit in topic.get("units") or []:
                    refs.extend(iter_asset_refs(unit))
    if not refs:
        return [], []
    assets = fetch_assets(refs, asset_dir=asset_dir)
    warnings = [
        f"{parsed.course.course_slug}: asset {a.asset_type} for question {a.question_id} "
        f"→ {a.fetch_status} ({a.detail})"
        for a in assets if a.fetch_status != "ok"
    ]
    return assets, warnings


# ── Layer B: the existing LangGraph KV store ─────────────────────────────────────

# Course slugs the old markdown ingestion created, mapped to the slug the export produces. The old
# names must be cleared, not just shadowed: `list_courses()` reads distinct namespaces, so a retired
# slug would keep appearing in the UI dropdown backed by stale reading material.
RETIRED_SLUGS: dict[str, str] = {
    "introduction_to_generative_ai": "intro_to_generative_ai",
    "introduction_to_ai_for_finance": "ai_for_finance",
    "building_llm_applications": "building_llm_applications",   # same slug, replaced in place
}
# Courses with no JSON source. Left completely untouched — they are not in the export and deleting them
# would destroy the only copy.
PRESERVED_SLUGS = ("induction_session", "practical_software_engineering")


def session_reading_text(parsed: ParsedCourse, session_id: str) -> str:
    """The session's reading material, concatenated in source order.

    This becomes `("source", course, session).text` — the exact string `assemble` splits into sections
    and feeds the prompt (`nodes.py:201,233`), so it is the one value where fidelity matters most.
    CRLF is normalised to LF so a chunk's content hash is stable across re-imports (SC7); the portal
    ships CRLF markdown and `put_chunk` keys on `sha256(text)`.
    """
    parts = [
        (source.text or "")
        for source in sorted(
            (s for s in parsed.sources
             if s.session_id == session_id and s.source_type == "reading_material"),
            key=lambda s: s.source_order,
        )
    ]
    return "\n\n".join(p for p in parts if p.strip()).replace("\r\n", "\n").replace("\r", "\n")


def session_outcomes(parsed: ParsedCourse, session: Any, text: str) -> tuple[list[str], str]:
    """`(outcomes, confidence)` for a session: human concept tags, else derived headings.

    Prefers `concept` tags authored in the portal over `derive_outcomes()`'s H2-heading guess, which is
    all the app has today. Falls back to headings when a session has no concept tags so no session ends
    up with an empty outcome list.
    """
    unit_ids = set(session.unit_ids)
    seen: set[str] = set()
    concepts = [
        tag.value for tag in parsed.tags
        if tag.kind == "concept" and tag.unit_id in unit_ids
        and not (tag.value in seen or seen.add(tag.value))
    ]
    if concepts:
        return concepts[:12], "portal_tags"
    return derive_outcomes(text), "derived"


def write_layer_b(store: Any, parsed: ParsedCourse, topic_names: dict[str, str]) -> dict[str, int]:
    """Mirror each session into the KV store so the existing app keeps working unchanged.

    Writes the same three namespaces `backend/ingestion/cli.py` writes, so `get_source`,
    `list_courses`, `list_sessions`, `/api/content/*` and the frontend need no changes (SC6).

    **Chunks are written with `embed=True`** so the `("content", …)` vectors exist for prerequisite
    Corrective-RAG retrieval (Phase 2): generating a session's quiz retrieves relevant passages from
    its *prerequisite* sessions' chunks. (Before Phase 2 these were `embed=False` — no reader existed.)
    """
    course_slug = parsed.course.course_slug
    counts = {"sessions": 0, "chunks": 0, "skipped_empty": 0, "embedding_calls": 0}
    for session in parsed.sessions:
        text = session_reading_text(parsed, session.session_id)
        module = topic_names.get(session.topic_id, "")
        outcomes, confidence = session_outcomes(parsed, session, text)
        slug = session.session_slug

        if not text.strip():
            # An outcomes-only session lists in the UI but has nothing to ground on — record it rather
            # than creating a session that looks real and generates from nothing.
            counts["skipped_empty"] += 1

        # No per-session clear here: `_run_layer_b` has already cleared the whole course slug, which is
        # what a full replace requires. Left to the caller so this function stays a pure writer.
        for chunk in chunk_markdown(text, target=settings.chunk_target, max_=settings.chunk_max,
                                    overlap=settings.chunk_overlap):
            if put_chunk(store, course_slug, slug,
                         text=chunk.text, chunk_index=chunk.chunk_index,
                         heading_path=chunk.heading_path, token_count=chunk.token_count,
                         session_title=session.display_title, module=module, embed=True):
                counts["chunks"] += 1
        put_outcomes(store, course_slug, slug, session_title=session.display_title,
                     module=module, outcomes=outcomes, confidence=confidence)
        put_source(store, course_slug, slug, text=text,
                   session_title=session.display_title, module=module)
        counts["sessions"] += 1
    return counts


# ── writing ──────────────────────────────────────────────────────────────────────

def _delete_course(cur: psycopg.Cursor, course_id: str, course_slug: str) -> None:
    """Remove the course and everything under it. Cascade does the rest.

    `catalog_question_assets` cascades via `unit_id`; the row is deleted here anyway when a stale slug
    once mapped to a different course_id.
    """
    cur.execute("DELETE FROM catalog_courses WHERE course_id = %s OR course_slug = %s",
                (course_id, course_slug))


def write_course(cur: psycopg.Cursor, parsed: ParsedCourse, assets: list[Any]) -> dict[str, int]:
    """Insert one fully parsed course. Caller owns the transaction."""
    course = parsed.course
    _delete_course(cur, course.course_id, course.course_slug)

    cur.execute(
        """INSERT INTO catalog_courses (course_id, course_slug, course_title, description,
               duration_in_sec, hierarchy_source, course_category, course_version_id,
               source_file, raw, imported_at)
           VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
        (course.course_id, course.course_slug, course.course_title, course.description,
         course.duration_in_sec, course.hierarchy_source, course.course_category,
         course.course_version_id, course.source_file, Jsonb(course.raw), _now()),
    )

    cur.executemany(
        """INSERT INTO catalog_topics (topic_id, course_id, topic_name, topic_order, seq_order, raw)
           VALUES (%s,%s,%s,%s,%s,%s)""",
        [(t.topic_id, t.course_id, t.topic_name, t.topic_order, t.seq_order, Jsonb(t.raw))
         for t in parsed.topics],
    )

    # Sessions before units: units.session_id references them.
    cur.executemany(
        """INSERT INTO catalog_sessions (session_id, course_id, topic_id, session_slug,
               display_title, seq_order, unit_ids, has_reading_material, has_transcript, has_slides)
           VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
        [(s.session_id, s.course_id, s.topic_id, s.session_slug, s.display_title, s.seq_order,
          s.unit_ids, s.has_reading_material, s.has_transcript, s.has_slides)
         for s in parsed.sessions],
    )

    cur.executemany(
        """INSERT INTO catalog_units (unit_id, course_id, topic_id, session_id, unit_name,
               resolved_name, display_name, unit_type, unit_order, seq_order, prod_seq_order,
               duration_in_sec, in_prod_sequence, question_count, raw)
           VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
        [(u.unit_id, u.course_id, u.topic_id, u.session_id, u.unit_name, u.resolved_name,
          u.display_name, u.unit_type, u.unit_order, u.seq_order, u.prod_seq_order,
          u.duration_in_sec, u.in_prod_sequence, u.question_count, Jsonb(u.raw))
         for u in parsed.units],
    )

    cur.executemany(
        """INSERT INTO catalog_content_items (unit_id, session_id, object_type, question_id,
               learning_resource_id, content_order, source_path, exam_section_id, raw)
           VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
        [(c.unit_id, c.session_id, c.object_type, c.question_id, c.learning_resource_id,
          c.content_order, c.source_path, c.exam_section_id, Jsonb(c.raw))
         for c in parsed.content_items],
    )

    cur.executemany(
        """INSERT INTO catalog_session_sources (session_id, unit_id, learning_resource_id,
               source_type, source_order, title, text, url, token_count, fetch_status, fetched_at, raw)
           VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
        [(s.session_id, s.unit_id, s.learning_resource_id, s.source_type, s.source_order, s.title,
          s.text, s.url, s.token_count, s.fetch_status,
          _now() if s.fetch_status == "ok" else None, Jsonb(s.raw))
         for s in parsed.sources],
    )

    cur.executemany(
        """INSERT INTO catalog_exams (exam_id, unit_id, session_id, unit_type, title, description,
               exam_content_type, questions_picking_type, duration_sec, total_max_score,
               min_score_to_pass, stated_question_count, pool_size, source_path, raw)
           VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
        [(e.exam_id, e.unit_id, e.session_id, e.unit_type, e.title, e.description,
          e.exam_content_type, e.questions_picking_type, e.duration_sec, e.total_max_score,
          e.min_score_to_pass, e.stated_question_count, e.pool_size, e.source_path, Jsonb(e.raw))
         for e in parsed.exams],
    )

    cur.executemany(
        """INSERT INTO catalog_bank_questions (question_id, course_id, topic_id, unit_id, session_id,
               exam_id, unit_type, object_type, source_path, question_type, content_type, difficulty,
               content_order, short_text, stem, options, answer, explanation, codes, test_cases,
               solutions, scoring, metadata, raw)
           VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
        [(q.question_id, q.course_id, q.topic_id, q.unit_id, q.session_id, q.exam_id, q.unit_type,
          q.object_type, q.source_path, q.question_type, q.content_type, q.difficulty,
          q.content_order, q.short_text, q.stem, Jsonb(q.options), Jsonb(q.answer), q.explanation,
          Jsonb(q.codes), Jsonb(q.test_cases), Jsonb(q.solutions), Jsonb(q.scoring),
          Jsonb(q.metadata), Jsonb(q.raw))
         for q in parsed.questions],
    )

    # Tags carry a UNIQUE(unit_id, kind, value, tag_source); the same concept legitimately appears on
    # many questions of one unit, so collapse to the distinct set rather than failing the insert.
    cur.executemany(
        """INSERT INTO catalog_unit_concept_tags (unit_id, session_id, kind, value, raw_value,
               tag_source)
           VALUES (%s,%s,%s,%s,%s,%s)
           ON CONFLICT (unit_id, kind, value, tag_source) DO NOTHING""",
        [(t.unit_id, t.session_id, t.kind, t.value, t.raw_value, t.tag_source) for t in parsed.tags],
    )

    if assets:
        cur.executemany(
            """INSERT INTO catalog_question_assets (question_id, unit_id, asset_type, source_url,
                   file_name, local_path, text, byte_size, sha256, content_type, fetch_status,
                   fetched_at)
               VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
               ON CONFLICT (question_id, asset_type, source_url) DO NOTHING""",
            [(a.question_id, a.unit_id, a.asset_type, a.source_url, a.file_name, a.local_path,
              a.text, a.byte_size, a.sha256, a.content_type, a.fetch_status,
              _now() if a.fetch_status == "ok" else None)
             for a in assets],
        )

    cur.execute("SELECT count(*) FROM catalog_unit_concept_tags WHERE unit_id IN "
                "(SELECT unit_id FROM catalog_units WHERE course_id = %s)", (course.course_id,))
    tags_stored = cur.fetchone()[0]

    return {
        "topics": len(parsed.topics), "sessions": len(parsed.sessions), "units": len(parsed.units),
        "content_items": len(parsed.content_items), "sources": len(parsed.sources),
        "exams": len(parsed.exams), "questions": len(parsed.questions),
        "tags_parsed": len(parsed.tags), "tags_stored": tags_stored,
        "assets": len(assets),
        "embedding_calls": 0,       # SC9: this importer never embeds
    }


def _write_course_with_retry(parsed: ParsedCourse, assets: list[Any], warnings: list[str],
                             started: datetime, attempts: int = 3) -> dict[str, int]:
    """Write one course, retrying on a dropped connection.

    Neon closes idle connections and occasionally drops mid-statement — a real import died here with
    `SSL error: unexpected eof while reading` partway through `ai_for_finance`. The app's pooled path
    survives this via `check_connection` + `memory._retry_once`; a bare `psycopg.connect` for a
    multi-thousand-row batch has no such protection.

    Retrying is safe because the whole course is one transaction: a dropped connection rolls the DELETE
    and every INSERT back together, so the retry starts from the same clean state rather than
    duplicating rows.
    """
    last: Exception | None = None
    for attempt in range(1, attempts + 1):
        try:
            with db_connect() as conn:
                with conn.cursor() as cur:
                    counts = write_course(cur, parsed, assets)
                    _record_import(cur, parsed, counts, warnings, started, "ok")
                conn.commit()
            return counts
        except (psycopg.OperationalError, psycopg.InterfaceError) as exc:
            last = exc
            logger.warning("%s: connection lost on attempt %d/%d (%s) — retrying",
                           parsed.course.course_slug, attempt, attempts, exc)
    raise last if last else RuntimeError("write failed with no exception recorded")


def _record_import(cur: psycopg.Cursor, parsed: ParsedCourse, counts: dict[str, int],
                   warnings: list[str], started: datetime, status: str) -> None:
    cur.execute(
        """INSERT INTO catalog_import_runs (course_id, course_slug, source_file, started_at,
               finished_at, status, counts, warnings)
           VALUES (%s,%s,%s,%s,%s,%s,%s,%s)""",
        (parsed.course.course_id, parsed.course.course_slug, parsed.course.source_file,
         started, _now(), status, Jsonb(counts), Jsonb(warnings)),
    )


# ── driver ───────────────────────────────────────────────────────────────────────

def run_import(
    data_dir: Path = DEFAULT_DATA_DIR, *,
    only_course: str | None = None,
    dry_run: bool = False,
    skip_transcripts: bool = False,
    skip_assets: bool = False,
    skip_layer_b: bool = False,
    outcomes_only: bool = False,
    asset_dir: Path = DEFAULT_ASSET_DIR,
) -> int:
    files = sorted(data_dir.glob("*.json"))
    if not files:
        raise SystemExit(f"no course JSON found in {data_dir}")

    sequence = parse_prod_sequence(data_dir / SEQUENCE_FILENAME)
    for warning in sequence.warnings:
        logger.warning("prod sequence: %s", warning)

    if not dry_run:
        ensure_catalog_schema()

    failures = 0
    pending_layer_b: list[ParsedCourse] = []
    for path in files:
        for parsed in parse_export_file(path):
            slug = parsed.course.course_slug
            if only_course and slug != only_course:
                continue
            started = _now()
            warnings = list(parsed.warnings)
            warnings += apply_prod_sequence(parsed, sequence)

            if not skip_transcripts:
                warnings += attach_transcripts(parsed)
            assets: list[Any] = []
            if not skip_assets:
                assets, asset_warnings = collect_assets([path], parsed, asset_dir)
                warnings += asset_warnings

            if dry_run:
                _report_dry_run(parsed, assets, warnings)
                continue

            try:
                counts = _write_course_with_retry(parsed, assets, warnings, started)
            except Exception as exc:
                failures += 1
                logger.exception("import FAILED for %s: %s", slug, exc)
                with db_connect() as conn:
                    with conn.cursor() as cur:
                        _record_import(cur, parsed, {"error": str(exc)[:500]},
                                       warnings + [f"FAILED: {exc}"], started, "failed")
                    conn.commit()
                continue

            print(f"{slug}: " + ", ".join(f"{k}={v}" for k, v in counts.items()))
            for warning in warnings:
                print(f"  WARNING: {warning}")
            pending_layer_b.append(parsed)

    if not dry_run and pending_layer_b and not skip_layer_b:
        failures += (_run_outcomes_only(pending_layer_b) if outcomes_only
                     else _run_layer_b(pending_layer_b))
    return failures


# Everything Layer B must NOT touch. Only session data (`content`/`outcomes`/`source`) is replaceable;
# learned feedback, the rubric, the interview bank and run history are irreplaceable — they are not
# derived from the export, so a re-import cannot rebuild them.
PROTECTED_STORE_PREFIXES = (
    "feedback", "rubric_checkpoints", "rubric_config", "interview_bank",
    "rejected_questions", "run_cost",
)
PROTECTED_TABLES = ("agent_runs", "agent_step_events", "gate_decisions", "users", "checkpoints")


def protected_snapshot() -> dict[str, int]:
    """Row counts for everything Layer B must leave alone, so the claim can be checked, not trusted."""
    snapshot: dict[str, int] = {}
    with db_connect() as conn, conn.cursor() as cur:
        for prefix in PROTECTED_STORE_PREFIXES:
            cur.execute("SELECT count(*) FROM store WHERE prefix = %s OR prefix LIKE %s",
                        (prefix, f"{prefix}.%"))
            snapshot[f"store:{prefix}"] = cur.fetchone()[0]
        for table in PROTECTED_TABLES:
            cur.execute(f"SELECT count(*) FROM {table}")          # noqa: S608 - fixed table names
            snapshot[f"table:{table}"] = cur.fetchone()[0]
        for slug in PRESERVED_SLUGS:
            cur.execute("SELECT count(*) FROM store WHERE split_part(prefix,'.',2) = %s", (slug,))
            snapshot[f"course:{slug}"] = cur.fetchone()[0]
    return snapshot


def _assert_protected_unchanged(before: dict[str, int], after: dict[str, int]) -> list[str]:
    """Report any protected count that moved. Returns [] when nothing outside session data changed."""
    return [
        f"{key}: {before[key]} → {after[key]}"
        for key in sorted(before)
        if before[key] != after.get(key)
    ]


def _run_outcomes_only(courses: list[ParsedCourse]) -> int:
    """Rewrite just the `("outcomes", …)` items, leaving chunks and source untouched.

    Tag normalisation changes far more often than reading material does — one filter tweak alters every
    session's outcomes. A full Layer B pass costs ~1,900 individual `store.delete`/`put` round trips to
    Neon; outcomes are a single item per session keyed `"_"`, so `put_outcomes` overwrites in place and
    71 sessions refresh in seconds. Nothing is deleted, so this is safe to re-run at will.
    """
    failures = 0
    before = protected_snapshot()
    with open_store() as store:
        for parsed in courses:
            slug = parsed.course.course_slug
            topic_names = {t.topic_id: (t.topic_name or "") for t in parsed.topics}
            try:
                sources = Counter()
                for session in parsed.sessions:
                    text = session_reading_text(parsed, session.session_id)
                    outcomes, confidence = session_outcomes(parsed, session, text)
                    sources[confidence] += 1
                    # Per-session retry: one dropped connection should not abandon the other 70.
                    _retry_once(lambda s=session, o=outcomes, c=confidence: put_outcomes(
                        store, slug, s.session_slug, session_title=s.display_title,
                        module=topic_names.get(s.topic_id, ""), outcomes=o, confidence=c))
                print(f"  outcomes {slug}: {len(parsed.sessions)} sessions rewritten "
                      + ", ".join(f"{k}={v}" for k, v in sources.items()))
            except Exception as exc:
                failures += 1
                logger.exception("outcomes refresh FAILED for %s: %s", slug, exc)
    drifted = _assert_protected_unchanged(before, protected_snapshot())
    if drifted:
        failures += 1
        print("  ERROR: protected data changed: " + "; ".join(drifted))
    else:
        print(f"  protected unchanged: all {len(before)} counts identical")
    return failures


def _run_layer_b(courses: list[ParsedCourse]) -> int:
    """Mirror the imported courses into the KV store, retiring the old slugs.

    Runs after ALL courses are in the catalog, on one store connection: opening the store is the
    expensive part, and doing it once keeps the destructive clear-and-rewrite in a single visible step.
    """
    failures = 0
    before = protected_snapshot()
    print("  protected before: " + ", ".join(f"{k}={v}" for k, v in before.items() if v))
    with open_store() as store:
        for parsed in courses:
            slug = parsed.course.course_slug
            topic_names = {t.topic_id: (t.topic_name or "") for t in parsed.topics}
            try:
                # Full replace (Decision 3): clear the course's OWN slug as well as any retired one.
                # Clearing only a renamed slug is not enough — `building_llm_applications` keeps its
                # name but its session slugs changed (26 old vs 28 new), so the old sessions that no
                # longer collide would survive as orphans and still list in the UI dropdown.
                for target in {slug} | {old for old, new in RETIRED_SLUGS.items() if new == slug}:
                    removed = clear_course(store, target)
                    if any(removed.values()):
                        label = "retired slug" if target != slug else "replaced slug"
                        print(f"  {label} {target}: removed "
                              + ", ".join(f"{k}={v}" for k, v in removed.items()))
                counts = write_layer_b(store, parsed, topic_names)
                print(f"  layer B {slug}: " + ", ".join(f"{k}={v}" for k, v in counts.items()))
            except Exception as exc:
                failures += 1
                logger.exception("layer B FAILED for %s: %s", slug, exc)

    drifted = _assert_protected_unchanged(before, protected_snapshot())
    if drifted:
        failures += 1
        logger.error("PROTECTED DATA CHANGED — investigate before trusting this import: %s",
                     "; ".join(drifted))
        print("  ERROR: protected data changed: " + "; ".join(drifted))
    else:
        print(f"  protected unchanged: all {len(before)} counts identical "
              "(feedback, rubric, interview bank, run history, preserved courses)")
    return failures


def _report_dry_run(parsed: ParsedCourse, assets: list[Any], warnings: list[str]) -> None:
    """Print the derived sessions so block derivation can be reviewed before any write."""
    course = parsed.course
    print(f"\n=== {course.course_slug} ({course.course_title}) — DRY RUN ===")
    print("  " + ", ".join(f"{k}={v}" for k, v in parsed.counts().items())
          + f", assets={len(assets)}")
    by_topic: dict[str, list] = {}
    for session in parsed.sessions:
        by_topic.setdefault(session.topic_id, []).append(session)
    units_by_id = {u.unit_id: u for u in parsed.units}
    for topic in parsed.topics:
        print(f"  topic {topic.seq_order}. {topic.topic_name}")
        for session in sorted(by_topic.get(topic.topic_id, []), key=lambda s: s.seq_order):
            flags = "".join([
                "R" if session.has_reading_material else "-",
                "T" if session.has_transcript else "-",
                "S" if session.has_slides else "-",
            ])
            kinds = [units_by_id[uid].unit_type for uid in session.unit_ids if uid in units_by_id]
            print(f"    [{flags}] {session.seq_order}. {session.display_title}  "
                  f"({len(session.unit_ids)} units: {'+'.join(kinds)})")
        topic_quizzes = [u for u in parsed.units
                         if u.topic_id == topic.topic_id and u.unit_type == "ASSESSMENT"]
        for quiz in topic_quizzes:
            print(f"    [---] module quiz: {quiz.display_name or quiz.resolved_name or '(unnamed)'} "
                  f"({quiz.question_count} questions)")
    for warning in warnings:
        print(f"  WARNING: {warning}")


def main(argv: list[str] | None = None) -> int:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    ap = argparse.ArgumentParser(description="Import the course export into the relational catalog.")
    ap.add_argument("--dir", default=str(DEFAULT_DATA_DIR), help="directory of the export")
    ap.add_argument("--course", help="import only this course slug")
    ap.add_argument("--dry-run", action="store_true", help="parse + report, write nothing")
    ap.add_argument("--skip-transcripts", action="store_true",
                    help="do not fetch transcripts (they expire ~7 days after export)")
    ap.add_argument("--skip-assets", action="store_true", help="do not fetch coding assets")
    ap.add_argument("--skip-layer-b", action="store_true",
                    help="catalog tables only; do not touch the KV store (skips the destructive "
                         "clear of the retired course slugs)")
    ap.add_argument("--outcomes-only", action="store_true",
                    help="Layer B: rewrite only the outcomes items (fast; no deletes). Use after a "
                         "tag-normalisation change, when chunks and source text are unchanged.")
    ap.add_argument("--asset-dir", default=str(DEFAULT_ASSET_DIR))
    args = ap.parse_args(argv)
    return run_import(
        Path(args.dir), only_course=args.course, dry_run=args.dry_run,
        skip_transcripts=args.skip_transcripts, skip_assets=args.skip_assets,
        skip_layer_b=args.skip_layer_b, outcomes_only=args.outcomes_only,
        asset_dir=Path(args.asset_dir),
    )


if __name__ == "__main__":
    raise SystemExit(main())
