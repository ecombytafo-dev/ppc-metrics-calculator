# PPC Metrics Calculator

![Python](https://img.shields.io/badge/Python-3-blue)
![Dependencies](https://img.shields.io/badge/dependencies-none-green)
![Tests](https://img.shields.io/badge/tests-pytest-orange)

**The five numbers every marketplace advertiser checks daily — in one calculation.** A small, dependency-free Python tool that turns raw campaign numbers (impressions, clicks, spend, orders, revenue) into CTR, CPC, conversion rate, ACOS and ROAS.

## The problem

Amazon and Walmart ad consoles bury the key ratios across reports and exports. Sellers end up judging campaigns by spend alone, without knowing whether clicks are converting or whether ACOS is eating the product margin. This calculator gives the full picture from five inputs.

## Features

| Metric | What it tells you |
|---|---|
| **CTR %** | How often shoppers click after seeing your ad |
| **CPC** | What each click costs you |
| **Conversion rate %** | How often a click becomes an order |
| **ACOS %** | Ad spend as a share of ad revenue — compare it with your break-even ACOS |
| **ROAS** | Revenue earned for every $1 of ad spend |

Zero clicks, spend or revenue are handled safely (no division-by-zero crashes), impossible inputs (negative values, clicks above impressions) are rejected with a clear error, and command-line flags let you run your own campaign numbers.

## Example

Input: `10,000` impressions, `320` clicks, `$256` spend, `41` orders, `$1,229.59` revenue.

```text
PPC Metrics Calculator
--------------------------------
CTR:              3.20%
CPC:              $0.80
Conversion rate:  12.81%
ACOS:             20.82%
ROAS:             4.80x
```

Reading it: shoppers click at **3.2% CTR**, each click costs **$0.80**, **12.81%** of clicks convert, and every $1 of spend returns **$4.80** in revenue at **20.82% ACOS**.

## How to run

Requires Python 3. No packages to install.

```bash
python ppc_metrics.py
```

With your own campaign numbers:

```bash
python ppc_metrics.py --impressions 25000 --clicks 610 --spend 488 --orders 74 --revenue 2219.26
```

Or use it in your own code:

```python
from ppc_metrics import metrics

result = metrics(impressions=10000, clicks=320, spend=256,
                 orders=41, revenue=1229.59)
print(result)
```

## How to test

```bash
pip install pytest
python -m pytest -q
```

Tests cover a normal campaign and the zero-clicks edge case.

## Who it helps

Amazon/Walmart PPC managers, marketplace sellers running their own ads, and virtual assistants preparing campaign reports for clients.

## Roadmap

- [ ] Analyse a full PPC report CSV (per-campaign metrics)
- [ ] Break-even ACOS comparison with a healthy/unhealthy verdict
- [ ] Web version with a live demo

## Author

Built by **Tafazul Khan**, Founder of **Ecom by Tafo** — marketplace specialist for Walmart, Amazon, eBay, Shopify and TikTok Shop.
[LinkedIn](https://www.linkedin.com/in/tafazul) · [X](https://x.com/EcomByTafo)

If this made your PPC review faster, a ⭐ helps other sellers find it.
