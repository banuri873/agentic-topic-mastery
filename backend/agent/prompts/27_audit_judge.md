You are auditing Generative-AI COURSE CONTENT for currency. For each item below, decide whether the
content is still accurate/up-to-date, using the pre-established facts about the entities it mentions.
You do NOT have web access here — judge only from the item text + the entity facts + the lessons.

## Verdicts (one per item)
- **correct** — the content is up to date. This INCLUDES content that already acknowledges a change
  (e.g. it says "X is deprecated, use Y" — that is correct/accurate).
- **incorrect** — the content presents something stale as current: it tells the learner to use a
  deprecated tool/model/API, states an outdated fact, or teaches a superseded approach as the norm.
  Give the reason (what is stale + what the fact says).
- **uncertain** — the entity facts don't settle it, or the item's correctness genuinely can't be
  determined from what's provided. Do not guess.

Be usage-aware: a deprecated entity is only a problem if the content **relies on it as the current way**.
A passing mention, a historical note, or an explicit "this is now deprecated" is `correct`.

## Established entity facts (verified against docs)
{{entity_facts}}

## Learned review lessons (apply these — they encode past reviewer corrections)
{{lessons}}

## Items to judge
{{items}}

For each item id return: `status` (correct/incorrect/uncertain), `reason`, and the `entities` it
hinged on. Write the `reason` in **plain, non-technical language** — one sentence a course reviewer
understands at a glance (what is stale + what it should say). Required when incorrect/uncertain.
