"""Retirement stress test: simulate a plan against real US market history.

Run:  python3 model.py
"""
import csv
from dataclasses import dataclass, replace
from pathlib import Path

ROWS = list(csv.DictReader(open(Path(__file__).with_name("returns.csv"))))
STOCKS = [float(r["sp500_pct"]) for r in ROWS]
BONDS = [float(r["treasury10_pct"]) for r in ROWS]


@dataclass
class Plan:
    start: float = 400_000      # saved so far
    save: float = 20_000        # added each year until retirement
    spend: float = 60_000       # spent each year in retirement
    save_years: int = 20
    spend_years: int = 27
    stock: float = 0.60         # share in stocks, the rest in Treasuries
    fee: float = 0.01
    inflation: float = 0.03


def rng(seed):
    """Same small generator as model.js, so both versions give the same answer."""
    M = 0xFFFFFFFF
    while True:
        seed = (seed + 0x6D2B79F5) & M
        t = ((seed ^ (seed >> 15)) * (1 | seed)) & M
        t = ((t + (((t ^ (t >> 7)) * (61 | t)) & M)) & M) ^ t
        yield ((t ^ (t >> 14)) & M) / 4294967296


def simulate(plan, runs=2000, block=5, seed=7):
    """Return (share of runs where the money lasts, ending balances sorted)."""
    rand, n = rng(seed), len(STOCKS)
    lasted, ends = 0, []
    for _ in range(runs):
        bal, ok, at = plan.start, True, 0
        for y in range(plan.save_years + plan.spend_years):
            # Draw five years in a row, so crashes and recoveries stay together.
            at = int(next(rand) * n) if y % block == 0 else (at + 1) % n
            gross = 1 + (plan.stock * STOCKS[at] + (1 - plan.stock) * BONDS[at]) / 100
            growth = gross * (1 - plan.fee) / (1 + plan.inflation)  # today's dollars
            if y < plan.save_years:
                bal = bal * growth + plan.save
            else:
                if bal < plan.spend:
                    ok = False
                bal = max(0, bal - plan.spend) * growth
        lasted += ok
        ends.append(bal)
    return lasted / runs, sorted(ends)


if __name__ == "__main__":
    base = Plan()
    for name, p in [("Example plan", base), ("No fee", replace(base, fee=0)),
                    ("All stocks", replace(base, stock=1)), ("No stocks", replace(base, stock=0))]:
        share, ends = simulate(p)
        print(f"{name:13} money lasts in {share:6.1%}   middle ending balance ${ends[len(ends)//2]:>12,.0f}")
