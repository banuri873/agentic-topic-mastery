<!-- Loaded by: nodes.plan — derives the key learning outcomes for ONE set (the planning points). -->
# Plan the learning outcomes for {{set_label}}

You are planning a short quiz for **one half of a session**. Read the content below and identify the
**key learning outcomes** a learner should demonstrate after studying this material.

These outcomes are the **planning points**: the quiz will generate **exactly one question per
outcome**, so the number of outcomes you choose IS the number of questions.

Rules:
{{count_directive}}
- Each outcome must be grounded in THIS content (not generic AI knowledge).
- Format each as a short `lowercase_snake_case` phrase, 3–5 words max.
  Good: `understanding_mcp_server_role`, `applying_tool_registration`.
  Bad (too verbose): `understanding_how_mcp_servers_register_and_expose_tools_to_hosts`.
- Cover the suggested topics/outcomes below where the content supports them, but you are the final
  judge of the real outcome list.

## SUGGESTED TOPICS (from the split)
{{set_topics}}

## SUGGESTED OUTCOMES (from the split)
{{set_outcomes}}

## CONTENT (this set's full text — the ground truth)
{{set_content}}

## OUTPUT
Return the structured object with `outcomes`: a list of `lowercase_snake_case` outcome phrases.
