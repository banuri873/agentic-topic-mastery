"""Module Quiz phase (Feature 9) — a merged-session assessment alongside the classroom quiz.

Unlike the classroom flow there is **no Set 1 / Set 2 split**: the reviewer-selected sessions are
merged (in `nodes.assemble`) into one body under a single label `"module"`, an LLM **consolidates**
the unioned learning outcomes into a clean module-level set, and one base question is authored per
consolidated outcome with a **mix of easy/medium/hard** difficulty. The run then continues through
the SAME generation gate → rubric gate → **variants** phase → variants gate → export as a classroom
quiz (the variants/rubric/export code is label-neutral via `rubric.present_labels`).

Graph (module branch):
    assemble (merge) → generate_module → human_gate → collect_accepted
                     → rubric_score → rubric_gate → finalize → variants_generate → … → export_finalize

`generate_module` is the module analogue of `nodes.process_set` (plan + generate + concept-check ↔
refine), differing only in: single label, an outcome-consolidation plan (prompt 18), and the
difficulty-mix generation prompt (prompt 19). Code question types are added automatically downstream
by the variants phase when the merged content is a coding session (Feature 7).
"""
from __future__ import annotations

from typing import Any, Dict, List

from backend.agent.cancellation import RunStopped, check_stop
from backend.agent.concurrency import pmap
from backend.agent.events import emit
from backend.agent.feedback import rules_block
from backend.agent.llm import fill, get_critic_llm, get_llm, load_prompt
from backend.agent.mcq_parser import parse_mcq_blocks, parse_one_block, structural_ok
from backend.agent.nodes import _OneCheck, _PlanResult, _refine, _run_concept_check
from backend.agent.prereq_crag import get_prereq_context_multi
from backend.memory import app_store
from backend.agent.provenance import _sum_usage, make_usage_cb, record_prompt, record_result, traced
from backend.domain.models import Question
from backend.domain.state import MAX_REFINE_ROUNDS, MIN_REFINE_ROUNDS

LABEL = "module"   # the single grounding label for a module run (no "set" vocabulary)
MODULE_MIN_PER_SESSION = 6   # each selected session contributes at least this many base questions (no cap)


def plan_module(state: Dict[str, Any]) -> Dict[str, Any]:
    """Consolidate the assessment-worthy concepts across the merged sessions, before the outcome
    gate (Feature F.2). Plans per session (prompt 18, ≥ min_per_session each) so no session starves;
    `min_per_session` is the reviewer's target when set, else the default (Feature F)."""
    run_id = state["run_id"]
    label = LABEL
    sections = state.get("sections", [])
    set_text = "".join(s.get("text", "") for s in sections)
    topics = [s["heading"] for s in sections if s.get("heading") and s["heading"] != "(intro)"]
    suggested_outcomes = state.get("course_outcomes", []) or []
    sessions_meta: List[Dict[str, Any]] = state.get("module_sessions", []) or []
    min_per_session = int(state.get("target_outcome_count") or 0) or MODULE_MIN_PER_SESSION

    def _plan_session(sess: Dict[str, Any]) -> List[str]:
        s_title = sess.get("title", "session")
        s_outcomes = [o for o in (sess.get("outcomes", []) or []) if str(o).strip()]
        prompt = fill(
            load_prompt("18_module_plan"),
            session_title=s_title,
            min_count=str(min_per_session),
            session_outcomes="\n".join(f"- {o}" for o in s_outcomes) or "(none)",
            content=sess.get("text", ""),
        )
        try:
            plan = traced(run_id, "plan", "18_module_plan", prompt,
                          lambda p, cfg: get_critic_llm().with_structured_output(_PlanResult).invoke(p, config=cfg))
            picked = [o.strip() for o in plan.outcomes if o.strip()]
        except Exception as exc:
            emit(run_id, "plan", {"set": label, "warn": f"plan failed for '{s_title}': {exc}"}, level="warn")
            picked = list(s_outcomes)
        if len(picked) < min_per_session:
            emit(run_id, "plan", {"set": label,
                                  "warn": f"session '{s_title}' yielded {len(picked)} (<{min_per_session}) concepts"},
                 level="warn")
        return picked

    check_stop(run_id)   # bail before per-session planning if a stop was already requested
    per_session = pmap(_plan_session, sessions_meta) if sessions_meta else [list(suggested_outcomes)]
    outcomes, seen = [], set()
    for lst in per_session:                       # concat in session order; drop only EXACT repeats
        for o in lst:
            if o and o not in seen:
                seen.add(o)
                outcomes.append(o)
    if not outcomes:
        outcomes = topics or ["key_concepts"]
    entry = {"set_label": label, "section_idx": list(range(len(sections))),
             "text": set_text, "topics": topics, "outcomes": outcomes}
    emit(run_id, "plan", {"set": label, "outcomes": outcomes, "count": len(outcomes),
                          "sessions": len(sessions_meta)})
    return {"set_plan": {label: entry}, "pending_outcomes": {label: outcomes}}


def generate_module(state: Dict[str, Any]) -> Dict[str, Any]:
    """Generate one base MCQ per consolidated outcome (difficulty mix) → refine. Outcomes were planned
    in `plan_module` and confirmed at the outcome gate (Feature F.2)."""
    run_id = state["run_id"]
    label = LABEL
    sections = state.get("sections", [])
    entry = dict((state.get("set_plan", {}) or {}).get(label, {}))
    set_text = entry.get("text") or "".join(s.get("text", "") for s in sections)
    topics = entry.get("topics", []) or [
        s["heading"] for s in sections if s.get("heading") and s["heading"] != "(intro)"]
    outcomes = [o.strip() for o in (entry.get("outcomes") or []) if str(o).strip()] or (topics or ["key_concepts"])
    check_stop(run_id)   # bail before the (costly) generation if a stop was already requested

    # 2) GENERATE — one base MCQ per consolidated outcome, mixed easy/medium/hard (prompt 19).
    # Corrective-RAG: union of the module sessions' prerequisites (minus the module's own sessions).
    try:
        _pctx = get_prereq_context_multi(
            app_store(), state.get("course", ""), state.get("sessions", []), outcomes)
        prerequisite_context = _pctx.block or "(none)"
    except Exception:
        prerequisite_context = "(none)"
    gen_prompt = fill(
        load_prompt("19_module_generate"),
        reading_material=set_text,
        learning_outcomes="\n".join(f"{i+1}. {o}" for i, o in enumerate(outcomes)),
        prerequisite_context=prerequisite_context,
        question_count=str(len(outcomes)),
        feedback_rules=rules_block(),
    )
    gen_seq = record_prompt(run_id, "generate", "19_module_generate", gen_prompt)
    gen_cb = make_usage_cb()
    gen_cfg = {"callbacks": [gen_cb]} if gen_cb is not None else {}
    questions: List[Question] = []
    buffer = ""
    try:
        for chunk in get_llm().stream(gen_prompt, config=gen_cfg):
            check_stop(run_id)   # cooperative pause/cancel between streamed chunks
            buffer += chunk.content or ""
            while "-END-" in buffer:
                block, buffer = buffer.split("-END-", 1)
                q = parse_one_block(block, label)
                if q is not None and structural_ok(q)[0]:
                    questions.append(q)
                    emit(run_id, "question", {"set": label, "question": q.model_dump()})
    except RunStopped:
        raise
    except Exception as exc:  # fall back to a single shot if streaming fails
        emit(run_id, "generator", {"set": label, "warn": f"stream failed: {exc}"}, level="warn")
        raw = get_llm().invoke(gen_prompt, config=gen_cfg).content
        questions = [q for q in parse_mcq_blocks(raw, label) if structural_ok(q)[0]]
        for q in questions:
            emit(run_id, "question", {"set": label, "question": q.model_dump()})
    g_in, g_out = _sum_usage(gen_cb) if gen_cb is not None else (0, 0)
    record_result(run_id, gen_seq, f"parsed {len(questions)} questions", input_tokens=g_in, output_tokens=g_out)
    emit(run_id, "generator", {"set": label, "qcount": len(questions)})

    # 3) CONCEPT-CHECK ↔ REFINE loop (reused verbatim; >= MIN rounds, <= MAX rounds).
    checks: Dict[str, _OneCheck] = {}
    round_no = 0
    while round_no < MAX_REFINE_ROUNDS:
        check_stop(run_id)   # cooperative pause/cancel between concept-check ↔ refine rounds
        round_no += 1
        checks = _run_concept_check(run_id, label, set_text, outcomes, questions, round_no)
        not_met = [q for q in questions if not checks.get(q.qid, _OneCheck(qid=q.qid)).met]
        if not not_met and round_no >= MIN_REFINE_ROUNDS:
            break
        if round_no >= MAX_REFINE_ROUNDS:
            break
        if not_met:
            questions = _refine(run_id, label, set_text, questions, not_met, checks, round_no)

    # 4) Eligibility flags (same contract as process_set).
    for q in questions:
        c = checks.get(q.qid)
        q.eligible_for_rubric = bool(c and c.met)
        q.needs_attention = not q.eligible_for_rubric

    entry = {"set_label": label, "section_idx": list(range(len(sections))),
             "text": set_text, "topics": topics, "outcomes": outcomes}
    # Same event shape as process_set's `set_done` so the UI renders the single merged column live.
    emit(run_id, "set_done", {
        "set": label, "topics": topics, "outcomes": outcomes, "rounds": round_no, "text": set_text,
        "questions": [{**q.model_dump(), "check": checks[q.qid].model_dump()}
                      for q in questions if q.qid in checks],
    })
    return {
        "questions": questions,
        "outcome_checks": {q.qid: checks[q.qid].model_dump() for q in questions if q.qid in checks},
        "iteration": {label: round_no},
        "set_plan": {label: entry},
    }
