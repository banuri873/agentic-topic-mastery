# Gen AI in Finance — Packages Required (Sessions 1–13)

> **Loaded Previously** column compares against the pre-installed package list (langchain-community, google-genai, langchain-core, groq, langchain, langchain-google-genai, agents, langchain-tavily, langchain-text-splitters, langchain-huggingface, langchain-groq, langchain-chroma, python-dotenv, torch). **Yes** = already pinned in the existing env; **No** = needs a fresh install for this curriculum.

| Package Name | Version | Size (MiB) | Loaded Previously | Session Name |
|--------------|---------|------------|-------------------|--------------|
| langchain | 1.0.x | 0.91 | Yes | Building a Personal Finance AI Advisor; Evaluating the Personal Finance AI Advisor; Building a Stock Trading Agent (Part 1); Building a Stock Trading Agent (Part 2); Integrating LangSmith with Trading Agent; Building a Fraud Detection Agent |
| langchain-community | 0.4.x | 20.84 | Yes | Building a Personal Finance AI Advisor; Evaluating the Personal Finance AI Advisor |
| langchain-core | 1.0.x | 4.59 | Yes | Pulled in by all LangChain installs (Personal Finance AI Advisor; Evaluating Personal Finance AI Advisor; Stock Trading Agent Part 1; Stock Trading Agent Part 2; Introduction to LLM Observability; Integrating LangSmith with Trading Agent; Building a Fraud Detection Agent) |
| langchain-text-splitters | 1.0.x | 0.25 | Yes | Building a Personal Finance AI Advisor; Evaluating the Personal Finance AI Advisor |
| langchain-huggingface | 1.0.x | 0.22 | Yes | Building a Personal Finance AI Advisor; Evaluating the Personal Finance AI Advisor |
| langchain-chroma | 1.0.x | 0.12 | Yes | Building a Personal Finance AI Advisor; Evaluating the Personal Finance AI Advisor |
| langchain-google-genai | 2.x | 0.51 | Yes | Building a Personal Finance AI Advisor; Evaluating the Personal Finance AI Advisor; Building a Stock Trading Agent (Part 1); Building a Stock Trading Agent (Part 2); Introduction to LLM Observability; Integrating LangSmith with Trading Agent |
| langchain-groq | 0.3.x | 0.15 | Yes | Building a Fraud Detection Agent |
| langsmith | 0.2.x | 0.50 | No | Introduction to LLM Observability; Integrating LangSmith with Trading Agent |
| google-genai | 1.x | 7.23 | Yes | Evaluating the Personal Finance AI Advisor |
| ragas | 0.2.x | 1.20 | No | Evaluating the Personal Finance AI Advisor |
| jsonref | 1.1.x | 0.05 | No | Evaluating the Personal Finance AI Advisor |
| pypdf | 5.x | 1.50 | No | Building a Personal Finance AI Advisor; Evaluating the Personal Finance AI Advisor |
| gradio | 5.x | 18.50 | No | Building a Personal Finance AI Advisor |
| assemblyai | 0.3x | 0.30 | No | Building a Personal Finance AI Advisor |
| requests | 2.32.x | 0.45 | No | Building a Personal Finance AI Advisor; Building a Stock Trading Agent (Part 1); Building a Stock Trading Agent (Part 2) |
| finnhub-python | 2.4.x | 0.10 | No | Building a Stock Trading Agent (Part 2); Integrating LangSmith with Trading Agent |
| datasets | 3.x | 1.80 | No | Fine-tuning a Fraud Detection Assistant (Part 1); Fine-tuning a Fraud Detection Assistant (Part 2); Evaluating the Fine-tuned Model |
| transformers | 4.4x | 12.50 | No | Fine-tuning a Fraud Detection Assistant (Part 2); Evaluating the Fine-tuned Model; Building a Fraud Detection Agent |
| peft | 0.13.x | 0.40 | No | Fine-tuning a Fraud Detection Assistant (Part 2); Evaluating the Fine-tuned Model; Building a Fraud Detection Agent |
| trl | 0.12.x | 0.50 | No | Fine-tuning a Fraud Detection Assistant (Part 2) |
| bitsandbytes | 0.45.x | 65.00 | No | Fine-tuning a Fraud Detection Assistant (Part 2) |
| accelerate | 1.x | 0.45 | No | Fine-tuning a Fraud Detection Assistant (Part 2) |
| torchao | 0.7.x | 8.20 | No | Fine-tuning a Fraud Detection Assistant (Part 2); Evaluating the Fine-tuned Model; Building a Fraud Detection Agent |
| torch | 2.5+ | 1763.85 | Yes | Fine-tuning a Fraud Detection Assistant (Part 2) — used directly via `torch.bfloat16` |
| huggingface_hub | 0.26.x | 1.20 | No | Fine-tuning a Fraud Detection Assistant (Part 2) — `notebook_login` for pushing model |
| scikit-learn | 1.5.x | 30.00 | No | Evaluating the Fine-tuned Model |
| **Compatibility Resolvers** | | | | |
| tokenizers | 0.20.x | 3.10 | No | Pulled in by `transformers` (Fine-tuning Part 2; Evaluating the Fine-tuned Model; Building a Fraud Detection Agent) |
| safetensors | 0.4.x | 0.55 | No | Pulled in by `transformers` + `peft` (Fine-tuning Part 2; Evaluating the Fine-tuned Model; Building a Fraud Detection Agent) |
| sentencepiece | 0.2.x | 1.40 | No | Required by Qwen tokenizer (Fine-tuning Part 2; Evaluating the Fine-tuned Model; Building a Fraud Detection Agent) |
| protobuf | 5.x | 0.40 | No | Required by `transformers` + Google SDKs (across all sessions that use them) |
| pyarrow | 18.x | 35.00 | No | Backing format for `datasets` (Fine-tuning Part 1; Fine-tuning Part 2; Evaluating the Fine-tuned Model) |
| fsspec | 2024.x | 0.30 | No | Required by `datasets` + `huggingface_hub` (Fine-tuning Part 1; Fine-tuning Part 2; Evaluating the Fine-tuned Model; Building a Fraud Detection Agent) |
| pydantic | 2.x | 1.50 | No | Required by `langchain` v1 + `ragas` (Personal Finance AI Advisor; Evaluating Personal Finance AI Advisor; Stock Trading Agent Part 1; Stock Trading Agent Part 2; Integrating LangSmith with Trading Agent; Building a Fraud Detection Agent) |
| chromadb | 0.5.x | 4.50 | No | Backing store for `langchain-chroma` (Building a Personal Finance AI Advisor; Evaluating the Personal Finance AI Advisor) |

> Versions and sizes above are best-known recent values — please validate fresh with `pip install` + `pip show <pkg>` in your Colab/target env, since exact pins resolve based on the install order and the rest of the stack.

---

## Fine-Tuning Related Packages

Used for training, loading, evaluating, or running inference on the fine-tuned fraud-detection model.

| Package Name | Version | Size (MiB) | Loaded Previously | Session Name |
|--------------|---------|------------|-------------------|--------------|
| datasets | 3.x | 1.80 | No | Fine-tuning a Fraud Detection Assistant (Part 1); Fine-tuning a Fraud Detection Assistant (Part 2); Evaluating the Fine-tuned Model |
| transformers | 4.4x | 12.50 | No | Fine-tuning a Fraud Detection Assistant (Part 2); Evaluating the Fine-tuned Model; Building a Fraud Detection Agent |
| peft | 0.13.x | 0.40 | No | Fine-tuning a Fraud Detection Assistant (Part 2); Evaluating the Fine-tuned Model; Building a Fraud Detection Agent |
| trl | 0.12.x | 0.50 | No | Fine-tuning a Fraud Detection Assistant (Part 2) |
| bitsandbytes | 0.45.x | 65.00 | No | Fine-tuning a Fraud Detection Assistant (Part 2) |
| accelerate | 1.x | 0.45 | No | Fine-tuning a Fraud Detection Assistant (Part 2) |
| torchao | 0.7.x | 8.20 | No | Fine-tuning a Fraud Detection Assistant (Part 2); Evaluating the Fine-tuned Model; Building a Fraud Detection Agent |
| torch | 2.5+ | 1763.85 | Yes | Fine-tuning a Fraud Detection Assistant (Part 2) — used directly via `torch.bfloat16` |
| huggingface_hub | 0.26.x | 1.20 | No | Fine-tuning a Fraud Detection Assistant (Part 2) — `notebook_login` for pushing model |
| scikit-learn | 1.5.x | 30.00 | No | Evaluating the Fine-tuned Model |
| **Compatibility Resolvers** | | | | |
| tokenizers | 0.20.x | 3.10 | No | Pulled in by `transformers` (Fine-tuning Part 2; Evaluating the Fine-tuned Model; Building a Fraud Detection Agent) |
| safetensors | 0.4.x | 0.55 | No | Pulled in by `transformers` + `peft` (Fine-tuning Part 2; Evaluating the Fine-tuned Model; Building a Fraud Detection Agent) |
| sentencepiece | 0.2.x | 1.40 | No | Required by Qwen tokenizer (Fine-tuning Part 2; Evaluating the Fine-tuned Model; Building a Fraud Detection Agent) |
| pyarrow | 18.x | 35.00 | No | Backing format for `datasets` (Fine-tuning Part 1; Fine-tuning Part 2; Evaluating the Fine-tuned Model) |
| fsspec | 2024.x | 0.30 | No | Required by `datasets` + `huggingface_hub` (Fine-tuning Part 1; Fine-tuning Part 2; Evaluating the Fine-tuned Model; Building a Fraud Detection Agent) |

---

## Remaining Packages

Used for RAG, LLM apps, agents, observability, and the LangChain-side of the fraud-detection agent.

| Package Name | Version | Size (MiB) | Loaded Previously | Session Name |
|--------------|---------|------------|-------------------|--------------|
| langchain | 1.0.x | 0.91 | Yes | Building a Personal Finance AI Advisor; Evaluating the Personal Finance AI Advisor; Building a Stock Trading Agent (Part 1); Building a Stock Trading Agent (Part 2); Integrating LangSmith with Trading Agent; Building a Fraud Detection Agent |
| langchain-community | 0.4.x | 20.84 | Yes | Building a Personal Finance AI Advisor; Evaluating the Personal Finance AI Advisor |
| langchain-core | 1.0.x | 4.59 | Yes | Pulled in by all LangChain installs (Personal Finance AI Advisor; Evaluating Personal Finance AI Advisor; Stock Trading Agent Part 1; Stock Trading Agent Part 2; Introduction to LLM Observability; Integrating LangSmith with Trading Agent; Building a Fraud Detection Agent) |
| langchain-text-splitters | 1.0.x | 0.25 | Yes | Building a Personal Finance AI Advisor; Evaluating the Personal Finance AI Advisor |
| langchain-huggingface | 1.0.x | 0.22 | Yes | Building a Personal Finance AI Advisor; Evaluating the Personal Finance AI Advisor |
| langchain-chroma | 1.0.x | 0.12 | Yes | Building a Personal Finance AI Advisor; Evaluating the Personal Finance AI Advisor |
| langchain-google-genai | 2.x | 0.51 | Yes | Building a Personal Finance AI Advisor; Evaluating the Personal Finance AI Advisor; Building a Stock Trading Agent (Part 1); Building a Stock Trading Agent (Part 2); Introduction to LLM Observability; Integrating LangSmith with Trading Agent |
| langchain-groq | 0.3.x | 0.15 | Yes | Building a Fraud Detection Agent |
| langsmith | 0.2.x | 0.50 | No | Introduction to LLM Observability; Integrating LangSmith with Trading Agent |
| google-genai | 1.x | 7.23 | Yes | Evaluating the Personal Finance AI Advisor |
| ragas | 0.2.x | 1.20 | No | Evaluating the Personal Finance AI Advisor |
| jsonref | 1.1.x | 0.05 | No | Evaluating the Personal Finance AI Advisor |
| pypdf | 5.x | 1.50 | No | Building a Personal Finance AI Advisor; Evaluating the Personal Finance AI Advisor |
| gradio | 5.x | 18.50 | No | Building a Personal Finance AI Advisor |
| assemblyai | 0.3x | 0.30 | No | Building a Personal Finance AI Advisor |
| requests | 2.32.x | 0.45 | No | Building a Personal Finance AI Advisor; Building a Stock Trading Agent (Part 1); Building a Stock Trading Agent (Part 2) |
| finnhub-python | 2.4.x | 0.10 | No | Building a Stock Trading Agent (Part 2); Integrating LangSmith with Trading Agent |
| **Compatibility Resolvers** | | | | |
| protobuf | 5.x | 0.40 | No | Required by `transformers` + Google SDKs |
| pydantic | 2.x | 1.50 | No | Required by `langchain` v1 + `ragas` (Personal Finance AI Advisor; Evaluating Personal Finance AI Advisor; Stock Trading Agent Part 1; Stock Trading Agent Part 2; Integrating LangSmith with Trading Agent; Building a Fraud Detection Agent) |
| chromadb | 0.5.x | 4.50 | No | Backing store for `langchain-chroma` (Building a Personal Finance AI Advisor; Evaluating the Personal Finance AI Advisor) |
