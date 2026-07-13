"""Human-in-the-loop "Improve" (Feature 6).

Instead of a manual text edit, a reviewer types feedback at any gate and the agent rewrites that one
question accordingly. `improve_question` does the rewrite (used by the /improve preview endpoint);
`persist_improve_feedback` distills the feedback into a generic, reusable rule so the system
self-evolves (used by the rubric/variants gate handlers when the reviewer accepts the rewrite).

The rewrite preserves the question's identity (qid/key), its set, and — for a variant — its type, and
is re-validated structurally (and against the variant-type format) before it is offered back.
"""
from __future__ import annotations

from typing import Any, Dict, Optional

from backend.agent.llm import fill, get_llm, load_prompt
from backend.agent.mcq_parser import parse_mcq_blocks, structural_ok
from backend.agent.provenance import traced
from backend.domain.models import Question


def _type_constraint(q: Question) -> str:
    """Tell the rewriter to keep a variant's type/format (or that it's a standard MCQ)."""
    if not q.variant_type:
        return "This is a standard single-answer MCQ (3-4 options, exactly one correct)."
    # Look up the label/hint in BOTH catalogs (text + code variant types — Feature 7).
    from backend.agent.variants import CODE_VARIANT_TYPES, VARIANT_TYPES  # local import avoids a cycle
    catalog = VARIANT_TYPES + CODE_VARIANT_TYPES
    label = next((t["label"] for t in catalog if t["suffix"] == q.variant_type), q.variant_type)
    hint = next((t["hint"] for t in catalog if t["suffix"] == q.variant_type), "")
    extra = ""
    if q.is_code_type:
        extra = (f" Keep QUESTION_TYPE {q.question_type} and the CODE field (in {q.code_language}); the "
                 "code must stay present and must not reveal the answer.")
        if q.is_optionless:
            extra += " This type has NO options — keep the INPUT/OUTPUT answer fields instead."
    return f"Keep this a **{label}** variant — do not change its type or format. {hint}{extra}"


def _render_question(q: Question) -> str:
    # Code questions (Feature 7): include CODE/CODE_LANGUAGE/QUESTION_TYPE and the INPUT/OUTPUT answer
    # so the rewriter can reproduce them; otherwise the rewrite drops the snippet and fails validation.
    code_block = ""
    if q.is_code_type:
        code_block = f"QUESTION_TYPE: {q.question_type}\nCODE:\n{q.code}\nCODE_LANGUAGE: {q.code_language}\n"
        if q.is_optionless:
            in_key, out_key = ("INPUT_1", "OUTPUT_1") if q.question_type == "FIB_CODING" else ("INPUT", "OUTPUT")
            code_block += f"{in_key}: {q.code_input}\n{out_key}: {q.expected_output}\n"
    opts = "\n".join(f"{k}: {v}" for k, v in sorted(q.options.items()))
    return (
        f"TOPIC: {q.topic}\nSUB_TOPIC: {q.sub_topic}\nCONCEPT: {q.concept or q.covers_concept}\n"
        f"QUESTION_KEY: {q.question_key or q.qid}\nQUESTION_TEXT: {q.question_text}\n"
        f"LEARNING_OUTCOME: {q.learning_outcome}\nBLOOM_LEVEL: {q.bloom_level}\n{code_block}{opts}\n"
        f"CORRECT_OPTION: {q.correct_option}\nEXPLANATION: {q.explanation}"
    )


def improve_question(run_id: str, question: Dict[str, Any], feedback: str, set_text: str) -> Optional[Question]:
    """Rewrite one question per the reviewer's feedback. Returns a validated Question (original
    qid/key/set/variant-type preserved) or None if the rewrite didn't parse/validate."""
    from backend.agent.rubric import _fb_block  # top feedback rules (local import avoids a cycle)

    orig = question if isinstance(question, Question) else Question(**question)
    # The reviewer's note IS the problem to match feedback against (semantic/hybrid mode).
    fb_query = f"{(feedback or '').strip()} {orig.question_text[:200]}".strip()
    prompt = fill(
        load_prompt("14_improve_question"),
        feedback_rules=_fb_block(query=fb_query),
        set_content=set_text or "(unavailable)",
        question=_render_question(orig),
        feedback=(feedback or "").strip() or "(no specific feedback given)",
        type_constraint=_type_constraint(orig),
    )
    try:
        raw = traced(run_id, "improve", "14_improve_question", prompt,
                     lambda p, cfg: get_llm().invoke(p, config=cfg)).content
    except Exception:
        return None

    blocks = parse_mcq_blocks(raw, orig.set_label)
    if not blocks:
        return None
    cand = blocks[0]
    # Preserve identity + immutable fields — only the rewritten content changes.
    cand.qid = orig.qid
    cand.set_label = orig.set_label
    cand.question_type = orig.question_type   # immutable identity: never let a rewrite demote a code type to MCQ
    cand.variant_type = orig.variant_type
    cand.base_question_keys = orig.base_question_keys
    cand.question_key = orig.question_key or cand.question_key
    cand.covers_concept = orig.covers_concept or cand.covers_concept
    # Feature 7 safety: a code question must keep its snippet. If the rewrite dropped the CODE field
    # (came back "NA"), restore the original code answer fields — the type is already immutable above,
    # so the question stays a code question and the card/export keep showing the snippet.
    if orig.is_code_type and not cand.has_code:
        cand.code, cand.code_language = orig.code, orig.code_language
        cand.code_input, cand.expected_output = orig.code_input, orig.expected_output

    if not structural_ok(cand)[0]:
        return None
    if orig.variant_type:
        from backend.agent.variants import validate_variant_type
        if not validate_variant_type(cand)[0]:
            return None
    return cand


def persist_improve_feedback(run_id, store, q: Question, score: dict, feedback: str,
                             *, category: str = "") -> Optional[str]:
    """Distill the reviewer's improve-feedback into a generic, category-tagged rule and store it, so
    the next run benefits. Returns a promoted checkpoint id if the rule recurred past the threshold."""
    feedback = (feedback or "").strip()
    if not feedback:
        return None
    from backend.agent.rubric import (
        _distill_rejection, _first_not_met_in_category, _primary_failed_category,
    )
    from backend.memory import promote_checkpoint_from_feedback, put_feedback_rule, top_feedback_rules
    from backend.settings import settings

    cat = category or _primary_failed_category(score or {})
    cp_ref = _first_not_met_in_category(score or {}, cat)
    existing = top_feedback_rules(store, k=8, category=cat)
    text = (
        f"A reviewer asked to improve a question with this feedback: {feedback}\n"
        f"Question (for context only): {q.question_text[:200]}"
    )
    res = _distill_rejection(run_id, cat, text, existing)
    if res is None or not res.rule.strip():
        # Still learn something: store the raw feedback as a rule (deduped by the store).
        put_feedback_rule(store, feedback, source="human_improve", category=cat, checkpoint_ref=cp_ref)
        return None
    ref = res.checkpoint_ref or cp_ref
    hits = put_feedback_rule(store, res.rule.strip(), source="human_improve", category=cat, checkpoint_ref=ref)
    if res.promote and hits >= settings.rubric_promote_threshold:
        return promote_checkpoint_from_feedback(store, ref, res.rule.strip())
    return None
