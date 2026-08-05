<!-- Loaded by: module.generate_module — base-question generation for a MODULE ASSESSMENT (Feature 9).
     Same MD block contract as 03_generate_mcq, but authored across MERGED sessions and every question
     is ASSESSMENT-LEVEL (apply / analyse / evaluate) — no rote recall. Code question TYPES are added
     later by the variants phase (Feature 7) — keep these bases standard MCQs. -->
# COMPLETE TECHNICAL INSTRUCTIONAL DESIGNER PROMPT — MODULE ASSESSMENT

## Role and Objective

Act as a Technical Instructional Designer building a **module assessment** that spans several merged
sessions. Generate **exactly {{question_count}} multiple-choice questions** — **one question per
learning outcome** listed below, in order. Each question must test its assigned outcome and nothing
else.

This is a **summative assessment**, so **EVERY question must be assessment-level** — it tests whether
the learner can *use* a concept, not whether they remember a fact:

- Set every `BLOOM_LEVEL` to **`APPLY`, `ANALYZE`, or `EVALUATE`** — apply a concept to a concrete
  situation, analyse/compare/reason about a scenario or trade-off, or judge the best option.
- **NEVER emit `BLOOM_LEVEL: REMEMBER` or `UNDERSTAND`.** Do **not** write rote-recall or
  bare-definition questions ("What is X?", "Which of these defines Y?"). These do not belong in a
  module assessment.
- Frame each question at application level, but **VARY the form — do NOT wrap every stem in a persona
  scenario.** A direct application question ("Why does …?", "Which approach best fits …?", "What
  happens when …?") is assessment-level without a role-play. Use a concrete scenario for only some
  questions, where it genuinely sharpens the concept; never open stem after stem with "A team is…",
  "A developer is…", "A company wants…" — that formulaic wrapper is a defect. Distractors should be
  plausible mistakes someone makes when *applying* the concept, not random facts.
- **Keep the stem short and direct** — one or two sentences, under ~30 words, no long multi-clause
  setups or backstory.

The MCQs, options and explanations must be universally technically correct and must NOT include
phrases like "as per the session" or "according to the reading material". Use the technical
terminology from the merged material. Each question must be standalone: someone who understood the
material should answer it correctly **without seeing the options**. Ask only what the merged material
**explicitly states** — never require outside/general knowledge, and don't ask what a listed-but-
unexplained item "indicates" or "means" beyond the text.

## LEARNING OUTCOMES (one question each, set `CONCEPT`/`LEARNING_OUTCOME` to the outcome)
{{learning_outcomes}}

## PREREQUISITE CONTEXT — WHAT STUDENTS ALREADY LEARNED (grounding, NOT a test target)
Students taking this module quiz have already completed the prerequisite sessions summarised below
(these come BEFORE the module's own sessions). Treat all of it as **already known**:
- **Assume this knowledge** — build questions that go *beyond* it; never spend a question re-checking a
  prerequisite concept, and never write a question whose correct answer is merely one of these prior concepts.
- **For CODE questions especially:** you may freely use this already-learned syntax, APIs, libraries and
  patterns in the stem, code, and options **without explaining or defining them** — as if the student
  already knows them. Prefer questions that make the student *apply, trace, debug, or extend* that prior
  syntax inside THIS module's material, rather than recall it.
- If this section says "(none)", treat the material as foundational and generate normally.

{{prerequisite_context}}

## FEEDBACK RULES (learned from past review — obey every one)
{{feedback_rules}}

## QUESTION GUIDELINES
1. Each question presents a single, clearly-understandable problem.
2. Use positive phrasing; avoid tricky or misleading wording.
3. Ensure grammatical agreement between question and options.
4. The question and options must be answerable **only** from the merged reading material below.
5. Keep these bases standard MCQs (no `CODE` field) — code-analysis variants are generated later.

## OPTIONS GUIDELINES
1. Use 3–4 options per question; exactly one correct (best) answer (unless multi-select).
2. Avoid absolutes ('always', 'never') in options.
3. Keep all options similar in length and grammatical structure.
4. Don't let wording give away the answer.
5. Do NOT end options with full stops.

## WRONG OPTIONS — NO PARTIAL CORRECTNESS (MANDATORY)
Wrong options must be **completely incorrect**, not partially true and not a consequence/symptom of
the correct answer. Draw distractors from **adjacent concepts in the material**, never from unrelated
categories. No analogies — material-specific terminology only.

## CORRECT OPTION
Randomize the correct option's position. The correct option is the most technically accurate answer.

## REQUIREMENTS
- `LEARNING_OUTCOME` must be 3–5 words, `lowercase_snake_case` (matches the outcome it covers).
- `BASE_QUESTION_KEYS` is `NA`. Every `QUESTION_KEY` must be unique.
- For multiple correct answers set `QUESTION_TYPE: MORE_THAN_ONE_MULTIPLE_CHOICE` and list all correct
  options comma-separated in `CORRECT_OPTION` (e.g. `OPTION_1, OPTION_3`); the explanation must name
  all correct options.
- Every question MUST end with `-END-`.

## READING MATERIAL (source of truth — the full merged module text)
{{reading_material}}

## OUTPUT — one MD block per question, each ending with `-END-`
```
TOPIC: <topic from the material>
SUB_TOPIC: <sub-topic from the material>
CONCEPT: <the learning outcome this question covers>
QUESTION_KEY: <unique_key>
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: <the question; no code here>
CONTENT_TYPE: MARKDOWN
QUESTION_TYPE: MULTIPLE_CHOICE
LEARNING_OUTCOME: <lowercase_snake_case>
CODE: NA
CODE_LANGUAGE: NA
OPTION_1: <option>
OPTION_2: <option>
OPTION_3: <option>
OPTION_4: <option>
CORRECT_OPTION: OPTION_2
EXPLANATION: <one-sentence explanation grounded in the material>
BLOOM_LEVEL: APPLY
-END-
```
Produce {{question_count}} such blocks — one per outcome, no more, no less. **Every** question must be
assessment-level (`BLOOM_LEVEL: APPLY`, `ANALYZE`, or `EVALUATE`) with a scenario-based stem — no
`REMEMBER`/`UNDERSTAND`, no bare-definition questions.
