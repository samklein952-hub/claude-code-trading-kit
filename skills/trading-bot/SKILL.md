# Trading Bot Skill

Build and manage automated trading bots with built-in risk controls and safety guardrails.

## Capabilities

- Design trading strategies from natural language descriptions
- Place limit/market orders with configurable size limits
- Monitor positions and P&L in real-time
- Implement stop-loss and take-profit logic
- Rate-limit API calls to avoid exchange bans
- Log all trades to SQLite for post-trade analysis
- Backtest strategies against historical data before going live

## Safety Rules (NON-NEGOTIABLE)

1. **NEVER** trade more than `MAX_POSITION_SIZE` per trade
2. **ALWAYS** start in paper/testnet mode — require explicit user confirmation for live trading
3. **NEVER** store API keys, private keys, or secrets in source code — use environment variables
4. **ALWAYS** implement circuit breakers:
   - Max daily loss limit (default: 2% of account)
   - Max number of trades per hour (default: 10)
   - Max single trade size (default: 5% of account)
5. **ALWAYS** add logging for every order placed, filled, or cancelled
6. **NEVER** use market orders without slippage protection

## Architecture Pattern

```
bot/
├── strategy.py      # Signal generation logic
├── executor.py      # Order execution with risk checks
├── risk_manager.py  # Position limits, drawdown checks
├── data_feed.py     # Real-time price data
├── logger.py        # Trade logging to SQLite
├── config.py        # Load from .env
└── main.py          # Orchestrator
```

## When to Use

- User wants to build any kind of automated trading system
- User asks about placing orders, managing positions, or tracking P&L
- User mentions risk management, stop-losses, or position sizing
