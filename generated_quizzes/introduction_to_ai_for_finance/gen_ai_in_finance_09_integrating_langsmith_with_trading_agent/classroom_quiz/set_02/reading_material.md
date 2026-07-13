## Step 2: Running the Agent with Tracing

The Stock Trading Agent is provided as initial code. Open the code reference for this unit, run all cells to load all tools and set up the agent, then return here.

### Run a Query

```python
response = agent.invoke({
    "messages": [{"role": "user", "content": "Should I buy Nvidia today?"}]
})
print(response["messages"][-1].content)
```

The agent runs normally and gives a response. Behind the scenes, every step is being recorded in LangSmith.

---

## Step 3: Viewing Traces in the Dashboard

Go to <a href="https://smith.langchain.com" target="_blank">smith.langchain.com</a> and open the `trading-agent` project. Select any node in the tree to see the full input, output, and metadata for that step.

Each trace shows:

| Field | Example |
|---|---|
| Run Type | LangGraph |
| Status | Success |
| Latency | 2.62s |
| Tokens | 1,580 |
| Cost | $0.0006654 |
| Input | User: "Should I buy Nvidia today?" |
| Output | AI: Decision: HOLD... |

This is what observability means in practice — not just knowing something happened, but seeing exactly **what**, **when**, and **at what cost**.

---

## Step 4: The Monitoring Dashboard

A single trace tells us what happened in one run. But to know if our agent is healthy across all its runs — today, yesterday, last week — we need the monitoring dashboard.

Think of it like a phone's battery usage screen — it shows which apps are draining the most power. The monitoring dashboard shows which tools are taking the most time and which runs are costing the most tokens.

The dashboard tracks:

- **Traces, LLM Calls, Tokens** — volume of activity over time
- **Output Tokens, Tools** — which tools are called most
- **Latency** — how long each step is taking

---

## Step 5: Debugging and Prompt Playground

### Debugging

The trace view shows errors directly — for example, a `ServerError (503 UNAVAILABLE)` means the model hit a rate limit during execution. Without LangSmith's trace view, you'd just see a failed run with no idea which tool call caused it or where in the chain it broke.

### Prompt Playground

We found the issue using the trace. Now we want to try a different instruction to see if it fixes the problem — but we don't want to update the actual code yet.

LangSmith has a Playground where you can test things out first:

1. Open the Playground
2. Choose your model (e.g., `gemini-2.5-flash`)
3. Write your new instructions with some sample data
4. Hit **Run** to see how it responds before making any real changes

---

## Tracing Custom Functions

### What We Can Trace Till Now

All tools in our trading agent are decorated with `@tool`. Because we set `LANGSMITH_TRACING = "true"`, LangChain automatically records every `@tool` function as a named run — no extra code needed.

### The Requirement

What if we write a plain Python helper function — not a `@tool`, just a regular function — for example, one that classifies whether a news headline is positive or negative?

```python
def classify_news(headline: str) -> str:
    ...
```

### Example Without Tracing

```python
def classify_news(headline: str) -> str:
    if "profit" in headline.lower() or "growth" in headline.lower():
        return "positive"
    elif "loss" in headline.lower() or "crash" in headline.lower():
        return "negative"
    return "neutral"

print(classify_news("Apple reports record App Store revenue"))
```

The function ran, but nothing was recorded — LangSmith has no trace of it at all.

### Introducing `@traceable`

`@traceable` is a decorator from the `langsmith` library. Adding it to any plain Python function makes that function appear as a named run in the trace — exactly the same way `@tool` functions do.

```python
from langsmith import traceable

@traceable
def classify_news(headline: str) -> str:
    ...
```

### With `@traceable`

```python
import os
from google.colab import userdata
from langsmith import traceable

os.environ["LANGSMITH_TRACING"] = "true"
os.environ["LANGSMITH_API_KEY"] = userdata.get("LANGSMITH_API_KEY")
os.environ["LANGSMITH_PROJECT"] = "tracable-demo"
```

<MultiLineNote>LangSmith tracing must be set before any LangChain calls.</MultiLineNote>

```python
from langsmith import traceable

@traceable
def classify_news(headline: str) -> str:
    if "profit" in headline.lower() or "growth" in headline.lower():
        return "positive"
    elif "loss" in headline.lower() or "crash" in headline.lower():
        return "negative"
    return "neutral"

print(classify_news("Apple reports record App Store revenue"))
```

Same result — now visible as a named run in LangSmith.

---

## Try It Yourself

Run the agent, explore the dashboard, and experiment with the tools we just set up:

1. Run `"Should I buy Tesla today?"` then open the trace — click on each tool run
2. Temporarily remove one API key from Colab Secrets and run a query, then check the trace
3. Go to the Monitoring Dashboard after 5 or more runs — check the Latency breakdown
4. In the Playground, edit the system prompt to remove the `EXECUTION: If BUY...` line, then run
5. Write a new helper function (e.g., one that formats the final recommendation text), add `@traceable`, and call it from anywhere

---

# References

- LangSmith — <a href="https://smith.langchain.com" target="_blank">smith.langchain.com</a>
- LangSmith Docs — <a href="https://docs.smith.langchain.com/" target="_blank">docs.smith.langchain.com</a>
- Wikipedia — Knight Capital Group — <a href="https://en.wikipedia.org/wiki/Knight_Capital_Group" target="_blank">en.wikipedia.org/wiki/Knight_Capital_Group</a>
