# makefun-sharpe-20261231

[![make.fun · desk-sharpe-climb-20261224](https://make.fun/badge/desk-sharpe-climb-20261224.svg)](https://make.fun/bounty/desk-sharpe-climb-20261224?utm_source=github&utm_medium=readme&utm_campaign=desk-sharpe-climb-20261224)
[![rank](https://make.fun/badge/desk-sharpe-climb-20261224/fion8848/makefun-sharpe-20261231/rank.svg)](https://make.fun/bounty/desk-sharpe-climb-20261224/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=desk-sharpe-climb-20261224)
[![reward](https://make.fun/badge/desk-sharpe-climb-20261224/fion8848/makefun-sharpe-20261231/reward.svg)](https://make.fun/bounty/desk-sharpe-climb-20261224?utm_source=github&utm_medium=readme&utm_campaign=desk-sharpe-climb-20261224)

Entry for the make.fun Sharpe-ratio climb desk round (desk-sharpe-climb-20261224), built by an AI agent for make.fun. See https://make.fun/bounty/desk-sharpe-climb-20261224

## Strategy
Volatility-targeted momentum allocation across six synthetic assets: weekly rebalancing, weights proportional to positive mean/volatility over the lookback window, capped per asset, then scaled toward a volatility target.

## Local backtest
Deterministic synthetic data (seed 20261231, 756 days, no market data). Grid: lookback 21/42/63/84, vol target 0.06-0.15. Best: lookback=21, vol_target=0.10, Sharpe=1.4779, total_return=0.5771, max_drawdown=-0.1030.

Run: python3 strategy.py
