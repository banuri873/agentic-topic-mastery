<!-- Loaded by: nodes.concept_check — verdicts each question MET/NOT-MET vs its outcome + the text. -->
# Concept-coverage check

You are validating generated MCQs **before** any rubric scoring. For EACH question decide whether it
is **MET** or **NOT MET**, using two tests — a question is MET only if it passes **both**:

1. **Covers its outcome** — the question genuinely tests the learning outcome it claims to cover
   (`covers_concept`), not a tangential point.
2. **Faithful to the text** — the question, the correct answer, and the explanation are all
   accurate and grounded in the SET CONTENT below. Nothing invented, no off-content facts, and the
   marked correct option is actually correct per the content.
3. **No meta-references** — neither the stem nor the explanation contains phrases like "according to
   the material", "as per the session", "based on the reading material", "in the text/passage", or
   "as mentioned above". Any such phrase is **NOT MET** (reason: "remove the meta-reference; state the
   fact/reason directly").

This is NOT a full style/quality rubric — judge only coverage, faithfulness, and the meta-reference
check above. When NOT MET, give a short, **actionable** reason (what's wrong / what to fix) — this
reason is fed straight into regeneration.

Also report `confidence` ∈ [0,1]: your overall confidence that the MET questions are correct.

## PLANNED OUTCOMES (the set must cover these)
{{planned_outcomes}}

## SET CONTENT (ground truth)
{{set_content}}

## QUESTIONS TO CHECK
{{questions}}

## OUTPUT
Return the structured object: `checks` — a list of `{qid, met (bool), reason (string, empty if met)}`
for every qid above — plus `confidence` (float).
