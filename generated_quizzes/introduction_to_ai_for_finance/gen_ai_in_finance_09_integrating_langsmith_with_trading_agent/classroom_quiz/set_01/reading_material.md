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

