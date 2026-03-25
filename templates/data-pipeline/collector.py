"""Async Market Data Collector — stores snapshots to SQLite."""

import asyncio
import aiohttp
import sqlite3
import json
from datetime import datetime

DB_PATH = "market_data.db"
INTERVAL = 300  # 5 minutes


def init_db():
    db = sqlite3.connect(DB_PATH)
    db.execute("""
        CREATE TABLE IF NOT EXISTS snapshots (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            source TEXT NOT NULL,
            symbol TEXT NOT NULL,
            price REAL,
            volume_24h REAL,
            funding_rate REAL,
            open_interest REAL,
            extra TEXT
        )
    """)
    db.execute("CREATE INDEX IF NOT EXISTS idx_sym_ts ON snapshots(symbol, timestamp)")
    db.commit()
    return db


async def fetch_hyperliquid(session: aiohttp.ClientSession) -> list[dict]:
    async with session.post(
        "https://api.hyperliquid.xyz/info",
        json={"type": "metaAndAssetCtxs"},
    ) as resp:
        data = await resp.json()
    
    meta, ctxs = data[0], data[1]
    rows = []
    for i, asset in enumerate(meta["universe"]):
        ctx = ctxs[i] if i < len(ctxs) else {}
        rows.append({
            "source": "hyperliquid",
            "symbol": asset["name"],
            "price": float(ctx.get("markPx", 0)),
            "volume_24h": float(ctx.get("dayNtlVlm", 0)),
            "funding_rate": float(ctx.get("funding", 0)),
            "open_interest": float(ctx.get("openInterest", 0)),
        })
    return rows


async def fetch_coingecko(session: aiohttp.ClientSession) -> list[dict]:
    url = "https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&order=market_cap_desc&per_page=50"
    async with session.get(url) as resp:
        data = await resp.json()
    
    return [
        {
            "source": "coingecko",
            "symbol": coin["symbol"].upper(),
            "price": coin.get("current_price", 0),
            "volume_24h": coin.get("total_volume", 0),
            "extra": json.dumps({"market_cap": coin.get("market_cap", 0)}),
        }
        for coin in data
    ]


def store_rows(db: sqlite3.Connection, rows: list[dict]):
    ts = datetime.utcnow().isoformat()
    for row in rows:
        db.execute(
            "INSERT INTO snapshots (timestamp, source, symbol, price, volume_24h, funding_rate, open_interest, extra) VALUES (?,?,?,?,?,?,?,?)",
            (ts, row.get("source"), row.get("symbol"), row.get("price"), row.get("volume_24h"), row.get("funding_rate"), row.get("open_interest"), row.get("extra")),
        )
    db.commit()
    print(f"[{ts}] Stored {len(rows)} rows")


async def main():
    db = init_db()
    async with aiohttp.ClientSession() as session:
        while True:
            try:
                hl, cg = await asyncio.gather(
                    fetch_hyperliquid(session),
                    fetch_coingecko(session),
                )
                store_rows(db, hl + cg)
            except Exception as e:
                print(f"Error: {e}")
            await asyncio.sleep(INTERVAL)


if __name__ == "__main__":
    asyncio.run(main())
