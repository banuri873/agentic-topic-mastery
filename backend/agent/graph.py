"""Build + compile the full workflow graph, with a long-lived Postgres checkpointer.

Topology:
  START → assemble → split → (process_set ×2 via Send) → human_gate          (generation gate)
        → collect_accepted → rubric_score → rubric_gate                       (rubric gate)
        → finalize → variants_generate → variants_score → variants_gate       (variants gate)
        → export_finalize → END

Three human gates per run (generation, rubric, variants), each a separate interrupt/resume cycle on
the same thread_id = run_id. The checkpointer persists state across all three. The saver is opened
once and kept alive (its context-manager retained) so the pool isn't GC-closed — like
`memory.app_store()`.
"""
from __future__ import annotations

from langgraph.checkpoint.postgres import PostgresSaver
from langgraph.graph import END, START, StateGraph

from backend.agent.audit import (
    audit_gate, draft_fixes, finalize_audit, gather_artifacts, judge_items, refine_judgments,
    route_after_audit_gate, scan_claims, verify_sources,
)
from backend.agent.module import generate_module, plan_module
from backend.agent.mock_interview import export_md, extract_outcomes, harvest, interview_gate, verify
from backend.agent.nodes import (
    assemble, collect_accepted, human_gate, plan_sets, process_set, route_after_split,
    split, split_fanout, split_gate,
)
from backend.agent.outcome_review import (
    apply_outcomes, outcome_gate, replan_outcomes, route_after_outcome_gate,
)
from backend.agent.practice import generate_practice_pool, plan_practice, practice_export, practice_gate
from backend.agent.rubric import finalize, rubric_gate, rubric_score
from backend.agent.variants import export_finalize, variants_gate, variants_generate, variants_score
from backend.domain.state import QuizState
from backend.memory import make_neon_pool
from backend.settings import settings

_SAVER: PostgresSaver | None = None
_GRAPH = None


def _saver() -> PostgresSaver:
    """A pooled checkpointer. A single connection (from_conn_string) gets closed by Neon when idle,
    which 500s any later resume/history-reopen; a ConnectionPool reconnects transparently — same
    reasoning as the pooled `memory.app_store()`. PostgresSaver needs autocommit + dict_row +
    prepare_threshold=0 on its connections.

    The serde explicitly allow-lists our `Question` model so checkpointed question/variant lists
    round-trip as objects, not dicts. Newer langgraph-checkpoint blocks deserializing unregistered
    types under LANGGRAPH_STRICT_MSGPACK (and warns it will become the default); without this the
    QuizState Question-list fields come back as dicts and the reducers would drop them. The reducers
    are also hardened to accept dicts (state._as_question) as a second line of defence."""
    global _SAVER
    if _SAVER is None:
        from langgraph.checkpoint.serde.jsonplus import JsonPlusSerializer
        pool = make_neon_pool(settings.checkpoint_dsn)
        serde = JsonPlusSerializer(allowed_msgpack_modules=[("backend.domain.models", "Question")])
        _SAVER = PostgresSaver(pool, serde=serde)
        _SAVER.setup()  # idempotent: creates checkpoint tables
    return _SAVER


def _route_after_assemble(state) -> str:
    """Fork by product workflow: mcq_practice → single pool; module_quiz → merged body (no split,
    keeps variants); else classroom split (Feature 8/9). Each generation workflow now begins with a
    PLAN node so its outcomes can be reviewed at the shared outcome gate (Feature F.2)."""
    wf = state.get("workflow")
    if wf == "mcq_practice":
        return "plan_practice"
    if wf == "module_quiz":
        return "plan_module"
    if wf == "mock_interview":
        return "extract_outcomes"
    if wf == "content_audit":
        return "gather_artifacts"          # Feature 12 — audit branch (no split/plan/variants)
    return "split"


def _route_after_apply_outcomes(state):
    """After the outcome gate confirms: classroom fans out one process_set per set; practice/module
    continue to their single generation node. Returns Sends (classroom) or a node name."""
    wf = state.get("workflow")
    if wf == "mcq_practice":
        return "generate_practice_pool"
    if wf == "module_quiz":
        return "generate_module"
    return split_fanout(state)   # classroom → list[Send("process_set", …)]


def _route_after_finalize(state) -> str:
    """After the rubric gate: practice exports the pool (no variants); classroom builds variants."""
    return "practice_export" if state.get("workflow") == "mcq_practice" else "variants_generate"


def build_graph():
    """Compile once and cache. Returns a graph ready for .invoke(..., config={thread_id})."""
    global _GRAPH
    if _GRAPH is not None:
        return _GRAPH

    g = StateGraph(QuizState)
    g.add_node("assemble", assemble)
    g.add_node("split", split)
    g.add_node("split_gate", split_gate)                           # Feature C (optional split edit)
    g.add_node("plan_sets", plan_sets)                             # Feature F.2 (classroom plan)
    g.add_node("process_set", process_set)
    g.add_node("human_gate", human_gate)
    g.add_node("plan_practice", plan_practice)                     # Feature F.2 (practice plan)
    g.add_node("generate_practice_pool", generate_practice_pool)   # Feature 8 (practice branch)
    g.add_node("practice_gate", practice_gate)
    g.add_node("plan_module", plan_module)                         # Feature F.2 (module plan)
    g.add_node("generate_module", generate_module)                 # Feature 9 (module branch)
    # Shared outcome-review gate (Feature F.2) — review/edit/add/replan planned outcomes.
    g.add_node("outcome_gate", outcome_gate)
    g.add_node("replan_outcomes", replan_outcomes)
    g.add_node("apply_outcomes", apply_outcomes)
    g.add_node("collect_accepted", collect_accepted)
    g.add_node("rubric_score", rubric_score)
    g.add_node("rubric_gate", rubric_gate)
    g.add_node("finalize", finalize)
    g.add_node("variants_generate", variants_generate)
    g.add_node("variants_score", variants_score)
    g.add_node("variants_gate", variants_gate)
    g.add_node("export_finalize", export_finalize)
    g.add_node("practice_export", practice_export)                 # Feature 8 (practice branch)
    # Feature 11 (mock_interview branch) — harvest+verify REAL interview questions, never generated.
    g.add_node("extract_outcomes", extract_outcomes)
    g.add_node("harvest", harvest)
    g.add_node("verify", verify)
    g.add_node("interview_gate", interview_gate)   # Part 3 — exception-only human review queue
    g.add_node("export_md", export_md)
    # Feature 12 (content_audit branch) — gather → scan → verify(entity cache) → judge → gate ⟲ refine.
    g.add_node("gather_artifacts", gather_artifacts)
    g.add_node("scan_claims", scan_claims)
    g.add_node("verify_sources", verify_sources)
    g.add_node("judge_items", judge_items)
    g.add_node("draft_fixes", draft_fixes)
    g.add_node("audit_gate", audit_gate)
    g.add_node("refine_judgments", refine_judgments)
    g.add_node("finalize_audit", finalize_audit)

    g.add_edge(START, "assemble")
    # Fork on the product workflow: classroom splits into Set 1/Set 2; practice keeps one pool;
    # module_quiz merges sessions; mock_interview harvests. Each generation workflow starts with a
    # PLAN node feeding the shared outcome-review gate (Feature F.2).
    g.add_conditional_edges("assemble", _route_after_assemble,
                            ["split", "plan_practice", "plan_module", "extract_outcomes", "gather_artifacts"])

    # ── Classroom branch ── split → (optional editable split gate, Feature C) → plan both sets.
    g.add_conditional_edges("split", route_after_split, ["split_gate", "plan_sets"])
    g.add_edge("split_gate", "plan_sets")        # split gate resumes here, then plans
    g.add_edge("plan_sets", "outcome_gate")
    g.add_edge("process_set", "human_gate")      # barrier: runs once after both sets finish
    g.add_edge("human_gate", "collect_accepted")   # generation gate resumes here

    # ── Practice branch ── plan → outcome gate → generate the pool.
    g.add_edge("plan_practice", "outcome_gate")
    g.add_edge("generate_practice_pool", "practice_gate")
    g.add_edge("practice_gate", "collect_accepted")   # practice generation gate resumes here

    # ── Module branch ── plan (per-session consolidate) → outcome gate → generate the merged body.
    g.add_edge("plan_module", "outcome_gate")
    g.add_edge("generate_module", "human_gate")

    # ── Shared outcome-review gate (Feature F.2) ── review/edit, optionally re-plan (bounded), then
    # apply the confirmed outcomes and fan out to the workflow's generation node(s).
    g.add_conditional_edges("outcome_gate", route_after_outcome_gate,
                            ["replan_outcomes", "apply_outcomes"])
    g.add_edge("replan_outcomes", "outcome_gate")   # re-plan loops back to the gate
    g.add_conditional_edges("apply_outcomes", _route_after_apply_outcomes,
                            ["process_set", "generate_practice_pool", "generate_module"])

    # ── Shared rubric middle ──
    g.add_edge("collect_accepted", "rubric_score")
    g.add_edge("rubric_score", "rubric_gate")
    g.add_edge("rubric_gate", "finalize")          # rubric gate resumes here
    # Fork again: classroom continues to variants; practice exports the pool and ends.
    g.add_conditional_edges("finalize", _route_after_finalize, ["variants_generate", "practice_export"])

    # ── Classroom variants tail ──
    g.add_edge("variants_generate", "variants_score")
    g.add_edge("variants_score", "variants_gate")
    g.add_edge("variants_gate", "export_finalize")  # variants gate resumes here
    g.add_edge("export_finalize", END)

    # ── Practice tail ──
    g.add_edge("practice_export", END)

    # ── Mock-interview branch (Feature 11) ── harvest+verify real questions → export the md table.
    # Part 1 is gateless (auto-publish); the exception-only human gate is added in Part 3.
    g.add_edge("extract_outcomes", "harvest")
    g.add_edge("harvest", "verify")
    g.add_edge("verify", "interview_gate")     # auto-publish corroborated; queue under-evidenced for review
    g.add_edge("interview_gate", "export_md")  # gate resumes here (or passes straight through if nothing queued)
    g.add_edge("export_md", END)

    # ── Content-audit branch (Feature 12) ── gather → scan → verify → judge → gate ⟲ refine → finalize.
    g.add_edge("gather_artifacts", "scan_claims")
    g.add_edge("scan_claims", "verify_sources")
    g.add_edge("verify_sources", "judge_items")
    g.add_edge("judge_items", "draft_fixes")       # draft a correction per flagged item…
    g.add_edge("draft_fixes", "audit_gate")        # …then review + approve at the gate
    g.add_conditional_edges("audit_gate", route_after_audit_gate,
                            ["refine_judgments", "finalize_audit"])   # gate resumes here
    g.add_edge("refine_judgments", "draft_fixes")  # re-judge → re-draft → back to the gate
    g.add_edge("finalize_audit", END)

    _GRAPH = g.compile(checkpointer=_saver())
    return _GRAPH


def warm_agent() -> None:
    """Startup warm-up: enable tracing + create operational tables + compile the graph (and its
    Postgres checkpointer) once, so the first /api/agent/run isn't a cold init."""
    from backend.agent.observability import init_tracing
    from backend.agent.storage import ensure_schema, reconcile_stalled
    from backend.memory import app_store, ensure_rubric_checkpoints
    init_tracing()
    ensure_schema()
    ensure_rubric_checkpoints(app_store())  # backfill new (e.g. Feature 7 code 6.x) checkpoints
    reconcile_stalled()   # orphaned 'running' rows from a previous process → 'stalled' (Feature 5.2)
    build_graph()
