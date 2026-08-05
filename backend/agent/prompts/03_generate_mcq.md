<!-- Loaded by: nodes.generate — the canonical default-generation prompt (reused from the legacy
     gen-ai-courseware/prompts/mcq_prompt.md), parametrized for one-question-per-outcome + feedback. -->
# COMPLETE TECHNICAL INSTRUCTIONAL DESIGNER PROMPT

## Role and Objective

Act as a Technical Instructional Designer. Generate **exactly {{question_count}} multiple-choice
questions** — **one question per learning outcome** listed below, in order. Each question must test
its assigned outcome and nothing else.

The MCQs, options and explanations must be universally technically correct. Use the technical
terminology and phrasing from the reading material. Each question must be standalone: someone who
understood the material should answer it correctly **without seeing the options**.

**MANDATORY — no meta-references to the source.** Neither the question stem NOR the explanation may
contain phrases like "according to the material", "as per the session", "based on the reading
material", "in the text/passage", "as mentioned above", or any reference to "the material / session /
reading". State every fact and every reason **directly** (e.g. write "Message metadata can include
token usage" — never "According to the material, message metadata can include token usage").

**MANDATORY — test understanding, not rote memorization.** Never ask students to recall which value
goes in which field/slot of a table, the exact ordering of items, or arbitrary facts/labels. Ask
*why / how / what happens / which applies* so the question tests comprehension or application — not
bare recall.

**MANDATORY — vary the question form; do NOT wrap every stem in a role-play scenario.** A strong set
MIXES forms: mostly direct conceptual questions ("Why does …?", "Which best describes …?", "What
happens when …?", "How does … differ from …?") with, at most, one or two short scenario questions
where a concrete situation genuinely sharpens the concept. Do NOT open question after question with
"A team is…", "A developer is…", "A company wants…"; that formulaic persona wrapper is a defect.

**MANDATORY — keep the stem short and direct.** One sentence where possible (two at most). No long
multi-clause setups, personas, or backstory. If a scenario adds nothing the plain question wouldn't,
drop it. Aim for stems under ~30 words.

## LEARNING OUTCOMES (one question each, set `CONCEPT`/`LEARNING_OUTCOME` to the outcome)
{{learning_outcomes}}

## PREREQUISITE CONTEXT — WHAT STUDENTS ALREADY LEARNED (grounding, NOT a test target)
Students taking this quiz have already completed the prerequisite sessions summarised below. Treat all
of it as **already known**, and let it shape the questions:
- **Assume this knowledge** — build questions that go *beyond* it; never spend a question re-checking a
  prerequisite concept, and never write a question whose correct answer is merely one of these prior concepts.
- **For CODE questions especially:** you may freely use this already-learned syntax, APIs, libraries and
  patterns in the stem, code, and options **without explaining or defining them** — as if the student
  already knows them. Prefer questions that make the student *apply, trace, debug, or extend* that prior
  syntax inside THIS material, rather than recall it.
- If this section says "(none)", treat the material as foundational and generate normally.

{{prerequisite_context}}

## FEEDBACK RULES (learned from past review — obey every one)
{{feedback_rules}}

## QUESTION GUIDELINES
1. Each question presents a single, clearly-understandable problem.
2. Use positive phrasing; avoid tricky or misleading wording.
3. Ensure grammatical agreement between question and options.
4. The question and options must be answerable **only** from the reading material below — using facts
   the material **explicitly states**. If the material merely lists or names something without
   explaining it (e.g. it lists parameter sizes but never says what a larger count *means*), do NOT
   ask what it "indicates", "implies", or "means" — ask only what the material actually establishes.
   Never require outside/general knowledge. If an outcome isn't substantively covered, ask the closest
   thing the text DOES support rather than inventing an out-of-context question.
5. Include a code snippet (in the `CODE` field) only if the question is code-related.

## OPTIONS GUIDELINES
1. Use 4 options per question; exactly one correct (best) answer (unless multi-select).
2. Avoid absolutes ('always', 'never') in options.
3. Keep all options similar in length AND grammatically parallel — use one consistent format/notation
   across all four (all noun phrases, or all verb-led, or all using the same arrow/symbol notation);
   never mix styles (e.g. don't pair "It is free" with "24/7 support").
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

## READING MATERIAL (source of truth — this set's full text)
{{reading_material}}

## OUTPUT — one MD block per question, each ending with `-END-`
```
TOPIC: <topic from the material>
SUB_TOPIC: <sub-topic from the material>
CONCEPT: <the learning outcome this question covers>
QUESTION_KEY: <unique_key>
BASE_QUESTION_KEYS: NA
QUESTION_TEXT: <the question; no code here for CODE_ANALYSIS>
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
BLOOM_LEVEL: UNDERSTAND
-END-
```
Produce {{question_count}} such blocks — one per outcome, no more, no less.
