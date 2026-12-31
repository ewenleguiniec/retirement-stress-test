# Retirement stress test

Will a retirement plan last? This runs one plan through 2,000 futures built from real US market history (1928 to 2025) and counts how many still have money at the end.

**Example plan:** age 45, $400,000 saved, $20,000 added a year, retire at 65, spend $60,000 a year in today's dollars to 92, 60% stocks, 1% fee, 3% inflation.

```
Example plan  money lasts in  80.0%   middle ending balance $   1,521,240
No fee        money lasts in  92.0%   middle ending balance $   3,502,790
All stocks    money lasts in  85.7%   middle ending balance $   5,174,084
No stocks     money lasts in   5.9%   middle ending balance $           0
```

## Files
- `index.html`: the interactive page (open it in a browser)
- `model.py`: the same model in Python. Run `python3 model.py`
- `test_model.py`: checks. Run `python3 test_model.py`
- `returns.csv`: yearly returns

## Method
- Each future is stitched from random five-year blocks of history (a block bootstrap), so crashes and recoveries stay together.
- The mix is rebalanced once a year. The fee comes out at year end. Inflation is one steady rate.

## What it leaves out
Taxes, Social Security, spending cuts after bad years, changing inflation, and anything worse than US history. Not financial advice.

## Source
Aswath Damodaran, NYU Stern, [Historical Returns on Stocks, Bonds and Bills](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histretSP.html), updated January 5, 2026. The page's 2025 Treasury return (7.80%) doesn't match its own running total (8.29% implied). This uses the listed 7.80%.

Built with AI help (Claude), December 2026.
