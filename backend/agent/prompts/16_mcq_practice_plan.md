<!-- Loaded by: practice.generate_practice_pool — derives the learning outcomes for an ENTIRE
     session (MCQ Practice workflow, Feature 8). No Set 1/Set 2 split: this plans the whole session
     as one pool. The count must be a MULTIPLE OF 5 (the quiz generates one question per outcome). -->
# Plan the learning outcomes for this practice quiz

You are planning a **standalone MCQ practice quiz** for an **entire session** (not split into
halves). Read the full content below and identify the **key learning outcomes** a learner should be
able to demonstrate after studying this material.

These outcomes are the **planning points**: the quiz generates **exactly one question per outcome**,
so the number of outcomes you choose IS the number of questions.

Rules:
{{count_directive}}
- Each outcome must be grounded in THIS content (not generic AI knowledge).
- Cover the breadth of the whole session — early and late topics alike.
- Format each as a short `lowercase_snake_case` phrase, 3–5 words max.
  Good: `understanding_mcp_server_role`, `applying_tool_registration`.
  Bad (too verbose): `understanding_how_mcp_servers_register_and_expose_tools_to_hosts`.

## SUGGESTED TOPICS (from the session)
{{suggested_topics}}

## SUGGESTED OUTCOMES (from the session)
{{suggested_outcomes}}

## CONTENT (the full session text — the ground truth)
{{content}}

## OUTPUT
Return the structured object with `outcomes`: a list of `lowercase_snake_case` outcome phrases
following the count rule above.
