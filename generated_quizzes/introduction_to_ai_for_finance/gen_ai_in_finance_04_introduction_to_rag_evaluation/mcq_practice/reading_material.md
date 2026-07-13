# Introduction to RAG Evaluation

In this session, we explore how to systematically evaluate a Personal Finance AI Advisor using RAGAS, an open-source framework designed specifically for assessing RAG systems.

## What We've Built

In the previous unit, we built a Personal Finance AI Advisor that answers questions using official government documents. But when someone asks "What's the GST rate on laptops?" and the advisor says 12% instead of 18% — that's real money lost. When an LLM hallucinates a tax-saving scheme that doesn't exist, that's bad financial advice.

This raises a critical question: How do we know our advisor is actually working correctly? We need to evaluate our RAG system systematically.

## Recap: LLM Application Evaluation

There are different metrics to measure different aspects of AI system performance. The most important automated metrics include **BLEU** and **BERTScore**.

**LLM-as-a-Judge** is the process of using LLMs to evaluate LLM (system) outputs. Think of it like this: your AI application generates a response, a separate "judge" LLM reviews that response, and the judge gives a score and explains why.

## LLM vs RAG Evaluation

Previously we learned general LLM evaluation — metrics, scoring outputs. RAG systems need their own kind of evaluation because there are two things to check: did the retriever find the right documents, and did the LLM use them correctly?

## RAG Evaluation Frameworks

A few popular open-source frameworks are built specifically for RAG Evaluation:

**RAGAS**, **LangSmith**, **TruLens**, **DeepEval**, **Phoenix (Arize)**, and many more.

## RAGAS

### What is RAGAS

> **RAGAS** (Retrieval Augmented Generation Assessment) is an open-source library that automatically evaluates our RAG system. Instead of manually checking every answer, RAGAS uses an LLM to judge how well our system is working — both the retrieval (did we find the right documents?) and the generation (did we use them correctly?)

RAGAS is pronounced as **"Rag-us"**.

### The 4 RAGAS Metrics

The four core metrics in RAGAS are **Context Precision**, **Context Recall**, **Answer Relevancy**, and **Faithfulness**.

#### Context Precision

> **Context Precision** is a metric that evaluates the retriever's ability to rank relevant chunks higher than irrelevant ones for a given query in the retrieved context. Specifically, it assesses the degree to which relevant chunks in the retrieved context are placed at the top of the ranking.

Compares: Retrieved Documents vs Question + Reference Answer.

The simple idea: high precision means retrieved chunks are useful; low precision means many irrelevant chunks are retrieved.

**Example:** A student asks about GST on laptops. If the top retrieved chunk is about insurance and the laptop GST chunk is at position 3, Context Precision will be low — the retriever found the right information but ranked it poorly.

#### Context Recall

> **Context Recall** measures how many of the relevant documents were successfully retrieved. It focuses on not missing important results. Higher recall means fewer relevant documents were left out. In short, recall is about not missing anything important.

Compares: Retrieved Documents vs Reference Answer.

The simple idea: high recall means most important chunks were retrieved; low recall means some important information was missed.

**Example:** The ground truth says Section 80C covers "life insurance, provident fund, ELSS, bank deposits, NPS, NSC, and housing loan principal." If the retrieved chunks only mention 3 of these 7, Context Recall is low — the retriever missed important information.

#### Faithfulness

> **Faithfulness** measures how factually consistent a response is with the retrieved context. It ranges from 0 to 1, with higher scores indicating better consistency.

Compares: Response vs Retrieved Documents.

It checks whether the LLM used the provided context correctly or hallucinated extra information.

**Example:** The retrieved documents say PPF interest rate is 7.1%. If the advisor says 8.5%, it hallucinated a number — Faithfulness score will be low.

#### Answer Relevancy

> **Answer Relevancy** measures how relevant a response is to the user input. It ranges from 0 to 1, with higher scores indicating better alignment with the user input.

Compares: Response vs Input Question.

**Example:** A student asks "What's the GST on laptops?" If the advisor responds with a long explanation of what GST is and its history but never gives the actual rate, Answer Relevancy will be low.

## Evaluating Personal Finance Advisor Using RAGAS

### Evaluation Plan

Here's the evaluation plan:

1. **Prepare test questions** — Write questions with known correct answers (ground truth) based on what's actually in the government documents.
2. **Run the RAG bot** — Pass each question through our advisor and collect the generated answer and the retrieved document chunks.
3. **Feed into RAGAS** — Give RAGAS the questions, answers, retrieved contexts, and ground truths — it scores each metric automatically using an LLM as judge.
4. **Inspect results** — Look at per-question scores to find exactly where the advisor is struggling.

### Personal Finance AI Advisor

The Personal Finance AI Advisor is provided as initial code. It loads the SEBI Financial Education Booklet and GST Ready Reckoner into a vector store, and answers questions using retrieval and Gemini. For evaluation, the `rag_bot` function returns both the answer and the retrieved documents — so RAGAS can inspect each part separately.

### The Test Data

To evaluate our advisor, we need test questions paired with **ground truth answers** — the known correct answers based on what's actually in the government documents. These ground truth answers are based on what's actually in the SEBI Financial Education Booklet and the GST Ready Reckoner.

```python
test_questions = [
    {
        "question": "What is the GST rate on laptops and computers?",
        "ground_truth": "Laptops and computers attract 18% GST.",
    },
    {
        "question": "What are the tax saving options under Section 80C?",
        "ground_truth": "Section 80C of the Income Tax Act allows deductions through investments in life insurance, provident fund, ELSS mutual fund schemes, 5-year bank term deposits, NPS Tier 1 account, National Savings Certificate, and housing loan principal repayment.",
    },
]
```

## Evaluating with RAGAS

### Collecting RAG Outputs

RAGAS needs the actual outputs from our RAG application — not just questions and ground truth, but also the generated answers and retrieved documents. We run the RAG bot on each test question and collect everything.

The four fields collected for each question are:

`user_input` — The question asked. `response` — The answer generated by the RAG bot. `retrieved_contexts` — The document chunks that were retrieved. `reference` — The ground truth (expected correct answer).

```python
from pprint import pprint

eval_data = []
for item in test_questions:
    result = rag_bot(item["question"])
    eval_data.append({
        "user_input": item["question"],
        "response": result["answer"],
        "retrieved_contexts": [doc.page_content for doc in result["documents"]],
        "reference": item["ground_truth"],
    })
pprint(eval_data)
```

### Configuring the Evaluator LLM

RAGAS uses an LLM internally to judge outputs — it reads the response, checks claims against the context, and assigns scores. Install `ragas` (the evaluation framework) and `google-genai` (the Google Gemini SDK that RAGAS will use as the evaluator LLM):

```bash
!pip install -qU ragas google-genai
```

#### Introducing llm_factory

`llm_factory` is RAGAS's helper for creating an evaluator LLM. We give it the model name, the provider ("google", "openai", etc.), and a pre-initialized client — it returns an LLM object that any RAGAS metric can use as judge.

```python
llm_factory(model_name, provider="google", client=genai_client)
```

In simple terms, `llm_factory()` means: "Convert this AI model into a format RAGAS can use."

#### Initializing the Evaluator LLM

```python
import os
from google import genai
from google.colab import userdata
from ragas.llms import llm_factory

os.environ["GOOGLE_API_KEY"] = userdata.get("GEMINI_API_KEY")

client = genai.Client(api_key=os.environ.get("GOOGLE_API_KEY"))
evaluator_llm = llm_factory("gemini-2.5-flash", provider="google", client=client)
```

### Creating the Metrics

Each RAGAS metric is a class. We create one instance per metric, passing in the evaluator LLM.

<MultiLineNote>
There's a known compatibility issue between the new `ragas.metrics.collections` module and Gemini's `google-genai` SDK — tracked upstream in instructor#1658 and documented in the official RAGAS Gemini integration guide. For now, we'll use the previous `ragas.metrics` API instead.
</MultiLineNote>

```python
from ragas.metrics import Faithfulness, ContextPrecision, ContextRecall

faithfulness = Faithfulness(llm=evaluator_llm)
context_precision = ContextPrecision(llm=evaluator_llm)
context_recall = ContextRecall(llm=evaluator_llm)
```

### Scoring the Test Questions

At this point we have everything we need — the collected `eval_data`, the evaluator LLM, and the metric instances. The final step is to feed all of this to RAGAS so it can score each question against each metric.

RAGAS does this in two small steps: first we wrap our `eval_data` into the standard input format that RAGAS expects, then we hand that wrapped dataset to RAGAS's evaluation function along with our metrics and evaluator LLM.

#### Installing jsonref

```bash
!pip install -qU jsonref
```

Install `jsonref` — RAGAS uses it internally to resolve JSON schema references in its prompt models while scoring the metrics.

#### RAGAS Evaluation Dataset

`EvaluationDataset` is RAGAS's standard input format for evaluation. We build it from our `eval_data` list — a list of dicts where each dict has the four fields RAGAS expects (`user_input`, `response`, `retrieved_contexts`, `reference`). The `.from_list()` classmethod converts our Python list into the dataset object that `evaluate()` can consume.

```python
eval_dataset = EvaluationDataset.from_list(eval_data)
```

#### The evaluate() Function

`evaluate()` is the function that runs all our metrics over the entire dataset in a single call. We give it the dataset, the list of metrics, and the evaluator LLM — it scores every question against every metric and returns the combined results.

```python
results = evaluate(dataset=eval_dataset, metrics=[...], llm=evaluator_llm)
```

Now, load the `eval_data` we collected into an `EvaluationDataset` object and evaluate our RAG system on it using the metrics we defined above:

```python
from ragas import evaluate, EvaluationDataset

eval_dataset = EvaluationDataset.from_list(eval_data)

results = evaluate(
    dataset=eval_dataset,
    metrics=[faithfulness, context_precision, context_recall],
    llm=evaluator_llm,
)
print(results)
```

## Understanding Our Results

### What the Scores Mean

Each RAGAS metric returns a score between 0 and 1.

| Score Range | Meaning |
| ----------- | ------- |
| 0.9 - 1.0 | Excellent — the advisor is performing well |
| 0.7 - 0.9 | Good — minor issues to address |
| 0.5 - 0.7 | Needs improvement — investigate the weak areas |
| Below 0.5 | Serious issues — the advisor is unreliable on these questions |

### Debugging with Metrics

When a score is low, the metric tells us exactly where to look:

| Low Metric | The Problem | What to Fix |
| ---------- | ----------- | ----------- |
| Faithfulness | LLM is hallucinating beyond the documents | Strengthen the system prompt ("use ONLY the provided documents"), lower temperature |
| Context Precision | Relevant chunks are ranked too low in retrieved results | Improve chunking, try different chunk sizes, or use a different embedding model |
| Context Recall | Retriever is missing important information that exists in the documents | Increase `k` (retrieve more chunks), reduce chunk size for finer granularity |

## Try It Yourself

RAGAS ships many more metrics beyond the ones we've used here. Browse the RAGAS metrics reference, pick one or two that interest you, plug them into the same `evaluate()` call, and see what new insights they give you about the advisor's performance.

## Key Takeaways

This session covered Introduction to RAG Evaluation and Evaluating a Personal Finance Advisor Using RAGAS.