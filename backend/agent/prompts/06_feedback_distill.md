<!-- Loaded by: nodes.feedback — distills failure reasons into GENERIC one-sentence authoring rules. -->
# Distill generic authoring rules from this run's failures

Below are the reasons questions failed the concept check this run, plus reasons a human reviewer
edited or deleted questions. Turn the **recurring patterns** into a few **generic, reusable authoring
rules** that would prevent this class of mistake in **future runs on any session**.

Hard requirements:
- Each rule is **one sentence**, generic and generalizable.
- **NO session-specific facts, topics, question text, or content** — only authoring guidance.
  Good: "Draw distractors from concepts adjacent to the correct answer, never unrelated categories."
  Bad: "MCP servers expose tools to hosts" (that's a session fact, not a rule).
- Emit only rules supported by a **recurring** pattern; if nothing recurs, return an empty list.
- A handful at most (≤5). Deduplicate.

## CONCEPT-CHECK NOT-MET REASONS
{{not_met_reasons}}

## HUMAN EDIT / DELETE REASONS
{{human_reasons}}

## OUTPUT
Return the structured object `rules`: a list of generic one-sentence rule strings (possibly empty).
