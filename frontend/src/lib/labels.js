// Human-readable labels for question-format codes shown in the UI. The practice summary counts
// questions by `variant_type || question_type` (backend: agent/practice.py), which mixes UPPER_SNAKE
// question types (MULTIPLE_CHOICE) with short variant suffixes (fill, multi, sb_two) — cryptic when
// shown raw. Mirrors backend/agent/variants.py `_TYPE_LABEL` + the portal QUESTION_TYPE names.
const TYPE_LABELS = {
  // question_type (portal) values
  MULTIPLE_CHOICE: "Multiple choice",
  MORE_THAN_ONE_MULTIPLE_CHOICE: "Multi-select",
  CODE_ANALYSIS_MULTIPLE_CHOICE: "Code analysis (MC)",
  CODE_ANALYSIS_TEXTUAL: "Code output (free-text)",
  FIB_CODING: "Fill-in-the-blank coding",
  // variant_type suffixes (agent/variants.py)
  v2: "Standard multiple choice",
  fill: "Fill in the blank",
  tf_true: "True/False",
  tf_false: "True/False",
  sb_two: "Statement-based",
  multi: "Multiple correct",
  all: "All of the given options",
  none: "None of the given options",
  match: "Match the following",
  co: "Code output (MC)",
  cotf: "Code output (True/False)",
  cerr: "Code error (MC)",
  cfix: "Code fix (MC)",
  cfun: "Code functionality (MC)",
  clogic: "Code logic (MC)",
  ctxt: "Code output (free-text)",
  cfib: "Fill-in-the-blank coding",
};

// Map a format code to a readable label; unknown codes fall back to a de-underscored, sentence-cased form.
export function typeLabel(code) {
  if (!code) return "";
  if (TYPE_LABELS[code]) return TYPE_LABELS[code];
  const s = code.replace(/_/g, " ").toLowerCase();
  return s.charAt(0).toUpperCase() + s.slice(1);
}
