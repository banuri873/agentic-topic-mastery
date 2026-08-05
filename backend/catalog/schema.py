"""Idempotent DDL for the relational course catalog (Layer A).

Same pattern as `backend/agent/storage.py::ensure_schema()` — one `_DDL` string of
`CREATE TABLE IF NOT EXISTS` / `ADD COLUMN IF NOT EXISTS`, executed on `settings.agent_dsn`, safe to
re-run. Created separately from the LangGraph store's `store`/`store_vectors` tables, which stay
untouched.

Two id facts drove the key design, both measured against the real export rather than assumed:

* **`question_id` is NOT unique** — 6,785 question rows carry 6,763 distinct ids, because one shared
  question (`30faecda…`) is reused across 23 units in two different courses. A `question_id` primary
  key would have silently dropped 22 rows. `(unit_id, question_id)` has **0 collisions** across all
  6,785, so that is the natural key; the primary key is a surrogate.
* **`learning_resource_id` is NOT unique either** — 18 ids appear twice *within the same unit*. They
  are not duplicates: one row is the reading material (`content` markdown, no video) and the other is
  the video session (`session_id`, `multimedia_url`, and the `session_transcript` URL). Keying on it
  would overwrite one with the other and lose either the reading material or the transcript, so
  `content_items` has no unique constraint on it at all.

`raw JSONB` on every table holds the verbatim export row. That is what makes SC1 ("nothing is lost")
achievable: a field nobody modelled yet — `solutions[].evaluation_prompt`, per-option `metadata`, the
`enable_attempt_review` flags — is still recoverable without a re-export.
"""
from __future__ import annotations

from backend.db import connect as db_connect
from backend.settings import settings

_DDL = """
CREATE TABLE IF NOT EXISTS catalog_courses (
    course_id         UUID PRIMARY KEY,
    course_slug       TEXT NOT NULL UNIQUE,
    course_title      TEXT NOT NULL,
    description       TEXT,
    duration_in_sec   BIGINT,
    hierarchy_source  TEXT,
    course_category   TEXT,
    course_version_id UUID,
    source_file       TEXT NOT NULL,
    raw               JSONB NOT NULL DEFAULT '{}',
    imported_at       TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS catalog_topics (
    topic_id    UUID PRIMARY KEY,
    course_id   UUID NOT NULL REFERENCES catalog_courses(course_id) ON DELETE CASCADE,
    topic_name  TEXT,
    topic_order INTEGER,          -- raw `order` from the JSON (has gaps/duplicates)
    seq_order   INTEGER NOT NULL, -- resolved production order, dense and stable
    raw         JSONB NOT NULL DEFAULT '{}'
);
CREATE INDEX IF NOT EXISTS catalog_topics_course_idx ON catalog_topics(course_id, seq_order);

-- A session is a derived "learning block": consecutive LEARNING_SET units plus the
-- QUIZ/PRACTICE/QUESTION_SET units that follow. Its id is the FIRST unit's unit_id, so the key is a
-- real portal id rather than a synthetic counter. ASSESSMENT units belong to the TOPIC, not a
-- session, and carry session_id IS NULL.
CREATE TABLE IF NOT EXISTS catalog_sessions (
    session_id            UUID PRIMARY KEY,
    course_id             UUID NOT NULL REFERENCES catalog_courses(course_id) ON DELETE CASCADE,
    topic_id              UUID NOT NULL REFERENCES catalog_topics(topic_id) ON DELETE CASCADE,
    session_slug          TEXT NOT NULL,
    display_title         TEXT NOT NULL,
    seq_order             INTEGER NOT NULL,
    unit_ids              UUID[] NOT NULL DEFAULT '{}',
    has_reading_material  BOOLEAN NOT NULL DEFAULT FALSE,
    has_transcript        BOOLEAN NOT NULL DEFAULT FALSE,
    has_slides            BOOLEAN NOT NULL DEFAULT FALSE,
    UNIQUE (course_id, session_slug)
);
CREATE INDEX IF NOT EXISTS catalog_sessions_topic_idx ON catalog_sessions(topic_id, seq_order);

CREATE TABLE IF NOT EXISTS catalog_units (
    unit_id          UUID PRIMARY KEY,
    course_id        UUID NOT NULL REFERENCES catalog_courses(course_id) ON DELETE CASCADE,
    topic_id         UUID NOT NULL REFERENCES catalog_topics(topic_id) ON DELETE CASCADE,
    session_id       UUID REFERENCES catalog_sessions(session_id) ON DELETE SET NULL,
    unit_name        TEXT,             -- NULL on all 60 QUIZ + 24 ASSESSMENT units
    resolved_name    TEXT,             -- verbatim xlsx cell; the only record of those 84 names
    display_name     TEXT,             -- unit_name, else resolved_name with known typos corrected
    unit_type        TEXT NOT NULL,    -- ALWAYS from the JSON; the xlsx type columns are wrong
    unit_order       INTEGER,
    seq_order        INTEGER NOT NULL,
    duration_in_sec  BIGINT,
    in_prod_sequence BOOLEAN NOT NULL DEFAULT TRUE,
    question_count   INTEGER NOT NULL DEFAULT 0,
    raw              JSONB NOT NULL DEFAULT '{}'
);
-- Added after the first schema apply; ADD COLUMN IF NOT EXISTS so an existing DB picks it up.
ALTER TABLE catalog_units ADD COLUMN IF NOT EXISTS display_name TEXT;
-- The xlsx row sequence, kept for audit only. It is NOT the ordering authority: on
-- building_llm_applications it disagrees with the JSON in 28 places, grouping a topic's LEARNING_SETs
-- together and its PRACTICE/QUESTION_SET units after them. Deriving sessions from that would have
-- merged two sessions into one giant block, so `seq_order` comes from the JSON `order` the portal
-- actually renders. Storing both makes the disagreement auditable instead of invisible.
ALTER TABLE catalog_units ADD COLUMN IF NOT EXISTS prod_seq_order INTEGER;

CREATE INDEX IF NOT EXISTS catalog_units_session_idx ON catalog_units(session_id);
CREATE INDEX IF NOT EXISTS catalog_units_topic_idx   ON catalog_units(topic_id, seq_order);
CREATE INDEX IF NOT EXISTS catalog_units_course_idx  ON catalog_units(course_id, unit_type);

-- Every `contents[]` row, verbatim, from BOTH nesting levels. `source_path` records which one, so
-- "did the Module Quiz questions land?" is a GROUP BY rather than a code review. Surrogate PK because
-- neither learning_resource_id nor question_id is unique (see module docstring).
CREATE TABLE IF NOT EXISTS catalog_content_items (
    content_item_id      BIGSERIAL PRIMARY KEY,
    unit_id              UUID NOT NULL REFERENCES catalog_units(unit_id) ON DELETE CASCADE,
    session_id           UUID REFERENCES catalog_sessions(session_id) ON DELETE SET NULL,
    object_type          TEXT NOT NULL,   -- LEARNING_RESOURCE | OBJECTIVE_QUESTIONS | CODING_QUESTIONS
    question_id          UUID,
    learning_resource_id UUID,
    content_order        INTEGER,
    source_path          TEXT NOT NULL,   -- 'contents' | 'exam_sections'
    exam_section_id      UUID,
    raw                  JSONB NOT NULL
);
CREATE INDEX IF NOT EXISTS catalog_content_unit_idx ON catalog_content_items(unit_id);
CREATE INDEX IF NOT EXISTS catalog_content_type_idx ON catalog_content_items(object_type, source_path);

-- The table Spec 3's agent will select sources from. One row per selectable artifact. The unique key
-- deliberately includes source_type + source_order, because a single learning_resource_id can yield
-- both a reading_material row and a video_text row (that is the 18-duplicate case).
CREATE TABLE IF NOT EXISTS catalog_session_sources (
    source_id            BIGSERIAL PRIMARY KEY,
    session_id           UUID NOT NULL REFERENCES catalog_sessions(session_id) ON DELETE CASCADE,
    unit_id              UUID NOT NULL REFERENCES catalog_units(unit_id) ON DELETE CASCADE,
    learning_resource_id UUID,
    source_type          TEXT NOT NULL,   -- reading_material | transcript | slides | video_text
    source_order         INTEGER NOT NULL DEFAULT 0,
    title                TEXT,
    text                 TEXT,            -- NULL for slides (no extractable text from /pubembed)
    url                  TEXT,
    token_count          INTEGER,
    fetch_status         TEXT,            -- ok | expired | error | not_fetched
    fetched_at           TIMESTAMPTZ,
    raw                  JSONB NOT NULL DEFAULT '{}',
    UNIQUE (session_id, unit_id, source_type, source_order)
);
CREATE INDEX IF NOT EXISTS catalog_sources_session_idx ON catalog_session_sources(session_id, source_type);

-- 151 exam configs: 127 on the unit (QUIZ/PRACTICE) + 24 inside exam_sections (ASSESSMENT).
-- stated_question_count is parsed out of the instructions_metadata HTML ("Number of Questions:15") and
-- is the number actually SERVED; pool_size is how many are stored. 85 of 151 differ.
CREATE TABLE IF NOT EXISTS catalog_exams (
    exam_id                UUID PRIMARY KEY,
    unit_id                UUID NOT NULL REFERENCES catalog_units(unit_id) ON DELETE CASCADE,
    session_id             UUID REFERENCES catalog_sessions(session_id) ON DELETE SET NULL,
    unit_type              TEXT NOT NULL,
    title                  TEXT,
    description            TEXT,
    exam_content_type      TEXT,
    questions_picking_type TEXT,          -- QUESTION_POOL (85) | FIXED_QUESTIONS (66)
    duration_sec           INTEGER,
    total_max_score        NUMERIC,
    min_score_to_pass      NUMERIC,
    stated_question_count  INTEGER,       -- served per attempt; the real generation target
    pool_size              INTEGER,       -- questions stored
    source_path            TEXT NOT NULL, -- 'unit' | 'exam_sections'
    raw                    JSONB NOT NULL
);
CREATE INDEX IF NOT EXISTS catalog_exams_unit_idx ON catalog_exams(unit_id);

-- All 6,785 questions, from both nesting levels. Stored, never embedded: no store.search(query=)
-- caller exists for them, so a vector would be unreachable (Decision 12 / SC9).
CREATE TABLE IF NOT EXISTS catalog_bank_questions (
    bank_question_id BIGSERIAL PRIMARY KEY,
    question_id      UUID NOT NULL,       -- NOT unique: one question is reused across 23 units
    course_id        UUID NOT NULL REFERENCES catalog_courses(course_id) ON DELETE CASCADE,
    topic_id         UUID NOT NULL REFERENCES catalog_topics(topic_id) ON DELETE CASCADE,
    unit_id          UUID NOT NULL REFERENCES catalog_units(unit_id) ON DELETE CASCADE,
    session_id       UUID REFERENCES catalog_sessions(session_id) ON DELETE SET NULL,
    exam_id          UUID,
    unit_type        TEXT NOT NULL,
    object_type      TEXT NOT NULL,       -- OBJECTIVE_QUESTIONS (6,715) | CODING_QUESTIONS (70)
    source_path      TEXT NOT NULL,       -- 'contents' (3,089) | 'exam_sections' (3,696)
    question_type    TEXT,
    content_type     TEXT,
    difficulty       TEXT,
    content_order    INTEGER,
    short_text       TEXT,
    stem             TEXT,                -- the question body; input for any future embedding backfill
    options          JSONB,
    answer           JSONB,
    explanation      TEXT,
    codes            JSONB,
    test_cases       JSONB,               -- 602 rows; reference data, no consumer (no coding workflow)
    solutions        JSONB,               -- 102 rows; same
    scoring          JSONB,
    metadata         JSONB,
    raw              JSONB NOT NULL,
    UNIQUE (unit_id, question_id)         -- verified: 0 collisions across all 6,785
);
CREATE INDEX IF NOT EXISTS catalog_bank_unit_idx     ON catalog_bank_questions(unit_id);
CREATE INDEX IF NOT EXISTS catalog_bank_session_idx  ON catalog_bank_questions(session_id);
CREATE INDEX IF NOT EXISTS catalog_bank_topic_idx    ON catalog_bank_questions(topic_id);
CREATE INDEX IF NOT EXISTS catalog_bank_question_idx ON catalog_bank_questions(question_id);

-- Coding-question assets rescued from presigned URLs that expire ~7 days after export. Text assets
-- (27 .py + 32 .json, 224 KB) are inlined; the 140 zips (46 MB) live on disk and are referenced by
-- `local_path` + `sha256`, because 46 MB of BYTEA serving no reader is the wrong trade.
-- Archival only: no coding workflow exists to consume these.
CREATE TABLE IF NOT EXISTS catalog_question_assets (
    asset_id     BIGSERIAL PRIMARY KEY,
    question_id  UUID NOT NULL,
    unit_id      UUID NOT NULL REFERENCES catalog_units(unit_id) ON DELETE CASCADE,
    asset_type   TEXT NOT NULL,   -- boilerplate_code | student_boilerplate_code | solution_answer
    source_url   TEXT NOT NULL,   -- presigned; expired by the time anyone reads this
    file_name    TEXT,
    local_path   TEXT,            -- set for every fetched asset, including inlined text
    text         TEXT,            -- inlined when textual and <= 256 KB, else NULL
    byte_size    BIGINT,
    sha256       TEXT,
    content_type TEXT,
    fetch_status TEXT NOT NULL DEFAULT 'not_fetched',
    fetched_at   TIMESTAMPTZ,
    UNIQUE (question_id, asset_type, source_url)
);
CREATE INDEX IF NOT EXISTS catalog_assets_unit_idx ON catalog_question_assets(unit_id);
CREATE INDEX IF NOT EXISTS catalog_assets_question_idx ON catalog_question_assets(question_id);

-- question_tags/unit_tags normalised into two kinds. `raw_value` is kept so a wrong filter is
-- reversible without re-importing 26MB of JSON.
CREATE TABLE IF NOT EXISTS catalog_unit_concept_tags (
    tag_row_id BIGSERIAL PRIMARY KEY,
    unit_id    UUID NOT NULL REFERENCES catalog_units(unit_id) ON DELETE CASCADE,
    session_id UUID REFERENCES catalog_sessions(session_id) ON DELETE SET NULL,
    kind       TEXT NOT NULL,   -- 'bloom' | 'concept'
    value      TEXT NOT NULL,
    raw_value  TEXT NOT NULL,
    tag_source TEXT NOT NULL,   -- 'question_tags' | 'unit_tags'
    UNIQUE (unit_id, kind, value, tag_source)
);
CREATE INDEX IF NOT EXISTS catalog_tags_unit_idx ON catalog_unit_concept_tags(unit_id, kind);

-- One row per import, so SC2/SC7/SC8 stay auditable after the fact: what was counted, what warned
-- (expired transcripts, xlsx-only ids ignored, slug remaps), and the embedding-call counter that
-- must read zero.
CREATE TABLE IF NOT EXISTS catalog_import_runs (
    import_run_id BIGSERIAL PRIMARY KEY,
    course_id     UUID,
    course_slug   TEXT,
    source_file   TEXT,
    started_at    TIMESTAMPTZ NOT NULL DEFAULT now(),
    finished_at   TIMESTAMPTZ,
    status        TEXT NOT NULL DEFAULT 'running',
    counts        JSONB NOT NULL DEFAULT '{}',
    warnings      JSONB NOT NULL DEFAULT '[]'
);
CREATE INDEX IF NOT EXISTS catalog_import_runs_idx ON catalog_import_runs(course_slug, started_at DESC);
"""

# Every table this module owns, in dependency order (parents first) — used by the importer's
# full-replace path and by reconcile.py's count checks.
CATALOG_TABLES: tuple[str, ...] = (
    "catalog_courses",
    "catalog_topics",
    "catalog_sessions",
    "catalog_units",
    "catalog_content_items",
    "catalog_session_sources",
    "catalog_exams",
    "catalog_bank_questions",
    "catalog_question_assets",
    "catalog_unit_concept_tags",
    "catalog_import_runs",
)


def ensure_catalog_schema() -> None:
    """Create the catalog tables and indexes if absent. Safe to re-run."""
    with db_connect() as conn:
        with conn.cursor() as cur:
            cur.execute(_DDL)
        conn.commit()


if __name__ == "__main__":   # python -m backend.catalog.schema
    ensure_catalog_schema()
    print("catalog schema OK")
