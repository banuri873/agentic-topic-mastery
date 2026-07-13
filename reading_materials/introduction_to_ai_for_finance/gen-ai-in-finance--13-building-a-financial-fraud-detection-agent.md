
# Building a Financial Fraud Detection Agent

In the previous unit, we evaluated our fine-tuned fraud detection model against a base model using classification metrics. The fine-tuned model can analyze a transaction and output a risk level. But it can only do **one thing**.

In this unit, we wrap that model as a tool and connect it to an agent that can think through problems step by step.

---

## The Challenge

Our fine-tuned model analyzes transactions and outputs risk levels. But it has limits:

| Model Can | Model Cannot |
|---|---|
| Analyze a transaction | Decide what to do next |
| Output risk level | Take multiple steps |
| Provide reasoning | Use other data sources |

**Example:** We ask _"Should I block this $85,000 transfer?"_

The model outputs _"Risk Level: HIGH"_ — but it cannot decide to block the transaction or explain the full context.

---

## The Solution: Agent

What if our AI could think through the problem step by step?

An agent:

- Thinks about what to do
- Uses tools to gather information
- Makes decisions based on results

---

## Steps to Build

1. Creating the Agent
2. Loading the Model
3. Wrapping the Model as a Tool
4. Connecting the Tool & Testing

---

## Step 1: Creating the Agent

### Why Not Use the Fine-Tuned Model as Agent Brain

Our fine-tuned model is a specialist — it learned one task (fraud detection) extremely well. But an agent needs a generalist that can:

- Understand what the user is asking
- Decide which tool to call and when
- Interpret tool results and form a response

A 1.5B-parameter model fine-tuned on fraud data doesn't have these reasoning abilities. We use a larger model (**Llama 3.1 8B via Groq**) as the agent's brain for general reasoning, and our fine-tuned model as a specialized tool it calls when it needs fraud analysis.

### Pairing a Specialist with a Generalist

| Component | Role | Model |
|---|---|---|
| Agent brain | Reasoning, tool selection | Llama 3.1 8B (via Groq) |
| Fraud tool | Fraud detection | Our fine-tuned Qwen 1.5B |

### Companies Using This Pattern

This "brain + specialist tool" pattern is used in real-world applications by major companies:

- **AWS** — specialized models as tools within unified agent frameworks (<a href="https://aws.amazon.com/solutions/guidance/multi-agent-orchestration-on-aws/" target="_blank">AWS Multi-Agent Orchestration</a>)
- **Microsoft Azure** — dynamic agent selection based on task requirements (<a href="https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/ai-agent-design-patterns" target="_blank">Azure AI Agent Design Patterns</a>)
- **OpenAI** — distilling large models into smaller task-specific models (<a href="https://cookbook.openai.com/examples/fine_tuning_for_function_calling" target="_blank">Fine-tuning for Function Calling</a>)
- **NVIDIA** — small orchestrators directing specialized models outperform single large models (<a href="https://developer.nvidia.com/blog/train-small-orchestration-agents-to-solve-big-problems/" target="_blank">Train Small Orchestration Agents</a>)

### Installing Required Packages

```python
!pip install -q langchain langchain-groq
```

Go to <a href="https://console.groq.com/keys" target="_blank">console.groq.com/keys</a> → Sign Up (free, no credit card) → Create API Key. Add it to Colab Secrets as `GROQ_API_KEY`.

```python
import os
from google.colab import userdata

os.environ["GROQ_API_KEY"] = userdata.get("GROQ_API_KEY")
```

### Initializing the LLM

```python
from langchain.chat_models import init_chat_model

llm = init_chat_model("groq:llama-3.1-8b-instant")
```

### Creating the Agent

```python
from langchain.agents import create_agent

system_prompt = """You are a fraud detection assistant.
Help the user decide whether a transaction looks risky and explain your reasoning clearly."""

agent = create_agent(
    model=llm,
    tools=[],  # no tools attached yet
    system_prompt=system_prompt
)

print("Agent ready — no tools attached.")
```

---

## Step 2: Loading the Model

### Teaching the Model to Detect Fraud

Our agent can think and reply, but it has no idea how to spot fraud. The fine-tuned model from the previous sessions — that's where the learned fraud patterns live. We need to load it so the agent can call it as a tool.

### Upgrade torchao

Colab ships with an outdated `torchao` version. Upgrade it before loading:

```python
!pip install -q --upgrade torchao
```

<MultiLineNote>After this cell runs, go to **Runtime → Restart runtime**, then re-run all cells from the top before continuing.</MultiLineNote>

### Install Model Libraries

```python
!pip install -q transformers peft
```

### Load the Model

```python
from transformers import pipeline

repo_name = "YOUR_USERNAME/fraud-detector"  # Replace with your repo

generator = pipeline("text-generation", model=repo_name, device="cuda")
```

---

## Step 3: Wrapping the Model as a Tool

### Marking the Function as a Tool

Our model can analyze transactions, but the agent doesn't know how to use it yet. We wrap the model in a function and mark it as a tool — this tells the agent: _"Call this function when you need fraud analysis."_

- `@tool` — registers the function as a LangChain tool
- **Docstring** — tells the agent when and why to use this tool

```python
from langchain.tools import tool

@tool
def analyze_transaction(
    transaction_type: str,
    amount: float,
    sender_balance_before: float,
    sender_balance_after: float,
    recipient_balance_before: float,
    recipient_balance_after: float
) -> str:
    """Analyze a financial transaction for fraud risk.
    Returns risk level (HIGH/LOW) with reasoning."""

    prompt = f"""Analyze this transaction for fraud risk:
- Type: {transaction_type}
- Amount: ${amount:,.2f}
- Sender Balance Before: ${sender_balance_before:,.2f}
- Sender Balance After: ${sender_balance_after:,.2f}
- Recipient Balance Before: ${recipient_balance_before:,.2f}
- Recipient Balance After: ${recipient_balance_after:,.2f}"""

    messages = [{"role": "user", "content": prompt}]
    output = generator(messages, max_new_tokens=150, return_full_text=False)[0]

    return output["generated_text"]
```

**What's happening:**
- The function takes transaction details as individual parameters
- Formats them into the same prompt structure used during training
- Passes the prompt to the `generator` (our fine-tuned model)
- Returns the model's raw output back to the agent

---

## Step 4: Connecting the Tool & Testing

### Connect the Tool to the Agent

Now we rebuild the agent with the fraud tool attached and a system prompt that tells it what to do with the result:

```python
system_prompt = """You are a fraud detection assistant.

When asked about a transaction, use the analyze_transaction tool to check for fraud risk.

Based on the analysis:
- If HIGH risk: Recommend blocking the transaction
- If LOW risk: Recommend approving the transaction

Always explain your reasoning clearly."""

agent = create_agent(
    model=llm,
    tools=[analyze_transaction],
    system_prompt=system_prompt,
)

print("Agent ready with the fraud tool attached.")
```

### Invoking the Agent

```python
response = agent.invoke({
    "messages": [{"role": "user", "content": """Analyze this:
- Type: PAYMENT
- Amount: $150
- Sender balance: $5,000 before, $4,850 after
- Recipient balance: $1,000 before, $1,150 after"""}]
})

print(response["messages"][-1].content)
```

---

# References

- AWS Multi-Agent Orchestration — <a href="https://aws.amazon.com/solutions/guidance/multi-agent-orchestration-on-aws/" target="_blank">aws.amazon.com/solutions/guidance/multi-agent-orchestration-on-aws</a>
- Azure AI Agent Design Patterns — <a href="https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/ai-agent-design-patterns" target="_blank">learn.microsoft.com/.../ai-agent-design-patterns</a>
- OpenAI — Fine-tuning for Function Calling — <a href="https://cookbook.openai.com/examples/fine_tuning_for_function_calling" target="_blank">cookbook.openai.com/examples/fine_tuning_for_function_calling</a>
- NVIDIA — Train Small Orchestration Agents — <a href="https://developer.nvidia.com/blog/train-small-orchestration-agents-to-solve-big-problems/" target="_blank">developer.nvidia.com/blog</a>
- Groq Console — <a href="https://console.groq.com/keys" target="_blank">console.groq.com/keys</a>
- LangChain Python Docs — <a href="https://python.langchain.com" target="_blank">python.langchain.com</a>
