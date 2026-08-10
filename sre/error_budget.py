#!/usr/bin/env python3
"""Error-budget calculator for a single SLO.

Example:
  python sre/error_budget.py --slo 99.9 --window-days 30 --good 2597800 --total 2598000
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass


@dataclass
class BudgetReport:
    slo_pct: float
    window_seconds: float
    allowed_failures: float
    observed_availability: float
    budget_consumed_pct: float
    remaining_fail_seconds: float


def compute(slo_pct: float, window_days: float, good: float, total: float) -> BudgetReport:
    if not 0 < slo_pct < 100:
        raise ValueError("slo must be between 0 and 100")
    if total <= 0 or good < 0 or good > total:
        raise ValueError("good/total look wrong")

    window_seconds = window_days * 24 * 3600
    allowed_fail_ratio = 1 - (slo_pct / 100.0)
    allowed_failures = window_seconds * allowed_fail_ratio
    observed = good / total
    bad_ratio = 1 - observed
    # map request-based failure ratio onto the time budget (common simplification)
    consumed = (bad_ratio / allowed_fail_ratio) * 100 if allowed_fail_ratio else float("inf")
    remaining = max(allowed_failures - (bad_ratio * window_seconds), 0.0)

    return BudgetReport(
        slo_pct=slo_pct,
        window_seconds=window_seconds,
        allowed_failures=allowed_failures,
        observed_availability=observed * 100,
        budget_consumed_pct=consumed,
        remaining_fail_seconds=remaining,
    )


def main() -> None:
    p = argparse.ArgumentParser(description="SLO error budget helper")
    p.add_argument("--slo", type=float, required=True, help="e.g. 99.9")
    p.add_argument("--window-days", type=float, default=30)
    p.add_argument("--good", type=float, required=True, help="successful events")
    p.add_argument("--total", type=float, required=True, help="total events")
    args = p.parse_args()

    r = compute(args.slo, args.window_days, args.good, args.total)
    print(f"SLO                     : {r.slo_pct}%")
    print(f"Window                  : {args.window_days}d ({r.window_seconds:.0f}s)")
    print(f"Allowed failure budget  : {r.allowed_failures:.1f}s")
    print(f"Observed availability   : {r.observed_availability:.4f}%")
    print(f"Budget consumed         : {r.budget_consumed_pct:.1f}%")
    print(f"Remaining fail seconds  : {r.remaining_fail_seconds:.1f}s")

    if r.budget_consumed_pct >= 100:
        print("\n→ budget exhausted: freeze risky deploys, focus on reliability work")
    elif r.budget_consumed_pct >= 50:
        print("\n→ >50% consumed: tighten change management")
    else:
        print("\n→ budget healthy")


if __name__ == "__main__":
    main()
