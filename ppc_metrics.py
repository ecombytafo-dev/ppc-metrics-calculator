"""PPC metrics calculator: CTR, CPC, CVR, ACOS and ROAS.

Example:
    >>> metrics(10000, 320, 256, 41, 1229.59)["ctr_percent"]
    3.2
"""

from __future__ import annotations

import argparse
import math
from typing import Union

Number = Union[int, float]


def _validate_count(name: str, value: Number) -> int:
    """Return ``value`` as a non-negative int count."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a number, got {type(value).__name__}")
    if not math.isfinite(float(value)) or float(value) != int(value):
        raise ValueError(f"{name} must be a whole number")
    if value < 0:
        raise ValueError(f"{name} must be at least 0")
    return int(value)


def _validate_money(name: str, value: Number) -> float:
    """Return ``value`` as a non-negative float amount."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a number, got {type(value).__name__}")
    number = float(value)
    if not math.isfinite(number):
        raise ValueError(f"{name} must be a finite number")
    if number < 0:
        raise ValueError(f"{name} must be at least 0")
    return number


def metrics(impressions: Number, clicks: Number, spend: Number,
            orders: Number, revenue: Number) -> dict[str, float]:
    """Calculate the five core PPC metrics for a campaign.

    Args:
        impressions: Ad impressions. Must be greater than 0.
        clicks: Ad clicks. Must be >= 0 and no more than impressions.
        spend: Total ad spend. Must be >= 0.
        orders: Orders attributed to the ads. Must be >= 0.
        revenue: Revenue attributed to the ads. Must be >= 0.

    Returns:
        Dict with ``ctr_percent``, ``cpc``, ``conversion_rate_percent``,
        ``acos_percent`` and ``roas``, rounded to 2 decimals. Metrics with
        a zero denominator are returned as 0.0.

    Raises:
        ValueError: If any input is negative, non-numeric or inconsistent.
    """
    impressions = _validate_count("impressions", impressions)
    clicks = _validate_count("clicks", clicks)
    orders = _validate_count("orders", orders)
    spend = _validate_money("spend", spend)
    revenue = _validate_money("revenue", revenue)

    if impressions <= 0:
        raise ValueError("impressions must be greater than 0")
    if clicks > impressions:
        raise ValueError("clicks cannot exceed impressions")

    ctr = clicks / impressions * 100
    cpc = spend / clicks if clicks else 0.0
    cvr = orders / clicks * 100 if clicks else 0.0
    acos = spend / revenue * 100 if revenue else 0.0
    roas = revenue / spend if spend else 0.0

    return {
        "ctr_percent": round(ctr, 2),
        "cpc": round(cpc, 2),
        "conversion_rate_percent": round(cvr, 2),
        "acos_percent": round(acos, 2),
        "roas": round(roas, 2),
    }


def main() -> None:
    """Command-line entry point (defaults show a worked example)."""
    parser = argparse.ArgumentParser(
        description="Calculate CTR, CPC, conversion rate, ACOS and ROAS.")
    parser.add_argument("--impressions", type=int, default=10000)
    parser.add_argument("--clicks", type=int, default=320)
    parser.add_argument("--spend", type=float, default=256.0)
    parser.add_argument("--orders", type=int, default=41)
    parser.add_argument("--revenue", type=float, default=1229.59)
    args = parser.parse_args()

    try:
        result = metrics(args.impressions, args.clicks, args.spend,
                         args.orders, args.revenue)
    except ValueError as exc:
        parser.error(str(exc))

    print("PPC Metrics Calculator")
    print("-" * 32)
    print(f"CTR:              {result['ctr_percent']:.2f}%")
    print(f"CPC:              ${result['cpc']:.2f}")
    print(f"Conversion rate:  {result['conversion_rate_percent']:.2f}%")
    print(f"ACOS:             {result['acos_percent']:.2f}%")
    print(f"ROAS:             {result['roas']:.2f}x")


if __name__ == "__main__":
    main()
