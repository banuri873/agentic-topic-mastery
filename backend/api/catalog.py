"""Read-only catalog endpoints — the course cascade the UI will render (Spec 1b consumes these).

Selecting a course has to bring back everything related to it in one round trip: its topics in taught
order, the sessions in each, which sources each session has, its quizzes and how many questions they
already hold. The flat `("content", course, session)` store could not express that at all — it has no
hierarchy and no ordering — which is why the relational catalog exists.

**Metadata and counts only; never source text.** The three courses carry ~810 KB of reading material
and ~1.9 MB of transcripts. Returning that on a course click would make the payload grow with the
syllabus, so text is fetched per session from `/session/{id}` on demand.

**The cascade is ONE query.** The tree is built with `jsonb_agg` server-side rather than assembled in
Python, because the endpoint's cost is dominated entirely by round trips, not by work: execution
measures 6ms while a single round trip to Neon costs ~250ms from a dev machine. See `_COURSE_TREE_SQL`.
"""
from __future__ import annotations

from typing import Any

from contextlib import contextmanager

from fastapi import APIRouter
from psycopg.rows import dict_row

from backend.api.schemas import ApiError
from backend.memory import make_neon_pool
from backend.settings import settings

router = APIRouter(prefix="/api/catalog")

# One long-lived pool for the process, exactly as `memory.app_store()` does. A fresh
# `psycopg.connect()` per query costs a full TLS handshake to Neon (~1-3s each): the cascade issues six
# queries, which measured **22.9s** before pooling and ~0.2s after. `make_neon_pool` also applies the
# `search_path` pin every catalog query needs on the pooled endpoint.
_POOL = None


def _pool():
    global _POOL
    if _POOL is None:
        _POOL = make_neon_pool(settings.agent_dsn)
    return _POOL


@contextmanager
def _conn():
    """A pooled connection. Held for the whole request so a multi-query endpoint pays one checkout."""
    with _pool().connection() as conn:
        yield conn

# A page of the question bank. Bounded so a topic with 3,696 Module Quiz questions cannot be pulled
# into one response by accident.
DEFAULT_PAGE_SIZE = 50
MAX_PAGE_SIZE = 500


def _rows(sql: str, params: tuple = (), conn=None) -> list[dict[str, Any]]:
    """Run one query. Pass `conn` to reuse a connection across an endpoint's queries."""
    if conn is not None:
        with conn.cursor(row_factory=dict_row) as cur:
            cur.execute(sql, params)
            return cur.fetchall()
    with _conn() as owned, owned.cursor(row_factory=dict_row) as cur:
        cur.execute(sql, params)
        return cur.fetchall()


@router.get("/courses")
def courses():
    """Every imported course with headline counts — enough to render a picker without a second call."""
    return {"courses": _rows("""
        SELECT c.course_id, c.course_slug, c.course_title, c.imported_at,
               (SELECT count(*) FROM catalog_topics t WHERE t.course_id = c.course_id)          AS topics,
               (SELECT count(*) FROM catalog_sessions s WHERE s.course_id = c.course_id)        AS sessions,
               (SELECT count(*) FROM catalog_units u WHERE u.course_id = c.course_id)           AS units,
               (SELECT count(*) FROM catalog_bank_questions q WHERE q.course_id = c.course_id)  AS questions
          FROM catalog_courses c
         ORDER BY c.course_title
    """)}


@router.get("/course/{course_slug}")
def course(course_slug: str):
    """The whole cascade for one course, in taught order.

    Shape: `course → topics[] → { sessions[] → {sources, units, exams}, module_quizzes[] }`.
    Module quizzes hang off the TOPIC, not a session — an ASSESSMENT covers a whole module, so its
    `session_id` is NULL by design and it would be invisible in a session-only tree.
    """
    rows = _rows(_COURSE_TREE_SQL, (course_slug,))
    if not rows or rows[0]["tree"] is None:
        raise ApiError(f"course not found: {course_slug}", "not_found", 404)
    return rows[0]["tree"]


# Assembling the tree in Postgres rather than in Python is a latency decision, not a style one, and the
# numbers are measured rather than estimated:
#
#   unpooled, 6 queries      22.9 s   (a fresh TLS handshake per query)
#   pooled,   6 queries       2.7 s   (6 × round trip)
#   pooled,   1 query         0.9 s   (1 × round trip, from a dev machine in India)
#   server-side execution     6.0 ms  (EXPLAIN ANALYZE)
#
# Execution is 6ms; everything else is round-trip to Neon us-east-1, where a warm `SELECT 1` alone
# costs ~250ms. So the cost of this endpoint is *one* RTT — the only variable the code controls — and it
# lands in single-digit ms once the API runs in the database's region. Adding a query back would add a
# whole RTT for ~1ms of work.
_COURSE_TREE_SQL = """
WITH course AS (
    SELECT * FROM catalog_courses WHERE course_slug = %s
),
unit_exams AS (
    SELECT e.unit_id, jsonb_agg(jsonb_build_object(
               'exam_id', e.exam_id, 'title', e.title, 'unit_type', e.unit_type,
               'questions_picking_type', e.questions_picking_type, 'duration_sec', e.duration_sec,
               'total_max_score', e.total_max_score, 'min_score_to_pass', e.min_score_to_pass,
               'stated_question_count', e.stated_question_count, 'pool_size', e.pool_size)) AS exams
      FROM catalog_exams e JOIN catalog_units u USING (unit_id)
      JOIN course c ON c.course_id = u.course_id
     GROUP BY e.unit_id
),
unit_json AS (
    SELECT u.unit_id, u.topic_id, u.session_id, u.unit_type, u.question_count, u.seq_order,
           jsonb_build_object(
               'unit_id', u.unit_id, 'unit_type', u.unit_type, 'seq_order', u.seq_order,
               'name', coalesce(u.display_name, u.unit_name, u.resolved_name),
               'question_count', u.question_count, 'in_prod_sequence', u.in_prod_sequence,
               'exams', coalesce(x.exams, '[]'::jsonb)) AS unit
      FROM catalog_units u
      JOIN course c ON c.course_id = u.course_id
      LEFT JOIN unit_exams x USING (unit_id)
),
session_units AS (
    SELECT session_id, jsonb_agg(unit ORDER BY seq_order) AS units
      FROM unit_json WHERE session_id IS NOT NULL
     GROUP BY session_id
),
session_qcounts AS (
    -- Questions a session already has, per unit_type. Zero-count types are omitted so the UI shows
    -- only kinds that actually exist.
    SELECT session_id, jsonb_object_agg(unit_type, total) AS qcounts
      FROM (SELECT session_id, unit_type, sum(question_count) AS total
              FROM unit_json WHERE session_id IS NOT NULL
             GROUP BY session_id, unit_type
            HAVING sum(question_count) > 0) z
     GROUP BY session_id
),
session_sources AS (
    SELECT s.session_id, jsonb_object_agg(s.source_type,
               jsonb_build_object('count', s.n, 'chars', s.chars)) AS sources
      FROM (SELECT ss.session_id, ss.source_type, count(*) AS n,
                   sum(length(coalesce(ss.text, ''))) AS chars
              FROM catalog_session_sources ss
              JOIN catalog_sessions cs USING (session_id)
              JOIN course c ON c.course_id = cs.course_id
             GROUP BY 1, 2) s
     GROUP BY s.session_id
),
topic_sessions AS (
    SELECT s.topic_id, jsonb_agg(jsonb_build_object(
               'session_id', s.session_id, 'session_slug', s.session_slug,
               'display_title', s.display_title, 'seq_order', s.seq_order,
               'has_reading_material', s.has_reading_material,
               'has_transcript', s.has_transcript, 'has_slides', s.has_slides,
               'sources', coalesce(src.sources, '{}'::jsonb),
               'units', coalesce(su.units, '[]'::jsonb),
               'question_counts', coalesce(qc.qcounts, '{}'::jsonb)) ORDER BY s.seq_order) AS sessions
      FROM catalog_sessions s
      JOIN course c ON c.course_id = s.course_id
      LEFT JOIN session_units su USING (session_id)
      LEFT JOIN session_qcounts qc USING (session_id)
      LEFT JOIN session_sources src USING (session_id)
     GROUP BY s.topic_id
),
topic_quizzes AS (
    -- ASSESSMENT units hang off the TOPIC (session_id IS NULL): a Module Quiz covers a whole module,
    -- so it would be invisible in a session-only tree.
    SELECT topic_id, jsonb_agg(unit ORDER BY seq_order) AS module_quizzes
      FROM unit_json WHERE session_id IS NULL
     GROUP BY topic_id
)
SELECT jsonb_build_object(
           'course', to_jsonb(c.*) - 'raw',
           'topics', coalesce((
               SELECT jsonb_agg(jsonb_build_object(
                          'topic_id', t.topic_id, 'topic_name', t.topic_name,
                          'seq_order', t.seq_order,
                          'sessions', coalesce(ts.sessions, '[]'::jsonb),
                          'module_quizzes', coalesce(tq.module_quizzes, '[]'::jsonb)
                      ) ORDER BY t.seq_order)
                 FROM catalog_topics t
                 LEFT JOIN topic_sessions ts USING (topic_id)
                 LEFT JOIN topic_quizzes tq USING (topic_id)
                WHERE t.course_id = c.course_id), '[]'::jsonb)
       ) AS tree
  FROM course c
"""


@router.get("/session/{session_id}")
def session(session_id: str):
    """One session in full, **including source text** — the on-demand half of the cascade."""
    with _conn() as conn:
        return _session_detail(conn, session_id)


def _session_detail(conn, session_id: str) -> dict[str, Any]:
    rows = _rows("""SELECT s.*, c.course_slug, t.topic_name
                      FROM catalog_sessions s
                      JOIN catalog_courses c USING (course_id)
                      JOIN catalog_topics t USING (topic_id)
                     WHERE s.session_id = %s""", (session_id,), conn)
    if not rows:
        raise ApiError(f"session not found: {session_id}", "not_found", 404)
    row = rows[0]
    row["sources"] = _rows("""SELECT source_id, unit_id, source_type, source_order, title, text, url,
                                     fetch_status, fetched_at
                                FROM catalog_session_sources
                               WHERE session_id = %s
                               ORDER BY source_type, source_order""", (session_id,), conn)
    row["units"] = _rows("""SELECT unit_id, unit_type, seq_order, question_count,
                                   coalesce(display_name, unit_name, resolved_name) AS name
                              FROM catalog_units WHERE session_id = %s ORDER BY seq_order""",
                          (session_id,), conn)
    return row


@router.get("/questions")
def questions(unit_id: str = "", session_id: str = "", topic_id: str = "",
              limit: int = DEFAULT_PAGE_SIZE, offset: int = 0):
    """A page of the existing question bank, filtered by exactly one scope.

    Requires a scope: the bank is 6,785 rows and an unfiltered listing is never what a caller wants.
    """
    scopes = {"unit_id": unit_id.strip(), "session_id": session_id.strip(),
              "topic_id": topic_id.strip()}
    given = {k: v for k, v in scopes.items() if v}
    if len(given) != 1:
        raise ApiError("provide exactly one of unit_id, session_id, topic_id",
                       "missing_scope", 400)
    column, value = next(iter(given.items()))
    page = max(1, min(int(limit or DEFAULT_PAGE_SIZE), MAX_PAGE_SIZE))

    total = _rows(f"SELECT count(*) AS n FROM catalog_bank_questions WHERE {column} = %s",  # noqa: S608
                  (value,))[0]["n"]
    rows = _rows(f"""SELECT question_id, unit_id, session_id, unit_type, object_type, source_path,
                            question_type, difficulty, short_text, stem, options, answer, explanation,
                            content_order
                       FROM catalog_bank_questions
                      WHERE {column} = %s
                      ORDER BY unit_id, content_order
                      LIMIT %s OFFSET %s""",                                                # noqa: S608
                 (value, page, max(0, int(offset or 0))))
    return {"total": total, "limit": page, "offset": max(0, int(offset or 0)),
            "scope": {column: value}, "questions": rows}
