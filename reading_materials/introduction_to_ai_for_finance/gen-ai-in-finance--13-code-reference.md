# Code References — Building a Fraud Detection Agent

**Companion document for:** Unit 12  
**Verified current as of:** May 2026

---

## 1. Transformers Pipeline with PEFT

```python
from transformers import pipeline

generator = pipeline("text-generation", model=REPO_NAME, device="cuda")
```

| Item | Detail |
|------|--------|
| Function | <a href="https://huggingface.co/docs/transformers/main_classes/pipelines" target="_blank">`pipeline()` — Transformers reference</a> |
| PEFT support | <a href="https://huggingface.co/docs/peft/main/en/tutorial/peft_integrations" target="_blank">Pipeline automatically loads adapters if repo has `adapter_config.json`</a> |
| `device="cuda"` | Places model on GPU |

---

## 2. Pipeline Inference

```python
output = generator([{"role": "user", "content": question}], max_new_tokens=150, return_full_text=False)[0]
print(output["generated_text"])
```

| Item | Detail |
|------|--------|
| Input format | List of message dicts: `[{"role": "user", "content": "..."}]` |
| `max_new_tokens` | Maximum tokens to generate |
| `return_full_text=False` | Returns only generated text, not the prompt |

---

## 3. @tool Decorator

```python
from langchain.tools import tool

@tool
def analyze_transaction(...) -> str:
    """Docstring becomes tool description."""
    return result
```

| Item | Detail |
|------|--------|
| Decorator | <a href="https://reference.langchain.com/python/langchain/tools" target="_blank">`@tool` — LangChain Tools Reference</a> |
| Docstring | LangChain infers tool description from docstring |
| Return type | Must be `str` |

---

## 4. init_chat_model()

```python
from langchain.chat_models import init_chat_model

llm = init_chat_model("groq:llama-3.1-8b-instant")
```

| Item | Detail |
|------|--------|
| Function | <a href="https://reference.langchain.com/python/langchain/chat_models/base/init_chat_model" target="_blank">`init_chat_model()` — LangChain Reference</a> |
| Format | `"provider:model_name"` |
| Requires | `GROQ_API_KEY` environment variable, `langchain-groq` package |

---

## 5. create_agent()

```python
from langchain.agents import create_agent

agent = create_agent(
    model=llm,
    tools=[analyze_transaction],
    system_prompt=system_prompt
)
```

| Item | Detail |
|------|--------|
| Function | <a href="https://reference.langchain.com/python/langchain/agents/factory/create_agent" target="_blank">`create_agent()` — LangChain Reference</a> |
| `model` | LLM for reasoning (calls tools in a loop until task completes) |
| `tools` | List of tools the agent can call |
| `system_prompt` | Instructions for agent behavior |

---

## 6. agent.invoke()

```python
response = agent.invoke({
    "messages": [{"role": "user", "content": "..."}]
})
print(response["messages"][-1].content)
```

| Item | Detail |
|------|--------|
| Input | `{"messages": [{"role": "user", "content": "..."}]}` |
| Output | `response["messages"][-1].content` — final assistant message |

---

## Common Issues

| Issue | Fix |
|-------|-----|
| Pipeline fails to load adapter | Ensure repo has `adapter_config.json` |
| Tool returns wrong type | Ensure tool returns `str` |
| Groq API error | Set `GROQ_API_KEY` in Colab secrets |
