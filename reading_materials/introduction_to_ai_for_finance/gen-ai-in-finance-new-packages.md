# Gen AI in Finance — Package Reference

## New Packages vs Sem 1 & Sem 2

Only **2 packages** are introduced in Gen AI in Finance that are **not present** in the Sem 1/Sem 2 package list.

> `ragas` and `langsmith` are **NOT new** — both are already part of the Sem 1/Sem 2 list (used in Introduction to LLM Evaluation and Introduction to Agent Evaluation).

| Package Name   | Version | Size (MiB) | Session Name                                                                    |
| -------------- | ------- | ---------- | ------------------------------------------------------------------------------- |
| finnhub-python | 2.4.27  | 0.12       | Building a Stock Trading Agent Part 2, Integrating LangSmith with Trading Agent |
| jsonref        | 1.1.0   | 0.05       | Evaluating the Personal Finance AI Advisor                                      |

---

## Per-Session Package Breakdown

### Session 01 — Your AI Journey So Far

No packages required.

---

### Session 03 — Building a Personal Finance AI Advisor

| Package                  | Status                 |
| ------------------------ | ---------------------- |
| langchain-community      | Existing (Sem 1/Sem 2) |
| pypdf                    | Existing (Sem 1/Sem 2) |
| langchain                | Existing (Sem 1/Sem 2) |
| langchain-text-splitters | Existing (Sem 1/Sem 2) |
| langchain-huggingface    | Existing (Sem 1/Sem 2) |
| langchain-chroma         | Existing (Sem 1/Sem 2) |
| langchain-google-genai   | Existing (Sem 1/Sem 2) |
| gradio                   | Existing (Sem 1/Sem 2) |
| assemblyai               | Existing (Sem 1/Sem 2) |

> `murf` is used via REST API calls (`requests`) — no pip install in this session.

---

### Session 04 — Evaluating the Personal Finance AI Advisor

| Package      | Status                 |
| ------------ | ---------------------- |
| ragas        | Existing (Sem 1/Sem 2) |
| google-genai | Existing (Sem 1/Sem 2) |
| **jsonref**  | **NEW**                |

---

### Session 05 — Enhancing Productivity with AI

No packages required.

---

### Session 06 — Building a Stock Trading Agent Part 1

| Package                | Status                 |
| ---------------------- | ---------------------- |
| langchain              | Existing (Sem 1/Sem 2) |
| langchain-google-genai | Existing (Sem 1/Sem 2) |
| requests               | Pre-installed in Colab |


---

### Session 07 — Building a Stock Trading Agent Part 2

| Package            | Status  |
| ------------------ | ------- |
| **finnhub-python** | **NEW** |

> Alpaca paper trading is accessed via REST API using `requests` — no separate package needed.

---

### Session 08 — Introduction to LLM Observability

| Package                | Status                 |
| ---------------------- | ---------------------- |
| langchain-google-genai | Existing (Sem 1/Sem 2) |
| langsmith              | Existing (Sem 1/Sem 2) |

---

### Session 09 — Integrating LangSmith with Trading Agent

No new pip installs. Uses packages already installed in Sessions 06–08:

| Package                | Installed In            |
| ---------------------- | ----------------------- |
| langchain              | Session 06              |
| langchain-google-genai | Session 06 / Session 08 |
| requests               | Session 06              |
| finnhub-python         | Session 07              |
| langsmith              | Session 08              |
