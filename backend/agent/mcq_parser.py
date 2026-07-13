"""Parse the generator's MD `-END-` blocks into `Question` objects + structural validation.

The generation/refine prompts emit portal-style MD blocks (02 §6):

    TOPIC: ...
    QUESTION_KEY: ...
    QUESTION_TEXT: ...
    OPTION_1: ...
    CORRECT_OPTION: OPTION_2
    EXPLANATION: ...
    BLOOM_LEVEL: UNDERSTAND
    -END-

`parse_mcq_blocks` is tolerant of code fences and blank lines. `structural_ok` enforces the
deterministic invariants (3–5 unique options, a valid correct option, non-empty explanation) so a
malformed generation never reaches the concept-check.
"""
from __future__ import annotations

import re
from typing import List, Tuple

from backend.domain.models import Question

_KEY_LINE = re.compile(r"^([A-Z][A-Z0-9_]*?)\s*:\s*(.*)$")
_OPTION_KEY = re.compile(r"^OPTION_\d+$")
# Field keys that are single-line scalars; everything else (QUESTION_TEXT, EXPLANATION, OPTION_n)
# may span multiple lines until the next recognized key.
_SCALAR_KEYS = {
    "TOPIC", "SUB_TOPIC", "CONCEPT", "QUESTION_KEY", "BASE_QUESTION_KEYS", "CONTENT_TYPE",
    "QUESTION_TYPE", "LEARNING_OUTCOME", "CODE_LANGUAGE", "CORRECT_OPTION", "BLOOM_LEVEL",
}
# Multi-line value keys (may span lines until the next recognized key). CODE/INPUT/OUTPUT for the
# code question types (Feature 7); INPUT_1/OUTPUT_1 are the FIB_CODING spellings.
_MULTILINE_KEYS = {"QUESTION_TEXT", "CODE", "EXPLANATION", "INPUT", "OUTPUT", "INPUT_1", "OUTPUT_1"}


def _strip_fences(text: str) -> str:
    return "\n".join(ln for ln in text.splitlines() if not ln.strip().startswith("```"))


def _block_to_question(block: str, set_label: str) -> Question | None:
    fields: dict[str, str] = {}
    options: dict[str, str] = {}
    cur_key: str | None = None
    for raw in block.splitlines():
        m = _KEY_LINE.match(raw.strip())
        if m and (m.group(1) in _SCALAR_KEYS or _OPTION_KEY.match(m.group(1))
                  or m.group(1) in _MULTILINE_KEYS):
            key, val = m.group(1), m.group(2)
            cur_key = key
            if _OPTION_KEY.match(key):
                options[key] = val
            else:
                fields[key] = val
        elif cur_key:  # continuation line of a multi-line field
            if _OPTION_KEY.match(cur_key):
                options[cur_key] = (options[cur_key] + "\n" + raw).strip()
            else:
                fields[cur_key] = (fields.get(cur_key, "") + "\n" + raw).strip()

    qtype = fields.get("QUESTION_TYPE", "MULTIPLE_CHOICE").strip()
    # Option-less code types (CODE_ANALYSIS_TEXTUAL, FIB_CODING) answer via OUTPUT, not options.
    optionless = qtype in Question.OPTIONLESS_CODE_TYPES
    if not fields.get("QUESTION_TEXT"):
        return None
    if not options and not optionless:
        return None
    # INPUT_1/OUTPUT_1 (FIB) and INPUT/OUTPUT (textual) are the same answer slots.
    code_input = fields.get("INPUT", fields.get("INPUT_1", "")).strip()
    expected_output = fields.get("OUTPUT", fields.get("OUTPUT_1", "")).strip()
    return Question(
        set_label=set_label,
        covers_concept=fields.get("CONCEPT", ""),
        topic=fields.get("TOPIC", ""),
        sub_topic=fields.get("SUB_TOPIC", ""),
        concept=fields.get("CONCEPT", ""),
        question_key=fields.get("QUESTION_KEY", ""),
        base_question_keys=fields.get("BASE_QUESTION_KEYS", "NA"),
        question_text=fields.get("QUESTION_TEXT", "").strip(),
        content_type=fields.get("CONTENT_TYPE", "MARKDOWN"),
        question_type=qtype,
        learning_outcome=fields.get("LEARNING_OUTCOME", ""),
        code=fields.get("CODE", "NA"),
        code_language=fields.get("CODE_LANGUAGE", "NA"),
        options={k: v.strip() for k, v in sorted(options.items())},
        correct_option=fields.get("CORRECT_OPTION", "").strip(),
        explanation=fields.get("EXPLANATION", "").strip(),
        bloom_level=fields.get("BLOOM_LEVEL", "UNDERSTAND").strip(),
        code_input=code_input,
        expected_output=expected_output,
    )


def parse_mcq_blocks(text: str, set_label: str) -> List[Question]:
    """Split on `-END-` and parse each block into a Question (skips unparseable blocks)."""
    clean = _strip_fences(text)
    questions: List[Question] = []
    for block in clean.split("-END-"):
        if not block.strip():
            continue
        q = _block_to_question(block, set_label)
        if q is not None:
            questions.append(q)
    return questions


def parse_one_block(block: str, set_label: str) -> Question | None:
    """Parse a single MD block (no `-END-`) into a Question — used for streamed, per-block reveal."""
    if not block.strip():
        return None
    return _block_to_question(_strip_fences(block), set_label)


def render_code_fields(q: Question) -> str:
    """The CODE block to feed a rewriter (refine / rubric-optimize) for a code question, so the
    rewrite can reproduce the snippet instead of dropping it and failing `structural_ok`. Empty for
    a text question. Mirrors improve.py's `_render_question` code block (Feature 7/8)."""
    if not q.is_code_type:
        return ""
    block = f"QUESTION_TYPE: {q.question_type}\nCODE:\n{q.code}\nCODE_LANGUAGE: {q.code_language}\n"
    if q.is_optionless:
        in_key, out_key = ("INPUT_1", "OUTPUT_1") if q.question_type == "FIB_CODING" else ("INPUT", "OUTPUT")
        block += f"{in_key}: {q.code_input}\n{out_key}: {q.expected_output}\n"
    return block


_INLINE_BLANK = re.compile(r"<InlineBlank>\s*(.+?)\s*</InlineBlank>", re.DOTALL)


def _code_ok(q: Question) -> bool:
    return q.has_code   # single source of truth (Question.has_code)


def structural_ok(q: Question) -> Tuple[bool, str]:
    """Deterministic validity. Branches by question_type; the MULTIPLE_CHOICE path is unchanged.

    Option-less code types (CODE_ANALYSIS_TEXTUAL, FIB_CODING) are validated against CODE + OUTPUT
    instead of options (Feature 7).
    """
    if not q.question_text.strip():
        return False, "empty question text"

    # ── Option-less code types ──────────────────────────────────────────────────
    if q.question_type == "CODE_ANALYSIS_TEXTUAL":
        if not _code_ok(q):
            return False, "code-analysis textual must include a CODE snippet"
        if not q.expected_output.strip():
            return False, "code-analysis textual must include an OUTPUT (answer key)"
        if not q.explanation.strip():
            return False, "empty explanation"
        return True, ""
    if q.question_type == "FIB_CODING":
        if not _code_ok(q):
            return False, "fill-in-the-blank coding must include a CODE snippet"
        blanks = _INLINE_BLANK.findall(q.code or "")
        if len(blanks) != 1 or not blanks[0].strip():
            return False, "FIB_CODING must contain exactly one non-empty <InlineBlank>…</InlineBlank>"
        if not q.expected_output.strip():
            return False, "FIB_CODING must include an OUTPUT (expected result after filling the blank)"
        return True, ""

    # ── Options-based types (MULTIPLE_CHOICE, MORE_THAN_ONE_…, CODE_ANALYSIS[_MULTIPLE_CHOICE]) ──
    opts = q.options
    if not (3 <= len(opts) <= 5):
        # True/False is a legitimate 2-option shape
        if not (len(opts) == 2 and set(v.strip().lower() for v in opts.values()) == {"true", "false"}):
            return False, f"expected 3-5 options, got {len(opts)}"
    values = [v.strip().lower() for v in opts.values()]
    if len(set(values)) != len(values):
        return False, "duplicate options"
    correct = [c.strip() for c in q.correct_option.split(",") if c.strip()]
    if not correct or any(c not in opts for c in correct):
        return False, f"correct_option {q.correct_option!r} not among options"
    if q.question_type in ("MULTIPLE_CHOICE", "CODE_ANALYSIS", "CODE_ANALYSIS_MULTIPLE_CHOICE") and len(correct) != 1:
        return False, "single-select must have exactly one correct option"
    # Code MC must actually show its code.
    if q.question_type in ("CODE_ANALYSIS", "CODE_ANALYSIS_MULTIPLE_CHOICE") and not _code_ok(q):
        return False, "code-analysis MC must include a CODE snippet"
    if not q.explanation.strip():
        return False, "empty explanation"
    return True, ""
