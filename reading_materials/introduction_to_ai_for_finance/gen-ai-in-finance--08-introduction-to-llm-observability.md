
# Introduction to LLM Observability

We built a stock trading agent that reads stock data, news headlines, and places practice trades. The agent gives us a final answer — **BUY**, **SELL**, or **HOLD**.

But here is the challenge: we have no idea what happened inside the agent.

- Did it read the news before or after checking RSI?
- Which tool did it call first?
- Why did it decide to HOLD instead of BUY?
- If the answer is wrong, where exactly did it go wrong?

Right now, the agent is a **black box**. We give it a question, and it gives us an answer. We cannot see the steps in between.

---

## The Problem — Debugging LLM Applications is Hard

Imagine asking the agent:

> _"Should I buy Nvidia today?"_

The agent responds: _"HOLD — The stock looks risky right now."_

But when you check manually, Nvidia's RSI is normal, the news is positive, and the price is trending up. **Why did the agent say HOLD?**

Without monitoring, you have no way to know:

- Did the agent even call the tool?
- Did the RSI tool return an error?
- Did the agent misinterpret the data?

### The Current Approach — Print Statements

The typical approach is to add `print()` statements everywhere:

```python
print("Calling get_stock_price...")
print(f"Price result: {price}")
print("Calling calculate_rsi...")
print(f"RSI result: {rsi}")
# ... and so on
```

**Problems with this approach:**

- You have to add print statements manually to every tool
- The output is messy and hard to read
- You cannot see the full picture of what happened
- You cannot go back and check previous runs
- In production, print statements are not useful

### Why is LLM Debugging Different?

Traditional code debugging is straightforward — you can set breakpoints, inspect variables, and trace execution line by line.

But LLM applications are different:

- The LLM decides which tools to call (not predetermined)
- The order of execution can change based on the input
- Responses are non-deterministic
- Errors can happen at multiple levels (API, tool, LLM reasoning)

---

## Observability

**Observability** means being able to see everything that happens inside your application — every input, every output, every tool call, every decision.

### Components

| Component | What It Does |
|---|---|
| **Traces** | A complete record of every step the agent took |
| **Debugging** | See exactly where something went wrong |
| **Monitoring** | Track performance over time |

---

## Observability vs. Evaluation

We are already familiar with evaluation — measuring whether the LLM's output is correct, relevant, and useful.

| Aspect | Evaluation | Observability |
|---|---|---|
| Question it answers | Is the output correct? | What steps did the agent take? |
| When we use it | After getting the output | During and after execution |
| What it shows | Quality score (good/bad) | Flow (tool calls, inputs, outputs) |
| Example | "The agent gave a wrong BUY recommendation" | "The agent called the RSI tool but it returned an error, so it made a decision without RSI data" |

> **Think of it this way:**
> Evaluation tells you the patient is sick.
> Observability shows you the X-ray to find out why.

In practice, you need both — measure if the final output was correct, and also understand exactly what happened inside.

---

## LLM Observability Tools

There are several tools available for observing and debugging LLM applications:

- Datadog LLM
- OpenTelemetry
- **LangSmith**

---

## What is LangSmith?

LangSmith is an observability platform for LLM applications. It lets you trace, debug, evaluate, and monitor your AI application.

We built our trading agent using LangChain. LangSmith is made by the same team and integrates automatically with LangChain applications — no extra code needed to get started.

### Core Features

| Feature | What It Does |
|---|---|
| **Traces** | Records every step your agent takes — inputs, outputs, tool calls, errors |
| **Projects** | Organizes traces by application (e.g., "Trading Agent", "RAG Assistant") |
| **Token Usage** | Tracks how many tokens each request uses |
| **Monitoring** | Dashboards and alerts for latency, errors, and costs |
| **Prompt Engineering** | Test prompts in a playground before deploying |
| **Evaluation** | Compare different versions of your agent |

**Monitoring tracks things like:**

- **Latency** — How much time a request takes (e.g., AI reply took 5 seconds)
- **Errors** — Failed requests or bugs (e.g., API returned error 500)
- **Costs** — How much money/token usage is happening (e.g., today used ₹500 worth of AI tokens)

---

## Understanding Traces

A **trace** is a complete record of one execution of your LLM application — from the moment a user sends a message to when they receive a response.

A trace contains:

- **User input** — The question or request
- **Tool calls** — Which tools were called, in what order, with what inputs
- **Tool outputs** — What each tool returned
- **LLM reasoning** — How the model decided what to do
- **Final response** — The answer sent back to the user
- **Timing** — How long each step took
- **Errors** — Any failures that occurred

### Traces and Runs

A trace contains multiple **runs**. Each run is one unit of work — a single LLM call, a tool call, or a chain execution.

> Think of it like a recipe:
> The **trace** is the entire recipe.
> Each **run** is one step.

### Projects

A **project** is a container for traces from one application.

---

## Setting Up LangSmith

### Step 1: Creating a LangSmith Account

1. Go to <a href="https://smith.langchain.com" target="_blank">smith.langchain.com</a>
2. Click **Sign Up** (free, no credit card required)
3. Create an account using Google or email

### Step 2: Generating an API Key

1. After signing in, click on **Settings** (gear icon)
2. Go to **API Keys** → Click **Create API Key**
3. Copy the key

### Step 3: Securing the LangSmith API Key

We will use Colab Secrets to store the LangSmith API key securely.

1. In Colab, click the key icon in the left sidebar
2. Add a new secret named `LANGSMITH_API_KEY`
3. Paste your API key as the value

### Step 4: Installing Required Packages

```python
!pip install -U langchain-google-genai langsmith
```

### Step 5: Enabling LangSmith Tracing

```python
import os
from google.colab import userdata

os.environ["LANGSMITH_TRACING"] = "true"
os.environ["LANGSMITH_API_KEY"] = userdata.get("LANGSMITH_API_KEY")
os.environ["LANGSMITH_PROJECT"] = "my-first-trace"
```

- `LANGSMITH_TRACING` — Set to `"true"` to enable tracing
- `LANGSMITH_API_KEY` — Your LangSmith API key for authentication
- `LANGSMITH_PROJECT` — The project name where traces will be stored

### Step 6: Making a Request to the Model

Use the `invoke()` method to make a request. This call is automatically traced to LangSmith.

```python
from langchain.chat_models import init_chat_model
from google.colab import userdata

api_key = userdata.get("GEMINI_API_KEY")

model = init_chat_model(
    "google_genai:gemini-2.5-flash",
    api_key=api_key
)

response = model.invoke("What is observability in software?")
print(response.content)
```

After running this, go to your LangSmith project — you will see the trace appear with every step recorded automatically.

---

# References

- LangSmith — <a href="https://smith.langchain.com" target="_blank">smith.langchain.com</a>
- LangSmith Docs — <a href="https://docs.smith.langchain.com/" target="_blank">docs.smith.langchain.com</a>
