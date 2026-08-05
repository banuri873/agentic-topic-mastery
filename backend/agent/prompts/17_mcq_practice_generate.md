<!-- Loaded by: practice.generate_practice_pool — the MCQ Practice generator (Feature 8). Unlike the
     classroom generator (03), there are NO variants downstream, so the VARIED CONTENT TYPES are
     authored directly here as standalone base questions. Emits portal `-END-` blocks that
     mcq_parser reads; field KEYS and order are exact — the JSON/zip conversion depends on them. -->

# ROLE AND OBJECTIVE

Act as a Technical Instructional Designer building a **standalone MCQ practice quiz** for an entire
session. Produce **exactly {{question_count}} questions — one per learning outcome listed below, in
order** — and **spread them across the allowed CONTENT TYPES** so the quiz is varied (not all plain
multiple choice). Each question is **standalone** (no variants, no base/child linkage).

Every question, its options, and its explanation must be universally technically correct and grounded
ONLY in the reading material. Someone who understood the material should answer correctly **without
seeing the options**.

**MANDATORY — no meta-references to the source.** Neither the stem NOR the explanation may contain
phrases like "according to the material", "as per the session", "based on the reading material", "in
the text/passage", or "as mentioned above". State every fact and reason **directly**.

**MANDATORY — test understanding, not rote memorization.** Never ask students to recall which value
goes in which field/slot of a table, the exact ordering of items, or arbitrary facts/labels. Ask
*why / how / what happens / which applies*, not bare recall.

**MANDATORY — vary the question form & keep stems short.** Mostly direct conceptual questions ("Why
does …?", "Which best describes …?", "What happens when …?"); use a short scenario for only one or two
questions where it genuinely sharpens the concept. Do NOT open stem after stem with "A team is…", "A
developer is…", "A company wants…" — that formulaic persona wrapper is a defect. One sentence where
possible (two at most), under ~30 words, no backstory.

**MANDATORY — grounded, never out-of-context.** Ask only what the reading material **explicitly
states**. If it merely lists or names something without explaining it, do NOT ask what it "indicates"
or "means" beyond the text; never require outside/general knowledge.

## LEARNING OUTCOMES (one question each, in order; set `CONCEPT`/`LEARNING_OUTCOME` to the outcome)
{{learning_outcomes}}

## PREREQUISITE CONTEXT — WHAT STUDENTS ALREADY LEARNED (grounding, NOT a test target)
Students taking this quiz have already completed the prerequisite sessions summarised below. Treat all
of it as **already known**, and let it shape the questions:
- **Assume this knowledge** — build questions that go *beyond* it; never spend a question re-checking a
  prerequisite concept, and never write a question whose correct answer is merely one of these prior concepts.
- **For CODE questions especially:** you may freely use this already-learned syntax, APIs, libraries and
  patterns in the stem, code, and options **without explaining or defining them** — as if the student
  already knows them. Prefer questions that make the student *apply, trace, debug, or extend* that prior
  syntax inside THIS session's new material, rather than recall it.
- If this section says "(none)", treat the session as foundational and generate normally.

{{prerequisite_context}}

## CONTENT TYPES TO USE (distribute the {{question_count}} questions across these)
Rotate through these text types so each appears roughly evenly across the quiz:
{{text_types}}

{{code_types_block}}

## HOW TO ASSIGN A TYPE TO EACH QUESTION
- Go outcome by outcome. Assign each a content type by **cycling through the list above** (type 1 to
  the 1st outcome, type 2 to the 2nd, … wrapping around), but you may swap an assignment when an
  outcome is a poor fit for a type (e.g. force a non-code outcome onto a code type) — pick the next
  best type instead. Aim for an even spread.
- Set `QUESTION_KEY` to `q01_<suffix>`, `q02_<suffix>`, … using the **suffix shown for the chosen
  type** as the final token (e.g. `q03_match`, `q07_cfib`). Keys must be unique.
- `BASE_QUESTION_KEYS` is always `NA`.
- Set `QUESTION_TYPE` to the value required by the chosen type (default `MULTIPLE_CHOICE`; see the
  per-type rules below).

## FEEDBACK RULES (learned from past reviews — obey every one)
{{feedback_rules}}

## MECHANICAL RULES PER TYPE (a question that breaks its type's rule will be rejected)
- **Standard / fresh MCQ** (`v2`): 3–4 options, exactly one correct.
- **Fill in the blank** (`fill`): the blank in QUESTION_TEXT is escaped underscores
  `\_\_\_\_\_\_\_` (never plain `__________`); options are the candidate fill-ins, one correct.
- **True/False** (`tf_true`, `tf_false`): exactly two options `OPTION_1: True`, `OPTION_2: False`.
  For `tf_true` the statement is TRUE (CORRECT_OPTION: OPTION_1); for `tf_false` it is FALSE
  (CORRECT_OPTION: OPTION_2).
- **Statement-based** (`sb_two`): number the claims "Statement I" and "Statement II" in QUESTION_TEXT;
  options are combinations ("Only Statement I", "Both Statement I and Statement II", …).
- **Multiple correct** (`multi`): `QUESTION_TYPE: MORE_THAN_ONE_MULTIPLE_CHOICE`, two or more correct,
  `CORRECT_OPTION` comma-separated (e.g. `OPTION_1, OPTION_3`).
- **All of the given options** (`all`): the last option is exactly `All of the given options` and every
  other option is fully correct; CORRECT_OPTION is the last option.
- **None of the given options** (`none`): the last option is exactly `None of the given options` and
  every other option is fully incorrect; CORRECT_OPTION is the last option.
- **Match the following** (`match`): QUESTION_TEXT presents two columns `List I` (items A, B, C…) and
  `List II` (items 1, 2, 3…); each option is a full mapping permutation such as `A-2, B-1, C-3`,
  exactly one correct; each left item maps to exactly one right item (unambiguous).
{{code_rules_block}}

## SHARED OPTION RULES
- Options balanced in length AND grammatically parallel — one consistent format/notation across all
  options (all noun phrases, or all verb-led, or all the same arrow/symbol notation); never mix
  styles. **No full stop / period at the end of an option**.
- Wrong options must be **completely incorrect** — never partially true, never a consequence of the
  correct answer. Draw distractors from adjacent concepts in the material; no analogies.
- `EXPLANATION` is one sentence grounded in the material and names the correct option(s).
- Randomize the correct option's position. Every block ends with exactly `-END-`. Do NOT wrap blocks
  in code fences. Do NOT emit QUESTION_ID or OPTION_x_ID.

## READING MATERIAL (source of truth — the full session)
{{reading_material}}

## OUTPUT — one portal block per outcome, each ending with `-END-`
Use exactly these keys in this order (option-based types):
```
TOPIC: <topic from the material>
SUB_TOPIC: <sub-topic from the material>
CONCEPT: <the learning outcome this question covers>
QUESTION_KEY: q01_<suffix>
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: <the question; no code here>
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: <lowercase_snake_case, 3-5 words>
CODE: NA
CODE_LANGUAGE: NA
OPTION_1: <option>
OPTION_2: <option>
OPTION_3: <option>
OPTION_4: <option>
CORRECT_OPTION: OPTION_2
EXPLANATION: <one-sentence explanation grounded in the material>
BLOOM_LEVEL: UNDERSTAND
-END-
```
Produce **{{question_count}}** such blocks — one per outcome, no more, no less.
