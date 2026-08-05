"""MCQ Practice phase (Feature 8) — an isolated workflow alongside the classroom quiz.

Unlike the classroom flow there is **no Set 1 / Set 2 split** and **no variants phase**: the whole
session becomes a single question **pool** (label `"pool"`, never `set_*`), the pool is authored
**directly across all content types** (since there are no variants to add them later), and the run
ends after the rubric gate.

Graph (practice branch):
    assemble → generate_practice_pool → practice_gate → collect_accepted
             → rubric_score → rubric_gate → finalize → practice_export → END

`generate_practice_pool` is the practice analogue of `split`+`process_set`; `practice_gate` of
`human_gate`; `practice_export` of `export_finalize`. The rubric engine + `collect_accepted` are
reused verbatim (made label-neutral in `rubric.present_labels`), so every quality + self-evolving
behaviour (concept-check ↔ refine, the 25-checkpoint critic, reject-reason learning, improve
distillation, checkpoint promotion, learned-feedback injection) is inherited unchanged.
"""
from __future__ import annotations

from typing import Any, Dict, List

from langgraph.types import interrupt

from backend.agent.cancellation import RunStopped, check_stop
from backend.agent.events import emit, flush_events
from backend.agent.feedback import rules_block
from backend.agent.llm import fill, get_critic_llm, get_llm, load_prompt
from backend.agent.mcq_parser import parse_mcq_blocks, parse_one_block, structural_ok
from backend.agent.nodes import _OneCheck, _PlanResult, _refine, _run_concept_check, count_directive, fit_count
from backend.agent.provenance import _sum_usage, make_usage_cb, record_prompt, record_result, traced
from backend.agent.variants import (
    _detect_suffix, _render_code_variant_types, _render_variant_types, validate_variant_type,
)
from backend.agent.export import export_set, write_portal_zip
from backend.agent.prereq_crag import get_prereq_context
from backend.domain.models import Question
from backend.domain.state import MAX_REFINE_ROUNDS, MIN_REFINE_ROUNDS
from backend.memory import app_store

LABEL = "pool"   # the single grounding label for a practice run (no "set" vocabulary)

# Per-type CODE rules + output formats for the practice generator (mirrors prompt 15, condensed).
_CODE_RULES = """- **Code output prediction MC** (`co`): show a CODE snippet (in {language}); ask its output. 3-4 options, one correct. QUESTION_TYPE CODE_ANALYSIS_MULTIPLE_CHOICE.
- **Code output True/False** (`cotf`): a statement about the snippet's output; OPTION_1: True, OPTION_2: False. QUESTION_TYPE CODE_ANALYSIS_MULTIPLE_CHOICE.
- **Code error identification** (`cerr`) / **identify-and-fix** (`cfix`): the snippet has ONE error caused by violating the outcome; ask the error / the minimal fix. One correct. QUESTION_TYPE CODE_ANALYSIS_MULTIPLE_CHOICE.
- **Code functionality** (`cfun`) / **code logic** (`clogic`): ask what the snippet / a conditional/loop accomplishes. One correct. QUESTION_TYPE CODE_ANALYSIS_MULTIPLE_CHOICE.
- **Code output free-text** (`ctxt`): NO options; QUESTION_TYPE CODE_ANALYSIS_TEXTUAL; emit `OUTPUT: <exact output>`.
- **Fill-in-the-blank coding** (`cfib`): NO options; QUESTION_TYPE FIB_CODING; CODE contains exactly one `<InlineBlank>answer</InlineBlank>` at the tested token; emit `OUTPUT_1: <result after filling>`.

CODE rules: the CODE field holds the complete snippet in {language}, NOT in backticks, and NEVER inside QUESTION_TEXT; the code must not reveal the answer; OUTPUT/OUTPUT_1 must be exactly what the code produces."""


def _round_to_5(n: int) -> int:
    """Nearest multiple of 5, minimum 5 (the practice quiz size is always a multiple of 5)."""
    if n <= 5:
        return 5
    return int(round(n / 5.0)) * 5


def _enforce_count(questions: List[Question], keep: int) -> List[Question]:
    """Keep the strongest `keep` questions (concept-check survivors first), preserving original order.
    No-op when `keep` is >= the count or non-positive."""
    n = len(questions)
    if keep <= 0 or keep >= n:
        return questions
    ordered = sorted(enumerate(questions),
                     key=lambda iq: (0 if iq[1].eligible_for_rubric else 1, iq[0]))
    chosen = {id(q) for _, q in ordered[:keep]}
    return [q for q in questions if id(q) in chosen]  # original order, weakest dropped


def _enforce_multiple_of_5(questions: List[Question]) -> List[Question]:
    """Trim the generated pool to a multiple of 5 (the LLM may over/under-produce vs. the requested
    count, and validation may drop some). Keep concept-check survivors first so trimming sheds the
    weakest questions; preserve original order otherwise. Fewer than 5 valid → keep what we have."""
    n = len(questions)
    if n < 5:
        return questions
    return _enforce_count(questions, (n // 5) * 5)


def _stamp_type(q: Question) -> Question:
    """Derive the content type from the QUESTION_KEY suffix (reuses the variants machinery). If the
    question doesn't actually satisfy that type's format, demote it to an untyped MCQ so it is never
    mislabelled — the question still counts toward the pool."""
    vt = _detect_suffix(q.question_key or "", "")
    if vt:
        q.variant_type = vt
        if not validate_variant_type(q)[0]:
            q.variant_type = ""
    return q


def _code_blocks(state: Dict[str, Any]) -> tuple[str, str]:
    """The two code-only prompt fragments — empty for a non-coding session (text types only)."""
    if not state.get("is_coding"):
        return "", ""
    lang = (state.get("primary_language") or "PYTHON").strip() or "PYTHON"
    types_block = (
        f"## CODE CONTENT TYPES (this is a coding session — also use these; author CODE in {lang})\n"
        + _render_code_variant_types()
    )
    return types_block, _CODE_RULES.format(language=lang)


def plan_practice(state: Dict[str, Any]) -> Dict[str, Any]:
    """Plan the whole-session pool outcomes before the outcome-review gate (Feature F.2). The agent
    picks a MULTIPLE-OF-5 count unless the reviewer set an exact target pool size (Feature F)."""
    run_id = state["run_id"]
    label = LABEL
    sections = state.get("sections", [])
    set_text = "".join(s.get("text", "") for s in sections)
    topics = [s["heading"] for s in sections if s.get("heading") and s["heading"] != "(intro)"]
    suggested_outcomes = state.get("course_outcomes", []) or []
    check_stop(run_id)
    req_target = int(state.get("target_outcome_count") or 0)
    plan_prompt = fill(
        load_prompt("16_mcq_practice_plan"),
        suggested_topics="\n".join(f"- {t}" for t in topics) or "(none)",
        suggested_outcomes="\n".join(f"- {o}" for o in suggested_outcomes) or "(none)",
        content=set_text,
        count_directive=count_directive(
            req_target,
            "- **The number of outcomes MUST be a multiple of 5** (5, 10, 15, 20, 25, …). Choose the "
            "multiple of 5 that best matches the real depth of the material — **do not pad with "
            "trivial/duplicate outcomes** and **do not under-cover** the genuinely quiz-worthy "
            "concepts. A short session may warrant 5; a rich one 15 or 20.",
        ),
    )
    try:
        plan = traced(run_id, "plan", "16_mcq_practice_plan", plan_prompt,
                      lambda p, cfg: get_critic_llm().with_structured_output(_PlanResult).invoke(p, config=cfg))
        outcomes = [o.strip() for o in plan.outcomes if o.strip()]
    except Exception as exc:
        outcomes = list(suggested_outcomes)
        emit(run_id, "plan", {"set": label, "warn": f"plan failed: {exc}"}, level="warn")
    if not outcomes:
        outcomes = topics or ["key_concepts"]
    # Force the count: the reviewer's exact target when set, else the nearest multiple of 5.
    target = req_target if req_target > 0 else _round_to_5(len(outcomes))
    outcomes = fit_count(outcomes, target)
    entry = {"set_label": label, "section_idx": list(range(len(sections))),
             "text": set_text, "topics": topics, "outcomes": outcomes}
    emit(run_id, "plan", {"set": label, "outcomes": outcomes, "count": len(outcomes)})
    return {"set_plan": {label: entry}, "pending_outcomes": {label: outcomes}}


def generate_practice_pool(state: Dict[str, Any]) -> Dict[str, Any]:
    """Generate a typed pool → (concept-check ↔ refine) over the WHOLE session. Outcomes were planned
    in `plan_practice` and confirmed at the outcome gate (Feature F.2)."""
    run_id = state["run_id"]
    label = LABEL
    sections = state.get("sections", [])
    entry = dict((state.get("set_plan", {}) or {}).get(label, {}))
    set_text = entry.get("text") or "".join(s.get("text", "") for s in sections)
    topics = entry.get("topics", []) or [
        s["heading"] for s in sections if s.get("heading") and s["heading"] != "(intro)"]
    outcomes = [o.strip() for o in (entry.get("outcomes") or []) if str(o).strip()] or (topics or ["key_concepts"])
    req_target = int(state.get("target_outcome_count") or 0)
    check_stop(run_id)   # bail before the (costly) generation if a stop was already requested

    # 2) GENERATE the typed pool — one question per outcome, spread across all content types.
    code_types_block, code_rules_block = _code_blocks(state)
    # Corrective-RAG: what students already learned in this session's prerequisites (additive, never fatal).
    try:
        _pctx = get_prereq_context(app_store(), state.get("course", ""), state.get("session", ""), outcomes)
        prerequisite_context = _pctx.block or "(none)"
    except Exception:
        prerequisite_context = "(none)"
    gen_prompt = fill(
        load_prompt("17_mcq_practice_generate"),
        reading_material=set_text,
        learning_outcomes="\n".join(f"{i+1}. {o}" for i, o in enumerate(outcomes)),
        prerequisite_context=prerequisite_context,
        question_count=str(len(outcomes)),
        text_types=_render_variant_types(),
        code_types_block=code_types_block,
        code_rules_block=code_rules_block,
        feedback_rules=rules_block(),
    )
    gen_seq = record_prompt(run_id, "generate", "17_mcq_practice_generate", gen_prompt)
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
                    _stamp_type(q)
                    questions.append(q)
                    emit(run_id, "question", {"set": label, "question": q.model_dump()})
    except RunStopped:
        raise
    except Exception as exc:  # fall back to a single shot if streaming fails
        emit(run_id, "generator", {"set": label, "warn": f"stream failed: {exc}"}, level="warn")
        questions = []
        for q in parse_mcq_blocks(get_llm().invoke(gen_prompt, config=gen_cfg).content, label):
            if structural_ok(q)[0]:
                _stamp_type(q)
                questions.append(q)
                emit(run_id, "question", {"set": label, "question": q.model_dump()})
    g_in, g_out = _sum_usage(gen_cb) if gen_cb is not None else (0, 0)
    record_result(run_id, gen_seq, f"parsed {len(questions)} questions", input_tokens=g_in, output_tokens=g_out)
    emit(run_id, "generator", {"set": label, "qcount": len(questions)})

    # 3) CONCEPT-CHECK ↔ REFINE loop (reused verbatim; ≥ MIN rounds, ≤ MAX rounds).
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
            for q in questions:    # refine re-parses blocks → re-derive the content type metadata
                _stamp_type(q)

    # 4) Eligibility flags (same contract as process_set).
    for q in questions:
        c = checks.get(q.qid)
        q.eligible_for_rubric = bool(c and c.met)
        q.needs_attention = not q.eligible_for_rubric

    # 5) Pool size. When the reviewer set an exact target we keep every produced question (the
    #    target is already a multiple of 5) so we never trim BELOW the requested count; we only shed
    #    any over-production beyond the target. Otherwise, guarantee a multiple of 5 by trimming the
    #    weakest (non-concept-met) extras.
    before = len(questions)
    if req_target > 0:
        if len(questions) > req_target:
            questions = _enforce_count(questions, req_target)
    else:
        questions = _enforce_multiple_of_5(questions)
    if len(questions) != before:
        emit(run_id, "pool_trim", {"set": label, "from": before, "to": len(questions)})

    entry = {"set_label": label, "section_idx": list(range(len(sections))),
             "text": set_text, "topics": topics, "outcomes": outcomes}
    emit(run_id, "pool_done", {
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


def practice_gate(state: Dict[str, Any]) -> Dict[str, Any]:
    """Generation gate for practice — one flat list (no Set 1/Set 2). Pauses via interrupt()."""
    run_id = state["run_id"]
    questions: List[Question] = state.get("questions", [])
    checks = state.get("outcome_checks", {})

    def _q(q: Question) -> Dict[str, Any]:
        d = q.model_dump()
        d["check"] = checks.get(q.qid, {})
        return d

    items = [_q(q) for q in questions]
    payload = {"gate": "generation", "workflow": "mcq_practice", "questions": items}
    # Carry the questions on the SSE event too so the UI renders the gate without a follow-up fetch.
    emit(run_id, "awaiting_human", payload)
    flush_events()   # persist the gate event before parking, so a server kill can't lose it
    decisions = interrupt(payload)
    decisions = decisions or []
    return {"human_decisions": {d["qid"]: d for d in decisions if d.get("qid")}, "status": "running"}


def practice_export(state: Dict[str, Any]) -> Dict[str, Any]:
    """Write the single practice pool (md + json + zip) and finish — no variants phase."""
    run_id, course, session = state["run_id"], state["course"], state["session"]
    questions: List[Question] = [
        q if isinstance(q, Question) else Question(**q) for q in state.get("rubric_approved", [])
    ]
    reading_text = (state.get("set_plan", {}).get(LABEL) or {}).get("text", "")
    promoted = list(state.get("promoted_checkpoints", []) or [])

    exported: List[Dict[str, Any]] = []
    type_counts: Dict[str, int] = {}
    if questions:
        res = export_set(course, session, LABEL, questions, reading_text, workflow="mcq_practice")
        zres = write_portal_zip(course, session, LABEL,
                                {"default_new": res["default_new"], "code_analysis": res["code_analysis"]},
                                workflow="mcq_practice")
        exported.append({"set": res["set"], "dir": res["dir"], "files": res["files"],
                         "zip": zres["zip"], "count": res["count"]})
        for q in questions:
            t = q.variant_type or q.question_type or "MULTIPLE_CHOICE"
            type_counts[t] = type_counts.get(t, 0) + 1

    summary = {"approved": len(questions), "total": len(questions), "types": type_counts}
    flush_events()   # flush so get_result/History read a complete event log
    emit(run_id, "export", {**summary, "exported": exported, "promoted": promoted})
    return {
        "practice_summary": summary, "exported": exported,
        "promoted_checkpoints": promoted, "status": "done",
    }
