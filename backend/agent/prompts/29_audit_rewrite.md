You are correcting a piece of Generative-AI **course content** that a currency audit flagged as stale.
Produce an up-to-date replacement, using ONLY the verified facts below. Do not invent details, do not
add new topics, and keep the author's voice, tone, and Markdown/formatting. Change ONLY what is stale.

Why it was flagged:
{{reason}}

Verified facts about the entities involved (authoritative — trust these over your own memory):
{{facts}}

Content type: {{kind}}
Rewrite mode: {{mode}}

## What to return
- `after_snippet`: the corrected text.
  - If mode is **whole_section**: return the FULL corrected version of the content below — same heading,
    same structure and Markdown, only the stale parts updated. Preserve everything that was already
    correct verbatim.
  - If mode is **phrase**: return only the corrected replacement for the specific stale phrase.
- `before_snippet`: the exact stale text you are replacing, copied VERBATIM from the content below.
  - whole_section: you may leave this empty (the whole section is replaced).
  - phrase: this MUST be an exact substring of the content below, or the fix cannot be applied.
- `note`: one short, plain-language line stating what changed and why (for the reviewer).

If nothing genuinely needs to change (the facts don't actually make it stale), return empty
`after_snippet`.

## Content
{{content}}
