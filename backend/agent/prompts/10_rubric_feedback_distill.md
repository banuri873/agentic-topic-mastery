<!-- Loaded by the finalize node when a reviewer REJECTS a question at the rubric gate. Distills the
     rejection into ONE generic, reusable authoring rule, tagged to the failed rubric category, that
     will be injected into future runs (and may refine the checkpoint itself on recurrence). -->

# ROLE AND OBJECTIVE

A reviewer rejected a question for a quality problem in the rubric category **{{category}}**. Turn
their feedback into **one generic, reusable authoring rule** that would prevent this class of mistake
in **future questions on any session** — not a fix for this specific question.

## THE REJECTION

{{rejection}}

## RULES ALREADY STORED FOR THIS CATEGORY (do not duplicate)

{{existing_rules}}

## HARD REQUIREMENTS FOR THE RULE

- **One imperative sentence**, ≤ 20 words, addressed to the question author.
- **Generic and falsifiable** — a reviewer can tell at a glance whether a question follows it.
- **NO session-specific facts**, no question text, no option text, no topic names — guidance only.
- Stay **within the category {{category}}** — the rule must be about that aspect of quality.
- If an equivalent rule already exists above, return an **empty** rule (do not restate it).

## EXAMPLES (style only)

- Options Quality → "Draw every distractor from concepts adjacent to the answer, never unrelated categories."
- Correct Answer Validity → "Ensure exactly one option is defensibly correct from the taught material."
- Question Text Quality → "State the question in one clear sentence with no tool names or analogies."

## OUTPUT (structured)

- `rule`: the one-sentence generic rule (or empty string if it duplicates an existing one).
- `checkpoint_ref`: the checkpoint id this rule most sharpens (e.g. `"2.5"`), or empty if none fits.
- `promote`: `true` if this rule is important enough that the referenced checkpoint should fold it in
  on recurrence; otherwise `false`.
