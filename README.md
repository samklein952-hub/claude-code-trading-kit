# 🤖 Claude Code Trading Kit

> Battle-tested Claude Code configurations, skills, and system prompts for building trading bots, prediction market integrations, and DeFi tools.

[![Claude Code](https://img.shields.io/badge/Claude_Code-compatible-blue.svg)](https://docs.anthropic.com/en/docs/claude-code)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## What's Inside

### 📁 Skills

Pre-built Claude Code skills you can drop into your `.claude/skills/` folder:

| Skill | Description |
|-------|-------------|
| `trading-bot` | Build & manage automated trading bots with risk controls |
| `kalshi-integration` | Prediction market trading on Kalshi (REST API + WebSocket) |
| `hyperliquid-perps` | DeFi perpetual futures trading on Hyperliquid |
| `backtester` | Strategy backtesting framework with walk-forward optimization |
| `market-data` | Real-time data collection from multiple exchanges |

### 📁 System Prompts

Production-tested SYSTEM.md templates:

| Prompt | Use Case |
|--------|----------|
| `trading-agent.md` | Autonomous trading agent with risk management guardrails |
| `research-agent.md` | Market research, signal generation, report writing |
| `defi-analyst.md` | On-chain analytics, TVL tracking, yield analysis |

### 📁 Templates

Starter code that Claude Code can extend:

| Template | Stack |
|----------|-------|
| `kalshi-bot/` | Python + Kalshi SDK + RSA-PSS auth |
| `hl-signal-bot/` | Python + Hyperliquid SDK + Telegram alerts |
| `data-pipeline/` | Python + SQLite + async data collection |
| `nextjs-dashboard/` | Next.js 14 + Tailwind + Recharts |

## Quick Start

### 1. Install a skill

```bash
# Copy a skill to your Claude Code skills directory
cp -r skills/trading-bot ~/.claude/skills/
```

### 2. Use a system prompt

```bash
# Copy to your project
cp prompts/trading-agent.md ./SYSTEM.md
```

### 3. Start building

```bash
claude "Build a Kalshi trading bot that buys YES on crypto markets when implied probability < 20%"
```

## Skill: Trading Bot

```markdown
# Trading Bot Skill

## Capabilities
- Place limit/market orders with configurable size limits
- Monitor positions and P&L in real-time
- Implement stop-loss and take-profit logic
- Rate-limit API calls to avoid bans
- Log all trades to SQLite for analysis

## Safety Rules
- NEVER trade more than MAX_POSITION_SIZE per trade
- ALWAYS use paper trading mode first
- NEVER store API keys in source code
- ALWAYS implement circuit breakers (max daily loss)
```

## Skill: Hyperliquid Perps

```markdown
# Hyperliquid Perps Skill

## Capabilities
- Trade any of 200+ perpetual futures markets
- Monitor funding rates for arbitrage opportunities
- Track open interest changes for sentiment signals
- Set leverage (up to 40x on BTC)
- Manage positions with reduce-only orders

## Tools
- hyperliquid-python-sdk for API access
- MCP server available at hyperliquid-mcp
```

## Who This Is For

- **Traders** who want Claude Code to help build and manage their bots
- **DeFi developers** building on Hyperliquid, Kalshi, or other platforms
- **Quant researchers** who want AI-assisted strategy development
- **Beginners** who want production-tested starting points

## File Structure

```
claude-code-trading-kit/
├── skills/
│   ├── trading-bot/SKILL.md
│   ├── kalshi-integration/SKILL.md
│   ├── hyperliquid-perps/SKILL.md
│   ├── backtester/SKILL.md
│   └── market-data/SKILL.md
├── prompts/
│   ├── trading-agent.md
│   ├── research-agent.md
│   └── defi-analyst.md
├── templates/
│   ├── kalshi-bot/
│   ├── hl-signal-bot/
│   ├── data-pipeline/
│   └── nextjs-dashboard/
└── README.md
```

## Contributing

PRs welcome! If you've built a trading skill or prompt that works well, submit it.

## License

MIT
