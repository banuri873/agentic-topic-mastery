<!-- Loaded by: module.generate_module — called ONCE PER SELECTED SESSION (Feature 9). Picks the most
     important, assessment-worthy concepts FROM THIS ONE session; one base question is authored per
     concept, so the concepts you choose ARE this session's base questions. Per-session floor is
     enforced ({{min_count}}); there is no upper cap. -->
# Select the assessment concepts for ONE session of a module quiz

You are planning part of a **module-level assessment**. The content below is **one session** of that
module. Read it and choose the **most important concepts a learner must be able to demonstrate** after
studying THIS session — these become the session's base questions.

This is a **summative assessment**, not a recall drill. Choose concepts that are worth testing at an
**application / analysis / evaluation** level (using a concept, reasoning about a scenario, comparing
trade-offs) — **not** trivial facts, definitions, or anything answerable by rote memory.

Rules:
- Pick **at least {{min_count}}** concepts from this session. If the session is rich, pick **more** —
  there is **no upper cap and no rounding**. Cover the session's genuinely quiz-worthy depth; do not pad
  with trivia just to hit the floor, and do not under-cover important material.
- Each concept must be **grounded in THIS session's content** below (not generic AI knowledge), and must
  be **assessable beyond recall** — prefer "apply / analyse / evaluate" concepts over "define / list".
- Drop trivial, redundant, or definition-only concepts. The suggested outcomes below are hints from this
  session — keep the important ones, add any the content clearly warrants, and discard the weak ones.
- Format each as a short `lowercase_snake_case` phrase, 3–5 words max.
  Good: `applying_tool_registration`, `comparing_retriever_strategies`, `debugging_chain_failures`.
  Bad (recall-only): `definition_of_langchain`. Bad (too verbose): `understanding_how_mcp_servers_register_tools`.

## SESSION
{{session_title}}

## SUGGESTED OUTCOMES (hints from this session — keep the important, assessable ones)
{{session_outcomes}}

## CONTENT (this session's text — the ground truth)
{{content}}

## OUTPUT
Return the structured object with `outcomes`: this session's list of `lowercase_snake_case` concept
phrases (**at least {{min_count}}**, no upper cap). One base question is authored per concept.
