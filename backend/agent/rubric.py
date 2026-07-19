"""The rubric phase — runs after the generation gate, in the same LangGraph run.

Flow (all in one continuation):  collect_accepted → rubric_score → rubric_gate → finalize

* **rubric_score** scores each accepted question against the 25 per-question checkpoints, then
  auto-fixes the failures (evaluate ⟲ optimize) — iterating until every applicable checkpoint
  passes, bounded by `settings.rubric_max_rounds` + a no-improvement early stop. Scoring itself is
  the deterministic `domain.scoring.score_question` — the LLM only returns met/not-met + reasons.
* **rubric_gate** shows the reviewer plain-language briefing cards (built here, before the
  interrupt, so a resume never re-calls the LLM) and pauses for approve/edit/reject.
* **finalize** parks the survivors for the variants phase, and turns each rejection into a generic,
  category-tagged feedback rule — which, on recurrence, auto-refines the rubric checkpoint itself.

This module holds the rubric NODES + their LLM helpers; the generation nodes stay in `nodes.py`.
"""
from __future__ import annotations

from typing import Any, Dict, List

from langgraph.types import interrupt
from pydantic import BaseModel, Field

from backend.agent.cancellation import check_stop
from backend.agent.concurrency import pmap
from backend.agent.events import emit, flush_events
from backend.agent.improve import persist_improve_feedback
from backend.agent.llm import fill, get_critic_llm, get_llm, load_prompt
from backend.agent.mcq_parser import parse_mcq_blocks, render_code_fields, structural_ok
from backend.agent.provenance import traced
from backend.domain.models import Question
from backend.domain.rubric_seed import CHECKPOINTS
from backend.domain.scoring import score_question
from backend.memory import (
    app_store, load_rubric, promote_checkpoint_from_feedback,
    put_feedback_rule, relevant_feedback_rules, top_feedback_rules,
)
from backend.settings import settings

ANSWER_VALIDITY = "Correct Answer Validity"


def _unmet_count(scores: Dict[str, dict], keys) -> int:
    """Total not-met checkpoints across the given qids — the fine-grained loop-progress signal.

    Reads the per-checkpoint `met: {checkpoint_id: bool}` already in each score dict, so a round
    that fixes 2 of 5 unmet checkpoints inside a still-failing question counts as progress (a
    coarser failing-*question* count would misread that as "stuck"). Reused by the variants loop,
    where a broken variant-type folds into `met["type"]` and is thus counted automatically.
    """
    total = 0
    for qid in keys:
        met = scores.get(qid, {}).get("met", {}) or {}
        total += sum(1 for ok in met.values() if not ok)
    return total


def present_labels(state: Dict[str, Any]) -> List[str]:
    """The grounding labels actually present in this run (Feature 8 — label-neutral rubric).

    Classroom yields ("set_a","set_b"); MCQ Practice yields ("pool",). Falls back to the classroom
    pair when no plan text is recorded yet, preserving the original behaviour exactly.
    """
    sp = state.get("set_plan", {}) or {}
    labels = [l for l in sp if (sp.get(l) or {}).get("text", "").strip()]
    return labels or ["set_a", "set_b"]

# Stable id → name/category maps (seed; ids/names/categories never change, only met_when is refined).
_CP_NAME = {c.id: c.name for c in CHECKPOINTS}
_CP_CATEGORY = {c.id: c.category for c in CHECKPOINTS}
_PER_Q_IDS = [c.id for c in CHECKPOINTS if c.scope == "per_question"]


# ── Structured-output schemas ────────────────────────────────────────────────────

class _Problem(BaseModel):
    checkpoint: str = ""        # checkpoint id, e.g. "2.5"
    reason: str = ""


class _OneCriticScore(BaseModel):
    qid: str
    problems: List[_Problem] = Field(default_factory=list)   # only the NOT-met checkpoints


class _CriticBatch(BaseModel):
    scores: List[_OneCriticScore] = Field(default_factory=list)


class _OneBriefing(BaseModel):
    qid: str
    summary: str = ""
    suggested_fix: str = ""


class _BriefingBatch(BaseModel):
    cards: List[_OneBriefing] = Field(default_factory=list)


class _DistillRule(BaseModel):
    rule: str = ""
    checkpoint_ref: str = ""
    promote: bool = False


# ── Renderers ─────────────────────────────────────────────────────────────────────

def _render_checkpoints(checkpoints: List[Dict[str, Any]]) -> str:
    lines = []
    for c in checkpoints:
        lines.append(
            f"[{c['id']}] {c['name']} ({c['category']})\n"
            f"  criterion: {c['criterion']}\n"
            f"  met when: {c['met_when']}\n"
            f"  good: {c['good_example']}\n"
            f"  bad: {c['bad_example']}"
        )
    return "\n".join(lines)


def _render_questions(questions: List[Question]) -> str:
    out = []
    for q in questions:
        opts = "\n".join(f"  {k}: {v}" for k, v in sorted(q.options.items()))
        out.append(
            # Feature 7: include the CODE/INPUT/OUTPUT fields so the critic can SEE a code question's
            # snippet — otherwise checkpoints 1.10/6.1 falsely fire "code missing" on questions that
            # carry their code in the CODE field (mirrors the optimizer's render at _run_optimize).
            f"qid: {q.qid}\nQUESTION: {q.question_text}\n{render_code_fields(q)}{opts}\n"
            f"CORRECT: {q.correct_option}\nEXPLANATION: {q.explanation}\n"
            f"LEARNING_OUTCOME: {q.learning_outcome}"
        )
    return "\n---\n".join(out)


def _fb_block(category: str | None = None, query: str = "") -> str:
    """Render feedback rules for a prompt slot. `query` (a problem/dimension description) enables
    semantic selection in semantic/hybrid mode; blank query → frequency ranking (the critic, which
    runs before any failure exists, passes no query)."""
    rules = relevant_feedback_rules(app_store(), query, k=8, category=category)
    return "\n".join(f"- {r}" for r in rules) if rules else "(none yet)"


# ── LLM helpers ───────────────────────────────────────────────────────────────────

# The checkpoint a question is flagged on when the critic could NOT evaluate it. Any unmet checkpoint
# now fails the strict gate → band=red → it routes to the human reviewer instead of silently passing
# (see _run_critic_batch). 3.1 (answer validity) is used so the failure reads clearly as "key unverified".
_UNEVALUATED_CP = "3.1"


def _option_length_giveaway(q: Question) -> tuple[bool, str]:
    """Deterministic backstop for checkpoint 2.1 / 3.2 (correct answer must not be a length giveaway).

    The LLM critic reliably catches egregious length giveaways but can miss a moderate one (observed:
    a 23-word correct option vs an 11-word longest distractor banded green). This mechanical check
    flags only a CLEAR outlier — the single correct option is ≥1.8× the longest distractor AND ≥7
    words longer — so a naturally-fuller answer isn't flagged. Skips True/False, multi-select, and
    option-less types (length parity isn't the bar there)."""
    # Skip option shapes where length is intrinsic to the FORMAT, not a giveaway: statement-combination
    # ("Only Statement I" / "Both Statement I and Statement II…"), and all/none-of-the-above. (True/False
    # and multi-select are already excluded by the option-count / single-correct guards below.) Without
    # this, a legitimate statement-based question with a longer correct combination would be falsely
    # flagged a "length giveaway" and pushed to the gate as red.
    if q.variant_type in ("sb_two", "all", "none") or "statement i" in (q.question_text or "").lower():
        return False, ""
    opts = q.options or {}
    correct = [c.strip() for c in (q.correct_option or "").split(",") if c.strip()]
    if len(opts) < 3 or len(correct) != 1 or correct[0] not in opts:
        return False, ""
    wc = {k: len((v or "").split()) for k, v in opts.items()}
    cw = wc[correct[0]]
    distractors = [w for k, w in wc.items() if k != correct[0]]
    mx = max(distractors) if distractors else 0
    if mx and cw >= 1.8 * mx and (cw - mx) >= 7:
        return True, (f"The correct option is {cw} words while the longest distractor is {mx} — the "
                      "correct answer is noticeably longer/more detailed, which gives it away.")
    return False, ""


def _score_from_problems(q: Question, problems, run_id) -> dict:
    """Build a question's score dict from the critic's flagged problems (flag-based: anything not
    flagged counts as met). Unknown checkpoint ids are surfaced as a warning, not silently dropped."""
    met = {cid: True for cid in _PER_Q_IDS}
    reasons: Dict[str, str] = {}
    for p in problems:
        if p.checkpoint in met:
            met[p.checkpoint] = False
            reasons[p.checkpoint] = p.reason
        elif p.checkpoint:
            # Fix C: a flag for a non-existent checkpoint means the critic misfired — make it visible.
            emit(run_id, "critic", {"qid": q.qid, "warn": f"unknown checkpoint id '{p.checkpoint}' ignored"},
                 level="warn")
    # Deterministic backstop: a clear correct-option length giveaway the critic may have missed.
    if met.get("2.1", False):
        gv, why = _option_length_giveaway(q)
        if gv:
            met["2.1"] = False
            reasons["2.1"] = why
    # Feature 7: score against the checkpoints applicable to THIS question's type (code questions add
    # the 6.x; text questions stay at 25 and are unaffected).
    sc = score_question(met, "per_question", q.question_type)
    return {
        "qid": q.qid, "scope": "per_question", "met": met, "reasons": reasons,
        "category_points": sc["category_points"], "category_max": sc["category_max"],
        "category_min": sc["category_min"], "points": sc["points"], "max_points": sc["max_points"],
        "band": sc["band"], "passed": sc["pass"],
    }


def _unevaluated_score(q: Question, run_id) -> dict:
    """Fail-SAFE verdict for a question the critic couldn't score: flag answer-validity → red, so it
    goes to the human gate. The opposite (the old default) silently passed the whole batch green."""
    emit(run_id, "critic", {"qid": q.qid, "warn": "critic could not evaluate — flagged for human review"},
         level="warn")
    problems = [_Problem(checkpoint=_UNEVALUATED_CP, reason="Critic could not evaluate this question — flagged for human review.")]
    return _score_from_problems(q, problems, run_id)


def _run_critic_batch(run_id, set_content, ck_block, batch: List[Question], fb: str) -> Dict[str, dict]:
    """Score a batch against the per-question checkpoints. Returns {qid: score-dict}.

    Resilient: the structured-output call is retried once (it can transiently fail to parse). If a
    question is STILL unscored after that, it is failed-safe to red and flagged for human review —
    never silently passed. (Previously a failed batch defaulted every question to all-met = green.)
    """
    prompt = fill(
        load_prompt("07_rubric_critic"),
        set_content=set_content,
        checkpoints=ck_block,
        feedback_rules=fb,
        questions=_render_questions(batch),
    )

    raw: Dict[str, Any] = {}
    last_exc: Exception | None = None
    for attempt in range(2):  # one retry — parse failures are often transient
        try:
            result = traced(run_id, "rubric_critic", "07_rubric_critic", prompt,
                            lambda p, cfg: get_critic_llm().with_structured_output(_CriticBatch).invoke(p, config=cfg))
            raw = {s.qid: s for s in result.scores}
            break
        except Exception as exc:
            last_exc = exc
            emit(run_id, "critic", {"warn": f"critic attempt {attempt + 1} failed: {exc}"}, level="warn")
    if not raw and last_exc is not None:
        emit(run_id, "critic", {"warn": "critic failed after retry — failing affected questions safe (red)"}, level="warn")

    scores: Dict[str, dict] = {}
    for q in batch:
        s = raw.get(q.qid)
        if s is None:
            # The critic returned nothing for this question (call failed, or it omitted the qid) →
            # fail safe to red + human review rather than assume it passed.
            scores[q.qid] = _unevaluated_score(q, run_id)
        else:
            scores[q.qid] = _score_from_problems(q, s.problems, run_id)
    return scores


def _run_optimize(run_id, label, set_content, failing: List[Question], scores: Dict[str, dict]) -> List[Question]:
    """Rewrite the failing questions, fixing exactly their not-met checkpoints. Returns parsed blocks."""
    payload = []
    failed_reasons: List[str] = []
    for q in failing:
        sc = scores.get(q.qid, {})
        failed = "\n".join(
            f"  - {cid} ({_CP_NAME.get(cid, '')}): {sc.get('reasons', {}).get(cid, '')}"
            for cid, ok in sc.get("met", {}).items() if not ok
        )
        failed_reasons.extend(
            f"{_CP_NAME.get(cid, cid)}: {sc.get('reasons', {}).get(cid, '')}"
            for cid, ok in sc.get("met", {}).items() if not ok
        )
        opts = "\n".join(f"  {k}: {v}" for k, v in sorted(q.options.items()))
        payload.append(
            f"QUESTION_KEY: {q.question_key}\nQUESTION_TEXT: {q.question_text}\n{render_code_fields(q)}{opts}\n"
            f"CORRECT_OPTION: {q.correct_option}\nEXPLANATION: {q.explanation}\n"
            f"FAILED CHECKPOINTS:\n{failed}"
        )
    # The failures ARE the problem to match feedback against (semantic/hybrid mode).
    prompt = fill(
        load_prompt("08_rubric_optimize"),
        set_content=set_content,
        feedback_rules=_fb_block(query="\n".join(failed_reasons)),
        failing_questions="\n---\n".join(payload),
    )
    try:
        raw = traced(run_id, "rubric_optimize", "08_rubric_optimize", prompt,
                     lambda p, cfg: get_llm().invoke(p, config=cfg)).content
    except Exception as exc:
        emit(run_id, "optimizer", {"set": label, "warn": f"optimize failed: {exc}"}, level="warn")
        return []
    return parse_mcq_blocks(raw, label)


def _run_briefings(run_id, source_excerpt, nongreen: List[Question], scores: Dict[str, dict]) -> Dict[str, dict]:
    """Plain-language reviewer cards for the non-green questions (one batched LLM call)."""
    if not nongreen:
        return {}
    flagged = []
    for q in nongreen:
        sc = scores.get(q.qid, {})
        problems = "\n".join(
            f"  - {_CP_NAME.get(cid, cid)}: {sc.get('reasons', {}).get(cid, '')}"
            for cid, ok in sc.get("met", {}).items() if not ok
        )
        flagged.append(f"qid: {q.qid}\nQUESTION: {q.question_text}\nPROBLEMS:\n{problems}")
    prompt = fill(
        load_prompt("09_gate_briefing"),
        source_excerpt=source_excerpt[:3000],
        flagged="\n---\n".join(flagged),
    )
    try:
        result = traced(run_id, "rubric_briefing", "09_gate_briefing", prompt,
                        lambda p, cfg: get_critic_llm().with_structured_output(_BriefingBatch).invoke(p, config=cfg))
        return {c.qid: {"summary": c.summary, "suggested_fix": c.suggested_fix} for c in result.cards}
    except Exception as exc:
        emit(run_id, "rubric_done", {"warn": f"briefing failed: {exc}"}, level="warn")
        return {}


def _distill_rejection(run_id, category, rejection_text, existing_rules) -> _DistillRule | None:
    prompt = fill(
        load_prompt("10_rubric_feedback_distill"),
        category=category,
        rejection=rejection_text,
        existing_rules="\n".join(f"- {r}" for r in existing_rules) if existing_rules else "(none)",
    )
    try:
        return traced(run_id, "rubric_distill", "10_rubric_feedback_distill", prompt,
                      lambda p, cfg: get_critic_llm().with_structured_output(_DistillRule).invoke(p, config=cfg))
    except Exception as exc:
        emit(run_id, "finalize", {"warn": f"distill failed: {exc}"}, level="warn")
        return None


# ── Category helpers (which rubric category a rejection belongs to) ───────────────

def _primary_failed_category(score: dict) -> str:
    """The category a rejection should teach. If answer-validity actually failed, teach that (key
    safety is paramount); else the tightest-failing category; else (a passing question rejected on
    judgment) the category with the smallest margin.

    NB: under the strict binary rubric `band == "red"` means *any* checkpoint missed — not
    specifically an answer-validity miss — so we must inspect the per-category points, not the band.
    """
    cmin, cpts = score.get("category_min", {}), score.get("category_points", {})
    failed = [cat for cat in cmin if cpts.get(cat, 0) < cmin[cat]]
    if ANSWER_VALIDITY in failed:
        return ANSWER_VALIDITY
    if failed:
        return min(failed, key=lambda c: cpts.get(c, 0) - cmin[c])
    if cmin:
        return min(cmin, key=lambda c: cpts.get(c, 0) - cmin[c])
    return "Question Text Quality"


def _first_not_met_in_category(score: dict, category: str) -> str:
    for cid, ok in score.get("met", {}).items():
        if not ok and _CP_CATEGORY.get(cid) == category:
            return cid
    # Fall back to any checkpoint in the category (for promotion target).
    for cid, cat in _CP_CATEGORY.items():
        if cat == category:
            return cid
    return ""


# ── Nodes ──────────────────────────────────────────────────────────────────────────

def rubric_score(state: Dict[str, Any]) -> Dict[str, Any]:
    """Evaluate ⟲ optimize the accepted questions against the 25 per-question checkpoints."""
    run_id = state["run_id"]
    questions: List[Question] = [
        q if isinstance(q, Question) else Question(**q) for q in state.get("rubric_questions", [])
    ]
    set_plan = state.get("set_plan", {})
    if not questions:
        emit(run_id, "rubric_done", {"scored": 0, "green": 0, "red": 0, "flagged": 0})
        return {"critic_scores": {}, "briefings": {}, "rubric_iteration": 0, "flagged_for_human": []}

    rubric = load_rubric(app_store())
    per_q = [c for c in rubric["checkpoints"] if c.get("scope") == "per_question"]
    ck_block = _render_checkpoints(per_q)
    fb = _fb_block()

    labels = present_labels(state)   # ("set_a","set_b") classroom | ("pool",) practice — Feature 8

    def set_text(label: str) -> str:
        return (set_plan.get(label) or {}).get("text", "")

    bs = settings.critic_batch_size

    def _score_questions(qs: List[Question], round_no: int) -> Dict[str, dict]:
        """Score `qs` against the per-question checkpoints, all batches concurrently (one wave)."""
        batches = []
        for label in labels:
            lqs = [q for q in qs if q.set_label == label]
            content = set_text(label)
            for i in range(0, len(lqs), bs):
                batches.append((content, lqs[i:i + bs]))
        results = pmap(lambda b: _run_critic_batch(run_id, b[0], ck_block, b[1], fb), batches)
        out: Dict[str, dict] = {}
        for r in results:
            if r:
                out.update(r)
        for qid, sc in out.items():
            emit(run_id, "critic", {
                "qid": qid, "band": sc["band"], "pass": sc["passed"],
                "points": sc["points"], "max_points": sc["max_points"], "round": round_no,
            })
        return out

    by_qid: Dict[str, Question] = {q.qid: q for q in questions}
    check_stop(run_id)   # cooperative pause/cancel before the (costly) critic scoring
    scores: Dict[str, dict] = _score_questions(list(by_qid.values()), 1)
    round_no = 1
    ceiling = settings.rubric_max_rounds
    prev_unmet = _unmet_count(scores, by_qid.keys())
    stop_reason = "converged"
    # Iterate evaluate ⟲ optimize until every checkpoint passes. Bounded by the ceiling and a
    # no-improvement early stop, so an un-fixable set stops fast (same cost as before) and the
    # remainder flows to the human gate — nothing is ever dropped here.
    while True:
        check_stop(run_id)   # ...and between evaluate ⟲ optimize rounds
        failing = [by_qid[qid] for qid, sc in scores.items() if not sc["passed"] and qid in by_qid]
        if not failing:
            stop_reason = "converged"
            break
        if round_no >= ceiling:
            stop_reason = "ceiling"
            break
        round_no += 1
        # Optimize the failures (grouped per label so they share the right grounding text), in parallel.
        groups = [(label, [q for q in failing if q.set_label == label]) for label in labels]
        groups = [(lbl, g) for lbl, g in groups if g]
        optimized: List[Question] = []
        for fixed in pmap(lambda grp: _run_optimize(run_id, grp[0], set_text(grp[0]), grp[1], scores), groups):
            for rq in (fixed or []):
                optimized.append(rq)
        # Apply the rewritten questions in place (by question_key).
        by_key = {q.question_key: q for q in failing if q.question_key}
        changed: List[Question] = []
        for rq in optimized:
            base = by_key.get(rq.question_key)
            if base is not None and structural_ok(rq)[0]:
                rq.qid, rq.set_label = base.qid, base.set_label
                rq.covers_concept = base.covers_concept or rq.covers_concept
                by_qid[rq.qid] = rq
                changed.append(rq)
        emit(run_id, "optimizer", {"round": round_no, "fixed": [q.qid for q in changed]})
        # Re-score ONLY the rewritten questions; merge with the round-1 passing scores (cost cut).
        if changed:
            scores.update(_score_questions(changed, round_no))
        # No-improvement early stop: if this round didn't reduce the total unmet checkpoints, more
        # rounds won't help (optimizer plateaued / oscillated) — stop and let the gate handle it.
        cur_unmet = _unmet_count(scores, by_qid.keys())
        made_progress = cur_unmet < prev_unmet
        prev_unmet = cur_unmet
        if not made_progress:
            stop_reason = "no_improvement"
            break

    emit(run_id, "rubric_loop", {"rounds": round_no, "stop_reason": stop_reason,
                                 "remaining_unmet": prev_unmet, "ceiling": ceiling})
    questions = list(by_qid.values())
    flagged = [qid for qid, sc in scores.items() if not sc["passed"]]
    nongreen = [q for q in questions if scores.get(q.qid, {}).get("band") != "green"]
    excerpt = "\n".join(set_text(l) for l in labels)
    briefings = _run_briefings(run_id, excerpt, nongreen, scores)

    bands = {"green": 0, "red": 0}
    for sc in scores.values():
        bands[sc["band"]] = bands.get(sc["band"], 0) + 1
    emit(run_id, "rubric_done", {"scored": len(scores), **bands, "flagged": len(flagged), "rounds": round_no})

    return {
        "rubric_questions": questions, "critic_scores": scores, "briefings": briefings,
        "rubric_iteration": round_no, "flagged_for_human": flagged,
    }


def rubric_gate(state: Dict[str, Any]) -> Dict[str, Any]:
    """Show the scored questions for approve/edit/reject. Pauses via interrupt() until resumed.

    All briefing text is already in state (computed in rubric_score), so a resume re-runs this node
    cheaply with no further LLM calls.
    """
    run_id = state["run_id"]
    questions: List[Question] = [
        q if isinstance(q, Question) else Question(**q) for q in state.get("rubric_questions", [])
    ]
    scores = state.get("critic_scores", {})
    briefings = state.get("briefings", {})

    cards = []
    for q in questions:
        sc = scores.get(q.qid, {})
        failed = [
            {"id": cid, "name": _CP_NAME.get(cid, cid), "category": _CP_CATEGORY.get(cid, ""),
             "reason": sc.get("reasons", {}).get(cid, "")}
            for cid, ok in sc.get("met", {}).items() if not ok
        ]
        cards.append({
            "qid": q.qid, "set_label": q.set_label, "question": q.model_dump(),
            "band": sc.get("band", "red"), "pass": sc.get("passed", False),
            "points": sc.get("points", 0), "max_points": sc.get("max_points", 25),
            "category_points": sc.get("category_points", {}), "category_min": sc.get("category_min", {}),
            "failed_checkpoints": failed, "briefing": briefings.get(q.qid, {}),
        })
    cards.sort(key=lambda c: (1 if c["pass"] else 0, c["band"] == "green"))  # flagged first

    flagged = sum(1 for c in cards if not c["pass"])
    payload = {"gate": "rubric", "cards": cards, "flagged": flagged}
    # Auto-continue when every question passed (nothing flagged): don't ask the reviewer to
    # rubber-stamp an all-green set — approve all and proceed. The gate only pauses when there's a
    # flagged question that genuinely needs a human decision. (Learning is unaffected: an all-pass set
    # has nothing to reject; generation + variants gates still run.)
    if flagged == 0:
        emit(run_id, "rubric_done", {"scored": len(cards), "flagged": 0, "auto_approved": len(cards)})
        return {"rubric_decisions": {}, "status": "running"}
    # Carry the full cards on the SSE event too, so the UI renders the gate without a follow-up
    # fetch (avoids racing the checkpoint commit, same as generation's set_done payload).
    emit(run_id, "awaiting_human", {"gate": "rubric", "cards": cards, "flagged": flagged})
    flush_events()   # persist the gate event before parking, so a server kill can't lose it
    decisions = interrupt(payload)
    decisions = decisions or []
    return {"rubric_decisions": {d["qid"]: d for d in decisions if d.get("qid")}, "status": "running"}


def finalize(state: Dict[str, Any]) -> Dict[str, Any]:
    """Apply approve/edit/reject → carry survivors (in state) to the variants phase → learn from rejections."""
    run_id = state["run_id"]
    questions: List[Question] = [
        q if isinstance(q, Question) else Question(**q) for q in state.get("rubric_questions", [])
    ]
    scores = state.get("critic_scores", {})
    decisions: Dict[str, Any] = state.get("rubric_decisions", {})

    store = app_store()   # for _handle_rejection's feedback writes
    approved, rejected, promoted = [], [], []
    edited_count = 0
    edited_qids: List[str] = []
    for q in questions:
        d = decisions.get(q.qid)
        action = (d or {}).get("action")
        if action == "reject":
            rejected.append(q.model_dump())
            cp = _handle_rejection(run_id, store, q, scores.get(q.qid, {}), d)
            if cp:
                promoted.append(cp)
            continue
        final_q = q
        # "improve" (Feature 6): apply the accepted LLM rewrite, then distill the feedback to memory.
        if action == "improve" and (d or {}).get("edited"):
            cand = Question(**{**q.model_dump(), **d["edited"], "qid": q.qid, "set_label": q.set_label})
            if structural_ok(cand)[0]:
                final_q, edited_count = cand, edited_count + 1
                edited_qids.append(q.qid)
            else:
                # The accepted rewrite no longer validates — keep the original rather than ship a
                # broken question, but surface it so the downgrade is never silent (Item 0).
                emit(run_id, "finalize", {"qid": q.qid, "warn":
                     "improved question failed re-validation — keeping the original instead"}, level="warn")
            cp = persist_improve_feedback(run_id, store, final_q, scores.get(q.qid, {}),
                                          (d or {}).get("feedback_text", ""))
            if cp:
                promoted.append(cp)
        # approve (explicit) or default (CLI auto-accept of all when no decisions were sent);
        # survivors are carried to the variants phase via state (`rubric_approved`), not the store.
        approved.append(final_q.model_dump())

    bands = {"green": 0, "red": 0}
    for sc in scores.values():
        bands[sc.get("band", "red")] = bands.get(sc.get("band", "red"), 0) + 1
    summary = {**bands, "approved": len(approved), "rejected": len(rejected),
               "edited": edited_count, "edited_qids": edited_qids}
    emit(run_id, "finalize", {**summary, "promoted": promoted})
    return {
        "rubric_approved": approved, "rubric_rejected": rejected, "rubric_summary": summary,
        # Not terminal anymore: the variants phase (Feature 5) continues in the same run.
        "promoted_checkpoints": promoted, "critic_scores": scores, "status": "running",
    }


def _handle_rejection(run_id, store, q: Question, score: dict, d: dict) -> str | None:
    """Distill one rejection into a generic, category-tagged rule; promote the checkpoint on recurrence."""
    reasons = (d or {}).get("rejection_reasons", []) or []
    note = (d or {}).get("feedback_text", "") or ""
    category = _primary_failed_category(score)
    cp_ref = _first_not_met_in_category(score, category)
    existing = top_feedback_rules(store, k=8, category=category)
    rejection_text = (
        f"Reasons: {', '.join(reasons) or '(none)'}\n"
        f"Reviewer note: {note or '(none)'}\n"
        f"Question (for context only): {q.question_text[:200]}"
    )
    res = _distill_rejection(run_id, category, rejection_text, existing)
    if res is None or not res.rule.strip():
        return None
    ref = res.checkpoint_ref or cp_ref
    hits = put_feedback_rule(store, res.rule.strip(), source="rubric_gate", category=category, checkpoint_ref=ref)
    if res.promote and hits >= settings.rubric_promote_threshold:
        return promote_checkpoint_from_feedback(store, ref, res.rule.strip())
    return None
