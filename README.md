# Coin Change Algorithms Benchmark

This project benchmarks two algorithms for the coin change problem:

- Greedy: `find_coins_greedy(amount)` — repeatedly takes the largest possible coin.
- MinCoins: `find_min_coins(amount)` — recursively computes minimal coins using the available denominations.

The script measures execution time for each algorithm on a set of amounts, runs each algorithm **3 times per amount**, and prints:

1. A Markdown table of per-amount results with:
   - All run times (ms) for each algorithm
   - Average, min, and max time (ms) for each algorithm
   - A “Faster (avg)” indicator comparing average times
2. A Markdown summary table aggregated across all runs:
   - Average, min, and max time (ms) per algorithm
   - Average coin count per algorithm
3. A plain-text statement indicating which algorithm is faster on average, including percent difference and speedup factor.
4. A “Difference by amount” section showing how the time difference changes with the amount:
   - Columns: Greedy avg (ms), MinCoins avg (ms), Delta (Min-Greedy) (ms), Ratio (Min/Greedy), Greedy faster (%)
   - Correlation metrics to quantify trend vs amount:
     - `Correlation(amount, delta ms)` — correlation between amount and average time difference (MinCoins avg − Greedy avg). Negative suggests decreasing delta with larger amounts.
     - `Correlation(amount, ratio Min/Greedy)` — correlation between amount and the average runtime ratio. Negative suggests decreasing ratio with larger amounts.

## Requirements

- Python 3.8+

## How to Run

```
python3 main.py
```

Tip: Save the Markdown output to a file for viewing in a Markdown reader:

```
python3 main.py > REPORT.md
```

## Configuration

- Changing input amounts:
  - Edit the tuple in `main.py` (example default):
    ```python
    for amount in (113, 227, 514, 1_027, 2_053, 4_095, 8_191):
        ...
    ```
- Changing the number of runs (repeats):
  - Update the `repeats` argument in the `measure_n_times` calls:
    ```python
    results[amount] = {
        'find_coins_greedy': measure_n_times(find_coins_greedy, amount, repeats=3),
        'find_min_coins': measure_n_times(find_min_coins, amount, repeats=3),
    }
    ```

## Output Format

- Per-amount results in a Markdown table with columns:
  - Amount
  - Greedy runs (ms)
  - Greedy avg (ms)
  - Greedy min (ms)
  - Greedy max (ms)
  - MinCoins runs (ms)
  - MinCoins avg (ms)
  - MinCoins min (ms)
  - MinCoins max (ms)
  - Faster (avg)
- Summary table (aggregated across all runs):
  - Algorithm
  - Avg time (ms) over all runs
  - Min (ms)
  - Max (ms)
  - Avg coins
- Difference by amount:
  - Amount
  - Greedy avg (ms)
  - MinCoins avg (ms)
  - Delta (Min-Greedy) (ms)
  - Ratio (Min/Greedy)
  - Greedy faster (%)
- Correlation metrics:
  - `Correlation(amount, delta ms)` and `Correlation(amount, ratio Min/Greedy)` printed below the table.

## Example Output
Check [REPORT.md](./REPORT.md) for example results.  
The results show that greedy function works faster on smaller ammounts.  
However, with amount increase the situation changes and dynamic programming function starts working faster.


## Implementation Notes

- Measurement:
  - `measure_n_times(func, amount, repeats)` runs an algorithm multiple times and returns `(list_of_duration_seconds, result_from_last_run)`.
  - Times are converted to milliseconds for display.
- Table rendering:
  - `markdown_table(headers, rows)` pads columns to the maximum width for clean Markdown tables.
- Summary statistics:
  - Per-amount: average, min, max computed from the runs for each algorithm.
  - Overall summary: average, min, max computed across all runs for all amounts.
  - Average number of coins used per algorithm is shown for reference (coin counts are deterministic for given denominations).
- Trend analysis:
  - Per-amount difference/ratio table and correlations quantify how the relative performance changes with problem size.
- Denominations:
  - Default coins: `(50, 25, 10, 5, 2, 1)`.
