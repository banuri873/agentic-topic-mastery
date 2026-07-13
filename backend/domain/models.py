"""Domain models for the agentic generation phase (Feature 3).

These are the data shapes that flow through the LangGraph workflow and across the API/SSE
boundary. Kept deliberately small — only what split → plan → generate → concept-check → refine →
human-accept needs. The 30-checkpoint rubric models live in `domain/rubric_seed.py` (next phase).
"""
from __future__ import annotations

from typing import ClassVar, Dict, List, Literal, Optional, Set
from uuid import uuid4

from pydantic import BaseModel, Field


class Question(BaseModel):
    """One generated MCQ. Mirrors the portal MD `-END-` block fields (02 §6).

    `qid` is our stable internal id (regenerate preserves it). `question_key` is the human
    key from the MD. `covers_concept` is the planned learning outcome this question targets —
    it is how concept-check maps a question back to the outcome it must satisfy.
    """
    qid: str = Field(default_factory=lambda: str(uuid4()))
    set_label: str = ""                 # "set_a" | "set_b" — which half it belongs to
    covers_concept: str = ""            # the planned outcome this question targets

    topic: str = ""
    sub_topic: str = ""
    concept: str = ""
    question_key: str = ""
    base_question_keys: str = "NA"
    variant_type: str = ""              # "" for a base question; e.g. "tf_true"|"fill"|"multi" for a variant (Feature 5)
    question_text: str = ""
    content_type: str = "MARKDOWN"
    question_type: str = "MULTIPLE_CHOICE"
    learning_outcome: str = ""
    code: str = "NA"
    code_language: str = "NA"
    options: Dict[str, str] = Field(default_factory=dict)   # OPTION_1..OPTION_n
    correct_option: str = ""            # "OPTION_2" or "OPTION_1, OPTION_3" (multi)
    explanation: str = ""
    bloom_level: str = "UNDERSTAND"

    # Code question types (Feature 7) — option-less shapes carry an INPUT/OUTPUT answer instead.
    # Defaulted empty so non-code questions serialize exactly as before.
    code_input: str = ""                # INPUT / INPUT_1 (stdin for the snippet; usually blank)
    expected_output: str = ""           # OUTPUT / OUTPUT_1 — the answer key for textual/fib types

    # Pipeline status (not exported)
    eligible_for_rubric: bool = False   # set once met by concept-check
    needs_attention: bool = False       # still failing after the refine cap

    # Question types that carry a CODE snippet (Feature 7). The option-less ones
    # (CODE_ANALYSIS_TEXTUAL, FIB_CODING) answer via `expected_output`, not `options`.
    CODE_TYPES: ClassVar[Set[str]] = {
        "CODE_ANALYSIS", "CODE_ANALYSIS_MULTIPLE_CHOICE", "CODE_ANALYSIS_TEXTUAL", "FIB_CODING",
    }
    OPTIONLESS_CODE_TYPES: ClassVar[Set[str]] = {"CODE_ANALYSIS_TEXTUAL", "FIB_CODING"}

    @property
    def is_code_type(self) -> bool:
        return self.question_type in self.CODE_TYPES

    @property
    def is_optionless(self) -> bool:
        return self.question_type in self.OPTIONLESS_CODE_TYPES

    @property
    def has_code(self) -> bool:
        """True when a real CODE snippet is present (not the 'NA' sentinel). Single source of truth
        for the check that was otherwise hand-rolled across parser/export/variants."""
        return bool((self.code or "NA").strip()) and (self.code or "NA").strip().upper() != "NA"


class SetPlan(BaseModel):
    """One half of the session: the verbatim text of its sections + its topics/outcomes.

    `section_idx` are indices into the ordered `assemble.sections` list. `text` is the
    verbatim concatenation of exactly those sections, so set_a.text + set_b.text reproduces
    the entire session — the split partitions the full reading material, never samples it.
    """
    set_label: str                      # "set_a" | "set_b"
    section_idx: List[int] = Field(default_factory=list)
    text: str = ""                      # verbatim full text of this set's sections
    topics: List[str] = Field(default_factory=list)
    outcomes: List[str] = Field(default_factory=list)   # planned learning outcomes (count = #questions)


class OutcomeCheck(BaseModel):
    """Concept-check verdict for one question: does it cover its outcome AND match the text?"""
    qid: str
    met: bool = False
    reason: str = ""                    # one-line reason when not met (drives refine + feedback)


class HumanDecision(BaseModel):
    """A reviewer's action at the accept gate."""
    qid: str
    action: Literal["accept", "improve", "drop"]   # "improve" = feedback → LLM rewrite → memory (Feature 6)
    edited: Optional[Question] = None   # the accepted rewrite (for action == "improve")
    reason: str = ""                    # why dropped (feeds generic feedback)
    feedback_text: str = ""             # the improve feedback (feeds generic feedback)


# ── Rubric phase (Feature 4) ─────────────────────────────────────────────────────

class CriticScore(BaseModel):
    """One question's rubric verdict. The LLM returns only `met`/`reasons`; the rest is computed
    by `domain.scoring.score_question` (deterministic Python), so the model never does arithmetic.
    """
    qid: str = ""
    scope: str = "per_question"
    met: Dict[str, bool] = Field(default_factory=dict)       # {checkpoint_id: bool}
    reasons: Dict[str, str] = Field(default_factory=dict)    # {checkpoint_id: why} (not-met only)
    category_points: Dict[str, int] = Field(default_factory=dict)
    category_max: Dict[str, int] = Field(default_factory=dict)
    category_min: Dict[str, int] = Field(default_factory=dict)
    points: int = 0
    max_points: int = 0
    band: str = "red"                   # green | red  (strict: any unmet checkpoint → red)
    passed: bool = False                # ('pass' is a Python keyword → 'passed')


class RubricDecision(BaseModel):
    """A reviewer's action at the rubric gate."""
    qid: str
    action: Literal["approve", "improve", "reject"]   # "improve" = feedback → LLM rewrite → memory (Feature 6)
    edited: Optional[Question] = None           # the accepted rewrite (for action == "improve")
    rejection_reasons: List[str] = Field(default_factory=list)   # short reason codes/labels
    feedback_text: str = ""                     # free-text note (feeds the category rule)


class VariantDecision(BaseModel):
    """A reviewer's action at the variants gate (Feature 5). Same shape as RubricDecision —
    each decision targets one variant (by its qid); the feedback loop is shared."""
    qid: str
    action: Literal["approve", "improve", "reject"]   # "improve" = feedback → LLM rewrite → memory (Feature 6)
    edited: Optional[Question] = None           # the accepted rewrite (for action == "improve")
    rejection_reasons: List[str] = Field(default_factory=list)
    feedback_text: str = ""
