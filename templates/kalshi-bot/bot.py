"""Kalshi Trading Bot Starter Template.

Replace the strategy logic with your own. This handles auth, ordering, and risk management.
"""

import os
import time
import logging
from datetime import datetime

# pip install cryptography requests
import requests
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding, utils
import base64
import hashlib

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

API_BASE = "https://trading-api.kalshi.com"
API_KEY_ID = os.environ["KALSHI_API_KEY_ID"]
RSA_KEY_PATH = os.environ["KALSHI_RSA_KEY_PATH"]

# Risk parameters
MAX_POSITION = 100  # max contracts per market
MAX_DAILY_LOSS = 50  # dollars
daily_pnl = 0.0


def load_private_key():
    with open(RSA_KEY_PATH, "rb") as f:
        return serialization.load_pem_private_key(f.read(), password=None)


def sign_request(method: str, path: str, timestamp: str) -> str:
    key = load_private_key()
    message = f"{timestamp}\n{method}\n{path}".encode()
    signature = key.sign(
        message,
        padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
        hashes.SHA256(),
    )
    return base64.b64encode(signature).decode()


def api_request(method: str, path: str, data=None):
    ts = str(int(time.time()))
    sig = sign_request(method, path, ts)
    headers = {
        "KALSHI-ACCESS-KEY": API_KEY_ID,
        "KALSHI-ACCESS-SIGNATURE": sig,
        "KALSHI-ACCESS-TIMESTAMP": ts,
        "Content-Type": "application/json",
    }
    url = f"{API_BASE}{path}"
    resp = requests.request(method, url, headers=headers, json=data)
    resp.raise_for_status()
    return resp.json()


def get_balance():
    return api_request("GET", "/trade-api/v2/portfolio/balance")


def place_order(ticker: str, side: str, price: int, count: int):
    """Place an order. side='yes' or 'no', price in cents (1-99), count = # contracts."""
    global daily_pnl
    if abs(daily_pnl) >= MAX_DAILY_LOSS:
        logger.warning("Daily loss limit reached. Skipping order.")
        return None

    data = {
        "ticker": ticker,
        "action": "buy",
        "side": side,
        "type": "limit",
        "yes_price": price if side == "yes" else None,
        "no_price": price if side == "no" else None,
        "count": min(count, MAX_POSITION),
    }
    result = api_request("POST", "/trade-api/v2/portfolio/orders", data)
    logger.info(f"Order placed: {side} {count}x {ticker} @ {price}¢ -> {result}")
    return result


def your_strategy():
    """REPLACE THIS with your signal logic."""
    # Example: find markets where YES probability < 20% (potential value)
    events = api_request("GET", "/trade-api/v2/events?status=open&limit=20")
    for event in events.get("events", []):
        for market in event.get("markets", []):
            yes_price = market.get("yes_ask", 100)
            if yes_price < 20:
                logger.info(f"Opportunity: {market['ticker']} YES @ {yes_price}¢")
                # place_order(market['ticker'], 'yes', yes_price, 10)


if __name__ == "__main__":
    balance = get_balance()
    logger.info(f"Account balance: ${balance}")
    your_strategy()
