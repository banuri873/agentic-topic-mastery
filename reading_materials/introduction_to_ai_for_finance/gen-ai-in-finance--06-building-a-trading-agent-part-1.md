

# Building a Trading Agent | Part 1

You have probably heard this advice: _"Invest in stocks to grow your wealth."_

But what exactly are stocks? And how do people actually make money from them?

---

## What is Stock Trading?

A **stock** is ownership in a company — when you own Apple stock, you own a tiny piece of Apple.

A **share** is one unit of that ownership — companies split ownership into millions of shares, and you buy however many you want.

> **Stock represents ownership in a company through shares.**

### Ticker and Trader

The **stock market** is where people buy and sell shares — like NSE (National Stock Exchange of India) and BSE (Bombay Stock Exchange) in India, or NYSE and NASDAQ in the US.

A **ticker symbol** is a short code that identifies a company — Apple is AAPL, Microsoft is MSFT.

A **trader** is someone (or something, like our AI agent) who buys and sells shares to make a profit.

| Company | Ticker |
|---|---|
| Apple | AAPL |
| Microsoft | MSFT |
| Nvidia | NVDA |
| Infosys | INFY |

### Quick Reference

| Term | Meaning |
|---|---|
| Stock | Ownership in a company |
| Share | One unit of that ownership |
| Stock Market | Where shares are bought and sold |
| Ticker Symbol | Short code for a company (AAPL, MSFT) |
| Trader | Buys and sells shares to profit |

---

## The Goal of Trading

**The goal of trading:** Buy shares at a lower price, sell at a higher price.

**How do you make a profit?**

1. You buy 1 share of Apple at $150
2. Apple's price rises to $180
3. You sell the share at $180
4. Your profit = $180 − $150 = **$30**

### Current Price, Price History & Indicators

The tricky part is knowing _when_ to buy. If you buy when the price is already high and it drops, you lose money. So traders look at:

- **Current price** — what is the price right now?
- **Price history** — has the price been going up or down recently?
- **Indicators** — are there warning signs that the price might drop soon?

When all of these look good together, it is a good time to buy. When something looks risky, it is better to wait.

But doing this manually for every stock, every day, takes hours.

**What if an AI agent could do all of this — in seconds?**

<MultiLineNote>We are using virtual money, not real money. The agent will analyse real market data and place simulated trades. No actual money is involved — think of it like a stock market video game with real prices.</MultiLineNote>

---

## What We Are Building

By the end of this unit, you will have an agent that responds to:

> _"Should I buy Apple stock?"_

And returns:

```
DECISION: HOLD
CONFIDENCE: Medium

Current Price: $189.42
Recent trend: Rising — $184.10 → $185.80 → $187.20 → $188.95 → $189.42

RSI(14): 68.4 → Approaching Overbought — the stock has been rising fast.
         A short-term pullback is possible before the next move up.

50-day SMA: $181.40 | 200-day SMA: $172.60
→ Golden Cross — the long-term trend is bullish.

Rationale: The long-term trend is healthy (Golden Cross), but RSI is approaching
overbought territory. Waiting for RSI to cool below 60 before entering
reduces the risk of buying at a short-term peak.
```

---

## The Problem With LLM

You have already built agents using LangChain. Agents use tools to answer questions that an LLM cannot answer from memory alone.

So, what happens if we ask an LLM directly about a stock?

> _"Should I buy Apple stock right now?"_

The LLM responds:

> _"Apple is a fundamentally strong company with diversified revenue streams, consistent earnings, and a loyal customer base..."_

That is not a trading answer. The LLM is giving general knowledge — not live market information.

### The Real-Time Data Gap

The LLM has no idea:

- What Apple's price is at this moment
- Whether the price has been rising or falling this week
- Whether the signals suggest a good entry point today

To answer trading questions, the agent needs tools that fetch **live market data** and calculate patterns from that data in real time.

---

## Trading Agent — Core Components

| Component | Purpose |
|---|---|
| **Gemini 2.5 Flash** | Reasoning — interprets signals and makes BUY/SELL/HOLD decisions |
| **TwelveData API** | Live stock prices, price history, RSI, SMA |
| **LangChain** | Connects the model and tools into an agent |

---

## Steps to Build the Trading Agent

1. Creating the Agent
2. Creating the Stock Price Tool
3. Creating the Price History Tool
4. Understanding RSI and SMA
5. Creating the RSI & SMA Tool
6. Configuring the Agent and Running It

---

## Step 1: Creating the Agent

### Installing the Packages

```python
!pip install langchain langchain-google-genai
```

### Initializing the Model

Go to <a href="https://aistudio.google.com/app/apikey" target="_blank">Google AI Studio</a> → Create API Key. Add it to Colab Secrets as `GOOGLE_API_KEY`.

```python
from langchain.chat_models import init_chat_model
from google.colab import userdata

google_api_key = userdata.get('GOOGLE_API_KEY')

model = init_chat_model("google_genai:gemini-2.5-flash", api_key=google_api_key)
```

### Create the Agent

```python
from langchain.agents import create_agent

agent = create_agent(
    model=model,
    tools=[],
    system_prompt="You are a stock trading analyst."
)
```

`create_agent` creates an agent that calls tools in a loop until it has enough information to give a final answer.

---

## Step 2: Creating the Stock Price Tool

### What Data Do We Need?

The first question any trading analysis asks is: **what is the stock's price right now?**

There are several financial data APIs available:

| API | Free Limit | Notes |
|---|---|---|
| Yahoo Finance | Unlimited (unofficial) | Increasingly blocked in 2025 |
| Alpha Vantage | 25 calls/day | Too restrictive for live use |
| Polygon.io | Limited free tier | Complex setup |
| **TwelveData** | **800 credits/day** | Simple HTTP requests, no extra library |

### What is TwelveData?

TwelveData is a financial data API that gives us live stock prices, price history, and technical indicators like RSI and SMA. It is one of the most popular free APIs for stock market data.

### Getting TwelveData API Key

1. Go to <a href="https://twelvedata.com" target="_blank">twelvedata.com</a> → Sign Up (free, no credit card)
2. Dashboard → Copy your API Key
3. Add it to Colab Secrets as `TWELVEDATA_API_KEY`

### Understanding the Price API

Fetching real-time stock price data for Apple using the TwelveData API:

```python
import requests
from google.colab import userdata

twelvedata_api_key = userdata.get('TWELVEDATA_API_KEY')

url = "https://api.twelvedata.com/price"
params = {
    "symbol": "AAPL",
    "apikey": twelvedata_api_key
}

response = requests.get(url, params=params)
print(response.json())
```

**Output:**

```python
{"price": "189.4200"}
```

<MultiLineNote>For Indian stocks, use the exchange suffix — for example, Infosys: `"symbol": "INFY:NSE"`</MultiLineNote>

### Building the Stock Price Tool

```python
from langchain.tools import tool

@tool
def get_stock_price(ticker: str) -> str:
    """Get the current market price for a stock. Example: ticker='AAPL'"""
    url = "https://api.twelvedata.com/price"
    params = {"symbol": ticker, "apikey": twelvedata_api_key}
    response = requests.get(url, params=params)
    data = response.json()
    if "price" not in data:
        return f"Could not fetch price for {ticker}: {data.get('message', 'Unknown error')}"
    return f"{ticker} current price: ${float(data['price']):.2f}"
```

### Testing the Tool

```python
print(get_stock_price.invoke({"ticker": "AAPL"}))
```

---

## Step 3: Creating the Price History Tool

### What Do We Need Next?

Knowing the current price tells us _where_ the stock is. Knowing the **price history** tells us _where it has been_ — and whether the trend is moving up or down.

### Understanding the Time Series API

```python
url = "https://api.twelvedata.com/time_series"
params = {
    "symbol": "AAPL",
    "interval": "1day",
    "outputsize": "10",
    "apikey": twelvedata_api_key
}

response = requests.get(url, params=params)
print(response.json())
```

The API returns a list of daily closing prices. `outputsize=10` gives us the last 10 trading days.

### Building the Price History Tool

```python
@tool
def get_price_history(ticker: str) -> str:
    """Get the last 10 days of closing prices for a stock. Example: ticker='AAPL'"""
    url = "https://api.twelvedata.com/time_series"
    params = {
        "symbol": ticker,
        "interval": "1day",
        "outputsize": "10",
        "apikey": twelvedata_api_key
    }
    response = requests.get(url, params=params)
    data = response.json()
    if "values" not in data:
        return f"Could not fetch price history for {ticker}: {data.get('message', 'Unknown error')}"
    prices = [
        f"  {item['datetime']}: ${float(item['close']):.2f}"
        for item in reversed(data["values"])
    ]
    return f"{ticker} closing prices (last 10 days):\n" + "\n".join(prices)
```

---

## Step 4: Understanding RSI and SMA

We now have price data — current price and history. But just looking at the price is not enough. We need indicators that help us understand _what the price is doing_ — is it rising too fast? Is the trend healthy?

We will use two popular indicators: **RSI** and **SMA**.

### RSI — Relative Strength Index

RSI tells us if a stock has been bought too much or sold too much recently.

- **RSI > 70** → Too many people buying → _Overbought_ → price may drop soon
- **RSI < 30** → Too many people selling → _Oversold_ → price may rise soon
- **RSI 30–70** → Normal range — no warning sign

RSI is a number from 0 to 100.

> **Example:** If Apple's RSI is 75, it means lots of people have been buying Apple recently. When too many people buy at once, the price often drops a bit afterwards — like a sale that ends and prices go back to normal.

### SMA — Simple Moving Average

The **average closing price** over the last N days. Like your exam average over the semester — a better indicator of your overall performance than any single test.

- **50-day SMA** — average of the last 50 trading days → short-term trend
- **200-day SMA** — average of the last 200 trading days → long-term trend

**What to watch:**

- If today's price is **above** the 50-day SMA → stock is performing better than its recent average
- If the **50-day SMA is above the 200-day SMA** → _Golden Cross_ → long-term uptrend
- If the **50-day SMA is below the 200-day SMA** → _Death Cross_ → long-term downtrend

### Quick Reference

| Indicator | Value | What It Means |
|---|---|---|
| RSI | < 30 | Oversold — price may rise soon |
| RSI | 30–70 | Normal — no warning |
| RSI | > 70 | Overbought — price may drop soon |
| SMA | 50-day > 200-day | Golden Cross — price trending up |
| SMA | 50-day < 200-day | Death Cross — price trending down |

---

## Step 5: Creating the RSI & SMA Tool

### Understanding the RSI API

Fetching the 14-day RSI for Apple:

```python
url = "https://api.twelvedata.com/rsi"
params = {
    "symbol": "AAPL",
    "interval": "1day",
    "time_period": "14",
    "apikey": twelvedata_api_key
}

response = requests.get(url, params=params)
print(response.json())
```

### Building the RSI Tool

```python
@tool
def calculate_rsi(ticker: str) -> str:
    """Calculate the current RSI for a stock to check if it is overbought or oversold. Example: ticker='AAPL'"""
    url = "https://api.twelvedata.com/rsi"
    params = {
        "symbol": ticker,
        "interval": "1day",
        "time_period": "14",
        "apikey": twelvedata_api_key
    }
    response = requests.get(url, params=params)
    data = response.json()
    if "values" not in data:
        return f"Could not fetch RSI for {ticker}: {data.get('message', 'Unknown error')}"
    rsi = float(data["values"][0]["rsi"])
    if rsi > 70:
        signal = "Overbought — price may drop soon"
    elif rsi < 30:
        signal = "Oversold — price may rise soon"
    else:
        signal = "Normal"
    return f"{ticker} RSI(14): {rsi:.1f} → {signal}"
```

### Understanding the SMA API

Fetching the 50-day SMA for Apple:

```python
url = "https://api.twelvedata.com/sma"
params = {
    "symbol": "AAPL",
    "interval": "1day",
    "time_period": "50",
    "apikey": twelvedata_api_key
}

response = requests.get(url, params=params)
print(response.json())
```

<MultiLineNote>`time_period=50` does NOT mean "return only one value." It means "calculate SMA using a 50-day window." The API gives those rolling SMA calculations for many dates.</MultiLineNote>

### Building the SMA Tool

The SMA tool makes **two API calls** — one for the 50-day average and one for the 200-day average — then compares them:

1. Asks API for short-term average price (50-day)
2. Asks API for long-term average price (200-day)
3. Compares them
4. Returns whether the trend looks strong or weak

```python
@tool
def get_sma(ticker: str) -> str:
    """Get the 50-day and 200-day Simple Moving Averages to check the long-term price trend. Example: ticker='AAPL'"""
    base_params = {
        "symbol": ticker,
        "interval": "1day",
        "apikey": twelvedata_api_key
    }

    response_50 = requests.get(
        "https://api.twelvedata.com/sma",
        params={**base_params, "time_period": "50"}
    )
    response_200 = requests.get(
        "https://api.twelvedata.com/sma",
        params={**base_params, "time_period": "200"}
    )

    data_50 = response_50.json()
    data_200 = response_200.json()

    if "values" not in data_50 or "values" not in data_200:
        return f"Could not fetch SMA for {ticker}"

    sma_50 = float(data_50["values"][0]["sma"])
    sma_200 = float(data_200["values"][0]["sma"])

    if sma_50 > sma_200:
        trend = "Golden Cross — long-term uptrend (Bullish)"
    else:
        trend = "Death Cross — long-term downtrend (Bearish)"

    return f"{ticker} 50-day SMA: ${sma_50:.2f} | 200-day SMA: ${sma_200:.2f} | {trend}"
```

---

## Step 6: Configuring the Agent and Running It

We now have all four tools. Let's put them together into the complete agent.

### Define the System Prompt

```python
system_prompt = """You are a stock trading analyst.

When asked to analyse a stock, follow these steps in order:
1. Get the current price → get_stock_price
2. Get the recent price history → get_price_history
3. Calculate RSI → calculate_rsi
4. Get the 50-day and 200-day SMA → get_sma

Then output your analysis in this format:

DECISION: BUY / SELL / HOLD
CONFIDENCE: High / Medium / Low

Current Price: $[price]
Recent trend: [describe the direction from price history]

RSI(14): [value] → [Overbought / Neutral / Oversold]
SMA: [Golden Cross / Death Cross] — [short explanation]

Rationale: [2 sentences explaining the decision based on the signals above]

Do not skip any tool. Always run all four before giving a decision."""
```

### Configure & Run the Agent

```python
from langchain.agents import create_agent

agent = create_agent(
    model=model,
    tools=[get_stock_price, get_price_history, calculate_rsi, get_sma],
    system_prompt=system_prompt
)
```

### Run the Agent

```python
response = agent.invoke({
    "messages": [{"role": "user", "content": "Should I buy Apple stock?"}]
})
print(response["messages"][-1].content)
```

### Try More Queries

```python
response = agent.invoke({
    "messages": [{"role": "user", "content": "Give me a full analysis of Nvidia."}]
})
print(response["messages"][-1].content)
```

```python
response = agent.invoke({
    "messages": [{"role": "user", "content": "Apple vs Microsoft — which looks technically stronger?"}]
})
print(response["messages"][-1].content)
```

---

# References

- TwelveData — <a href="https://twelvedata.com" target="_blank">twelvedata.com</a>
- TwelveData API Docs — <a href="https://twelvedata.com/docs" target="_blank">twelvedata.com/docs</a>
- Google AI Studio — <a href="https://aistudio.google.com/app/apikey" target="_blank">aistudio.google.com</a>
- LangChain Python Docs — <a href="https://python.langchain.com" target="_blank">python.langchain.com</a>
