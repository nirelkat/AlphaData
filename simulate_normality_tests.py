"""Measure the Type I / Type II error rates of the two normality tests.

Draws many random samples with a known shape, rounds them to 2 decimal places
like the real measurements, and runs each through statistical_data() - the same
code the analysis uses - recording how often each test rejects normality
(h0 = 1) at alpha = 0.05:

    true shape normal      -> rejection rate = Type I error (false alarm)
    true shape not normal  -> rejection rate = power; 1 - power = Type II error

Usage:
    python simulate_normality_tests.py [--reps 2000] [--seed 2026] [--sizes 6 20 60]

Prints a Markdown table (as used in the README, chapter "Methodological evolution").
"""

import argparse
import warnings

import numpy as np

from statistical_data import statistical_data

# Shapes centred near the clock scale (13, spread ~0.9).
SHAPES = {
    "Normal": lambda rng, n: rng.normal(13.0, 0.9, n),
    "Skewed (log-normal)": lambda rng, n: 13.0 + rng.lognormal(0.0, 0.6, n),
    "Heavy-tailed (t, 3 d.f.)": lambda rng, n: 13.0 + 0.9 * rng.standard_t(3, n),
    "Flat (uniform)": lambda rng, n: rng.uniform(11.0, 15.0, n),
}


def rejection_rates(shape, n, reps, rng):
    """(KS rejection rate, Shapiro-Wilk rejection rate) over ``reps`` samples."""
    ks = sw = 0
    for _ in range(reps):
        values = np.round(SHAPES[shape](rng, n), 2)
        st = statistical_data(values, "sim")
        ks += st.ks_h0 == 1
        sw += st.sw_h0 == 1
    return ks / reps, sw / reps


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--reps", type=int, default=2000, help="samples per cell (default 2000)")
    parser.add_argument("--seed", type=int, default=2026, help="random seed (default 2026)")
    parser.add_argument("--sizes", type=int, nargs="+", default=[6, 20, 60],
                        help="sample sizes (default 6 20 60)")
    args = parser.parse_args()
    warnings.simplefilter("ignore")  # APD = 0 notices on tiny samples
    rng = np.random.default_rng(args.seed)

    print(f"Rejection rate of normality at alpha = 0.05 "
          f"({args.reps} samples per cell, seed {args.seed})\n")
    print("| True shape | n | K-S rejects | S-W rejects | Error measured | K-S | S-W |")
    print("|---|---|---|---|---|---|---|")
    for shape in SHAPES:
        for n in args.sizes:
            ks, sw = rejection_rates(shape, n, args.reps, rng)
            ks, sw = round(100 * ks, 1), round(100 * sw, 1)  # percent, as displayed
            if shape == "Normal":
                kind, ks_err, sw_err = "Type I (false alarm)", ks, sw
            else:  # missed = 100% - power, from the displayed values so rows add up
                kind, ks_err, sw_err = "Type II (missed)", 100 - ks, 100 - sw
            print(f"| {shape} | {n} | {ks:.1f}% | {sw:.1f}% | {kind} | "
                  f"{ks_err:.1f}% | {sw_err:.1f}% |")


if __name__ == "__main__":
    main()
