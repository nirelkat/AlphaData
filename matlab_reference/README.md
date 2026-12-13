# MATLAB reference

AlphaData was ported from a MATLAB project. This folder documents that original
code, the baseline the Python version was built from. Nothing here is run by the
Python program.

How the Python version relates to this code (formula parity, fixes, renamed
outputs, additions) is explained in
[SYSTEM_BOOK.md, Chapter 5](../SYSTEM_BOOK.md#5-matlab-baseline--migration-notes).

## Contents

| MATLAB file | Purpose | Python counterpart |
|---|---|---|
| Main script (file name not recorded) | Loads the data, runs `statisticalData` on `clock` | `main.py` |
| `statisticalData.m` | Statistics, outliers, K-S test, three figures | `statistical_data.py`, `ks_test.py`, `dashboards.py` |
| `WeightedMean.m` | Weighted mean (WM) | `weighted_mean.py` |
| `AbsolutePairwiseDifference.m` | APD (Sₙ) | `absolute_pairwise_difference.py` |
| `loadExcel.m` | Reads the Excel file into the struct `test` | **Not available**; reconstructed as `load_excel.py` |

## Original code

The listings below are the original scripts as provided at the start of the
project, unchanged, including the issues that were fixed in the Python port
(see the notes after each listing).

### Main script

```matlab
clear
close all
clc
loadExcel
test.p1 = 70 + randn(size(test.p1)); % to be removed
% test.p1(4) = 77;
clock = test.p1;
p70 = test.p2;
[average, Median, WM, sigma, APD] = statisticalData(clock, 'clock')
% [average, Median, WM, sigma, APD] = statisticalData(p70, 'p70')
```

Notes:
- `test.p1 = 70 + randn(...)` overwrote the measured `clock` values with random
  test data. The Python version doesn't do this.
- Only the first five outputs are requested, so `h0` and `p_normal` were never
  shown.
- The columns are taken by position (`p1`, `p2`); Python reads them by header
  name.

### `statisticalData.m`

```matlab
function [average, Median, WM, sigma, APD, h0, p_normal] = statisticalData(x, parameterName)
average = mean(x,"omitnan");
Median = median(x,"omitnan");
WM = WeightedMean(x);
sigma = std(x,"omitnan");
APD = AbsolutePairwiseDifference(x);
I = (x > WM+3*APD) | (x < WM-3*APD);
range = 1:length(x);
figure; hold on
plot(x, '.b', 'MarkerSize', 15)
plot(range(I), x(I), '.r', 'MarkerSize', 15)
plot(1:length(x), average*ones(size(x)), '--')
plot(1:length(x), WM*ones(size(x)), '--')
legend('data', 'mean', 'WM')
title([parameterName, ' average = ', num2str(round(average,2)), ', ', parameterName, ' WM = ', num2str(round(WM,2))])
figure
histogram(x, 'BinWidth',0.5)
title(parameterName)
[h0, p_normal] = kstest((x - WM)/APD);
figure
cdfplot(x)
hold on
x_values = linspace(min(x),max(x));
plot(x_values,normcdf((x_values-WM)/APD,0,1),'r-')
legend('Empirical CDF','Standard Normal CDF','Location','best')
title(parameterName)
end
```

Notes:
- Four lines are plotted in the first figure but the legend has three labels,
  so the labels are shifted.
- If APD is 0 (more than half the values identical), the outlier band has zero
  width and `kstest` divides by zero. Python uses σ instead in that case.
- The CDF curve is the normal CDF with mean WM and spread APD, not the standard
  normal its legend names.

### `WeightedMean.m`

```matlab
function WM = WeightedMean(x)
I = ~isnan(x);
x = x(I);
x = sort(x);
pairWiseMean = (x(1:end-1)+x(2:end))/2;
weights = 1./(x(2:end) - x(1:end-1));
weights(weights == Inf) = 200;
WM = sum(pairWiseMean.*weights)/sum(weights);
end
```

Notes:
- `weights(weights == Inf) = 200` gives identical neighbouring values a weight of
  200. Because measurements are rounded to 2 decimal places, every other weight
  is at most 1 / 0.01 = 100. Python keeps this rule exactly.

### `AbsolutePairwiseDifference.m`

```matlab
function APD = AbsolutePairwiseDifference(x)
    I = ~isnan(x);
    x = x(I);

    x = x(:);
    x = sort(x);
    for iElement = 1:length(x)
       y = [x(1:iElement-1);x(iElement+1:end)];
       y = abs(y-x(iElement));
       M(iElement) = median(y);
    end
    APD = 1.1926*median(M);
end
```

Notes:
- This is the Rousseeuw–Croux Sₙ estimator, with the inner median over all other
  values (j ≠ i). Python computes the same value; `M` is preallocated there.

### `loadExcel.m`

Not available. From the main script, it created a struct `test` with one field
per parameter (`test.p1`, `test.p2`, …). `load_excel.py` replaces it.

## Adding the original `.m` files

If the original MATLAB files are available, they can be kept in this folder for
reference:

1. Copy them here with their original names, e.g. `statisticalData.m`,
   `WeightedMean.m`, `AbsolutePairwiseDifference.m`, `loadExcel.m` and the main
   script.
2. Commit them like any other file. The Python program never reads or runs
   them.
3. If `loadExcel.m` turns up, compare it with `load_excel.py`. In particular,
   check which Excel column it assigned to each of `test.p1` … `test.p5`.

**Checking parity with MATLAB.** To confirm that both versions give the same
numbers:

1. Remove or comment out the line `test.p1 = 70 + randn(...)` in the main script,
   so MATLAB analyses the real data.
2. Run the MATLAB main script and `python main.py <file>.xlsx` on the same Excel
   file.
3. Compare `average`, `Median`, `WM`, `sigma`, `APD`, `h0` and `p_normal` from
   MATLAB with the Python console output for the same parameter (`p_normal` is
   the K-S p-value there).
