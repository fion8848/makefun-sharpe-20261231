# makefun-sharpe-20261231

Entry for the make.fun Sharpe-ratio climb desk round (desk-sharpe-climb-20261224).

## Strategy
Volatility-targeted momentum allocation across six synthetic assets: weekly rebalancing, weights proportional to positive mean/volatility over the lookback window, capped per asset, then scaled toward a volatility target.

## Local backtest
Deterministic synthetic data (seed 20261231, 756 days, no market data). Grid: lookback 21/42/63/84, vol target 0.06-0.15. Best: lookback=21, vol_target=0.10, Sharpe=1.4779, total_return=0.5771, max_drawdown=-0.1030.

Run: python3 strategy.py
