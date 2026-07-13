<!-- Loaded by: nodes.split — divides the WHOLE session into two coherent halves at a section seam. -->
# Split a session into two coherent halves

You are organizing a reading session into **two parts (Set A and Set B)** for two short quizzes.

The session is an ORDERED list of sections (each already a verbatim slice of the reading material).
You must choose a single **seam** — the index of the first section that belongs to Set B — so that:

- **Set A = sections 0 .. seam_index-1**, **Set B = sections seam_index .. end**.
- The seam falls at a **natural topic boundary** (don't cut a topic in half).
- Both parts are non-trivial (each gets at least one section; aim for a roughly balanced, coherent
  division, but coherence wins over exact balance).
- **Every section is covered** — together the two parts are the entire session. You only pick where
  to cut; you never drop or rewrite sections.

Also split the work conceptually:
- Assign each part a short list of **topics** (from the section headings it contains).
- Distribute the **course outcomes** below to whichever part covers them (an outcome may go to the
  part whose sections teach it; if unsure, place it where it best fits — every outcome should land
  in exactly one part).

## SESSION: {{session_title}}

## SECTIONS (ordered; index · heading · snippet)
{{sections}}

## COURSE OUTCOMES (distribute across the two parts)
{{course_outcomes}}

## OUTPUT
Return the structured object: `seam_index` (int), and for each of `set_a` and `set_b` a list of
`topics` and a list of `outcomes`. Do not include section text — just the seam and the topic/outcome
assignment.
