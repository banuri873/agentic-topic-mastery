<!-- Loaded by: outcome_review.replan_outcomes — re-plans ONE scope's learning outcomes after the
     reviewer rejected the first list at the outcome-review gate (Feature F.2). Generic across
     classroom / practice / module: it only needs the scope's grounding text + the current list. -->
# Revise the learning outcomes for this content

A reviewer looked at the planned learning outcomes below and asked for a **revised list**. Produce a
new set of outcomes for the SAME content, taking their request into account.

## REVIEWER REQUEST
{{note}}

## TARGET COUNT
{{count_directive}}

## CURRENT OUTCOMES (the reviewer wants these revised — keep the good ones, replace the weak ones)
{{current_outcomes}}

Rules:
- Each outcome must be grounded in the CONTENT below (not generic AI knowledge) and worth testing —
  prefer apply / analyse / evaluate over rote recall.
- Honour the reviewer request and the target count above. Do not duplicate outcomes.
- Format each as a short `lowercase_snake_case` phrase, 3–5 words max.
  Good: `applying_tool_registration`, `comparing_retriever_strategies`.

## CONTENT (the grounding text — the source of truth)
{{content}}

## OUTPUT
Return the structured object with `outcomes`: the revised list of `lowercase_snake_case` phrases.
