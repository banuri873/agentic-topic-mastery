<!-- Loaded by: nodes.refine — rewrites ONLY the not-met questions, preserving their QUESTION_KEY. -->
# Refine the questions that failed the concept check

The questions below FAILED concept-coverage review. Rewrite **each** to fix the cited problem while
keeping it grounded in the SET CONTENT. Preserve each question's `QUESTION_KEY` exactly (so it
replaces the original in place) and keep it testing the **same learning outcome**.

For each failed question you are given the reason it failed — address that reason directly:
- "doesn't cover the outcome" → re-aim the question at the stated outcome.
- "not faithful / wrong answer / off-content" → fix the stem, options, correct option, or explanation
  so they match the content exactly.

Obey every FEEDBACK RULE. Do not touch questions that passed (they are not listed).

The `EXPLANATION` must state directly why the correct option is correct — do NOT use phrases like
"as per the session", "according to the reading material", or "based on the material".

## FEEDBACK RULES (learned from past review)
{{feedback_rules}}

## SET CONTENT (ground truth)
{{set_content}}

## FAILED QUESTIONS + REASONS
{{not_met_questions}}

**Code questions:** if an input question carries a `QUESTION_TYPE` other than `MULTIPLE_CHOICE` and a
`CODE:` field, keep that exact `QUESTION_TYPE` and reproduce the `CODE` snippet (in its language); the
code must stay present and must not reveal the answer. Option-less code types (`CODE_ANALYSIS_TEXTUAL`,
`FIB_CODING`) have NO options — keep their `OUTPUT`/`OUTPUT_1` answer field instead.

## OUTPUT — one corrected MD block per failed question, each ending with `-END-`, SAME QUESTION_KEY
Use the exact same MD field format as generation (TOPIC … `-END-`). Return only the rewritten blocks.
