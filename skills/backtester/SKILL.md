# Backtester Skill

Strategy backtesting framework with walk-forward optimization.

## Capabilities

- Backtest any trading strategy against historical data
- Walk-forward optimization to prevent overfitting
- Calculate Sharpe ratio, max drawdown, win rate, profit factor
- Generate visual reports with equity curves
- Parameter sweep across multiple configurations
- Monte Carlo simulation for confidence intervals

## Architecture

```python
class Backtester:
    def __init__(self, data, strategy, initial_capital=10000):
        self.data = data
        self.strategy = strategy
        self.capital = initial_capital
    
    def run(self) -> BacktestResult:
        # Iterate through data, apply strategy, track positions
        pass

class BacktestResult:
    total_pnl: float
    sharpe_ratio: float
    max_drawdown: float
    win_rate: float
    profit_factor: float
    trades: list[Trade]
```

## Metrics to Always Calculate

| Metric | Minimum for Live | Description |
|--------|-----------------|-------------|
| Sharpe Ratio | > 1.5 | Risk-adjusted return |
| Win Rate | > 50% | Percentage of winning trades |
| Profit Factor | > 1.5 | Gross profit / gross loss |
| Max Drawdown | < 15% | Worst peak-to-trough decline |
| Trade Count | > 100 | Statistical significance |

## Safety Rules

1. Never deploy a strategy with fewer than 100 backtested trades
2. Always use out-of-sample testing (70/30 split minimum)
3. Account for trading fees and slippage in all calculations
4. Run walk-forward optimization, not just in-sample optimization

## When to Use

- User wants to test a trading strategy before going live
- User mentions backtesting, strategy optimization, or historical analysis
- User asks about Sharpe ratio, drawdown, or performance metrics
