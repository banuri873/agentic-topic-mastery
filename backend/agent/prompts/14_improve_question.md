<!-- Loaded by: improve.improve_question — rewrites ONE question from a reviewer's free-text feedback,
     preserving its QUESTION_KEY (and its variant type/format). Feature 6. -->
# Improve one question from reviewer feedback

A human reviewer wants the question below improved. Rewrite it so it **directly satisfies their
FEEDBACK**, while staying grounded in the SET CONTENT and testing the **same learning outcome**.
Preserve the question's `QUESTION_KEY` exactly (so it replaces the original in place).

Rules:
- Address the REVIEWER FEEDBACK directly — that is the entire point of this rewrite.
- Stay faithful to the SET CONTENT (ground truth). Never invent facts.
- Keep the same learning outcome / concept; keep exactly one correct option unless the type says otherwise.
- The `EXPLANATION` must state directly why the correct option is correct — do NOT use phrases like
  "as per the session", "according to the reading material", or "based on the material".
- {{type_constraint}}
- Obey every FEEDBACK RULE below.

## FEEDBACK RULES (learned from past review)
{{feedback_rules}}

## SET CONTENT (ground truth)
{{set_content}}

## CURRENT QUESTION
{{question}}

## REVIEWER FEEDBACK (what to improve)
{{feedback}}

## OUTPUT — exactly ONE corrected MD block ending with `-END-`, SAME QUESTION_KEY
Use the exact same MD field format as generation (TOPIC … `-END-`). Return only the single rewritten block.
If the CURRENT QUESTION carries a `CODE` field, keep it a code question: preserve `QUESTION_TYPE`,
emit the `CODE` (in the same `CODE_LANGUAGE`, not in backticks, not revealing the answer), and for
`CODE_ANALYSIS_TEXTUAL`/`FIB_CODING` emit the `INPUT`/`OUTPUT` (or `INPUT_1`/`OUTPUT_1`) answer fields
instead of options.
