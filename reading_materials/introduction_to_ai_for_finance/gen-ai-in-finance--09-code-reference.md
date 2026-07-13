# Unit 09 — Code Reference

## Initial Code

The Stock Trading Agent from Units 06–07. Run all cells below, then return to the unit session.

```python
!pip install langchain langchain-google-genai requests finnhub-python

import os
import requests
import finnhub
from datetime import datetime, timedelta
from google.colab import userdata
from langchain.tools import tool
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent

# API Keys
google_api_key = userdata.get('GOOGLE_API_KEY')
twelvedata_api_key = userdata.get('TWELVEDATA_API_KEY')
finnhub_client = finnhub.Client(api_key=userdata.get('FINNHUB_API_KEY'))

ALPACA_BASE_URL = "https://paper-api.alpaca.markets"
alpaca_headers = {
    "APCA-API-KEY-ID": userdata.get("ALPACA_API_KEY"),
    "APCA-API-SECRET-KEY": userdata.get("ALPACA_SECRET_KEY")
}

model = init_chat_model("google_genai:gemini-2.5-flash", api_key=google_api_key)

# --- Tools from Unit 06 ---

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

# --- Tools from Unit 07 ---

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

@tool
def get_balance() -> str:
    """Check how much virtual money we have left to buy stocks."""
    response = requests.get(f"{ALPACA_BASE_URL}/v2/account", headers=alpaca_headers)
    data = response.json()
    return (
        f"Total account value: ${float(data['equity']):,.2f} | "
        f"Available to spend: ${float(data['buying_power']):,.2f}"
    )

# --- Agent ---

system_prompt = """You are a stock trading analyst with practice trading ability.

IMPORTANT: Only call the tools needed for the user's question. Do not call unnecessary tools.

TOOL SELECTION GUIDE:
- "What is the price of X?" → get_stock_price only
- "What stocks do I own?" → get_stocks_owned only
- "How much money do I have?" → get_balance only
- "Buy X" or "Sell X" → place_order only (check get_stocks_owned first if selling)
- "Should I buy X?" or "Analyse X" → Full analysis (see below)

FOR FULL STOCK ANALYSIS:
Use these 5 tools: get_stock_price, get_price_history, calculate_rsi, get_sma, get_company_news

Then output:

DECISION: BUY / SELL / HOLD
CONFIDENCE: High / Medium / Low

Price: $[price] | Trend: [up/down] | RSI: [value] | SMA: [Golden/Death Cross]
News: [Positive/Neutral/Negative]

Rationale: [1-2 sentences]

EXECUTION: If BUY with High/Medium confidence → place_order to buy 1 share."""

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

---

## Final Code

```python
!pip install langchain langchain-google-genai requests finnhub-python langsmith

import os
import requests
import finnhub
from datetime import datetime, timedelta
from google.colab import userdata
from langchain.tools import tool
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langsmith import traceable  # for @traceable demo below

# LangSmith tracing — set before any LangChain calls
os.environ["LANGSMITH_TRACING"] = "true"
os.environ["LANGSMITH_API_KEY"] = userdata.get("LANGSMITH_API_KEY")
os.environ["LANGSMITH_PROJECT"] = "trading-agent"

# API Keys
google_api_key = userdata.get('GOOGLE_API_KEY')
twelvedata_api_key = userdata.get('TWELVEDATA_API_KEY')
finnhub_client = finnhub.Client(api_key=userdata.get('FINNHUB_API_KEY'))

ALPACA_BASE_URL = "https://paper-api.alpaca.markets"
alpaca_headers = {
    "APCA-API-KEY-ID": userdata.get("ALPACA_API_KEY"),
    "APCA-API-SECRET-KEY": userdata.get("ALPACA_SECRET_KEY")
}

model = init_chat_model("google_genai:gemini-2.5-flash", api_key=google_api_key)

# --- Tools from Unit 06 (auto-traced via LANGSMITH_TRACING) ---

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

# --- Tools from Unit 07 ---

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

@tool
def get_balance() -> str:
    """Check how much virtual money we have left to buy stocks."""
    response = requests.get(f"{ALPACA_BASE_URL}/v2/account", headers=alpaca_headers)
    data = response.json()
    return (
        f"Total account value: ${float(data['equity']):,.2f} | "
        f"Available to spend: ${float(data['buying_power']):,.2f}"
    )

# --- Agent ---

system_prompt = """You are a stock trading analyst with practice trading ability.

IMPORTANT: Only call the tools needed for the user's question. Do not call unnecessary tools.

TOOL SELECTION GUIDE:
- "What is the price of X?" → get_stock_price only
- "What stocks do I own?" → get_stocks_owned only
- "How much money do I have?" → get_balance only
- "Buy X" or "Sell X" → place_order only (check get_stocks_owned first if selling)
- "Should I buy X?" or "Analyse X" → Full analysis (see below)

FOR FULL STOCK ANALYSIS:
Use these 5 tools: get_stock_price, get_price_history, calculate_rsi, get_sma, get_company_news

Then output:

DECISION: BUY / SELL / HOLD
CONFIDENCE: High / Medium / Low

Price: $[price] | Trend: [up/down] | RSI: [value] | SMA: [Golden/Death Cross]
News: [Positive/Neutral/Negative]

Rationale: [1-2 sentences]

EXECUTION: If BUY with High/Medium confidence → place_order to buy 1 share."""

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

# --- @traceable demo (standalone — not part of the agent tools) ---

@traceable
def classify_news(headline: str) -> str:
    if "profit" in headline.lower() or "growth" in headline.lower():
        return "positive"
    elif "loss" in headline.lower() or "crash" in headline.lower():
        return "negative"
    return "neutral"

# Test it:
print(classify_news("Apple reports record App Store revenue"))
# Output: positive
# Check LangSmith — this call creates its own top-level trace:
# classify_news | Input: {"headline": "..."} | Output: "positive"
```
