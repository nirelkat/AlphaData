"""Measure the Type I / Type II error rates of the normality tests.

Draws many random 'lots' with a known shape, rounds them to 2 decimal places
like the real measurements, and runs each through statistical_data() - the same
code the analysis uses. For each lot it records whether each test rejects
normality at alpha = 0.05:

    K-S             the program's Kolmogorov-Smirnov test (all units, WM/APD)
    S-W all         Shapiro-Wilk on all units (the earlier set-up, for comparison)
    S-W healthy     Shapiro-Wilk on the units inside WM +/- 3*APD (the program's test)

The question each test should answer is "are the HEALTHY units normal?":

    healthy units normal (with or without defective units)
                    -> rejection rate = Type I error (false alarm)
    healthy units not normal
                    -> rejection rate = power; 1 - power = Type II error (missed)

Usage:
    python simulate_normality_tests.py [--reps 2000] [--seed 2026] [--sizes 6 20 60]

Prints a Markdown table (as used in SYSTEM_BOOK.md, chapter "Methodological evolution").
"""

import argparse
import warnings

import numpy as np
from scipy import stats

from statistical_data import statistical_data


def _with_defects(k):
    """Normal healthy units plus k defective units 6-9 spreads from the centre."""
    def draw(rng, n):
        values = rng.normal(13.0, 0.9, n)
        k_eff = min(k, n)
        values[:k_eff] = 13.0 + rng.choice([-1, 1], k_eff) * rng.uniform(6, 9, k_eff) * 0.9
        return values
    return draw


# (name, healthy units normal?, generator). Shapes centred near the clock scale.
# New shapes go at the end so earlier rows keep the same random draws.
SHAPES = [
    ("Normal", True, lambda rng, n: rng.normal(13.0, 0.9, n)),
    ("Skewed (log-normal)", False, lambda rng, n: 13.0 + rng.lognormal(0.0, 0.6, n)),
    ("Heavy-tailed (t, 3 d.f.)", False, lambda rng, n: 13.0 + 0.9 * rng.standard_t(3, n)),
    ("Flat (uniform)", False, lambda rng, n: rng.uniform(11.0, 15.0, n)),
    ("Normal + 1 defective unit", True, _with_defects(1)),
    ("Normal + 3 defective units", True, _with_defects(3)),
]


def rejection_rates(draw, n, reps, rng):
    """Rejection rates (K-S, S-W all units, S-W healthy units) over ``reps`` lots."""
    ks = sw_all = sw_healthy = 0
    for _ in range(reps):
        values = np.round(draw(rng, n), 2)
        st = statistical_data(values, "sim")
        ks += st.ks_h0 == 1
        sw_all += stats.shapiro(values).pvalue < 0.05
        sw_healthy += st.sw_h0 == 1
    return ks / reps, sw_all / reps, sw_healthy / reps


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--reps", type=int, default=2000, help="lots per cell (default 2000)")
    parser.add_argument("--seed", type=int, default=2026, help="random seed (default 2026)")
    parser.add_argument("--sizes", type=int, nargs="+", default=[6, 20, 60],
                        help="lot sizes (default 6 20 60)")
    args = parser.parse_args()
    warnings.simplefilter("ignore")  # APD = 0 notices on tiny samples
    rng = np.random.default_rng(args.seed)

    print(f"Rejection rate of normality at alpha = 0.05 "
          f"({args.reps} lots per cell, seed {args.seed})\n")
    print("| True shape of the lot | n | K-S rejects | S-W all units rejects | "
          "S-W healthy units rejects | Error measured |")
    print("|---|---|---|---|---|---|")
    for name, healthy_normal, draw in SHAPES:
        for n in args.sizes:
            rates = [round(100 * float(r), 1) for r in rejection_rates(draw, n, args.reps, rng)]
            kind = "Type I (false alarm)" if healthy_normal else "Power (Type II = 100% − value)"
            print(f"| {name} | {n} | " + " | ".join(f"{r:.1f}%" for r in rates) + f" | {kind} |")


if __name__ == "__main__":
    main()
