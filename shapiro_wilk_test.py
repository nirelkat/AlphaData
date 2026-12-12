"""Shapiro-Wilk normality test on the healthy units.

The program's primary normality check. It is run on the HEALTHY units only:
the units inside the acceptance band WM +/- 3*APD. Screening first matters
because on all units a single defective unit is enough for Shapiro-Wilk to
reject normality, while the question the limits depend on is whether the
healthy population is normal (SYSTEM_BOOK.md sections 3.3 and 4.7-4.8).

    W = (sum a_i x_(i))^2 / sum (x_i - mean)^2

compares an estimate of the spread built from the sorted values (weights a_i
from the expected normal order statistics) with the ordinary sum of squares.
W is close to 1 for normal data and unchanged by shifting or rescaling, so no
centre or spread has to be estimated. h0 = 1 means normality is rejected.
"""

import numpy as np
from scipy import stats

# Significance level of the test.
SW_ALPHA = 0.05
# Shapiro-Wilk needs at least 3 values.
SW_MIN_N = 3


def healthy_units(x, outliers):
    """Values of ``x`` that are numeric and not flagged as outliers."""
    x = np.asarray(x, dtype=float).ravel()
    return x[~np.isnan(x) & ~np.asarray(outliers, dtype=bool)]


def shapiro_wilk_test(x):
    """Return (W, p-value, h0, n) for the values ``x`` (NaN values are ignored).

    Call it with the healthy units (see ``healthy_units``). n is the number of
    values tested. h0 is 1.0 when normality is rejected at SW_ALPHA, 0.0 when
    not. W, p-value and h0 are NaN when there are fewer than SW_MIN_N values or
    all values are identical.
    """
    x = np.asarray(x, dtype=float).ravel()
    x = x[~np.isnan(x)]
    n = int(x.size)
    if n < SW_MIN_N or np.ptp(x) == 0:
        return np.nan, np.nan, np.nan, n

    result = stats.shapiro(x)
    statistic, p_value = float(result.statistic), float(result.pvalue)
    return statistic, p_value, float(p_value < SW_ALPHA), n
