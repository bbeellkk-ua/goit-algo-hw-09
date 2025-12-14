# Coin Change Algorithms Benchmark

## Per-amount results (3 runs each)
| Amount | Greedy runs (ms)    | Greedy avg (ms) | Greedy min (ms) | Greedy max (ms) | MinCoins runs (ms)  | MinCoins avg (ms) | MinCoins min (ms) | MinCoins max (ms) | Faster (avg) |
| ------ | ------------------- | --------------- | --------------- | --------------- | ------------------- | ----------------- | ----------------- | ----------------- | ------------ |
| 113    | 0.004, 0.002, 0.001 | 0.002           | 0.001           | 0.004           | 0.008, 0.004, 0.003 | 0.005             | 0.003             | 0.008             | Greedy       |
| 227    | 0.001, 0.001, 0.001 | 0.001           | 0.001           | 0.001           | 0.004, 0.003, 0.003 | 0.003             | 0.003             | 0.004             | Greedy       |
| 514    | 0.002, 0.001, 0.001 | 0.001           | 0.001           | 0.002           | 0.004, 0.003, 0.003 | 0.003             | 0.003             | 0.004             | Greedy       |
| 1027   | 0.002, 0.001, 0.002 | 0.002           | 0.001           | 0.002           | 0.003, 0.003, 0.003 | 0.003             | 0.003             | 0.003             | Greedy       |
| 2053   | 0.003, 0.003, 0.003 | 0.003           | 0.003           | 0.003           | 0.003, 0.003, 0.003 | 0.003             | 0.003             | 0.003             | Greedy       |
| 4095   | 0.005, 0.005, 0.005 | 0.005           | 0.005           | 0.005           | 0.003, 0.003, 0.003 | 0.003             | 0.003             | 0.003             | MinCoins     |
| 8191   | 0.008, 0.008, 0.009 | 0.008           | 0.008           | 0.009           | 0.004, 0.004, 0.004 | 0.004             | 0.004             | 0.004             | MinCoins     |

## Summary (aggregated across all runs)
| Algorithm | Avg time (ms) over all runs | Min (ms) | Max (ms) | Avg coins |
| --------- | --------------------------- | -------- | -------- | --------- |
| Greedy    | 0.003                       | 0.001    | 0.009    | 48.57     |
| MinCoins  | 0.004                       | 0.003    | 0.008    | 48.57     |

Greedy is faster on average by 11.80% (≈1.13x).

## Difference by amount
| Amount | Greedy avg (ms) | MinCoins avg (ms) | Delta (Min-Greedy) (ms) | Ratio (Min/Greedy) | Greedy faster (%) |
| ------ | --------------- | ----------------- | ----------------------- | ------------------ | ----------------- |
| 113    | 0.002           | 0.005             | 0.003                   | 2.25               | 55.65             |
| 227    | 0.001           | 0.003             | 0.002                   | 3.15               | 68.30             |
| 514    | 0.001           | 0.003             | 0.002                   | 2.25               | 55.59             |
| 1027   | 0.002           | 0.003             | 0.002                   | 1.96               | 49.09             |
| 2053   | 0.003           | 0.003             | 0.000                   | 1.16               | 13.88             |
| 4095   | 0.005           | 0.003             | -0.001                  | 0.70               | -43.61            |
| 8191   | 0.008           | 0.004             | -0.005                  | 0.45               | -120.84           |

Correlation(amount, delta ms) = -0.996 (negative suggests decreasing delta with larger amounts)

Correlation(amount, ratio Min/Greedy) = -0.851 (negative suggests decreasing ratio with larger amounts)
