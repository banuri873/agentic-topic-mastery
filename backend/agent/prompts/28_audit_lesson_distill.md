A human reviewer DISAGREED with the audit agent's currency judgments below. Turn each disagreement
into a **generic, reusable one-sentence rule** that would prevent the same mistake next time — for ANY
session, not just this one. Do not restate the specific item; extract the underlying principle.

Good lessons (generic, actionable):
- "Treat a model still listed on the provider's active-models page as current, even if community posts
  call it 'legacy'."
- "Content that explicitly says a tool is deprecated and points to the replacement is CORRECT, not
  incorrect."
- "Require an official deprecation notice before marking an API 'deprecated'; a changed tutorial is not
  enough."

Avoid item-specific, non-transferable statements (e.g. "Question 3 about gpt-4 is fine").

## Disagreements (agent verdict → reviewer's correction + reason)
{{disagreements}}

Return a list of `lessons` (each a single generic sentence). Merge near-duplicates into one. Return an
empty list if no transferable rule can be drawn.
