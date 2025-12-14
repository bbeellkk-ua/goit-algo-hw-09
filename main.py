from collections import defaultdict
from typing import Dict, Tuple
import time


COINS = (50, 25, 10, 5, 2, 1)


def measure_n_times(func, amount, repeats=3):
    """
    Measure the given function 'repeats' times.
    Returns a tuple: (list_of_duration_seconds, result_from_last_run)
    """
    times = []
    result = None
    for _ in range(repeats):
        start = time.perf_counter()
        result = func(amount)
        end = time.perf_counter()
        times.append(end - start)
    return times, result


def markdown_table(headers, rows):
    """
    Render a Markdown table with left-justified columns.
    Computes max width of each column from headers and rows and pads cells.
    """
    # Convert everything to strings
    str_rows = [[str(c) for c in row] for row in rows]
    widths = []
    for i, h in enumerate(headers):
        col_items = [len(h)]
        for r in str_rows:
            if i < len(r):
                col_items.append(len(r[i]))
        widths.append(max(col_items) if col_items else len(h))
    # Build lines
    header_line = "| " + " | ".join(h.ljust(widths[i]) for i, h in enumerate(headers)) + " |"
    sep_line = "| " + " | ".join("-" * widths[i] for i in range(len(headers))) + " |"
    row_lines = []
    for r in str_rows:
        padded = []
        for i in range(len(headers)):
            padded.append((r[i] if i < len(r) else "").ljust(widths[i]))
        row_lines.append("| " + " | ".join(padded) + " |")
    return "\n".join([header_line, sep_line] + row_lines)


def find_coins_greedy(amount: int) -> Dict[int, int]:
    coins = defaultdict(int)
    for coin in COINS:
        while amount >= coin:
            coins[coin] += 1
            amount -= coin
    return dict(coins)


def find_min_coins(amount: int, coins: Tuple = COINS) -> Dict[int, int]:
    if not coins:
        return dict()
    coin = coins[-1]
    result = find_min_coins(amount, tuple(c for c in coins if c != coin))
    for c, count in result.items():
        amount -= c * count
    count = amount // coin
    if count > 0:
        result = {coin: count} | result
    return result


if __name__ == '__main__':
    results = {}
    for amount in (113, 227, 514, 1_027, 2_053, 4_095, 8_191):
        results[amount] = {
            'find_coins_greedy': measure_n_times(find_coins_greedy, amount, repeats=3),
            'find_min_coins': measure_n_times(find_min_coins, amount, repeats=3),
        }

    # Prepare rows for markdown table (3 runs)
    headers = [
        "Amount",
        "Greedy runs (ms)",
        "Greedy avg (ms)",
        "Greedy min (ms)",
        "Greedy max (ms)",
        "MinCoins runs (ms)",
        "MinCoins avg (ms)",
        "MinCoins min (ms)",
        "MinCoins max (ms)",
        "Faster (avg)"
    ]
    rows = []
    all_greedy_times = []
    all_min_times = []
    greedy_coins_counts = []
    min_coins_counts = []
    per_amount_stats = []

    for amount in sorted(results.keys()):
        g_times, g_res = results[amount]['find_coins_greedy']
        m_times, m_res = results[amount]['find_min_coins']
        g_ms = [t * 1000.0 for t in g_times]
        m_ms = [t * 1000.0 for t in m_times]

        # Aggregate stats per amount
        g_avg = sum(g_ms) / len(g_ms) if g_ms else 0.0
        m_avg = sum(m_ms) / len(m_ms) if m_ms else 0.0
        g_min = min(g_ms) if g_ms else 0.0
        g_max = max(g_ms) if g_ms else 0.0
        m_min = min(m_ms) if m_ms else 0.0
        m_max = max(m_ms) if m_ms else 0.0

        g_coins = sum(g_res.values()) if isinstance(g_res, dict) else 0
        m_coins = sum(m_res.values()) if isinstance(m_res, dict) else 0
        faster = "Greedy" if g_avg < m_avg else ("MinCoins" if m_avg < g_avg else "Equal")

        rows.append([
            amount,
            ", ".join(f"{x:.3f}" for x in g_ms),
            f"{g_avg:.3f}",
            f"{g_min:.3f}",
            f"{g_max:.3f}",
            ", ".join(f"{x:.3f}" for x in m_ms),
            f"{m_avg:.3f}",
            f"{m_min:.3f}",
            f"{m_max:.3f}",
            faster,
        ])

        per_amount_stats.append({
            "amount": amount,
            "g_avg": g_avg,
            "m_avg": m_avg,
            "delta_ms": m_avg - g_avg,
            "ratio": (m_avg / g_avg) if g_avg > 0 else float("inf"),
            "percent_faster_greedy": ((m_avg - g_avg) / m_avg * 100) if m_avg > 0 else 0.0
        })

        all_greedy_times.extend(g_ms)
        all_min_times.extend(m_ms)
        greedy_coins_counts.append(g_coins)
        min_coins_counts.append(m_coins)

    print("# Coin Change Algorithms Benchmark")
    print()
    print("## Per-amount results (3 runs each)")
    print(markdown_table(headers, rows))
    print()

    def _summary_stats(vals):
        return (sum(vals)/len(vals) if vals else 0.0, min(vals) if vals else 0.0, max(vals) if vals else 0.0)

    # Summary across all runs (aggregated)
    g_avg, g_min, g_max = _summary_stats(all_greedy_times)
    m_avg, m_min, m_max = _summary_stats(all_min_times)
    g_avg_coins, _, _ = _summary_stats(greedy_coins_counts)
    m_avg_coins, _, _ = _summary_stats(min_coins_counts)

    summary_headers = ["Algorithm", "Avg time (ms) over all runs", "Min (ms)", "Max (ms)", "Avg coins"]
    summary_rows = [
        ["Greedy", f"{g_avg:.3f}", f"{g_min:.3f}", f"{g_max:.3f}", f"{g_avg_coins:.2f}"],
        ["MinCoins", f"{m_avg:.3f}", f"{m_min:.3f}", f"{m_max:.3f}", f"{m_avg_coins:.2f}"],
    ]
    print("## Summary (aggregated across all runs)")
    print(markdown_table(summary_headers, summary_rows))
    print()

    if g_avg < m_avg:
        speedup = m_avg / g_avg if g_avg > 0 else float("inf")
        print(f"Greedy is faster on average by {((m_avg - g_avg) / m_avg * 100):.2f}% (≈{speedup:.2f}x).")
    elif m_avg < g_avg:
        speedup = g_avg / m_avg if m_avg > 0 else float("inf")
        print(f"MinCoins is faster on average by {((g_avg - m_avg) / g_avg * 100):.2f}% (≈{speedup:.2f}x).")
    else:
        print("Both algorithms have equal average time.")

    # Show how the time difference changes with amount
    delta_headers = ["Amount", "Greedy avg (ms)", "MinCoins avg (ms)", "Delta (Min-Greedy) (ms)", "Ratio (Min/Greedy)", "Greedy faster (%)"]
    delta_rows = []
    amounts = []
    deltas = []
    ratios = []
    for s in per_amount_stats:
        delta_rows.append([
            s["amount"],
            f'{s["g_avg"]:.3f}',
            f'{s["m_avg"]:.3f}',
            f'{s["delta_ms"]:.3f}',
            f'{s["ratio"]:.2f}' if s["ratio"] != float("inf") else "inf",
            f'{s["percent_faster_greedy"]:.2f}',
        ])
        amounts.append(s["amount"])
        deltas.append(s["delta_ms"])
        ratios.append(s["ratio"] if s["ratio"] != float("inf") else 0.0)

    print()
    print("## Difference by amount")
    print(markdown_table(delta_headers, delta_rows))
    print()

    def _pearson_corr(xs, ys):
        if not xs or not ys or len(xs) != len(ys):
            return 0.0
        mx = sum(xs) / len(xs)
        my = sum(ys) / len(ys)
        num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
        dx = sum((x - mx) ** 2 for x in xs)
        dy = sum((y - my) ** 2 for y in ys)
        denom = (dx * dy) ** 0.5
        return (num / denom) if denom > 0 else 0.0

    corr_delta = _pearson_corr(amounts, deltas)
    corr_ratio = _pearson_corr(amounts, ratios)
    print(f"Correlation(amount, delta ms) = {corr_delta:.3f} (negative suggests decreasing delta with larger amounts)")
    print("")
    print(f"Correlation(amount, ratio Min/Greedy) = {corr_ratio:.3f} (negative suggests decreasing ratio with larger amounts)")
