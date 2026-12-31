"""Run: python3 test_model.py"""
from dataclasses import replace
import model
from model import Plan, simulate

# 1. The data rebuilds the source's own "value of $100" column through 2024.
#    (Its 2025 bond row disagrees with itself: 7.80% listed, 8.29% implied.)
s = b = 100
for x, y in zip(model.STOCKS[:-1], model.BONDS[:-1]):
    s, b = s * (1 + x / 100), b * (1 + y / 100)
assert abs(s / 982_817.82 - 1) < 0.001 and abs(b / 7_159.45 - 1) < 0.001

# 2. With flat returns, the answer matches arithmetic done by hand.
keep = model.STOCKS[:], model.BONDS[:]
model.STOCKS[:] = [0.0] * 98; model.BONDS[:] = [0.0] * 98
flat = Plan(start=100, save=10, spend=20, save_years=5, spend_years=7, fee=0, inflation=0)
assert simulate(flat, 10) == (1.0, [10] * 10)                       # 100 + 50 - 140
assert simulate(replace(flat, spend_years=8), 10)[0] == 0           # one year too many
model.STOCKS[:], model.BONDS[:] = keep

# 3. Common sense holds: fees and spending never help.
base, _ = simulate(Plan())
assert simulate(Plan(fee=0.02))[0] <= base <= simulate(Plan(fee=0))[0]
assert simulate(Plan(spend=80_000))[0] <= base
print("All checks passed")
