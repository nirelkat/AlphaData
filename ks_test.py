"""Kolmogorov-Smirnov normality test, standardised with WM and APD.

Port of the normality test in statisticalData.m:

    MATLAB: [h0, p_normal] = kstest((x - WM)/APD);

Every value is standardised with the robust centre (WM) and spread (APD, or
sigma when APD = 0) and the result is compared with the standard normal
distribution. The statistic D is the largest vertical gap between the data's
empirical CDF and the normal CDF; h0 = 1 means normality is rejected.

Kept as the baseline from the original MATLAB code. Because WM and APD come
from the same data, the transformed values already suit the normal curve, so the
test is lenient and misses most real departures from normality - see
SYSTEM_BOOK.md sections 3.2.9 and 4.5.
"""

import numpy as np
from scipy import stats

# MATLAB kstest default significance level.
KS_ALPHA = 0.05


def ks_test(x, centre, scale):
    """Return (D, p-value, h0) for the values ``x`` (NaN values are ignored).

    ``centre`` and ``scale`` standardise the data: z = (x - centre) / scale
    (WM and APD in this program). h0 is 1.0 when normality is rejected at
    KS_ALPHA, 0.0 when not. All three are NaN when the scale is 0 or undefined,
    because the test cannot be run without a spread.
    """
    x = np.asarray(x, dtype=float).ravel()
    x = x[~np.isnan(x)]
    if x.size == 0 or not (np.isfinite(scale) and scale > 0):
        return np.nan, np.nan, np.nan

    # MATLAB: kstest((x - WM)/APD) - tests against N(0, 1).
    result = stats.kstest((x - centre) / scale, "norm")
    statistic, p_value = float(result.statistic), float(result.pvalue)
    return statistic, p_value, float(p_value < KS_ALPHA)
