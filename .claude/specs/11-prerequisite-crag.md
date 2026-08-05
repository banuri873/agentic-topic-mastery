# 11 — Prerequisite Context via Corrective RAG (as-built, Phase 2)

> Quiz generation (`mcq_practice`, `classroom_quiz`, `module_quiz`) is grounded not only in the current
> material but also in **what students already learned in the prerequisite sessions**, using a course-
> grounded, self-correcting RAG (CRAG). Context-only: questions still test the current material.

## 1. Why
Plain generation stuffs only the current session's material into the prompt, so questions can't
deliberately build on prior sessions (e.g. assume LangChain syntax a student already knows). Phase 2
adds a **prerequisite context block** to the generator, derived from a human-verified prerequisite map
and the prior sessions' own reading material.

## 2. Data (store namespaces)
- `("content", course, session)` chunks are now written **`embed=True`** (`importer.write_layer_b`)
  and the 523 pre-existing chunks were backfilled (`catalog/backfill_content_embeddings.py`). Embedding
  model = `text-embedding-3-small`, 1536-dim, pure cosine (no lexical/hybrid). Chunking = `chunk_markdown`
  (heading-aware, target 400 / max 550 tokens, 60-token overlap, code blocks intact).
- `("prerequisites", course, session)` — **new**, one item/session, `index=False` (fetched by id, not
  searched). Value: `{prerequisites: [{course_slug, session_slug, title, takeaways[], why}], updated_at}`.
  Source of truth = the human-verified `course-prerequisites.xlsx`, loaded by `catalog/ingest_prereqs.py`
  (71 sessions, 256 links). `memory.put_prerequisites` / `get_prerequisites`.

## 3. The CRAG flow (`backend/agent/prereq_crag.py:get_prereq_context`)
Given `(course, session, outcomes)`:
1. **Look up** the session's prerequisites (top `prereq_max_sessions`).
2. **Retrieve** — for each prerequisite, vector-search its `content.*` chunks with the current session's
   outcomes as the query (`prereq_top_k` each); drop hits below `prereq_similarity_floor` (~0.15).
3. **Grade** — one `get_critic_llm().with_structured_output` call returns a **relevant yes/no per
   passage** (same pattern as `concept_check`). The cosine floor only pre-filters; the grader decides.
4. **Correct** — per prerequisite: ≥1 relevant passage → inject those **reading-material passages**;
   0 relevant → fall back to that prerequisite's curated **Key Takeaways** (course-grounded, never web).
5. **Assemble** one labelled block, capped by `prereq_token_budget`. Empty when disabled / no prereqs /
   nothing survives → generation is unchanged (graceful degradation).

Settings (`settings.py`): `prereq_enabled`, `prereq_max_sessions=4`, `prereq_top_k=3`,
`prereq_similarity_floor=0.15`, `prereq_token_budget=1000`.

## 4. Integration points (all three generation workflows)
Each generator builds the block and passes `prerequisite_context=` into its `fill(...)`; each prompt
gained the same **PREREQUISITE CONTEXT** section (treat as already-known, build beyond it, and for code
reuse prior syntax/APIs without explaining them — apply/trace/debug rather than recall). Additive and
wrapped in try/except, so it never breaks generation; the filled prompt is recorded in provenance.

- **`mcq_practice`** — `practice.generate_practice_pool` → `get_prereq_context(course, session, outcomes)`
  → prompt `17_mcq_practice_generate.md`.
- **`classroom_quiz`** — `nodes.process_set` (runs per Set A / Set B, same session) →
  `get_prereq_context(...)` → prompt `03_generate_mcq.md`.
- **`module_quiz`** — `module.generate_module` → `get_prereq_context_multi(course, sessions, outcomes)`,
  which takes the **union of the member sessions' prerequisites minus the module's own sessions** →
  prompt `19_module_generate.md`.

`prereq_crag.py` exposes `get_prereq_context` (single session) + `get_prereq_context_multi` (module),
both delegating to a shared `_assemble_context` (retrieve → grade → correct → assemble).

## 5. Onboarding a new course (scalable)
`catalog/onboard_course.py` runs import → embed (on write) → `build_prereq_sheet` → `enrich_prereq_sheet`
→ `review_prereqs --apply/--reformat-only`, then STOPS at the xlsx for human verification; after approval
`catalog/ingest_prereqs.py` loads the map. The xlsx-verification gate is always preserved.

## 6. Verification (as-run)
- Content vectors exist: `store_vectors ⨝ store` shows `content`=523.
- Map loaded: `prerequisites`=71 (24/28/19), 0 dangling references, not embedded.
- CRAG on *Intro to RAG P2*: RAG P1 / LLM-Work P1&P2 → passages; **LangChain → takeaways fallback**
  (grader rejected its passages) — the correction firing.
- Impact A/B on *Building AI Agents Using LangChain* (coding): with context the generator produced an
  apply-style `FIB_CODING` question assuming prior `requests`/Tavily syntax; the baseline re-checked a
  prerequisite basic (`@tool` docstring).
- End-to-end `mcq_practice` run: the recorded generation prompt contains the PREREQUISITE CONTEXT block.

## 7. Files
- New: `agent/prereq_crag.py` (`get_prereq_context`, `get_prereq_context_multi`, `_assemble_context`),
  `catalog/ingest_prereqs.py`, `catalog/backfill_content_embeddings.py`, `catalog/onboard_course.py`.
- Changed: `memory.py` (put/get_prerequisites), `catalog/importer.py` (embed=True), `settings.py`,
  and the three generators + prompts —
  `agent/practice.py` + `17_mcq_practice_generate.md`,
  `agent/nodes.py` (`process_set`) + `03_generate_mcq.md`,
  `agent/module.py` (`generate_module`) + `19_module_generate.md`.
