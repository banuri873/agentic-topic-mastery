"""The MCQ evaluation rubric — the single source of truth, seeded into memory.

The rubric lives in **memory** (the `rubric_checkpoints` table, store DB). This module is
the code seed: on first boot `eval/rubric_store.seed_rubric_if_empty()` inserts these
checkpoints; thereafter the rubric is read from — and grown in — memory (edits via the API,
new checkpoints promoted from category feedback). New checkpoints added here are backfilled into
an already-seeded store by `ensure_rubric_checkpoints` (idempotent, by id).

Scoring is **binary and strict** (see 04-evaluation-rubric.md):
  - each checkpoint is **met (1) or not (0)** — no 1–5 scale, no "normalized", no "critical".
  - points roll up by the 5 categories (kept for diagnosis); a text question is scored on the 27
    question-level checkpoints, the finished set adds the 5 set-level ones (code questions add the
    applicable 6.x on top).
  - PASS = **every applicable checkpoint is met** → GREEN; any miss → RED. No minimums, no AMBER.

Each checkpoint carries `criterion` (the rule) and `met_when` (what a passing question looks
like) plus a bad/good example — enough for the critic to judge met/not.
"""
from __future__ import annotations

from typing import List, Literal, Optional

from pydantic import BaseModel, Field

Category = Literal[
    "Question Text Quality",
    "Options Quality",
    "Correct Answer Validity",
    "Question Type and Format",
    "Pedagogy and Learning Value",
    "Code Question Quality",
]
Scope = Literal["per_question", "per_set"]

# Code question types (Feature 7) — used to scope the 6.x checkpoints so they apply ONLY to code
# questions (a text MCQ never has these in its applicable set, so its max stays 25, unchanged).
_ALL_CODE = ["CODE_ANALYSIS", "CODE_ANALYSIS_MULTIPLE_CHOICE", "CODE_ANALYSIS_TEXTUAL", "FIB_CODING"]
_OUTPUT_TYPES = ["CODE_ANALYSIS_TEXTUAL", "FIB_CODING"]   # answer is a computed OUTPUT
_FIB_ONLY = ["FIB_CODING"]
_CODE_MC = ["CODE_ANALYSIS", "CODE_ANALYSIS_MULTIPLE_CHOICE"]


class Checkpoint(BaseModel):
    """One rubric checkpoint. Validated here in code (no external JSON schema)."""
    id: str = Field(pattern=r"^[1-6]\.[0-9]+$")
    category: Category
    scope: Scope
    name: str = Field(min_length=1)
    criterion: str = Field(min_length=1)          # the rule
    met_when: str = Field(min_length=1)           # what a passing (met) question looks like
    bad_example: str = Field(min_length=1)
    good_example: str = Field(min_length=1)
    # None → applies to EVERY question type (all 30 original checkpoints). A list → applies only to
    # those question_types (the 6.x code checkpoints). Scoring skips non-applicable checkpoints.
    applies_to_types: Optional[List[str]] = None


def checkpoint_applies(cp: "Checkpoint | dict", question_type: Optional[str]) -> bool:
    """True if this checkpoint should be judged for a question of `question_type`.

    Accepts a Checkpoint or its dict form (memory loads dicts). `applies_to_types is None` → applies
    to all; otherwise the question_type must be in the list. A None question_type (the legacy callers
    that don't pass one) is treated as a plain text question → code-scoped checkpoints don't apply.
    """
    applies = cp.applies_to_types if isinstance(cp, Checkpoint) else cp.get("applies_to_types")
    if applies is None:
        return True
    return (question_type or "") in applies


# The rubric is a strict gate: every applicable checkpoint must be met to PASS. There is no
# per-category "minimum" any more — `CATEGORY_MIN` is DERIVED below (= every category's full count)
# purely so the per-category breakdown can be displayed as "x / N required". See after `category_max`.

# Set-level checkpoints (the rest are question-level). Drives the scope on each row below.
_PER_SET_IDS = {"1.4", "4.1", "4.2", "4.3", "4.4"}

# (id, category, name, criterion, met_when, bad_example, good_example)
_ROWS: list[tuple[str, str, str, str, str, str, str]] = [
    # ── Question Text Quality ──────────────────────────────────────────────
    ("1.1", "Question Text Quality", "Clarity and Understandability",
     "The question must be immediately understandable without re-reading; no ambiguous phrasing or unintroduced technical wording.",
     "Direct, clear, answerable in one read with no extra context needed.",
     "Which capability best defines the primary application of Generative AI in productivity workflows? — Synthesizing novel content across modalities using learned probabilistic distributions",
     "What does Generative AI do? — Creates new content like writing and pictures"),
    ("1.2", "Question Text Quality", "No Platform or Tool Reference Unless Necessary",
     "Avoid naming tools (Colab, n8n, ...) or platform-specific terms unless the question is specifically about that tool.",
     "The question stands on its own with no unnecessary platform reference.",
     "The %%writefile app.py command in a Colab notebook is used to save the content of a cell into a file named _____.",
     "What does the %%writefile app.py command do?"),
    ("1.3", "Question Text Quality", "No Analogy as Question Basis",
     "Questions must not be built around analogies; ask about actual definitions, features, or functions.",
     "The question is grounded in factual or technical content only.",
     "RSS is like a _______ delivery system.",
     "What is the primary purpose of an RSS feed?"),
    ("1.4", "Question Text Quality", "No Redundancy Across Questions",
     "The same concept must not be tested by two questions that are only rephrased versions of each other.",
     "Each question tests a distinct aspect not covered elsewhere in the set.",
     "Two questions in the same set: 'What is tool calling in LLMs?' and 'In LLMs, what is a tool call?' — both test the same definition.",
     "One question on the definition of tool calling + one on when tool calling is triggered."),
    ("1.5", "Question Text Quality", "No Memory-Based Syntax or Command Recall",
     "Questions must not require memorizing exact imports/pip commands/syntax; code questions test understanding, not verbatim recall.",
     "Tests understanding of what code does, not memorization of syntax.",
     "What is the correct command to install CrewAI tools? — pip install 'crewai[tools]'",
     "What does the given installation command provide access to? [code shown: !pip install 'crewai[tools]']"),
    ("1.6", "Question Text Quality", "Fill-in-the-Blank Completeness",
     "Fill-in-blank questions must put the blank in the position of the key term; the sentence must be complete and meaningful with the blank removed.",
     "The blank is in the ideal position and the sentence reads naturally.",
     "The AI News Summarizer is designed to deliver a _______ email with the most relevant AI news. (blank replaces the subject, not the tested term)",
     "_______ includes recent messages, results from tool calls, and current task context. (blank = Short-term memory)"),
    ("1.7", "Question Text Quality", "No Unknown Jargon",
     "All terminology used must be terms introduced in the session; advanced words must not appear unless previously defined.",
     "Every term comes from the session vocabulary.",
     "What is the main limitation of running LLM application code only in a coding environment? Option: 'It cannot connect to external APIs'",
     "The primary limitation of running LLM application code exclusively in a coding environment is restricted _______ for others. — accessibility"),
    ("1.8", "Question Text Quality", "Question Adds Instructional Value",
     "The question must test something meaningful — a concept, application, or distinction — not a trivial fact.",
     "Tests a key learning concept from the session.",
     "After how many hours of inactivity does a free Hugging Face Space enter sleep mode? — 48 hours",
     "What is Hugging Face Spaces primarily used for? — A free hosting service specifically for AI applications"),
    ("1.9", "Question Text Quality", "Statement-Type Questions — Statements Must Be Independent",
     "In 'Consider the following statements' questions, each statement must be independently verifiable.",
     "Each statement stands fully on its own.",
     "Statement I: RSS feeds deliver updates to users. Statement II: Instead of visiting many websites, updates come directly to the user. (Both say the same thing.)",
     "Statement I: HTTP Request node fetches from external APIs. Statement II: RSS Read node is limited to published feed sources."),
    ("1.10", "Question Text Quality", "Code Snippet Questions — Full Code Provided",
     "If a question references or analyzes code, the complete relevant code must be shown; no '...' or missing function bodies.",
     "Complete code is shown; nothing hidden or abbreviated.",
     "def speech_to_text(audio_path): ... @app.route('/submit-answer') def submit_answer(): ... app.run(debug=True)",
     "All three functions written in full with no '...' anywhere."),
    ("1.11", "Question Text Quality", "No Meta-References to the Source Material",
     "Neither the question stem nor the explanation may reference the source — no 'according to the material', 'as per the session', 'based on the reading material', 'in the text/passage', or 'as mentioned above'; facts and reasons are stated directly.",
     "The stem and explanation state facts/reasons directly, with no reference to 'the material / session / reading / text'.",
     "According to the material, message objects in LangChain can contain optional metadata fields such as token usage.",
     "Which optional fields can a LangChain message object contain? — Metadata such as response info, message IDs, and token usage."),
    ("1.12", "Question Text Quality", "No Rote Fact or Table-Value Memorization",
     "Questions must not require memorizing arbitrary facts, labels, exact orderings, or which value goes in which field/slot of a table; they must test understanding or application, not verbatim recall.",
     "The question tests why/how/what-happens (apply/analyze/evaluate), not recall of a table mapping or arbitrary fact.",
     "Which value belongs in the 'Deliverables' field of the project-plan template? — Final report and source code",
     "A team skips the planning phase and starts coding immediately. Which project-planning artifact is most at risk of being missed? — The deliverables definition"),
    ("1.13", "Question Text Quality", "Concise, Direct Stem — No Formulaic Persona Wrapper",
     "The stem must be short and direct (one or two sentences, roughly ≤30 words). It must NOT be a formulaic role-play wrapper (\"A team is…\", \"A developer is…\", \"A company wants…\") when a plain question would test the same concept; a scenario is allowed only when the concrete situation genuinely sharpens the concept.",
     "The stem is concise and to the point; any scenario is brief and load-bearing, not a boilerplate persona setup or padded with backstory.",
     "A development team is explaining to a non-technical stakeholder why the LLM is the most critical component in a Generative AI application, and they want a single crisp sentence. Which statement best describes the LLM's role?",
     "Why is the LLM considered the core component of a Generative AI application?"),
    ("1.14", "Question Text Quality", "Premise Answerable Only From Stated Content",
     "The question must ask only what the reading material EXPLICITLY states. It must not ask what a listed-but-unexplained item 'indicates', 'implies', or 'means' beyond the text, nor require outside/general knowledge to answer — the tested fact must be present in the material, not merely inferable from the wider world.",
     "The fact the question tests is explicitly established in the material (not just named/listed), so a learner who read only the material can answer without external knowledge.",
     "The material only lists parameter sizes (1B, 4.5B, 125B) without explaining them. Question: 'What does a higher parameter count indicate about an LLM?' — the answer requires outside knowledge.",
     "Which resources are required to train a large language model? — CPUs/GPUs/TPUs, terabytes of memory, months of training, and petabytes of data (all explicitly listed)."),
    # ── Options Quality ────────────────────────────────────────────────────
    ("2.1", "Options Quality", "Uniform Option Length",
     "All options roughly equal in length; the correct answer must not be noticeably longer or more detailed.",
     "All options are about the same length (within ~5 words).",
     "Option A: 'A framework enhancing RAG with intelligent agents for dynamic task handling' (10 words) vs Option B: 'A database system' (3 words)",
     "All options are 8-12 words and parallel in structure."),
    ("2.2", "Options Quality", "No Partial Correctness in Wrong Options",
     "Wrong options must be clearly and unambiguously incorrect.",
     "Every wrong option is definitively incorrect.",
     "Wrong option 'Retrieval-Augmented Generation (RAG)' for a tool calling question — RAG also provides info beyond training data.",
     "Wrong options: 'Increasing number of model parameters', 'Replacing training data', 'Requesting additional user input'"),
    ("2.3", "Options Quality", "No Lazy Use of None of the Given Options",
     "'None of the given options' must only be used when the three other options are demonstrably incorrect.",
     "Not used, or used only when all three other options are clearly wrong.",
     "Correct answer is 'None of the given options' when one of the three other options is actually correct.",
     "'None of the given options' used only when all three other options are demonstrably wrong."),
    ("2.4", "Options Quality", "All of the Given Options — Used Only When All Are Correct",
     "'All of the given options' must only appear when every individual option is independently and unambiguously correct.",
     "Every individual option is correct and 'All' is the right answer.",
     "Options are disadvantages of traditional methods but 'All of the given options' is marked correct for AI advantages.",
     "What are key features of F5-TTS? — Zero-shot voice cloning / Multi-language / Unlimited generation / All of the given options"),
    ("2.5", "Options Quality", "Wrong Options Must Be Meaningfully Plausible",
     "Wrong options must be plausible distractors a student who has not fully learned the concept might choose.",
     "Every wrong option is a plausible, topic-relevant distractor.",
     "Wrong options for 'open-source audio generation models': 'React, Angular, and Vue.js' (frontend frameworks).",
     "Wrong options for audio models: 'GPT-4, Claude, Gemini' — plausible because students might conflate LLMs with audio models."),
    ("2.6", "Options Quality", "No Student-Unknown Terminology in Options",
     "Options must not use technical terms or tool names students have not been exposed to.",
     "Every option uses only session-introduced vocabulary.",
     "Option: 'Mandatory collaboration with other users for content generation' — 'mandatory collaboration' not introduced in session.",
     "Option: 'Daily usage limits' — plain language, directly maps to a session concept."),
    ("2.7", "Options Quality", "Option Format Consistency",
     "All options must follow the same grammatical format (e.g. all verb-led or all noun phrases).",
     "All four options are grammatically parallel and consistent.",
     "Option 1: 'It is completely free to use' / Option 2: '24/7 customer support' / Option 3: 'Complex setup' / Option 4: 'It is a closed source model'",
     "All options start with 'It is...' or all are noun phrases — consistent throughout."),
    ("2.8", "Options Quality", "Multi-Select Questions — All Correct Options Are Genuinely Correct",
     "In multi-select questions, every option marked correct must be independently verifiable.",
     "Every marked-correct option is definitively correct from the session.",
     "Multi-select question on characteristics uses 'features' in options — type mismatch.",
     "All marked-correct options use consistent phrasing matching the question stem."),
    # ── Correct Answer Validity ────────────────────────────────────────────
    ("3.1", "Correct Answer Validity", "Correct Answer Is Definitively Correct",
     "The marked correct answer must be unambiguously correct — not 'most correct' or 'best of these'.",
     "The answer is factually accurate and unambiguous.",
     "Inconsistency between two questions about the same concept makes the correct answer uncertain.",
     "Correct answer uses exact phrasing from the session material and is unambiguous."),
    ("3.2", "Correct Answer Validity", "Correct Answer Length Does Not Give It Away",
     "The correct answer must not be identifiable by length or level of detail alone.",
     "The correct answer is about the same length as the wrong options.",
     "Correct: 'A protocol that standardizes how AI applications interact with external systems for accessing prompts, tools, and resources' (18 words) vs Wrong options: 'Internal architecture', 'Training data format', 'Output format' (2-3 words).",
     "All options are 8-12 words. Correct and wrong options have similar length and detail."),
    ("3.3", "Correct Answer Validity", "Correct Answer Is Session-Consistent",
     "The correct answer must be derivable from what was taught in the session — not from general knowledge.",
     "The answer maps directly to the session content.",
     "Correct answer references 'model weights' — a term never introduced in the session.",
     "Correct answer uses only session vocabulary: 'Updates the model's parameters using a specialized dataset'"),
    # ── Question Type and Format ───────────────────────────────────────────
    ("4.1", "Question Type and Format", "Question Type Variety in a Set",
     "A set of MCQs must not be entirely one format; mix direct, fill-in-blank, true/false, statement-based, multi-select, code analysis.",
     "The set has at least 3 different question formats.",
     "A 20-question set with 18 MCQ, 1 fill-in-blank, 1 true/false — no code analysis, no multi-select.",
     "Mix of 8 MCQ, 4 true/false with variants, 3 fill-in-blank, 2 multi-select, 2 code analysis, 1 match."),
    ("4.2", "Question Type and Format", "True/False Questions Have Variants",
     "Every true/false statement must have a corresponding false variant in the set.",
     "Both true and false variants exist for every true/false question.",
     "True statement 'F5-TTS is completely free to use' — only the true variant exists.",
     "True: 'F5-TTS is completely free and open-source' / False: 'F5-TTS requires a paid subscription.'"),
    ("4.3", "Question Type and Format", "Code Analysis Questions Show the Code",
     "Questions about what code does must display the actual code.",
     "The full relevant code is shown within the question.",
     "'What does the delete=False parameter accomplish in the given code?' — No code shown.",
     "Same question with code block: temp_path = tempfile.NamedTemporaryFile(delete=False, suffix='.webm').name"),
    ("4.4", "Question Type and Format", "Match-the-Following — Mapping Is Unambiguous",
     "In match-the-following questions, each left item must have one and only one correct match.",
     "Every mapping is unique and unambiguous.",
     "'name — Function name the LLM will call' and 'description — What the function does' — both could describe 'name' in different contexts.",
     "Each left item has one and only one correct right match with no overlap in meaning."),
    # ── Pedagogy and Learning Value ────────────────────────────────────────
    ("5.1", "Pedagogy and Learning Value", "Bloom's Taxonomy Level Is Appropriate",
     "Questions should test across Bloom's levels — application, analysis, and evaluation — not just recall.",
     "The question tests application, analysis, or evaluation (not pure recall).",
     "'What is LLM Evaluation? — The process of assessing the performance and capabilities of LLM applications' (pure recall).",
     "'A team fine-tunes an LLM on internal documents. Six months later the documents are updated. What is the main problem they will face?' (application)"),
    ("5.2", "Pedagogy and Learning Value", "No Opinion-Based or Subjective Questions",
     "All questions must have a factually correct answer.",
     "There is a single, factually verifiable correct answer.",
     "'What happened when AI was given complete control in the Replit incident?' — different sources report different interpretations.",
     "'What is a key disadvantage of full fine-tuning compared to PEFT?' — factually verifiable from documented model behavior."),
    ("5.3", "Pedagogy and Learning Value", "Options Do Not Give Away Answer Through Elimination",
     "Wrong options must require knowledge to eliminate.",
     "All wrong options require genuine knowledge to eliminate.",
     "Wrong options for Hugging Face Spaces: 'Training ML models on GPUs', 'Collaborative code editing', 'Storage solution for large datasets' — all trivially eliminable.",
     "Wrong options are all plausible AI-related services that could exist on such a platform."),
    ("5.4", "Pedagogy and Learning Value", "Real-World Scenarios Are Grounded in Taught Content",
     "Scenario-based questions must use relatable scenarios drawing only on concepts covered in the session.",
     "The scenario is relatable, uses session concepts, and has a clear single answer.",
     "'Rahul wants to find the latest news using ChatGPT. ChatGPT immediately fetches latest news and links. Which AI concept is applied?' — Deep Research is also partially correct.",
     "Scenario precisely describes exactly one concept with no ambiguity about which concept applies."),
    ("5.5", "Pedagogy and Learning Value", "Keyword Highlighting",
     "Important terms or code references in the question text must be highlighted (bold or code-formatted).",
     "Key terms and code references are consistently highlighted.",
     "'What does the delete parameter accomplish in the given code?' — parameter name not formatted.",
     "'What does the `delete=False` parameter accomplish in the given code?' — backtick-formatted."),
]

# ── Code Question Quality (Feature 7) — per-question, scoped to code question types ──────────
# (id, name, criterion, met_when, bad_example, good_example, applies_to_types)
_CODE_ROWS: list[tuple[str, str, str, str, str, list[str]]] = [
    ("6.1", "Code Snippet Present and Complete",
     "Code questions must include the complete, relevant CODE snippet needed to answer; no '...', no missing lines, code never inside the question text.",
     "The CODE field holds the full, runnable-as-shown snippet the question is about.",
     "QUESTION_TEXT: 'What is the output of print(x)?' with CODE: NA — the code is described, not shown.",
     "CODE: x = 5\\nprint(x)  shown in full in the CODE field; question_text only asks about it.",
     _ALL_CODE),
    ("6.2", "Code Must Not Reveal the Answer",
     "The CODE snippet (and its comments) must not contain the correct answer, the expected output, or a comment that gives it away.",
     "A learner must analyse the code to answer; the snippet does not print/comment the answer.",
     "Asking 'what is the output?' while CODE has a comment '# prints 8' or already shows the result.",
     "CODE computes a result the learner must work out; no comment or literal states the answer.",
     _ALL_CODE),
    ("6.3", "Expected Output Is Correct",
     "For output/answer questions the expected OUTPUT must equal exactly what the shown code produces when executed.",
     "OUTPUT is the precise, character-accurate result of running the snippet (after filling the blank, for FIB).",
     "CODE prints 'Hello World' but OUTPUT is 'HelloWorld'.",
     "CODE: print('a'*3) with OUTPUT: aaa — exactly what runs.",
     _OUTPUT_TYPES),
    ("6.4", "Fill-in-the-Blank Coding — Single Correct Blank",
     "A FIB_CODING question must have exactly one <InlineBlank>…</InlineBlank> placed at the tested token, containing the single correct fill that makes the code produce OUTPUT.",
     "One InlineBlank at the key position; the value inside is the unique correct answer.",
     "Two blanks, or a blank around an irrelevant token, or an InlineBlank value that doesn't yield OUTPUT.",
     "print('-' <InlineBlank>* 20</InlineBlank>) with OUTPUT of twenty hyphens.",
     _FIB_ONLY),
    ("6.5", "Errors and Fixes Are Tied to the Learning Outcome",
     "For error-identification / fix code questions, the error must arise only from violating the learning-outcome concept, and the correct fix must be the minimal change that restores it — no unrelated syntax/runtime trivia.",
     "The injected error and its fix are explainable using only the LO and session concepts.",
     "An LO about string concatenation, but the error is an unrelated missing import.",
     "An LO about closing quotes, error: print(\"Hello) — fix adds the missing quote.",
     _CODE_MC),
]

CHECKPOINTS: list[Checkpoint] = [
    Checkpoint(
        id=cid,
        category=cat,  # type: ignore[arg-type]
        scope="per_set" if cid in _PER_SET_IDS else "per_question",
        name=name, criterion=criterion, met_when=met_when,
        bad_example=bad, good_example=good,
    )
    for (cid, cat, name, criterion, met_when, bad, good) in _ROWS
] + [
    Checkpoint(
        id=cid, category="Code Question Quality", scope="per_question",
        name=name, criterion=criterion, met_when=met_when,
        bad_example=bad, good_example=good, applies_to_types=applies,
    )
    for (cid, name, criterion, met_when, bad, good, applies) in _CODE_ROWS
]


def category_max(scope: str, question_type: Optional[str] = None) -> dict[str, int]:
    """Max points per category for a given scope, restricted to checkpoints that APPLY to
    `question_type` (Feature 7). `question_type=None` → text question → the original 25/5 set
    (code-scoped 6.x are excluded), so all existing behaviour is unchanged."""
    out: dict[str, int] = {}
    for c in CHECKPOINTS:
        if c.scope == scope and checkpoint_applies(c, question_type):
            out[c.category] = out.get(c.category, 0) + 1
    return out


# Strict rubric: "required points" per category == the full count (every checkpoint must be met).
# Derived from the checkpoints so it can never drift. Kept under the name `CATEGORY_MIN` for the
# display/API/seed that still reference it; it no longer represents a tunable threshold. Built with
# question_type=None → the non-code default set, so the seeded config table is unchanged.
CATEGORY_MIN: dict[str, dict[str, int]] = {
    scope: category_max(scope) for scope in ("per_question", "per_set")
}


if __name__ == "__main__":  # quick sanity dump
    assert len(CHECKPOINTS) == 39, len(CHECKPOINTS)
    pq = [c for c in CHECKPOINTS if c.scope == "per_question"]
    ps = [c for c in CHECKPOINTS if c.scope == "per_set"]
    code = [c for c in CHECKPOINTS if c.applies_to_types is not None]
    print(f"{len(CHECKPOINTS)} checkpoints · {len(pq)} per_question · {len(ps)} per_set · {len(code)} code-scoped")
    print("text per_question category max:", category_max("per_question"))
    print("code-MC per_question category max:", category_max("per_question", "CODE_ANALYSIS_MULTIPLE_CHOICE"))
    print("FIB per_question category max:", category_max("per_question", "FIB_CODING"))
    print("per_set category max:", category_max("per_set"))
