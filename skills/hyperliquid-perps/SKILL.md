# Hyperliquid Perps Skill

Trade perpetual futures on Hyperliquid — the #1 decentralized derivatives exchange.

## Capabilities

- Trade 200+ perpetual futures markets (BTC, ETH, SOL, memecoins, S&P500, Gold, Oil)
- Monitor funding rates across all markets for arbitrage
- Track open interest changes for sentiment signals
- Set leverage (up to 40x on BTC, varies by market)
- Manage positions with reduce-only orders
- Access real-time orderbook data

## Setup

```bash
pip install hyperliquid-python-sdk
```

```python
from hyperliquid.info import Info
from hyperliquid.exchange import Exchange
import eth_account

# Read-only (no key needed)
info = Info("https://api.hyperliquid.xyz")

# Trading (needs private key)
account = eth_account.Account.from_key(os.environ["HL_PRIVATE_KEY"])
exchange = Exchange(account, "https://api.hyperliquid.xyz")
```

## Key Operations

| Operation | Method |
|-----------|--------|
| All markets + prices | `info.meta_and_asset_ctxs()` |
| Orderbook | `info.l2_snapshot("BTC")` |
| Account state | `info.user_state(address)` |
| Place order | `exchange.order(coin, is_buy, sz, px, order_type)` |
| Market order | `exchange.market_open(coin, is_buy, sz, px)` |
| Set leverage | `exchange.update_leverage(lev, coin)` |

## MCP Server Available

For AI agent integration, use the `hyperliquid-mcp` server which exposes all operations as MCP tools.

## When to Use

- User mentions Hyperliquid, perps, perpetual futures, or DeFi trading
- User wants to monitor funding rates or open interest
- User asks about decentralized derivatives
