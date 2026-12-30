import math, random, statistics

def rows_gen():
 rng = random.Random(20261231)
 drifts = [0.0004, 0.0002, 0.0006, -0.0001, 0.0003, 0.0001]
 vols = [0.012, 0.009, 0.016, 0.011, 0.008, 0.014]
 rows = []
 for t in range(756):
  regime = (t // 126) % 3
  shock = rng.gauss(0, 0.006 if regime == 1 else 0.003)
  rows.append([drifts[i] * (1.6 if regime == 0 else 0.4 if regime == 1 else 1.0) + shock * (0.5 + 0.1 * i) + rng.gauss(0, vols[i]) for i in range(6)])
 return rows

def backtest(rows, lookback, vol_target):
 weights = [1 / 6] * 6
 scale = 1.0
 port = []
 for t in range(lookback, len(rows)):
  if t % 5 == 0:
   scores = [max(statistics.mean([rows[k][i] for k in range(t - lookback, t)]), 0) / (statistics.pstdev([rows[k][i] for k in range(t - lookback, t)]) or 1e-9) for i in range(6)]
   total = sum(scores)
   if total > 0:
    weights = [min(0.45, s / total) for s in scores]
    weights = [x / sum(weights) for x in weights]
   past = [sum(weights[i] * rows[k][i] for i in range(6)) for k in range(t - 21, t)]
   scale = min(1.5, vol_target / ((statistics.pstdev(past) or 1e-9) * math.sqrt(252)))
  port.append(scale * sum(weights[i] * rows[t][i] for i in range(6)))
 sharpe = statistics.mean(port) / (statistics.pstdev(port) or 1e-9) * math.sqrt(252)
 equity = peak = 1.0
 maxdd = 0.0
 for r in port:
  equity *= 1 + r
  peak = max(peak, equity)
  maxdd = min(maxdd, equity / peak - 1)
 return sharpe, equity - 1, maxdd

rows = rows_gen()
results = []
for lb in (21, 42, 63, 84):
 for vt in (0.06, 0.08, 0.10, 0.12, 0.15):
  s, tot, dd = backtest(rows, lb, vt)
  results.append((s, lb, vt, tot, dd))
results.sort(reverse=True)
for s, lb, vt, tot, dd in results:
 print(f'lookback={lb} vol_target={vt:.2f} sharpe={s:.4f} total_return={tot:.4f} max_drawdown={dd:.4f}')
print(f'BEST lookback={results[0][1]} vol_target={results[0][2]:.2f} sharpe={results[0][0]:.4f}')
