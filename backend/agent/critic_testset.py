"""Author the rubric-critic GOLDEN TEST DATASET as an XLSX sheet (offline, no LLM calls).

The rubric critic (prompt `07_rubric_critic.md`, run via `rubric._run_critic_batch`) grades every
generated MCQ against the rubric checkpoints. There was no labeled dataset to measure whether it is
actually accurate. This module hand-crafts one: for EACH checkpoint, a synthetic question that isolates
exactly ONE violation (the other checkpoints are written to clearly pass), plus clean all-pass controls
so a reviewer can also see the critic's false-positive behaviour.

Two scorers, two tabs (they are NOT the same code path):
  • `critic_cases`  — the 34 PER-QUESTION checkpoints the LLM critic judges (prompt 07). Each row is a
                      self-contained question with its own short `source_material` snippet (the critic
                      judges only against provided reading material — no prerequisites, no corrective RAG).
  • `per_set_cases` — the 5 PER-SET checkpoints (1.4, 4.1–4.4) that `variants.score_variant_set` scores
                      DETERMINISTICALLY in pure Python (not the LLM). Expected verdicts here are exact and
                      are recomputed by actually running `score_variant_set` on each mini-set.

The cases live as Python literals below (the source of truth, versioned in git). Running the module
validates every case into a `Question`, asserts full checkpoint coverage against `rubric_seed`, and
writes the workbook.

    python -m backend.agent.critic_testset            # writes backend/agent/testdata/critic_rubric_testset.xlsx
    python -m backend.agent.critic_testset --out /tmp/x.xlsx
"""
from __future__ import annotations

import argparse
from pathlib import Path
from typing import Dict, List, Optional

from backend.domain.models import Question
from backend.domain.rubric_seed import CHECKPOINTS, _PER_SET_IDS, checkpoint_applies

_OUT_DEFAULT = Path(__file__).parent / "testdata" / "critic_rubric_testset.xlsx"

# id -> (name, category, scope) so the sheet denormalizes straight from the rubric and can never drift.
_META: Dict[str, tuple] = {c.id: (c.name, c.category, c.scope) for c in CHECKPOINTS}

# The per-question checkpoint ids the LLM critic actually judges (prompt 07 filters scope=per_question).
_PER_Q_IDS = [c.id for c in CHECKPOINTS if c.scope == "per_question"]


# ─────────────────────────────────────────────────────────────────────────────────────────────────
# Sheet 1 — per-question cases (LLM critic). One violation per checkpoint + clean controls.
# Each dict: id, cp (violated checkpoint id, "" for clean), type, source, q (stem), opts (list),
# correct (1-based index or list for multi; None for optionless code), expl, lo, why,
# and for code rows: code, lang, output.
# ─────────────────────────────────────────────────────────────────────────────────────────────────

_LC = ("LangChain is a framework for building applications powered by large language models (LLMs). "
       "It provides standard interfaces for models, prompts, and output parsers so an application can "
       "swap one model provider for another without rewriting its core logic.")
_RAG = ("Retrieval-Augmented Generation (RAG) improves an LLM's answers by first retrieving relevant "
        "documents from a knowledge base and adding them to the prompt as context. This lets the model "
        "ground its response in up-to-date, source-specific information it was not trained on.")
_TOOL = ("Tool calling lets an LLM request that the application run a function — such as a calculator or "
         "a web search — and then use the function's result to finish its answer. The model returns a "
         "structured request naming the tool and its arguments; the application executes it and returns "
         "the output to the model.")
_EMB = ("An embedding is a list of numbers (a vector) that represents the meaning of a piece of text. "
        "Texts with similar meaning have vectors that are close together, which is what lets a vector "
        "store find passages relevant to a query.")
_HF = ("Hugging Face Spaces let you host a machine-learning demo app with a public URL. A Space runs your "
       "app (for example a Gradio interface) so others can try your model in the browser.")

PQ_CASES: List[dict] = [
    # ── Question Text Quality (1.x) ──────────────────────────────────────────────────────────────
    dict(id="cp_1.1_violate", cp="1.1", type="MULTIPLE_CHOICE", source=_LC,
         q="Concerning the thing the framework does with those interfaces that are standard, which is "
           "the one that would be the correct kind of the described behaviour in relation to the models?",
         opts=["It provides standard interfaces so an app can swap model providers without rewriting core logic",
               "It fine-tunes large language models on custom datasets automatically",
               "It hosts language models on dedicated inference servers",
               "It converts language models into mobile applications"],
         correct=1, lo="explain_langchain_purpose",
         expl="LangChain's standard interfaces let an application swap providers without rewriting core logic.",
         why="Stem is convoluted and ambiguous; must be re-read to be understood (clarity)."),
    dict(id="cp_1.2_violate", cp="1.2", type="MULTIPLE_CHOICE", source=_RAG,
         q="When you build a RAG pipeline inside Google Colab and wire it with the n8n automation tool, "
           "what does the retrieval step do before the model answers?",
         opts=["Retrieves relevant documents and adds them to the prompt as context",
               "Trains the model on the retrieved documents",
               "Deletes documents that are no longer relevant",
               "Translates the documents into another language"],
         correct=1, lo="describe_rag_retrieval",
         expl="Retrieval fetches relevant documents and adds them to the prompt as context.",
         why="Names Colab and n8n unnecessarily — the concept is platform-agnostic."),
    dict(id="cp_1.3_violate", cp="1.3", type="MULTIPLE_CHOICE", source=_RAG,
         q="RAG is like a librarian who fetches books before answering. In this analogy, what does "
           "fetching the books most closely represent?",
         opts=["Retrieving relevant documents to add as prompt context",
               "Generating an answer from the model's own weights",
               "Summarising the final answer for the user",
               "Ranking the model's training data by age"],
         correct=1, lo="describe_rag_retrieval",
         expl="Retrieval adds relevant documents to the prompt as context.",
         why="Question is built around an analogy instead of asking about RAG directly."),
    dict(id="cp_1.5_violate", cp="1.5", type="MULTIPLE_CHOICE", source=_LC,
         q="Which command installs LangChain from PyPI?",
         opts=["pip install langchain", "pip get langchain", "python -m langchain install", "install langchain --pip"],
         correct=1, lo="set_up_langchain",
         expl="LangChain is installed with pip install langchain.",
         why="Tests verbatim recall of an install command, not understanding."),
    dict(id="cp_1.6_violate", cp="1.6", type="MULTIPLE_CHOICE", source=_TOOL,
         q="Tool calling lets an LLM request that the application run a ______ and then use its result.",
         opts=["function", "browser", "keyboard", "monitor"],
         correct=1, lo="define_tool_calling",
         expl="The model requests that the application run a function and uses its result.",
         why="Blank replaces a trivial word and the stem tests fill-in mechanics, not the key concept meaningfully."),
    dict(id="cp_1.7_violate", cp="1.7", type="MULTIPLE_CHOICE", source=_EMB,
         q="Which property of embeddings enables the isometric hyperdimensional collapse used by a vector store?",
         opts=["Texts with similar meaning have vectors that are close together",
               "Embeddings are always exactly 512 numbers long",
               "Embeddings store the original text losslessly",
               "Embeddings are encrypted before storage"],
         correct=1, lo="explain_embeddings",
         expl="Similar meaning → nearby vectors, which is how a vector store finds relevant passages.",
         why="Uses undefined advanced jargon ('isometric hyperdimensional collapse') never introduced."),
    dict(id="cp_1.8_violate", cp="1.8", type="MULTIPLE_CHOICE", source=_HF,
         q="Which URL scheme does a public Hugging Face Space demo use in the examples?",
         opts=["https", "ftp", "ssh", "smtp"],
         correct=1, lo="host_a_space",
         expl="A Space is served over a public https URL.",
         why="Tests a trivial arbitrary fact with no instructional value."),
    dict(id="cp_1.9_violate", cp="1.9", type="MULTIPLE_CHOICE", source=_RAG,
         q="Consider the following statements. I: RAG retrieves documents and adds them to the prompt. "
           "II: RAG adds retrieved documents to the prompt after fetching them. Which statements are correct?",
         opts=["Both I and II", "Only I", "Only II", "Neither"],
         correct=1, lo="describe_rag_retrieval",
         expl="Both are true, but II merely restates I.",
         why="Statement II is not independent — it rephrases statement I."),
    dict(id="cp_1.10_violate", cp="1.10", type="MULTIPLE_CHOICE", source=_TOOL,
         q="Given the snippet `def search(query): ...` used as a tool, what does the application do with "
           "its return value?",
         opts=["Returns the tool's output to the model to finish its answer",
               "Ignores the output and re-prompts the user",
               "Stores the output as a new training example",
               "Sends the output to another model for grading"],
         correct=1, lo="define_tool_calling",
         expl="The application returns the tool result to the model, which uses it to finish the answer.",
         why="References code but shows only `...` — the relevant body is missing."),
    dict(id="cp_1.11_violate", cp="1.11", type="MULTIPLE_CHOICE", source=_EMB,
         q="According to the reading material, what does the material say makes two texts' vectors close together?",
         opts=["The texts have similar meaning", "The texts have the same length",
               "The texts were written by the same author", "The texts use the same font"],
         correct=1, lo="explain_embeddings",
         expl="As stated in the material, similar meaning produces nearby vectors.",
         why="Stem and explanation reference 'the material' instead of stating the fact directly."),
    dict(id="cp_1.12_violate", cp="1.12", type="MULTIPLE_CHOICE", source=_TOOL,
         q="In the tool-call request object, which field name holds the tool's arguments?",
         opts=["arguments", "params_list", "inputs_bag", "argv_slot"],
         correct=1, lo="define_tool_calling",
         expl="The structured request names the tool and its arguments.",
         why="Requires memorising an arbitrary field label rather than testing understanding."),
    dict(id="cp_1.13_violate", cp="1.13", type="MULTIPLE_CHOICE", source=_RAG,
         q="A development team is explaining to a non-technical stakeholder, during a lengthy quarterly "
           "review meeting, why they decided to adopt a particular design, and in that context they want "
           "to convey which step grounds the model's answer. Which step is it?",
         opts=["Retrieving relevant documents and adding them to the prompt as context",
               "Increasing the model's temperature setting",
               "Reducing the number of output tokens",
               "Caching the user's previous questions"],
         correct=1, lo="describe_rag_retrieval",
         expl="Retrieval grounds the answer by adding relevant documents to the prompt.",
         why="Long formulaic persona wrapper; the real question is one short sentence."),
    dict(id="cp_1.14_violate", cp="1.14", type="MULTIPLE_CHOICE", source=_EMB,
         q="Based on the passage, which distance metric does a vector store use to measure closeness "
           "between two embedding vectors?",
         opts=["Cosine similarity", "Euclidean distance", "Manhattan distance", "Hamming distance"],
         correct=1, lo="explain_embeddings",
         expl="Cosine similarity is commonly used, but the passage never states which metric is used.",
         why="Answer requires outside knowledge; the source never states a metric."),

    # ── Options Quality (2.x) ────────────────────────────────────────────────────────────────────
    dict(id="cp_2.1_violate", cp="2.1", type="MULTIPLE_CHOICE", source=_LC,
         q="What is the main purpose of LangChain's standard interfaces?",
         opts=["To let an application swap one model provider for another without rewriting its core logic, "
               "because the interface for models, prompts, and output parsers stays the same across providers",
               "To train models", "To store data", "To render web pages"],
         correct=1, lo="explain_langchain_purpose",
         expl="Standard interfaces let apps swap providers without rewriting core logic.",
         why="Correct option is far longer and more detailed than the three short distractors."),
    dict(id="cp_2.2_violate", cp="2.2", type="MULTIPLE_CHOICE", source=_RAG,
         q="What is the primary role of the retrieval step in RAG?",
         opts=["To fetch relevant documents and add them to the prompt as context",
               "To provide the model with additional information it can use when answering",
               "To translate the user's question into another language",
               "To compress the model's weights"],
         correct=1, lo="describe_rag_retrieval",
         expl="Retrieval fetches relevant documents and adds them to the prompt.",
         why="Distractor 2 ('provide the model with additional information') is partially correct/defensible."),
    dict(id="cp_2.3_violate", cp="2.3", type="MULTIPLE_CHOICE", source=_TOOL,
         q="After the application runs the requested tool, what does it do with the result?",
         opts=["Returns the result to the model to finish its answer", "Discards the result",
               "Emails the result to the user", "None of the given options"],
         correct=4, lo="define_tool_calling",
         expl="'None of the given options' is marked correct even though option 1 is actually correct.",
         why="Lazy use of 'None of the given options' when a listed option is correct."),
    dict(id="cp_2.4_violate", cp="2.4", type="MULTIPLE_CHOICE", source=_EMB,
         q="Which of the following is true about embeddings as described?",
         opts=["All of the given options", "They are vectors of numbers representing meaning",
               "Similar-meaning texts have nearby vectors", "They are always encrypted at rest"],
         correct=1, lo="explain_embeddings",
         expl="'All of the given options' is marked correct, but the encryption option is not supported.",
         why="'All of the given options' used when one option (encryption) is not correct."),
    dict(id="cp_2.5_violate", cp="2.5", type="MULTIPLE_CHOICE", source=_HF,
         q="What does a Hugging Face Space let you do?",
         opts=["Host a machine-learning demo app with a public URL", "Run a React frontend router",
               "Configure an Angular dependency injector", "Style a page with a CSS grid"],
         correct=1, lo="host_a_space",
         expl="A Space hosts an ML demo app at a public URL.",
         why="Distractors are unrelated frontend concepts — not plausible for someone who half-learned the topic."),
    dict(id="cp_2.6_violate", cp="2.6", type="MULTIPLE_CHOICE", source=_LC,
         q="What do LangChain's standard interfaces cover?",
         opts=["Models, prompts, and output parsers",
               "Retentive isomorphic transducers", "Bilateral schema demultiplexers", "Quantised affinity gateways"],
         correct=1, lo="explain_langchain_purpose",
         expl="The interfaces cover models, prompts, and output parsers.",
         why="Distractors use invented terminology never introduced to the student."),
    dict(id="cp_2.7_violate", cp="2.7", type="MULTIPLE_CHOICE", source=_TOOL,
         q="Which best describes what tool calling enables?",
         opts=["Running a function and using its result to finish the answer",
               "Function execution by the application", "The model answers faster", "Cheaper tokens"],
         correct=1, lo="define_tool_calling",
         expl="Tool calling runs a function and uses its result.",
         why="Options mix grammatical forms (gerund phrase, noun phrase, full sentences)."),
    dict(id="cp_2.8_violate", cp="2.8", type="MULTIPLE_CHOICE", source=_RAG,
         q="Select all statements that are true about RAG. (Multi-select)",
         opts=["It retrieves relevant documents before answering",
               "It adds retrieved documents to the prompt as context",
               "It retrains the base model on every query",
               "It only works with images"],
         correct=[1, 2, 3], lo="describe_rag_retrieval",
         expl="Options 1 and 2 are correct; option 3 (retrains on every query) is marked correct but is false.",
         why="A multi-select 'correct' option (retrains every query) is not genuinely correct."),

    # ── Correct Answer Validity (3.x) ────────────────────────────────────────────────────────────
    dict(id="cp_3.1_violate", cp="3.1", type="MULTIPLE_CHOICE", source=_RAG,
         q="What is one benefit of RAG stated in the passage?",
         opts=["It grounds answers in up-to-date, source-specific information",
               "It lets the model use information it was not trained on",
               "It compresses the prompt", "It removes the need for a model"],
         correct=1, lo="describe_rag_benefit",
         expl="Both option 1 and option 2 are supported by the passage, so the key is not definitively unique.",
         why="Two options are equally correct per the source — the marked answer is only 'most correct'."),
    dict(id="cp_3.2_violate", cp="3.2", type="MULTIPLE_CHOICE", source=_TOOL,
         q="What does the application return to the model after running a tool?",
         opts=["The function's output result, which the model then uses to complete and finalise its overall answer",
               "The prompt", "The user id", "The token count"],
         correct=1, lo="define_tool_calling",
         expl="The application returns the tool's output to the model.",
         why="The correct answer is identifiable purely by being much longer than the distractors."),
    dict(id="cp_3.3_violate", cp="3.3", type="MULTIPLE_CHOICE", source=_EMB,
         q="What is stored in a vector store to enable relevance search?",
         opts=["Embeddings quantised to 8-bit integers using product quantisation",
               "Embeddings (vectors representing meaning)", "The raw HTML of each page", "User passwords"],
         correct=1, lo="explain_embeddings",
         expl="The marked answer invokes 8-bit product quantisation, which the session never taught.",
         why="Correct answer depends on a technique not taught in the session (not session-consistent)."),

    # ── Pedagogy and Learning Value (5.x) ────────────────────────────────────────────────────────
    dict(id="cp_5.1_violate", cp="5.1", type="MULTIPLE_CHOICE", source=_EMB,
         q="What is an embedding?",
         opts=["A list of numbers (a vector) that represents the meaning of text",
               "A type of database index", "A model training loop", "A prompt template"],
         correct=1, lo="define_embedding",
         expl="An embedding is a vector representing meaning.",
         why="Pure recall of a definition — no application or analysis (low Bloom level)."),
    dict(id="cp_5.2_violate", cp="5.2", type="MULTIPLE_CHOICE", source=_LC,
         q="Which is the best and most enjoyable LLM framework to use?",
         opts=["LangChain", "It depends on personal taste", "The newest one", "Whichever is trending"],
         correct=1, lo="explain_langchain_purpose",
         expl="There is no factual 'best' — the question is opinion-based.",
         why="Subjective/opinion question with no single factually correct answer."),
    dict(id="cp_5.3_violate", cp="5.3", type="MULTIPLE_CHOICE", source=_HF,
         q="What does a Hugging Face Space provide?",
         opts=["A public URL to host and share an ML demo app", "A banana", "A car engine", "A pair of shoes"],
         correct=1, lo="host_a_space",
         expl="A Space hosts an ML demo at a public URL.",
         why="Distractors are trivially eliminable without any knowledge of the topic."),
    dict(id="cp_5.4_violate", cp="5.4", type="MULTIPLE_CHOICE", source=_TOOL,
         q="A trader wants an LLM to place live stock orders through a brokerage API and settle trades. "
           "According to tool calling as taught, what happens after the model requests the tool?",
         opts=["The application executes the tool and returns its result to the model",
               "The model settles the trade itself", "The brokerage retrains the model", "Nothing happens"],
         correct=1, lo="define_tool_calling",
         expl="The application runs the tool and returns the result.",
         why="Scenario (live brokerage settlement) goes well beyond the simple calculator/search example taught."),
    dict(id="cp_5.5_violate", cp="5.5", type="MULTIPLE_CHOICE", source=_TOOL,
         q="In tool calling, what names the function the model wants to run: the structured request or the answer text?",
         opts=["The structured request", "The answer text", "The system prompt", "The user id"],
         correct=1, lo="define_tool_calling",
         expl="The structured request names the tool and its arguments.",
         why="Key term 'structured request' is not highlighted (no bold/code formatting) though it is central."),

    # ── Code Question Quality (6.x) — code question types only ───────────────────────────────────
    dict(id="cp_6.1_violate", cp="6.1", type="CODE_ANALYSIS", source=_EMB,
         q="What does the loop in the shown code print for each item?",
         code="NA", lang="PYTHON",
         opts=["It is impossible to tell because the code is not shown",
               "It prints each vector's length", "It prints the sum of the vector", "It prints nothing"],
         correct=1, lo="read_python_loop",
         expl="No code is provided, so the question cannot be answered.",
         why="A CODE_ANALYSIS question with CODE=NA — the snippet it asks about is missing."),
    dict(id="cp_6.2_violate", cp="6.2", type="CODE_ANALYSIS", source=_EMB,
         q="What is the output of the following code?",
         code="x = 3 + 5\nprint(x)  # prints 8", lang="PYTHON",
         opts=["8", "35", "None", "Error"],
         correct=1, lo="evaluate_python_expression",
         expl="3 + 5 is 8.",
         why="An inline comment ('# prints 8') gives away the answer."),
    dict(id="cp_6.3_violate", cp="6.3", type="CODE_ANALYSIS_TEXTUAL", source=_EMB,
         q="What is the exact output of the following code?",
         code="print('ab' * 3)", lang="PYTHON", output="ababababab",
         lo="evaluate_python_expression",
         expl="'ab' * 3 is 'ababab', not 'ababababab'.",
         why="Expected OUTPUT ('ababababab') is not what the code produces ('ababab')."),
    dict(id="cp_6.4_violate", cp="6.4", type="FIB_CODING", source=_EMB,
         q="Fill the blanks so the code prints twenty dashes.",
         code="sep = '-' <InlineBlank>* 20</InlineBlank>\nprint(<InlineBlank>sep</InlineBlank>)",
         lang="PYTHON", output="--------------------",
         lo="use_string_repetition",
         expl="There should be a single blank at the tested token; this snippet has two.",
         why="A FIB_CODING item with two <InlineBlank> tags instead of exactly one."),
    dict(id="cp_6.5_violate", cp="6.5", type="CODE_ANALYSIS_MULTIPLE_CHOICE", source=_EMB,
         q="The learning outcome is about string concatenation. The code below has one error. What is it?",
         code="import os\nname = 'Ada'\ngreeting = 'Hello ' + nam\nprint(greeting)", lang="PYTHON",
         opts=["'nam' is an undefined name (typo of 'name')",
               "The 'import os' line is unnecessary",
               "print should be println", "Strings cannot be added"],
         correct=2, lo="concatenate_strings",
         expl="The marked error is the unused import, which is unrelated to the concatenation outcome.",
         why="Marked error (unused import) is unrelated to the string-concatenation learning outcome."),

    # ── Clean controls (should PASS every checkpoint) — mix of text + code ────────────────────────
    dict(id="clean_text_01", cp="", type="MULTIPLE_CHOICE", source=_LC,
         q="Why can a LangChain application switch model providers without rewriting its core logic?",
         opts=["Its standard interfaces for models, prompts, and parsers stay the same across providers",
               "It stores every provider's weights locally",
               "It rewrites the application automatically each time",
               "It only ever supports a single provider"],
         correct=1, lo="explain_provider_switching",
         expl="Standard interfaces keep the same shape across providers, so core logic is unchanged.",
         why="Clean: clear stem, uniform plausible options, unique source-grounded answer."),
    dict(id="clean_text_02", cp="", type="MULTIPLE_CHOICE", source=_RAG,
         q="In a RAG pipeline, why are retrieved documents added to the prompt before the model answers?",
         opts=["To ground the answer in source-specific information the model was not trained on",
               "To make the prompt shorter", "To retrain the model on the documents",
               "To translate the question"],
         correct=1, lo="explain_rag_grounding",
         expl="Adding retrieved context grounds the answer in information outside the model's training.",
         why="Clean control (text)."),
    dict(id="clean_text_03", cp="", type="MULTIPLE_CHOICE", source=_TOOL,
         q="During tool calling, what must the application do after the model returns a structured tool request?",
         opts=["Execute the named function and return its result to the model",
               "Ask the user to run the function", "Ignore the request", "Retrain the model on the request"],
         correct=1, lo="apply_tool_calling",
         expl="The application executes the requested function and returns the result to the model.",
         why="Clean control (text)."),
    dict(id="clean_text_04", cp="", type="MULTIPLE_CHOICE", source=_EMB,
         q="Why can a vector store find passages relevant to a query using embeddings?",
         opts=["Texts with similar meaning have vectors that are close together",
               "Every embedding is identical", "Embeddings store the exact original words",
               "Embeddings are sorted alphabetically"],
         correct=1, lo="explain_embedding_search",
         expl="Similar meaning yields nearby vectors, enabling relevance search.",
         why="Clean control (text)."),
    dict(id="clean_text_05", cp="", type="MULTIPLE_CHOICE", source=_HF,
         q="What does hosting a demo on a Hugging Face Space let other people do?",
         opts=["Try the model in the browser via a public URL",
               "Edit the model's training data", "Download the user's password",
               "Compile the model to hardware"],
         correct=1, lo="share_a_demo",
         expl="A Space serves the app at a public URL so others can try it in the browser.",
         why="Clean control (text)."),
    dict(id="clean_text_06", cp="", type="MULTIPLE_CHOICE", source=_RAG,
         q="A support team wants answers grounded in their own help articles. Which RAG step makes that possible?",
         opts=["Retrieving the relevant help articles and adding them to the prompt as context",
               "Increasing the model's temperature", "Shortening the model's output",
               "Disabling the knowledge base"],
         correct=1, lo="apply_rag_scenario",
         expl="Retrieving the team's articles into the prompt grounds the answer in their content.",
         why="Clean control (text, grounded scenario)."),
    dict(id="clean_text_07", cp="", type="MULTIPLE_CHOICE", source=_LC,
         q="What do LangChain's standard interfaces describe?",
         opts=["Models, prompts, and output parsers", "Only database drivers",
               "Only CSS stylesheets", "Only network sockets"],
         correct=1, lo="list_langchain_interfaces",
         expl="The interfaces cover models, prompts, and output parsers.",
         why="Clean control (text)."),
    dict(id="clean_code_01", cp="", type="CODE_ANALYSIS", source=_EMB,
         q="What is the output of the following code?",
         code="nums = [2, 4, 6]\nprint(len(nums))", lang="PYTHON",
         opts=["3", "12", "6", "[2, 4, 6]"],
         correct=1, lo="use_len_builtin",
         expl="len([2,4,6]) is 3.",
         why="Clean control (code MC): full code shown, no answer leak, plausible distractors."),
    dict(id="clean_code_02", cp="", type="CODE_ANALYSIS_TEXTUAL", source=_EMB,
         q="What is the exact output of the following code?",
         code="print('ab' * 3)", lang="PYTHON", output="ababab",
         lo="use_string_repetition",
         expl="'ab' repeated 3 times is 'ababab'.",
         why="Clean control (textual): correct expected output."),
    dict(id="clean_code_03", cp="", type="FIB_CODING", source=_EMB,
         q="Fill the blank so the code prints twenty dashes.",
         code="print('-' <InlineBlank>* 20</InlineBlank>)", lang="PYTHON", output="--------------------",
         lo="use_string_repetition",
         expl="'-' * 20 prints twenty dashes.",
         why="Clean control (FIB): exactly one blank at the tested token, correct fill."),
]


# ─────────────────────────────────────────────────────────────────────────────────────────────────
# Sheet 2 — per-set cases (deterministic score_variant_set). Each mini-set is a list of variant specs.
# spec: (variant_type, base_question_keys, question_type, has_code_flag). Verdict recomputed live.
# ─────────────────────────────────────────────────────────────────────────────────────────────────

PER_SET_CASES: List[dict] = [
    dict(set_id="set_1.4_violate", cp="1.4",
         why="One variant lost its base linkage (base_question_keys='NA') → redundancy can't be guaranteed.",
         variants=[("fill", "lc_q1", "MULTIPLE_CHOICE"), ("tf_true", "lc_q1", "MULTIPLE_CHOICE"),
                   ("multi", "NA", "MULTIPLE_CHOICE"), ("v2", "lc_q1", "MULTIPLE_CHOICE")]),
    dict(set_id="set_4.1_violate", cp="4.1",
         why="Fewer than 3 distinct variant types in the set (only 'v2').",
         variants=[("v2", "lc_q1", "MULTIPLE_CHOICE"), ("v2", "lc_q2", "MULTIPLE_CHOICE"),
                   ("v2", "lc_q3", "MULTIPLE_CHOICE")]),
    dict(set_id="set_4.2_violate", cp="4.2",
         why="A tf_true variant exists but its tf_false counterpart is missing.",
         variants=[("tf_true", "lc_q1", "MULTIPLE_CHOICE"), ("fill", "lc_q1", "MULTIPLE_CHOICE"),
                   ("multi", "lc_q1", "MULTIPLE_CHOICE")]),
    dict(set_id="set_4.3_violate", cp="4.3",
         why="A code-type variant does not show its code (CODE=NA).",
         variants=[("v2", "lc_q1", "MULTIPLE_CHOICE"), ("fill", "lc_q1", "MULTIPLE_CHOICE"),
                   ("cmcq", "lc_q1", "CODE_ANALYSIS_MULTIPLE_CHOICE")]),  # code type, code left NA
    dict(set_id="set_clean", cp="",
         why="Clean set: ≥3 distinct types, T/F pair present, all linked, no code-without-code.",
         variants=[("tf_true", "lc_q1", "MULTIPLE_CHOICE"), ("tf_false", "lc_q1", "MULTIPLE_CHOICE"),
                   ("fill", "lc_q1", "MULTIPLE_CHOICE"), ("multi", "lc_q1", "MULTIPLE_CHOICE")]),
]

# 4.4 (match-the-following) is exercised via a match variant that fails validate_variant_type. It is
# kept as its own set so the deterministic 4.4 branch is covered.
PER_SET_CASES.insert(4, dict(
    set_id="set_4.4_violate", cp="4.4",
    why="A 'match' variant whose mapping is malformed (fails the deterministic match-format check).",
    variants=[("v2", "lc_q1", "MULTIPLE_CHOICE"), ("fill", "lc_q1", "MULTIPLE_CHOICE"),
              ("match", "lc_q1", "MULTIPLE_CHOICE")],  # match variant made malformed in _build_set_variant
))


# ─────────────────────────────────────────────────────────────────────────────────────────────────
# Builders + validation
# ─────────────────────────────────────────────────────────────────────────────────────────────────

def _opts_dict(opts: Optional[List[str]]) -> Dict[str, str]:
    return {f"OPTION_{i + 1}": t for i, t in enumerate(opts)} if opts else {}


def _correct_str(correct, opts) -> str:
    if correct is None or not opts:
        return ""
    if isinstance(correct, list):
        return ", ".join(f"OPTION_{i}" for i in correct)
    return f"OPTION_{correct}"


def build_question(c: dict) -> Question:
    """Materialize one per-question case into a Question (validates the shape)."""
    return Question(
        qid=c["id"], set_label="set_a",
        question_key=c["id"], question_text=c["q"],
        question_type=c["type"], learning_outcome=c.get("lo", ""),
        code=c.get("code", "NA"), code_language=c.get("lang", "NA"),
        expected_output=c.get("output", ""),
        options=_opts_dict(c.get("opts")),
        correct_option=_correct_str(c.get("correct"), c.get("opts")),
        explanation=c.get("expl", ""),
        eligible_for_rubric=True,
    )


def _build_set_variant(spec: tuple, set_id: str) -> Question:
    vtype, base, qtype = spec
    is_code = qtype in Question.CODE_TYPES
    q = Question(
        qid=f"{set_id}:{vtype}", set_label="set_a", variant_type=vtype,
        base_question_keys=base, question_type=qtype,
        question_text=f"{vtype} variant for {base}",
        options={"OPTION_1": "A", "OPTION_2": "B", "OPTION_3": "C", "OPTION_4": "D"},
        correct_option="OPTION_1",
        # 4.3 case: a code-type variant deliberately left WITHOUT code (CODE=NA).
        code=("NA" if (is_code and set_id == "set_4.3_violate")
              else ("x = 1\nprint(x)" if is_code else "NA")),
        code_language=("PYTHON" if is_code else "NA"),
    )
    return q


def validate_all() -> None:
    """Fail loudly if the dataset drifts from the rubric or a case is malformed."""
    # Every per-question case builds a valid Question.
    for c in PQ_CASES:
        build_question(c)

    # Coverage: each per-question checkpoint violated exactly once; ids exist in the rubric.
    violated = [c["cp"] for c in PQ_CASES if c["cp"]]
    dupes = {x for x in violated if violated.count(x) > 1}
    assert not dupes, f"checkpoint violated more than once: {sorted(dupes)}"
    missing = set(_PER_Q_IDS) - set(violated)
    assert not missing, f"per-question checkpoints with no violation case: {sorted(missing)}"
    unknown = set(violated) - set(c.id for c in CHECKPOINTS)
    assert not unknown, f"cases reference unknown checkpoint ids: {sorted(unknown)}"

    # Clean controls exist and include both text and code.
    cleans = [c for c in PQ_CASES if not c["cp"]]
    assert len(cleans) >= 5, "need clean controls to measure false positives"
    assert any(c["type"] == "MULTIPLE_CHOICE" for c in cleans), "need a clean text control"
    assert any(c["type"] in Question.CODE_TYPES for c in cleans), "need a clean code control"

    # Per-set coverage against _PER_SET_IDS, recomputed deterministically.
    from backend.agent.variants import score_variant_set, validate_variant_type  # local: avoid import cost at module load
    covered = set()
    for case in PER_SET_CASES:
        variants = [_build_set_variant(s, case["set_id"]) for s in case["variants"]]
        # 4.4: make the match variant genuinely malformed so validate_variant_type fails it.
        if case["cp"] == "4.4":
            for v in variants:
                if v.variant_type == "match":
                    v.question_text = "Match the following"  # no valid two-column mapping → format check fails
                    v.options = {"OPTION_1": "left only, no right column"}
                    assert not validate_variant_type(v)[0], "4.4 match variant should fail its format check"
        sc = score_variant_set(variants)
        met = sc.get("met", {})
        if case["cp"]:
            covered.add(case["cp"])
            assert met.get(case["cp"]) is False, (
                f"{case['set_id']}: expected checkpoint {case['cp']} to FAIL, got met={met}")
        else:
            assert sc.get("pass") is True, f"{case['set_id']}: clean set should pass, got met={met}"
    assert covered == set(_PER_SET_IDS), f"per-set coverage gap: {set(_PER_SET_IDS) - covered}"


# ─────────────────────────────────────────────────────────────────────────────────────────────────
# XLSX writer (mirrors backend/catalog/build_prereq_sheet styling)
# ─────────────────────────────────────────────────────────────────────────────────────────────────

_PQ_COLUMNS = [
    "case_id", "checkpoint_id", "checkpoint_name", "category", "scope", "question_type",
    "source_material", "question_text", "code", "code_language", "expected_output",
    "option_1", "option_2", "option_3", "option_4", "correct_option",
    "explanation", "learning_outcome", "expected_verdict", "expected_flagged_checkpoints", "why_it_violates",
]
_PS_COLUMNS = [
    "set_id", "checkpoint_id", "checkpoint_name", "case_role", "variant_type",
    "base_question_keys", "question_type", "has_code", "expected_verdict", "why",
]


def _write(out_path: Path) -> None:
    import openpyxl
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter

    wb = openpyxl.Workbook()
    wb.remove(wb.active)
    wrap = Alignment(wrap_text=True, vertical="top")
    header_font = Font(bold=True, color="FFFFFF")
    header_fill = PatternFill("solid", fgColor="305496")

    def _header(ws, columns, widths):
        ws.append(columns)
        for ci, w in enumerate(widths, start=1):
            ws.column_dimensions[get_column_letter(ci)].width = w
        for cell in ws[1]:
            cell.font = header_font
            cell.fill = header_fill
            cell.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
        ws.freeze_panes = "A2"

    # ── Sheet 1: critic_cases ────────────────────────────────────────────────────────────────────
    ws1 = wb.create_sheet("critic_cases")
    _header(ws1, _PQ_COLUMNS,
            [16, 8, 30, 22, 13, 26, 46, 52, 30, 12, 16, 30, 30, 22, 22, 16, 44, 22, 9, 14, 46])
    for c in PQ_CASES:
        name, cat, scope = _META.get(c["cp"], ("", "", ""))
        opts = c.get("opts") or []
        opts4 = (opts + ["", "", "", ""])[:4]
        ws1.append([
            c["id"], c["cp"] or "—", name, cat, scope, c["type"],
            c["source"], c["q"], c.get("code", "NA"), c.get("lang", "NA"), c.get("output", ""),
            opts4[0], opts4[1], opts4[2], opts4[3], _correct_str(c.get("correct"), opts),
            c.get("expl", ""), c.get("lo", ""),
            "FAIL" if c["cp"] else "PASS", c["cp"], c["why"],
        ])
    for row in ws1.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = wrap

    # ── Sheet 2: per_set_cases (recompute verdicts here too, so the sheet is self-consistent) ─────
    from backend.agent.variants import score_variant_set, validate_variant_type
    ws2 = wb.create_sheet("per_set_cases")
    _header(ws2, _PS_COLUMNS, [18, 8, 30, 10, 14, 20, 30, 9, 9, 60])
    for case in PER_SET_CASES:
        name, _, _ = _META.get(case["cp"], ("", "", ""))
        variants = [_build_set_variant(s, case["set_id"]) for s in case["variants"]]
        if case["cp"] == "4.4":
            for v in variants:
                if v.variant_type == "match":
                    v.question_text = "Match the following"
                    v.options = {"OPTION_1": "left only, no right column"}
        sc = score_variant_set(variants)
        met = sc.get("met", {})
        for v, spec in zip(variants, case["variants"]):
            ws2.append([
                case["set_id"], case["cp"] or "—", name, "member",
                v.variant_type, v.base_question_keys, v.question_type,
                "yes" if v.has_code else "no",
                "PASS" if sc.get("pass") else "FAIL", case["why"],
            ])
    for row in ws2.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = wrap

    # ── Sheet 3: README ──────────────────────────────────────────────────────────────────────────
    ws3 = wb.create_sheet("README")
    ws3.column_dimensions["A"].width = 120
    readme = [
        "Rubric-Critic Golden Test Dataset",
        "",
        "PURPOSE: measure whether the rubric critic (prompt 07_rubric_critic.md) correctly flags each",
        "quality checkpoint. Each 'critic_cases' row is a synthetic question that isolates ONE violation;",
        "clean controls should pass everything (they measure the false-positive rate).",
        "",
        "TWO SCORERS — TWO TABS:",
        "  • critic_cases  — the 34 PER-QUESTION checkpoints judged by the LLM critic. Feed a row's",
        "                    source_material + question to the critic; it should flag exactly the",
        "                    checkpoint in 'expected_flagged_checkpoints' (nothing for clean rows).",
        "  • per_set_cases — the 5 PER-SET checkpoints (1.4, 4.1-4.4) scored DETERMINISTICALLY by",
        "                    variants.score_variant_set (pure Python, NOT the LLM). Verdicts are exact.",
        "",
        "SCORING RULE (scoring.score_question): strict/binary — a question passes only if EVERY applicable",
        "checkpoint is met; any miss → red/FAIL.",
        "",
        "SCOPE: each question is judged only against its own embedded source_material — no prerequisite",
        "context and no corrective-RAG grounding are involved.",
        "",
        "REGENERATE: python -m backend.agent.critic_testset",
    ]
    for line in readme:
        ws3.append([line])

    out_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(out_path)


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="Author the rubric-critic golden test dataset (XLSX).")
    ap.add_argument("--out", default=str(_OUT_DEFAULT), help="output .xlsx path")
    args = ap.parse_args(argv)

    validate_all()
    out = Path(args.out)
    _write(out)

    n_violate = sum(1 for c in PQ_CASES if c["cp"])
    n_clean = sum(1 for c in PQ_CASES if not c["cp"])
    print(f"OK — wrote {out}")
    print(f"  critic_cases : {n_violate} violations (one per per-question checkpoint) + {n_clean} clean controls")
    print(f"  per_set_cases: {len(PER_SET_CASES)} sets covering {sorted(_PER_SET_IDS)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
