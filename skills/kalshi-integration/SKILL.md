# Kalshi Integration Skill

Trade prediction markets on Kalshi using their REST API with RSA-PSS authentication.

## Capabilities

- Authenticate via RSA-PSS signatures (no email/password)
- Browse and search event markets
- Place YES/NO limit orders
- Monitor portfolio positions and settlement
- Track market probabilities over time
- Calculate expected value for trade opportunities

## Authentication

Kalshi uses RSA-PSS key-based auth:

```python
# Sign requests with RSA private key
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, utils

# Load key from environment
key_path = os.environ["KALSHI_RSA_KEY_PATH"]
api_key_id = os.environ["KALSHI_API_KEY_ID"]
```

## Key Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/trade-api/v2/portfolio/balance` | GET | Account balance |
| `/trade-api/v2/events` | GET | Browse markets |
| `/trade-api/v2/portfolio/orders` | POST | Place order |
| `/trade-api/v2/portfolio/positions` | GET | Current positions |

## Safety Rules

1. Start with small position sizes ($1-5) until strategy is validated
2. Never risk more than 10% of account on a single market
3. Always check current balance before placing orders
4. Log every order with timestamp, market, side, price, and quantity

## When to Use

- User mentions Kalshi, prediction markets, or event contracts
- User wants to trade on political, economic, or weather events
- User asks about probability-based trading
