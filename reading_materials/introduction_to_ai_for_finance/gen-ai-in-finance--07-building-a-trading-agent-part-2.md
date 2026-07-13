
# Building a Trading Agent | Part 2

In the previous unit, we built an agent that reads price data and indicators like RSI and SMA. It knows the current price, whether the price has been going up or down, and whether the long-term trend is healthy.

But there is something no price chart can predict:

---

**27 January 2025 — Nvidia dropped 17% in a single day.**

DeepSeek built an AI nearly as powerful as the best US models — at a fraction of the cost. If AI gets cheaper to run, companies need fewer of Nvidia's expensive chips. Investors panicked and sold, wiping **$600 billion** of Nvidia's value in hours.

<a href="https://en.wikipedia.org/wiki/DeepSeek#Market_impact" target="_blank">Source: Wikipedia</a>

---

**27 February 2024 — Meta surged 17% in a single day.**

Meta reported 25% revenue growth and surprised everyone by sharing profits with investors for the very first time (called a dividend). The market hadn't expected either — the stock jumped 17% in a single day.

<a href="https://www.cnbc.com/2024/02/02/meta-earnings-q4-2023.html" target="_blank">Source: CNBC</a>

---

**2025 stock market crash — $6 trillion wiped from global markets in 48 hours.**

Trump announced new import taxes on nearly every country, threatening global trade. Markets lost $6 trillion in two days. A week later, he paused the tariffs for 90 days — and stocks surged 9.5% in a single session.

<a href="https://en.wikipedia.org/wiki/2025_stock_market_crash" target="_blank">Source: Wikipedia</a>

---

The price charts showed nothing unusual before any of these events. All indicators looked normal. An agent that only reads price data would have missed all of them.

**The missing piece is news.**

In this unit, we add news awareness to the agent — and the power to place real simulated trades based on its decisions.

---

## How Will the Agent Decide?

The agent will look at all the data together and make a decision. If it decides to BUY, it will place a practice order with virtual money.

| Situation | Decision |
|---|---|
| Price trending up + RSI normal + News is positive | BUY |
| Price trending up + RSI overbought (too many buyers) | HOLD (wait for price to settle) |
| News is negative (bad headlines) | HOLD or SELL |
| Price trending down + Death Cross | SELL (if we own the stock) |

---

## Steps to Build

1. Adding the News Tool
2. Setting Up Practice Trading
3. Adding the Buy/Sell Tool
4. Adding Tools to Check What We Own
5. Running the Final Agent

---

## Step 1: Adding the News Tool

### Why Do We Need News?

Nvidia dropped 17% because of a news event, not because of any price pattern. To make better decisions, our agent needs to read the latest news about a company.

### Financial News APIs

There are many APIs that provide news data:

- Alpha Vantage News
- Bloomberg API
- Reuters API
- NewsAPI
- Polygon.io
- Marketaux
- **Finnhub**

### Why Finnhub?

We will use Finnhub because:

- It is free (60 calls per minute)
- It gives company-specific news (not general news)
- It has a simple API — just one function call to get headlines
- It works for US and international stocks

When we ask Finnhub for Apple news, it returns headlines like:
- _"Apple reports record App Store revenue"_
- _"Apple faces EU antitrust review"_

Our agent will read these headlines and decide if the news is good or bad for the stock.

### Install & Set Up Finnhub

```python
!pip install finnhub-python
```

Go to <a href="https://finnhub.io" target="_blank">finnhub.io</a> → Sign Up (free, no credit card) → Dashboard → Copy your API Key. Add it to Colab Secrets as `FINNHUB_API_KEY`.

```python
import finnhub
from google.colab import userdata

finnhub_client = finnhub.Client(api_key=userdata.get('FINNHUB_API_KEY'))
```

### Fetching News

```python
from datetime import datetime, timedelta

today = datetime.now().strftime("%Y-%m-%d")
week_ago = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")

news = finnhub_client.company_news("AAPL", _from=week_ago, to=today)
print(news[:2])
```

Fetching the last 7 days of Apple's company news. `_from` is the start date and `to` is the end date.

### Building the News Tool

```python
from langchain.tools import tool
from datetime import datetime, timedelta

@tool
def get_company_news(ticker: str) -> str:
    """Get the latest 5 news headlines for a stock from the past 7 days. Example: ticker='AAPL'"""
    today = datetime.now().strftime("%Y-%m-%d")
    week_ago = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
    news = finnhub_client.company_news(ticker, _from=week_ago, to=today)
    if not news:
        return f"No recent news found for {ticker} in the past 7 days."
    headlines = [f"  • {item['headline']}" for item in news[:5]]
    return f"Latest news for {ticker}:\n" + "\n".join(headlines)
```

We take the most recent 5 headlines and let our agent read them to judge if the news is positive, negative, or neutral.

---

## Step 2: Setting Up Practice Trading

### What is Practice Trading?

When our agent decides to BUY a stock, we want it to actually place an order — but with fake money, not real money. This is called **paper trading** or practice trading.

Think of it like practice mode in a video game:

- You get virtual money to play with ($100,000)
- You can buy and sell real stocks at real prices
- If you lose money, you lose only virtual money — no real loss
- You can see all your orders and check if your strategy works

### Why Alpaca?

There are several trading platforms available: Zerodha (India), Webull, Interactive Brokers, Robinhood, TD Ameritrade, E\*Trade.

We will use **Alpaca** because:

- Free practice account with $100,000 virtual money
- No approval needed — sign up and start immediately
- Simple REST API — just HTTP requests
- Real market prices — practice orders execute at actual stock prices

### Get Alpaca API Keys

1. Go to <a href="https://alpaca.markets" target="_blank">alpaca.markets</a> → Sign Up (free, no credit card required)
2. Dashboard → Paper Trading → API Keys → Generate Key Pair
3. Add both to Colab Secrets:
   - `ALPACA_API_KEY`
   - `ALPACA_SECRET_KEY`

### Getting Account Details

```python
import requests
from google.colab import userdata

ALPACA_BASE_URL = "https://paper-api.alpaca.markets"

alpaca_headers = {
    "APCA-API-KEY-ID": userdata.get("ALPACA_API_KEY"),
    "APCA-API-SECRET-KEY": userdata.get("ALPACA_SECRET_KEY")
}

response = requests.get(f"{ALPACA_BASE_URL}/v2/account", headers=alpaca_headers)
print(response.json())
```

Your paper trading account starts with $100,000. You will see the same balance in your Alpaca dashboard.

<MultiLineNote>`v2/account` means: get account details using Alpaca API version 2.</MultiLineNote>

---

## Step 3: Adding the Buy/Sell Tool

### How Does Buying Work?

When our agent decides to buy Apple stock, it needs to tell Alpaca exactly what to do:

- **Which stock?** → Apple (AAPL)
- **How many shares?** → 1 share (we keep it small for safety)
- **Buy or sell?** → Buy
- **At what price?** → Current market price (whatever it is right now)

### Understanding the Parameters

| Parameter | What It Means | Example |
|---|---|---|
| symbol | The stock ticker to trade | "AAPL" |
| qty | How many shares to buy or sell | "1" — we use 1 share for safety |
| side | Direction of the trade | "buy" or "sell" |
| type | How the order executes | "market" = at current price, immediately |
| time_in_force | How long the order stays open | "day" = valid for today's session only |

### Placing a Market Buy Order via Alpaca

```python
response = requests.post(
    f"{ALPACA_BASE_URL}/v2/orders",
    json={
        "symbol": "AAPL",
        "qty": "1",
        "side": "buy",
        "type": "market",
        "time_in_force": "day"
    },
    headers={**alpaca_headers, "Content-Type": "application/json"}
)
print(response.json())
```

### Building the Place Order Tool

```python
@tool
def place_order(ticker: str, side: str, quantity: int) -> str:
    """Place a paper trade market order on Alpaca. side must be 'buy' or 'sell'. Example: ticker='AAPL', side='buy', quantity=1"""
    response = requests.post(
        f"{ALPACA_BASE_URL}/v2/orders",
        json={
            "symbol": ticker,
            "qty": str(quantity),
            "side": side.lower(),
            "type": "market",
            "time_in_force": "day"
        },
        headers={**alpaca_headers, "Content-Type": "application/json"}
    )
    data = response.json()
    if "id" not in data:
        return f"Order failed: {data.get('message', 'Unknown error')}"
    return f"Paper trade placed: {side.upper()} {quantity} share(s) of {ticker} | Order ID: {data['id']}"
```

Returns a success message with the Order ID if the trade is placed, or an error message if the order fails.

---

## Step 4: Adding Tools to Check What We Own

After buying stocks, the agent needs to know:

- What stocks do I own right now? (and am I making profit or loss?)
- How much virtual money do I have left?

### Check Stocks We Own

```python
response = requests.get(f"{ALPACA_BASE_URL}/v2/positions", headers=alpaca_headers)
print(response.json())
```

**What each field means:**

- `symbol` — the stock we own (AAPL = Apple)
- `qty` — how many shares we bought
- `avg_entry_price` — the price we paid when we bought
- `current_price` — the price right now
- `unrealized_pl` — our profit or loss (current price minus what we paid)

```python
@tool
def get_stocks_owned() -> str:
    """Check what stocks we currently own and if we are making profit or loss."""
    response = requests.get(f"{ALPACA_BASE_URL}/v2/positions", headers=alpaca_headers)
    positions = response.json()
    if not positions:
        return "You do not own any stocks yet."
    result = "Stocks you own:\n"
    for p in positions:
        result += (
            f"  {p['symbol']}: {p['qty']} share(s) | "
            f"Bought at: ${float(p['avg_entry_price']):.2f} | "
            f"Profit/Loss: ${float(p['unrealized_pl']):.2f}\n"
        )
    return result
```

### Check Virtual Money Balance

```python
@tool
def get_balance() -> str:
    """Check how much virtual money we have left to buy stocks."""
    response = requests.get(f"{ALPACA_BASE_URL}/v2/account", headers=alpaca_headers)
    data = response.json()
    return (
        f"Total account value: ${float(data['equity']):,.2f} | "
        f"Available to spend: ${float(data['buying_power']):,.2f}"
    )
```

### Testing the Tools

```python
print(get_balance.invoke({}))
# Total account value: $100,000.00 | Available to spend: $200,000.00

print(get_stocks_owned.invoke({}))
# You do not own any stocks yet.
```

---

## Step 5: Running the Final Agent

### Updating the System Prompt

```python
system_prompt = """You are a professional stock trading analyst with the ability to place paper trades.

When asked to analyse a stock, follow these steps in order:
1. Get the current price → get_stock_price
2. Get the recent price history → get_price_history
3. Calculate RSI → calculate_rsi
4. Get the 50-day and 200-day SMA → get_sma
5. Get recent news headlines → get_company_news
6. Read the headlines and judge whether the news is Positive, Neutral, or Negative for the stock
7. Look at all the data together and output the analysis in this format:

═══════════════════════════════════════════
STOCK ANALYSIS REPORT: [TICKER]
═══════════════════════════════════════════

DECISION: BUY / SELL / HOLD
CONFIDENCE: High / Medium / Low

Current Price: $[price]
Recent trend: [describe direction from price history]

RSI(14): [value] → [Overbought / Neutral / Oversold]
SMA: [Golden Cross / Death Cross] — [short explanation]

News: [Positive / Neutral / Negative]
Key headlines:
  • [headline 1]
  • [headline 2]

Rationale: [2-3 sentences combining all signals to explain the decision]

Risk Note: This is a paper trading simulation for educational purposes only.
═══════════════════════════════════════════

EXECUTION RULE:
- DECISION is BUY with High or Medium confidence → call place_order to buy 1 share
- DECISION is SELL with High confidence and you already hold the stock → call place_order to sell 1 share
- DECISION is HOLD → do not place any order"""
```

### Configure the Agent

```python
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from google.colab import userdata

google_api_key = userdata.get('GOOGLE_API_KEY')
model = init_chat_model("google_genai:gemini-2.5-flash", api_key=google_api_key)

agent = create_agent(
    model=model,
    tools=[
        get_stock_price,
        get_price_history,
        calculate_rsi,
        get_sma,
        get_company_news,
        place_order,
        get_stocks_owned,
        get_balance
    ],
    system_prompt=system_prompt
)
```

### Run the Agent

```python
response = agent.invoke({
    "messages": [{"role": "user", "content": "Should I buy Nvidia today?"}]
})
print(response["messages"][-1].content)
```

### Try It Like a Real Trading Simulator

```python
response = agent.invoke({
    "messages": [{"role": "user", "content": "What stocks do I own? Am I making profit?"}]
})
print(response["messages"][-1].content)
```

---

# References

- Alpaca Markets — <a href="https://alpaca.markets" target="_blank">alpaca.markets</a>
- Alpaca API Docs — <a href="https://docs.alpaca.markets/" target="_blank">docs.alpaca.markets</a>
- Finnhub — <a href="https://finnhub.io" target="_blank">finnhub.io</a>
- CNBC — Meta Q4 2023 Earnings — <a href="https://www.cnbc.com/2024/02/02/meta-earnings-q4-2023.html" target="_blank">cnbc.com</a>
- Wikipedia — 2025 Stock Market Crash — <a href="https://en.wikipedia.org/wiki/2025_stock_market_crash" target="_blank">en.wikipedia.org/wiki/2025_stock_market_crash</a>
- Wikipedia — DeepSeek Market Impact — <a href="https://en.wikipedia.org/wiki/DeepSeek#Market_impact" target="_blank">en.wikipedia.org/wiki/DeepSeek</a>
