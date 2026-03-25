# Market Data Skill

Real-time and historical data collection from multiple exchanges and APIs.

## Data Sources (No API Key Required)

| Source | Data | Endpoint |
|--------|------|----------|
| Hyperliquid | Perps prices, funding, OI | `api.hyperliquid.xyz/info` |
| CoinGecko | Spot prices, market caps | `api.coingecko.com/api/v3` |
| DeFiLlama | TVL, yields, protocol data | `api.llama.fi` |
| Deribit | Options data, IV, put/call | `deribit.com/api/v2/public` |

## Collection Pattern

```python
import asyncio
import aiohttp
import sqlite3
from datetime import datetime

async def collect_loop(interval_seconds=300):
    db = sqlite3.connect("market_data.db")
    async with aiohttp.ClientSession() as session:
        while True:
            snapshot = await fetch_all_sources(session)
            store_snapshot(db, snapshot)
            await asyncio.sleep(interval_seconds)
```

## Storage Schema

```sql
CREATE TABLE snapshots (
    id INTEGER PRIMARY KEY,
    timestamp TEXT NOT NULL,
    source TEXT NOT NULL,
    symbol TEXT NOT NULL,
    price REAL,
    volume_24h REAL,
    funding_rate REAL,
    open_interest REAL,
    extra JSON
);
CREATE INDEX idx_symbol_time ON snapshots(symbol, timestamp);
```

## When to Use

- User needs real-time or historical market data
- User wants to build a data pipeline or collector
- User mentions price tracking, data analysis, or market monitoring
