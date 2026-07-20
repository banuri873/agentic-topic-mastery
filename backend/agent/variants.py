"""The variants phase (Feature 5) — runs after the rubric gate, in the same LangGraph run.

Flow (continuation):  finalize → variants_generate → variants_score → variants_gate → export_finalize

* **variants_generate** — for each rubric-approved BASE question, one LLM call (prompt 11) emits the
  8 typed variants as portal `-END-` blocks (reuses `mcq_parser`). Each variant links to its base via
  `base_question_keys` and carries a `variant_type` suffix.
* **variants_score** — evaluate ⟲ optimize (until every checkpoint passes, ≤ settings.variant_max_rounds
  + a no-improvement early stop): each variant is scored against the
  25 per-question checkpoints (reuses `rubric._run_critic_batch`), a deterministic
  `validate_variant_type` checks the variant's format, and the variant SET is scored against the
  per-set checkpoints (4.x / 1.4) via `score_variant_set` → `score_question(scope="per_set")`.
* **variants_gate** — the third human gate (approve/edit/reject), grouped by base question.
* **export_finalize** — applies decisions (reject → the same self-learning loop as the rubric phase),
  writes the set folders + portal zips + manager_review.html, and ends the run.
"""
from __future__ import annotations

import re
from typing import Any, Dict, List, Tuple

from langgraph.types import interrupt
from pydantic import BaseModel, Field

from backend.agent.cancellation import check_stop
from backend.agent.concurrency import pmap
from backend.agent.events import emit, flush_events
from backend.agent.export import export_set, write_portal_zip
from backend.agent.improve import persist_improve_feedback
from backend.agent.llm import fill, get_critic_llm, get_llm, load_prompt
from backend.agent.mcq_parser import parse_mcq_blocks, structural_ok
from backend.agent.provenance import traced
from backend.agent.rubric import (
    _BriefingBatch, _CP_CATEGORY, _CP_NAME, _fb_block, _handle_rejection,
    _render_checkpoints, _run_critic_batch, _unmet_count, present_labels,
)
from backend.domain.models import Question
from backend.domain.scoring import score_question
from backend.memory import app_store, load_rubric
from backend.settings import settings

# The 8 fixed classroom-quiz variant types. Each base question gets exactly one of each.
# (No extensibility registry by design — adding a future type means a new prompt + an entry here.)
VARIANT_TYPES: List[Dict[str, str]] = [
    {"suffix": "v2", "label": "Standard multiple choice",
     "hint": "A fresh single-answer MCQ on the same outcome (3-4 options, exactly one correct)."},
    {"suffix": "fill", "label": "Fill in the blank",
     "hint": "A sentence with an escaped-underscore blank `\\_\\_\\_\\_\\_\\_\\_`; options are candidate fill-ins, one correct."},
    {"suffix": "tf_true", "label": "True/False (True is correct)",
     "hint": "A statement that is TRUE per the material. OPTION_1: True, OPTION_2: False, CORRECT_OPTION: OPTION_1."},
    {"suffix": "tf_false", "label": "True/False (False is correct)",
     "hint": "A statement that is FALSE per the material. OPTION_1: True, OPTION_2: False, CORRECT_OPTION: OPTION_2."},
    {"suffix": "sb_two", "label": "Statement-based (two statements)",
     "hint": "Numbered 'Statement I' and 'Statement II' in the text; options are combinations (Only I / Only II / Both / Neither)."},
    {"suffix": "multi", "label": "Multiple correct (select all)",
     "hint": "Two or more correct options; QUESTION_TYPE MORE_THAN_ONE_MULTIPLE_CHOICE, CORRECT_OPTION comma-separated."},
    {"suffix": "all", "label": "All of the given options",
     "hint": "Last option is exactly 'All of the given options' and every other option is fully correct; CORRECT_OPTION is the last."},
    {"suffix": "none", "label": "None of the given options",
     "hint": "Last option is exactly 'None of the given options' and every other option is fully incorrect; CORRECT_OPTION is the last."},
    {"suffix": "match", "label": "Match the following",
     "hint": "Two columns 'List I' and 'List II' in QUESTION_TEXT; options are mapping permutations (e.g. 'A-2, B-1, C-3'), exactly one correct. QUESTION_TYPE MULTIPLE_CHOICE."},
]

# Code-analysis / FIB variant types (Feature 7). Used INSTEAD of the text set for a code-related base
# in a coding session. `qtype` is the portal QUESTION_TYPE each variant must carry. Curated to ~8 so a
# code base produces a comparable count to the text set (incl. one textual + one fill-in-the-blank).
CODE_VARIANT_TYPES: List[Dict[str, str]] = [
    {"suffix": "co", "qtype": "CODE_ANALYSIS_MULTIPLE_CHOICE", "label": "Code output prediction (MC)",
     "hint": "Show a CODE snippet; ask what it outputs. 3-4 options, exactly one correct."},
    {"suffix": "cotf", "qtype": "CODE_ANALYSIS_MULTIPLE_CHOICE", "label": "Code output prediction (True/False)",
     "hint": "A statement about the snippet's output. OPTION_1: True, OPTION_2: False."},
    {"suffix": "cerr", "qtype": "CODE_ANALYSIS_MULTIPLE_CHOICE", "label": "Code error identification (MC)",
     "hint": "Snippet contains ONE error caused by violating the learning outcome; ask what the error is. One correct."},
    {"suffix": "cfix", "qtype": "CODE_ANALYSIS_MULTIPLE_CHOICE", "label": "Code identify-and-fix (MC)",
     "hint": "Snippet has an LO-tied error; ask for the minimal correct fix. One correct."},
    {"suffix": "cfun", "qtype": "CODE_ANALYSIS_MULTIPLE_CHOICE", "label": "Code functionality (MC)",
     "hint": "Ask the purpose/what the whole snippet accomplishes. One correct."},
    {"suffix": "clogic", "qtype": "CODE_ANALYSIS_MULTIPLE_CHOICE", "label": "Code logic (MC)",
     "hint": "Ask what a conditional/loop inside the snippet does. One correct."},
    {"suffix": "ctxt", "qtype": "CODE_ANALYSIS_TEXTUAL", "label": "Code output (free-text)",
     "hint": "Show a CODE snippet; the learner types the OUTPUT. No options; emit OUTPUT (the exact result)."},
    {"suffix": "cfib", "qtype": "FIB_CODING", "label": "Fill-in-the-blank coding",
     "hint": "Put one <InlineBlank>answer</InlineBlank> at the tested token in CODE; emit OUTPUT_1 (result after filling)."},
]

# Combined lookups span BOTH catalogs (a run may emit text variants for some bases, code for others).
_SUFFIXES = [t["suffix"] for t in VARIANT_TYPES] + [t["suffix"] for t in CODE_VARIANT_TYPES]
_TYPE_LABEL = {t["suffix"]: t["label"] for t in (VARIANT_TYPES + CODE_VARIANT_TYPES)}
_CODE_SUFFIXES = {t["suffix"] for t in CODE_VARIANT_TYPES}
_CODE_TF_SUFFIXES = {"cotf"}   # code variants whose answer is True/False


# ── Renderers ─────────────────────────────────────────────────────────────────────

def _render_variant_types() -> str:
    return "\n".join(
        f"{i+1}. **{t['label']}** — suffix `{t['suffix']}`. {t['hint']}"
        for i, t in enumerate(VARIANT_TYPES)
    )


def _render_code_variant_types() -> str:
    return "\n".join(
        f"{i+1}. **{t['label']}** — suffix `{t['suffix']}` (QUESTION_TYPE {t['qtype']}). {t['hint']}"
        for i, t in enumerate(CODE_VARIANT_TYPES)
    )


def _render_base(q: Question) -> str:
    opts = "\n".join(f"{k}: {v}" for k, v in sorted(q.options.items()))
    return (
        f"TOPIC: {q.topic}\nSUB_TOPIC: {q.sub_topic}\nCONCEPT: {q.concept or q.covers_concept}\n"
        f"QUESTION_KEY: {q.question_key or q.qid}\nQUESTION_TEXT: {q.question_text}\n"
        f"LEARNING_OUTCOME: {q.learning_outcome}\nBLOOM_LEVEL: {q.bloom_level}\n{opts}\n"
        f"CORRECT_OPTION: {q.correct_option}\nEXPLANATION: {q.explanation}"
    )


def _detect_suffix(question_key: str, base_key: str) -> str:
    """Map a variant's QUESTION_KEY back to its variant-type suffix."""
    qk = question_key or ""
    if base_key and qk.startswith(base_key + "_"):
        tail = qk[len(base_key) + 1:]
        if tail in _SUFFIXES:
            return tail
    for suf in sorted(_SUFFIXES, key=len, reverse=True):  # longest first (sb_two before v2 etc.)
        if qk.endswith("_" + suf):
            return suf
    return ""


# ── Deterministic variant-type validator ───────────────────────────────────────────

def _last_option_key(options: Dict[str, str]) -> str | None:
    def _n(k: str) -> int:
        tail = k.split("_")[-1]
        return int(tail) if tail.isdigit() else 0
    return max(options, key=_n) if options else None


def validate_variant_type(q: Question) -> Tuple[bool, str]:
    """Mechanically verify a variant matches the format its type promises. Returns (ok, reason)."""
    vt = q.variant_type
    opts = q.options
    correct = [c.strip() for c in q.correct_option.split(",") if c.strip()]
    low = {k: (v or "").strip().lower() for k, v in opts.items()}

    # ── Code variant types (Feature 7) — structural_ok already checked CODE/OUTPUT shape; here we
    #    verify the type-specific promise (TF shape for the code-TF variant; code present for the rest).
    if vt in _CODE_SUFFIXES:
        if q.question_type == "CODE_ANALYSIS_TEXTUAL":      # ctxt
            return (True, "") if q.expected_output.strip() else (False, "code textual must include an OUTPUT")
        if q.question_type == "FIB_CODING":                 # cfib
            return (True, "") if "<inlineblank>" in (q.code or "").lower() else (False, "FIB coding must contain an <InlineBlank>")
        # Code MC variants
        if not q.has_code:
            return False, "code variant must include a CODE snippet"
        if vt in _CODE_TF_SUFFIXES:
            if len(opts) != 2 or set(low.values()) != {"true", "false"} or len(correct) != 1:
                return False, "code True/False must have exactly two options (True/False) and one correct"
        elif len(correct) != 1:
            return False, "code multiple-choice must have exactly one correct option"
        return True, ""

    if vt == "match":
        ql = q.question_text.lower()
        has_lists = (("list i" in ql and "list ii" in ql) or ("column a" in ql and "column b" in ql)
                     or ("column i" in ql and "column ii" in ql))
        # The definitive signal of a match question is that its OPTIONS are mapping permutations like
        # "A-2, B-1, C-3" — independent of how the two columns are LABELLED in the stem. The model
        # routinely (and correctly) uses descriptive headers ("Scenario | Technique", a markdown table
        # with A./B./C. ↔ 1./2./3.) instead of the literal "List I/List II"; those are valid and must
        # not be marked invalid (which previously flagged every good match variant red AND reverted any
        # improve on one, since export re-validates the rewrite). Accept either signal.
        # A pair is a letter↔number mapping in EITHER order (prompt asks for "A-2"; accept "2-A" too,
        # so a valid permutation isn't rejected over label order). Require ≥2 pairs — a real match maps
        # multiple items, so a lone "A-1" is not a permutation.
        _pair = r"(?:[A-Za-z]\s*-\s*\d+|\d+\s*-\s*[A-Za-z])"
        opts_are_mappings = bool(opts) and all(
            re.fullmatch(rf"\s*{_pair}(\s*,\s*{_pair})+\s*", v or "")
            for v in opts.values()
        )
        if not (has_lists or opts_are_mappings):
            return False, ("match-the-following must present two columns (e.g. 'List I' and 'List II') "
                           "or use mapping options like 'A-2, B-1, C-3'")
        if len(correct) != 1:
            return False, "match-the-following must have exactly one correct mapping option"
        return True, ""

    if vt in ("tf_true", "tf_false"):
        if len(opts) != 2 or set(low.values()) != {"true", "false"}:
            return False, "True/False must have exactly two options: True and False"
        want = "true" if vt == "tf_true" else "false"
        if len(correct) != 1 or low.get(correct[0]) != want:
            return False, f"the correct option must be '{want.title()}' for this variant"
    elif vt == "fill":
        if "\\_" not in q.question_text and "____" not in q.question_text:
            return False, "fill-in-the-blank must contain an escaped-underscore blank"
        if len(correct) != 1:
            return False, "fill-in-the-blank must have exactly one correct option"
    elif vt == "sb_two":
        if "statement i" not in q.question_text.lower():
            return False, "statement-based must present 'Statement I' (and 'Statement II')"
    elif vt == "multi":
        if q.question_type != "MORE_THAN_ONE_MULTIPLE_CHOICE" or len(correct) < 2:
            return False, "multi-select must be MORE_THAN_ONE_MULTIPLE_CHOICE with two or more correct options"
    elif vt == "all":
        lk = _last_option_key(opts)
        if lk is None or "all of the" not in low.get(lk, ""):
            return False, "'All of the given options' must be the last option"
        if correct != [lk]:
            return False, "the 'All of the above' variant must mark the last option correct"
    elif vt == "none":
        lk = _last_option_key(opts)
        if lk is None or "none of the" not in low.get(lk, ""):
            return False, "'None of the given options' must be the last option"
        if correct != [lk]:
            return False, "the 'None of the above' variant must mark the last option correct"
    return True, ""


def apply_format_dimension(v: Question, sc: dict) -> dict:
    """Fold the deterministic variant-type format check into a score dict as a real +1 dimension.

    A variant's type-format validity is its own scored requirement: widen `max_points` by 1 for every
    variant and award the point only when the format is valid. So a format break reads e.g. `28/29`
    red (the missing point explains the red) instead of a confusing "full points but red". Mutates and
    returns `sc`. Idempotent via the `_fmt` marker so a re-score never double-counts the dimension."""
    if sc is None or sc.get("_fmt"):
        return sc
    sc["_fmt"] = True
    ok, reason = validate_variant_type(v)
    sc["max_points"] = sc.get("max_points", 0) + 1
    if ok:
        sc["points"] = sc.get("points", 0) + 1
    else:
        sc.setdefault("met", {})["type"] = False
        sc.setdefault("reasons", {})["type"] = reason
        sc["passed"] = False
        sc["band"] = "red"   # a wrong variant-type format is an unmet requirement → fails the strict gate
    return sc


# ── Per-set scoring (deterministic, over the variant set) ───────────────────────────

def score_variant_set(variants: List[Question]) -> dict:
    """Score a set's variants against the 5 per-set checkpoints (4.x / 1.4) → score_question."""
    types = {v.variant_type for v in variants if v.variant_type}
    # A "real" base linkage excludes the placeholder/blank — a variant with no base concept can't be
    # checked for redundancy, so its presence is itself the redundancy risk 1.4 guards against.
    real_bases = {(v.base_question_keys or "").strip() for v in variants} - {"", "NA"}
    all_linked = all((v.base_question_keys or "NA").strip() not in ("", "NA") for v in variants)
    has_tf = any(v.variant_type in ("tf_true", "tf_false") for v in variants)
    # A code question that fails to show its code (Feature 7: also catch is_code_type with CODE=NA).
    code_bad = any(
        ((v.code_language or "NA").strip() not in ("", "NA") and not v.has_code)
        or (v.is_code_type and not v.has_code)
        for v in variants
    )
    # 4.4 match-the-following: only meaningful when match variants exist; then every match variant
    # must pass its deterministic mapping check (two columns + exactly one correct mapping).
    match_vars = [v for v in variants if v.variant_type == "match"]
    met = {
        # 1.4 No-Redundancy proxy: every variant must carry a real base concept (≥1 distinct). Deep
        # semantic redundancy is judged per-question by the LLM critic; this fails only the genuine
        # breakage where a variant lost its base linkage (distinctness then can't be guaranteed).
        "1.4": bool(real_bases) and all_linked,
        "4.1": len(types) >= 3,                              # ≥3 distinct variant types in the set
        "4.2": ({"tf_true", "tf_false"} <= types) if has_tf else True,   # both T/F variants present
        "4.3": not code_bad,                                 # code questions actually show their code
        "4.4": all(validate_variant_type(v)[0] for v in match_vars) if match_vars else True,
    }
    sc = score_question(met, "per_set")
    sc["met"] = met
    return sc


# ── LLM helpers (mirror rubric.py, variant-specific prompts) ────────────────────────

def _run_variant_optimize(run_id, label, content, failing, scores) -> List[Question]:
    payload = []
    failed_reasons: List[str] = []
    for q in failing:
        sc = scores.get(q.qid, {})
        failed = "\n".join(
            f"  - {_CP_NAME.get(cid, 'Variant type format' if cid == 'type' else cid)}: "
            f"{sc.get('reasons', {}).get(cid, '')}"
            for cid, ok in sc.get("met", {}).items() if not ok
        )
        failed_reasons.extend(
            f"{_CP_NAME.get(cid, cid)}: {sc.get('reasons', {}).get(cid, '')}"
            for cid, ok in sc.get("met", {}).items() if not ok
        )
        opts = "\n".join(f"  {k}: {v}" for k, v in sorted(q.options.items()))
        # Code variants (Feature 7): carry CODE + INPUT/OUTPUT so the optimizer can fix them in place.
        code_block = ""
        if q.is_code_type:
            code_block = f"CODE:\n{q.code}\nCODE_LANGUAGE: {q.code_language}\n"
            if q.is_optionless:
                in_key, out_key = ("INPUT_1", "OUTPUT_1") if q.question_type == "FIB_CODING" else ("INPUT", "OUTPUT")
                code_block += f"{in_key}: {q.code_input}\n{out_key}: {q.expected_output}\n"
        payload.append(
            f"VARIANT_TYPE: {_TYPE_LABEL.get(q.variant_type, q.variant_type)}\n"
            f"QUESTION_KEY: {q.question_key}\nQUESTION_TYPE: {q.question_type}\n"
            f"QUESTION_TEXT: {q.question_text}\n{code_block}{opts}\nCORRECT_OPTION: {q.correct_option}\n"
            f"EXPLANATION: {q.explanation}\nFAILED CHECKPOINTS:\n{failed}"
        )
    # The failing checkpoints ARE the problem to match feedback against (semantic/hybrid mode).
    prompt = fill(
        load_prompt("12_variant_optimize"),
        reading_material=content, feedback_rules=_fb_block(query="\n".join(failed_reasons)),
        failing_variants="\n---\n".join(payload),
    )
    try:
        raw = traced(run_id, "variant_optimize", "12_variant_optimize", prompt,
                     lambda p, cfg: get_llm().invoke(p, config=cfg)).content
    except Exception as exc:
        emit(run_id, "variant_optimizer", {"set": label, "warn": f"optimize failed: {exc}"}, level="warn")
        return []
    return parse_mcq_blocks(raw, label)


def _repair_invalid_variants(run_id, base: Question, content: str, parsed: List[Question]) -> List[Question]:
    """Retry ONCE any freshly-generated variant whose type-format is invalid (e.g. a `cotf` code
    True/False that came back as a 4-option MC), preserving its type. Reuses the optimizer prompt with
    the format failure as the cited problem. If a repair still doesn't validate, the original is kept
    (the gate still flags it). Item 5."""
    base_key = base.question_key or base.qid
    invalid = [vq for vq in parsed if not validate_variant_type(vq)[0]]
    if not invalid:
        return parsed
    scores = {vq.qid: {"met": {"type": False}, "reasons": {"type": validate_variant_type(vq)[1]}}
              for vq in invalid}
    emit(run_id, "variant_generator",
         {"base": base_key, "repairing": [vq.variant_type for vq in invalid]}, level="warn")
    by_key = {vq.question_key: vq for vq in invalid if vq.question_key}
    repaired: Dict[str, Question] = {}
    for rq in (_run_variant_optimize(run_id, base.set_label, content, invalid, scores) or []):
        orig = by_key.get(rq.question_key)
        if orig is None:
            continue
        rq.base_question_keys = base_key
        rq.variant_type = orig.variant_type
        rq.covers_concept = orig.covers_concept or rq.covers_concept
        rq.topic = rq.topic or orig.topic
        rq.sub_topic = rq.sub_topic or orig.sub_topic
        rq.concept = rq.concept or orig.concept
        rq.learning_outcome = rq.learning_outcome or orig.learning_outcome
        rq.bloom_level = rq.bloom_level or orig.bloom_level
        if structural_ok(rq)[0] and validate_variant_type(rq)[0]:
            repaired[orig.qid] = rq
    return [repaired.get(vq.qid, vq) for vq in parsed] if repaired else parsed


def _run_variant_briefings(run_id, source_excerpt, nongreen: List[Question], scores) -> Dict[str, dict]:
    if not nongreen:
        return {}
    flagged = []
    for q in nongreen:
        sc = scores.get(q.qid, {})
        problems = "\n".join(
            f"  - {_CP_NAME.get(cid, 'Variant type format' if cid == 'type' else cid)}: "
            f"{sc.get('reasons', {}).get(cid, '')}"
            for cid, ok in sc.get("met", {}).items() if not ok
        )
        flagged.append(
            f"qid: {q.qid}\nTYPE: {_TYPE_LABEL.get(q.variant_type, q.variant_type)}\n"
            f"QUESTION: {q.question_text}\nPROBLEMS:\n{problems}"
        )
    prompt = fill(load_prompt("13_variant_briefing"), flagged="\n---\n".join(flagged))
    try:
        result = traced(run_id, "variant_briefing", "13_variant_briefing", prompt,
                        lambda p, cfg: get_critic_llm().with_structured_output(_BriefingBatch).invoke(p, config=cfg))
        return {c.qid: {"summary": c.summary, "suggested_fix": c.suggested_fix} for c in result.cards}
    except Exception as exc:
        emit(run_id, "variants_scored", {"warn": f"briefing failed: {exc}"}, level="warn")
        return {}


def _as_questions(items) -> List[Question]:
    return [q if isinstance(q, Question) else Question(**q) for q in items]


# ── Per-base code classification (Feature 7) ───────────────────────────────────────

class _CodeBaseClass(BaseModel):
    code_base_keys: List[str] = Field(default_factory=list)


def _classify_code_bases(run_id, bases: List[Question], language: str) -> set[str]:
    """Return the base keys whose concept is code-related → they get the CODE variant set instead of
    the text set. One batched LLM call; on failure falls back to bases that already carry a CODE
    snippet (so a non-coding concept never wrongly receives code variants)."""
    listing = "\n".join(
        f"- {b.question_key or b.qid}: {b.question_text}  "
        f"[concept: {b.covers_concept or b.concept or b.learning_outcome}]"
        for b in bases
    )
    prompt = (
        "You are selecting which quiz questions should become CODE-analysis variants.\n"
        f"The session is a {language or 'programming'} coding session. A base question is "
        "CODE-RELATED if a learner answers it by reading/writing/predicting code (syntax, output, "
        "errors, fixes, logic, APIs). It is NOT code-related if it asks for a pure definition or "
        "concept with no code involved.\n\nReturn ONLY the list of code-related base keys.\n\n"
        f"BASE QUESTIONS:\n{listing}"
    )
    valid = {b.question_key or b.qid for b in bases}
    try:
        res = traced(run_id, "classify_code_bases", "inline:classify_code_bases", prompt,
                     lambda p, cfg: get_critic_llm().with_structured_output(_CodeBaseClass).invoke(p, config=cfg))
        return {k.strip() for k in res.code_base_keys if k.strip()} & valid
    except Exception as exc:
        emit(run_id, "variant_generator", {"warn": f"code-base classify failed: {exc}"}, level="warn")
        return {b.question_key or b.qid for b in bases if (b.code or "NA").strip().upper() != "NA"}


# ── Nodes ────────────────────────────────────────────────────────────────────────

def variants_generate(state: Dict[str, Any]) -> Dict[str, Any]:
    """For each rubric-approved base question, generate its 8 typed variants (one LLM call/base)."""
    run_id = state["run_id"]
    approved = _as_questions(state.get("rubric_approved", []))
    if not approved:
        emit(run_id, "variants_generated", {"count": 0, "bases": 0})
        return {"variants": [], "status": "running"}

    set_plan = state.get("set_plan", {})
    fb = _fb_block()
    text_types_block = _render_variant_types()
    code_types_block = _render_code_variant_types()

    # Feature 7: in a coding session, classify which approved bases are code-related → they get the
    # CODE variant set (prompt 15); every other base keeps the text set (prompt 11). A non-coding
    # session skips this entirely, so behaviour is identical to before.
    is_coding = bool(state.get("is_coding", False))
    language = state.get("primary_language", "") or (state.get("code_languages") or [""])[0]
    code_keys: set[str] = _classify_code_bases(run_id, approved, language) if is_coding else set()
    if is_coding:
        emit(run_id, "variant_mode", {"is_coding": True, "language": language,
                                      "code_bases": sorted(code_keys), "total_bases": len(approved)})

    # Announce the base questions up front so the UI can render each base with its variants beneath it.
    emit(run_id, "variant_bases", {"bases": [
        {"key": b.question_key or b.qid, "question_text": b.question_text,
         "concept": b.covers_concept or b.learning_outcome, "set_label": b.set_label,
         "options": b.options, "correct_option": b.correct_option,
         "is_code": (b.question_key or b.qid) in code_keys}
        for b in approved
    ]})
    def _generate_for_base(base: Question) -> List[Question]:
        """One LLM call → the typed variant set for one base question (runs on the thread pool)."""
        content = (set_plan.get(base.set_label) or {}).get("text", "")
        base_key = base.question_key or base.qid
        is_code = base_key in code_keys
        if is_code:
            prompt_name = "15_code_variant_generate"
            prompt = fill(
                load_prompt(prompt_name),
                reading_material=content, base_question=_render_base(base),
                variant_types=code_types_block, feedback_rules=fb,
                language=language or (base.code_language if base.code_language != "NA" else "PYTHON"),
            )
        else:
            prompt_name = "11_variant_generate"
            prompt = fill(
                load_prompt(prompt_name),
                reading_material=content, base_question=_render_base(base),
                variant_types=text_types_block, feedback_rules=fb,
            )
        try:
            raw = traced(run_id, "variant_generate", prompt_name, prompt,
                         lambda p, cfg: get_llm().invoke(p, config=cfg)).content
        except Exception as exc:
            emit(run_id, "variant_generator", {"base": base_key, "warn": f"generate failed: {exc}"}, level="warn")
            return []
        parsed: List[Question] = []
        for vq in parse_mcq_blocks(raw, base.set_label):
            vq.base_question_keys = base_key
            vq.variant_type = _detect_suffix(vq.question_key, base_key)
            vq.covers_concept = base.covers_concept or vq.covers_concept
            vq.topic = vq.topic or base.topic
            vq.sub_topic = vq.sub_topic or base.sub_topic
            vq.concept = vq.concept or base.concept
            vq.learning_outcome = vq.learning_outcome or base.learning_outcome
            vq.bloom_level = vq.bloom_level or base.bloom_level
            parsed.append(vq)
        # Auto-repair any type-format-invalid variant once before we emit (e.g. a code True/False that
        # generated as a 4-option MC), so the gate sees the corrected 2-option form (Item 5).
        parsed = _repair_invalid_variants(run_id, base, content, parsed)
        produced: List[Question] = []
        for vq in parsed:
            if structural_ok(vq)[0]:
                produced.append(vq)
                emit(run_id, "variant", {
                    "base": base_key, "set": base.set_label,
                    "variant_type": vq.variant_type, "variant": vq.model_dump(),
                })
        emit(run_id, "variant_generator", {"base": base_key, "set": base.set_label, "count": len(produced)})
        return produced

    # One base per worker — bases are independent, so the whole set generates concurrently. Check the
    # stop signal BEFORE the fan-out (pmap swallows per-item exceptions, so an in-worker check_stop
    # wouldn't propagate — the responsive checks live at node boundaries + the streamed phases).
    check_stop(run_id)
    all_variants: List[Question] = []
    for produced in pmap(_generate_for_base, approved):
        all_variants.extend(produced or [])

    emit(run_id, "variants_generated", {"count": len(all_variants), "bases": len(approved)})
    return {"variants": all_variants, "status": "running"}


def score_improved(run_id: str, question: Question, set_text: str, *, is_variant: bool) -> dict:
    """Score ONE just-improved question through the same path a gate uses, so the card can refresh its
    band immediately after an Improve (Item 4). Rubric gate → per-question critic only; variants gate →
    critic + the deterministic type-format dimension. One critic call; improves are user-initiated."""
    per_q = [c for c in load_rubric(app_store())["checkpoints"] if c.get("scope") == "per_question"]
    ck_block = _render_checkpoints(per_q)
    scores = _run_critic_batch(run_id, set_text, ck_block, [question], _fb_block())
    sc = scores.get(question.qid, {})
    if is_variant:
        apply_format_dimension(question, sc)
    return sc


def variants_score(state: Dict[str, Any]) -> Dict[str, Any]:
    """Evaluate ⟲ optimize each variant (per-question rubric + type validator) + per-set scoring."""
    run_id = state["run_id"]
    variants = _as_questions(state.get("variants", []))
    set_plan = state.get("set_plan", {})
    if not variants:
        emit(run_id, "variants_scored", {"scored": 0, "green": 0, "red": 0, "flagged": 0})
        return {"variant_scores": {}, "set_variant_scores": {}, "variant_briefings": {}, "variant_iteration": 0}

    rubric = load_rubric(app_store())
    per_q = [c for c in rubric["checkpoints"] if c.get("scope") == "per_question"]
    ck_block = _render_checkpoints(per_q)
    fb = _fb_block()

    def set_text(label: str) -> str:
        return (set_plan.get(label) or {}).get("text", "")

    # Label-neutral (Feature 8/9): classroom → ("set_a","set_b"); practice → ("pool",); module → ("module",).
    labels = present_labels(state)
    bs = settings.critic_batch_size

    def _score_variants(vs: List[Question], round_no: int) -> Dict[str, dict]:
        """Score `vs` against the per-question checkpoints (batches in parallel) + fold the
        deterministic variant-type check (07 doesn't cover the 4.x format)."""
        batches = []
        for label in labels:
            lqs = [v for v in vs if v.set_label == label]
            content = set_text(label)
            for i in range(0, len(lqs), bs):
                batches.append((content, lqs[i:i + bs]))
        results = pmap(lambda b: _run_critic_batch(run_id, b[0], ck_block, b[1], fb), batches)
        out: Dict[str, dict] = {}
        for r in results:
            if r:
                out.update(r)
        # Fold the deterministic variant-type format check in as a real +1 scored dimension, so a
        # format break shows e.g. 28/29 red rather than a confusing "full points but red" (Item 3).
        for v in vs:
            apply_format_dimension(v, out.get(v.qid))
        for qid, sc in out.items():
            emit(run_id, "variant_critic", {
                "qid": qid, "band": sc["band"], "pass": sc["passed"],
                "points": sc["points"], "max_points": sc["max_points"], "round": round_no,
            })
        return out

    def _type_invalid(v: Question) -> bool:
        return not validate_variant_type(v)[0]

    by_qid: Dict[str, Question] = {v.qid: v for v in variants}
    check_stop(run_id)   # cooperative pause/cancel before the (costly) variant scoring
    scores: Dict[str, dict] = _score_variants(list(by_qid.values()), 1)
    round_no = 1
    ceiling = settings.variant_max_rounds
    prev_unmet = _unmet_count(scores, by_qid.keys())
    stop_reason = "converged"
    # Iterate until every variant is GREEN + type-valid, bounded by the ceiling and a no-improvement
    # early stop. The type-format check is folded into `met["type"]` by apply_format_dimension, so a
    # fixed broken-type variant is counted as progress by _unmet_count automatically.
    while True:
        check_stop(run_id)   # ...and between evaluate ⟲ optimize rounds
        # Strict gate: auto-fix any variant that isn't GREEN (any unmet checkpoint) or has a wrong
        # type-format. If still failing after the loop, the human gate sees it.
        failing = [by_qid[qid] for qid, sc in scores.items()
                   if qid in by_qid and (sc.get("band") == "red" or _type_invalid(by_qid[qid]))]
        if not failing:
            stop_reason = "converged"
            break
        if round_no >= ceiling:
            stop_reason = "ceiling"
            break
        round_no += 1
        groups = [(label, [q for q in failing if q.set_label == label]) for label in labels]
        groups = [(lbl, g) for lbl, g in groups if g]
        # pmap preserves input order, so each result lines up with its group.
        results = pmap(lambda grp: _run_variant_optimize(run_id, grp[0], set_text(grp[0]), grp[1], scores), groups)
        changed: List[Question] = []
        for (_lbl, grp_failing), fixed in zip(groups, results):
            # Match rewrites back to their base WITHIN this set only: question_key is unique per set
            # but can repeat across set_a/set_b, so a flattened global map would let a rewrite inherit
            # the wrong set's base (wrong qid/set_label/variant_type).
            by_key = {q.question_key: q for q in grp_failing if q.question_key}
            for rq in (fixed or []):
                base = by_key.get(rq.question_key)
                if base is not None and structural_ok(rq)[0]:
                    rq.qid, rq.set_label, rq.variant_type = base.qid, base.set_label, base.variant_type
                    rq.base_question_keys = base.base_question_keys
                    rq.covers_concept = base.covers_concept or rq.covers_concept
                    by_qid[rq.qid] = rq
                    changed.append(rq)
        emit(run_id, "variant_optimizer", {"round": round_no, "fixed": [q.qid for q in changed]})
        if changed:
            scores.update(_score_variants(changed, round_no))
        # No-improvement early stop: a round that doesn't reduce the total unmet checkpoints (incl.
        # the folded type dimension) has plateaued — stop and let the gate handle the remainder.
        cur_unmet = _unmet_count(scores, by_qid.keys())
        made_progress = cur_unmet < prev_unmet
        prev_unmet = cur_unmet
        if not made_progress:
            stop_reason = "no_improvement"
            break

    emit(run_id, "variants_loop", {"rounds": round_no, "stop_reason": stop_reason,
                                   "remaining_unmet": prev_unmet, "ceiling": ceiling})
    variants = list(by_qid.values())
    set_scores: Dict[str, dict] = {}
    for label in labels:
        lqs = [v for v in variants if v.set_label == label]
        if lqs:
            set_scores[label] = score_variant_set(lqs)

    flagged = [qid for qid, sc in scores.items() if not sc["passed"]]
    nongreen = [v for v in variants if scores.get(v.qid, {}).get("band") != "green"]
    excerpt = "\n".join(set_text(l) for l in labels)
    briefings = _run_variant_briefings(run_id, excerpt, nongreen, scores)

    bands = {"green": 0, "red": 0}
    for sc in scores.values():
        bands[sc["band"]] = bands.get(sc["band"], 0) + 1
    emit(run_id, "variants_scored", {
        "scored": len(scores), **bands, "flagged": len(flagged), "rounds": round_no,
        "set_scores": {k: v["band"] for k, v in set_scores.items()},
    })
    return {
        "variants": variants, "variant_scores": scores, "set_variant_scores": set_scores,
        "variant_briefings": briefings, "variant_iteration": round_no,
    }


def variants_gate(state: Dict[str, Any]) -> Dict[str, Any]:
    """The third human gate — approve/edit/reject the scored variants (grouped by base)."""
    run_id = state["run_id"]
    variants = _as_questions(state.get("variants", []))
    scores = state.get("variant_scores", {})
    briefings = state.get("variant_briefings", {})
    set_scores = state.get("set_variant_scores", {})

    def _cp_name(cid: str) -> str:
        return _CP_NAME.get(cid, "Variant type format" if cid == "type" else cid)

    cards = []
    for v in variants:
        sc = scores.get(v.qid, {})
        failed = [
            {"id": cid, "name": _cp_name(cid),
             "category": _CP_CATEGORY.get(cid, "Question Type and Format" if cid == "type" else ""),
             "reason": sc.get("reasons", {}).get(cid, "")}
            for cid, ok in sc.get("met", {}).items() if not ok
        ]
        cards.append({
            "qid": v.qid, "set_label": v.set_label, "base_question_keys": v.base_question_keys,
            "variant_type": v.variant_type, "variant_label": _TYPE_LABEL.get(v.variant_type, v.variant_type),
            "question": v.model_dump(),
            "band": sc.get("band", "red"), "pass": sc.get("passed", False),
            "points": sc.get("points", 0), "max_points": sc.get("max_points", 25),
            "category_points": sc.get("category_points", {}), "category_min": sc.get("category_min", {}),
            "failed_checkpoints": failed, "briefing": briefings.get(v.qid, {}),
        })
    # Group by base, flagged-first within each base.
    cards.sort(key=lambda c: (c["base_question_keys"], 1 if c["pass"] else 0, c["variant_type"]))

    bases = [
        {"key": b.question_key or b.qid, "question_text": b.question_text,
         "concept": b.covers_concept or b.learning_outcome, "set_label": b.set_label,
         "options": b.options, "correct_option": b.correct_option}
        for b in _as_questions(state.get("rubric_approved", []))
    ]
    payload = {
        "gate": "variants", "cards": cards, "bases": bases, "set_scores": set_scores,
        "flagged": sum(1 for c in cards if not c["pass"]),
    }
    emit(run_id, "awaiting_human", payload)
    flush_events()   # persist the gate event before parking, so a server kill can't lose it
    decisions = interrupt(payload)
    decisions = decisions or []
    return {"variant_decisions": {d["qid"]: d for d in decisions if d.get("qid")}, "status": "running"}


def export_finalize(state: Dict[str, Any]) -> Dict[str, Any]:
    """Apply variant decisions (reject → self-learning loop), then export files + zips + report."""
    run_id, course, session = state["run_id"], state["course"], state["session"]
    variants = _as_questions(state.get("variants", []))
    base_questions = _as_questions(state.get("rubric_approved", []))
    scores = state.get("variant_scores", {})
    decisions: Dict[str, Any] = state.get("variant_decisions", {})
    set_plan = state.get("set_plan", {})
    store = app_store()

    approved_variants: List[Question] = []
    rejected_variants: List[Dict[str, Any]] = []
    promoted = list(state.get("promoted_checkpoints", []) or [])   # keep rubric-phase promotions
    edited = 0
    edited_qids: List[str] = []
    for v in variants:
        d = decisions.get(v.qid)
        action = (d or {}).get("action")
        if action == "reject":
            rejected_variants.append(v.model_dump())
            cp = _handle_rejection(run_id, store, v, scores.get(v.qid, {}), d)
            if cp:
                promoted.append(cp)
            continue
        final = v
        # "improve" (Feature 6): apply the accepted LLM rewrite (type preserved), then learn from it.
        if action == "improve" and (d or {}).get("edited"):
            cand = Question(**{**v.model_dump(), **d["edited"],
                               "qid": v.qid, "set_label": v.set_label, "variant_type": v.variant_type})
            if structural_ok(cand)[0] and validate_variant_type(cand)[0]:
                final, edited = cand, edited + 1
                edited_qids.append(v.qid)
            else:
                # The accepted rewrite no longer validates — keep the original rather than ship a
                # broken variant, but surface it so the downgrade is never silent (Item 0).
                emit(run_id, "export", {"qid": v.qid, "warn":
                     "improved variant failed re-validation — exporting the original instead"}, level="warn")
            cp = persist_improve_feedback(run_id, store, final, scores.get(v.qid, {}),
                                          (d or {}).get("feedback_text", ""))
            if cp:
                promoted.append(cp)
        approved_variants.append(final)

    # Assemble per label = approved base + approved variants → export folders + portal zips.
    # Label-neutral (Feature 9): classroom exports set_a/set_b; module exports a single "module".
    workflow = state.get("workflow", "classroom_quiz")
    exported: List[Dict[str, Any]] = []
    for label in present_labels(state):
        bases = [b for b in base_questions if b.set_label == label]
        vs = [v for v in approved_variants if v.set_label == label]
        questions = bases + vs
        if not questions:
            continue
        reading_text = (set_plan.get(label) or {}).get("text", "")
        res = export_set(course, session, label, questions, reading_text, workflow=workflow)
        zres = write_portal_zip(course, session, label,
                                {"default_new": res["default_new"], "code_analysis": res["code_analysis"]},
                                workflow=workflow)
        exported.append({
            "set": res["set"], "dir": res["dir"], "files": res["files"],
            "zip": zres["zip"], "count": res["count"],
        })

    bands = {"green": 0, "red": 0}
    for sc in scores.values():
        bands[sc.get("band", "red")] = bands.get(sc.get("band", "red"), 0) + 1
    summary = {**bands, "approved": len(approved_variants), "rejected": len(rejected_variants),
               "edited": edited, "edited_qids": edited_qids, "total": len(variants)}

    # No per-session manager_review.html is written (Feature 5.4): the manager deliverable is the
    # whole-system architecture doc (.claude/plan/06-classroom-quiz-flow.html), and per-session detail
    # lives in LangSmith traces. Per-run cost/latency comes from report._cost_stats (in-app/cost path).
    from backend.agent.events import flush_events
    flush_events()   # still flush so get_result/History read a complete event log

    emit(run_id, "export", {**summary, "exported": exported, "promoted": promoted})
    return {
        "variants": variants,
        "variants_approved": [v.model_dump() for v in approved_variants],
        "variants_rejected": rejected_variants, "variant_summary": summary,
        "exported": exported, "promoted_checkpoints": promoted, "status": "done",
    }
