---
name: add-quiz-workflow
description: >-
  Scaffold a brand-new generation workflow end-to-end, following the exact pattern the existing four
  use (classroom_quiz, mcq_practice, module_quiz, mock_interview). Use when the user says "add a new
  quiz type / workflow", "create a new generation flow", "add another mode like practice/module", or
  wants a new product flow through the agent. Emphasises REUSING the shared plan→generate→gate→rubric
  →variants→export backbone instead of duplicating it.
---

# Add a new quiz workflow

The app runs four workflows over ONE shared LangGraph backbone. Adding a fifth is a well-worn
pattern — the trick is to reuse the shared spine (outcome gate → generation gate → rubric
score/gate → variants → export) and only add your fork's plan + generate nodes. Study `practice.py`
(simplest: single pool, no variants) and `module.py` (merges sessions) as templates before starting.

Working dir: `agentic-mcq-generation-workflow/`. Pick a `snake_case` id, e.g. `flashcard_quiz`.

## The shared backbone (reuse, don't rebuild)
`assemble → [your plan node] → outcome_gate → apply_outcomes → [your generate node] →
[your gate] → collect_accepted → rubric_score → rubric_gate → finalize →
(variants_generate → variants_score → variants_gate → export_finalize | your_export)`.
The rubric + variants + gates are **label-neutral** via `present_labels()` (`backend/agent/rubric.py`)
— they already work for any set labels (`set_a/set_b`, `pool`, `module`). Don't fork them.

## Procedure (checklist)

### Backend
1. **Register the id.** Add it to `WORKFLOWS` in `backend/api/agent.py`; add any request fields to
   `RunBody` (`backend/api/schemas.py` — e.g. `sessions`, `module_name`, `topic_name` already exist)
   and the branch in the `run` endpoint that calls `start_run(..., user_email=user["email"])`.
2. **Prompts.** Add numbered prompt file(s) under `backend/agent/prompts/NN_*.md` (next free number;
   currently up to 23) — one for planning outcomes, one for generation. Copy the shape of
   `16_mcq_practice_plan.md` / `17_mcq_practice_generate.md`.
3. **Node module.** Create `backend/agent/<your_flow>.py` with a `plan_<flow>(state)` and a
   `generate_<flow>(state)` node, mirroring `practice.py` (`plan_practice` /
   `generate_practice_pool`). Reuse: `get_llm`/`get_critic_llm`/`load_prompt`/`fill` (`llm.py`),
   `parse_mcq_blocks`/`structural_ok` (`mcq_parser.py`), the concept-check⟲refine helpers in
   `nodes.py`, `pmap` (`concurrency.py`), `emit` (`events.py`), `check_stop` (`cancellation.py`),
   and set `pending_outcomes` so the shared `outcome_gate` handles review.
4. **Wire the graph** (`backend/agent/graph.py`): `g.add_node(...)` your nodes; add branches in the
   routers `_route_after_assemble`, `_route_after_apply_outcomes`, and (if you skip variants like
   practice) `_route_after_finalize`; add the edges into `collect_accepted` (or your own export).
5. **Export.** Reuse `export_set` / `write_portal_zip` (`backend/agent/export.py`) via a node like
   `practice_export`, or `export_interview` for a table-style flow. `_layout()` already routes the
   output folder by `workflow`.

### Frontend
6. **Start call.** Add a `start<Flow>()` in `frontend/src/lib/api.js` (mirror `startModuleQuiz` /
   `startMockInterview`) posting your `workflow` id.
7. **Pipeline display.** Teach `frontend/src/lib/pipelineState.js` about the new flow (an `is<Flow>`
   flag like `isPractice`/`isModule`/`isInterview`, and which lanes to show/skip). Add any labels in
   `frontend/src/lib/labels.js`.
8. **UI entry.** Add the pre-run hero/selector + rendering branch in `frontend/src/pages/Generate.jsx`
   (copy the practice/module/interview hero pattern).

## Verify
- `grep` every file/symbol you touched to confirm it exists and the new id appears in: `WORKFLOWS`,
  the three graph routers, `api.js`, `pipelineState.js`.
- `PYTHONPATH=. python scripts/dry_run_gates.py` still green (imports + graph compile).
- Start a real run of the new workflow via the UI (see the `run-dev-stack` skill) and watch it stream
  through the gates to export.

## Notes / gotchas
- **Reuse the rubric/variants spine** — it's already label-neutral. Adding a parallel copy is the
  main anti-pattern here.
- If your flow has no A/B split, follow `practice` (single `pool` label, `_route_after_finalize` →
  your export, skip variants). If it needs variants, route into `variants_generate` like `module`.
- Keep per-round loop behavior consistent — rubric/variants now iterate until all checkpoints pass
  (bounded by `settings.rubric_max_rounds` / `variant_max_rounds`); you get that for free by reusing
  the spine.
- Every run must record the owner: pass `user_email` through `start_run` (per-user visibility).
