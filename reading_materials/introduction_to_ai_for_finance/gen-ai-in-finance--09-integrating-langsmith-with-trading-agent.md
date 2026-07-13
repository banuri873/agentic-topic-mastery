
# Integrating Langsmith with the trading Agent

Observability means being able to see everything that happens inside your application — every input, every output, every tool call, every decision.

---

## When Visibility is Everything

On 1 August 2012, Knight Capital Group — one of the largest trading firms in the US — deployed a software update. A bug activated old, unused code.

For 45 minutes, the algorithm placed thousands of unintended orders. The losses climbed: $10M → $50M → $200M → $440M.

Engineers could see the losses. But they had no visibility into what the algorithm was doing at each step — which stocks it was buying, in what sequence, why it kept going.

They could not see:
- Which stocks the algorithm was buying or selling
- What order or sequence the actions happened in
- Why the algorithm continued making bad trades

By the time they shut it down, **$440 million was gone**. <a href="https://en.wikipedia.org/wiki/Knight_Capital_Group" target="_blank">Source: Wikipedia</a>

This is what happens when we run a system we can't see inside.

Similarly, our trading agent makes decisions — which tools to use, how to read data, when to BUY or HOLD. Without being able to see what's happening, it's just as hidden as Knight Capital's system was that day.

---

## Tracing Every Step with LangSmith

LangSmith gives us the visibility they did not have. With LangSmith we can:

- See every tool call our agent makes
- Debug issues by tracing the execution
- Monitor performance and cost across all runs
- Test prompt changes in the playground

Every AI system needs observability — finance, healthcare, retail, any domain where a wrong answer has consequences.

### Why This Matters

| Company Type | How They Use It |
|---|---|
| Fintech startups | Debug why the AI chatbot gave wrong loan advice to a customer |
| Hedge funds | Trace every decision the trading bot made during a market crash |
| Retail banking | Monitor token costs as millions of users query their AI assistant |
| Insurance firms | Audit which tools the agent called before recommending a policy |

---

## Advantages of Observability

- **See exactly which step failed** — no more guessing when an answer is wrong
- **Understand why a decision was made** — see what data the agent had at each step
- **Catch silent failures** — errors that don't crash the agent but return bad data
- **Track cost and performance** over time across all runs
- **Fix issues faster** — root cause in under a minute instead of hours

| | Without Observability | With Observability |
|---|---|---|
| Wrong answer | Where did it go wrong? | See exactly which step failed |
| Silent error | Bad data returned, agent didn't crash | Hidden error detected and flagged |
| Root cause | Hours of manual log checking | Under 1 minute — open trace, see failure |

---

## Integrating LangSmith with the Trading Agent

We will add LangSmith tracing to our trading agent. After this, every time we ask the agent a question, LangSmith will record:

- Every tool call (price, RSI, SMA, news)
- The input and output of each tool
- The time taken for each step
- The final decision and reasoning

---

## Steps

1. Setting Up LangSmith
2. Running the Agent with Tracing
3. Viewing Traces in the Dashboard
4. The Monitoring Dashboard
5. Debugging and Prompt Playground

---

## Step 1: Setting Up LangSmith

### Recap — Account, API Key, and Colab Secret

1. Go to <a href="https://smith.langchain.com" target="_blank">smith.langchain.com</a> → Sign Up (free, no credit card required)
2. Settings → API Keys → Create API Key → Copy the key
3. In Colab, add a secret named `LANGSMITH_API_KEY` and paste the key

### Install Required Packages

```python
!pip install -U langchain-google-genai langsmith
```

### Enable Tracing

```python
import os
from google.colab import userdata

os.environ["LANGSMITH_TRACING"] = "true"
os.environ["LANGSMITH_API_KEY"] = userdata.get("LANGSMITH_API_KEY")
os.environ["LANGSMITH_PROJECT"] = "trading-agent"
```

- `LANGSMITH_TRACING` — Set to `"true"` to enable tracing
- `LANGSMITH_API_KEY` — Our LangSmith API key for authentication
- `LANGSMITH_PROJECT` — The project where traces will be stored

---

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
