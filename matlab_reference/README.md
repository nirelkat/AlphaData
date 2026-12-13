# MATLAB reference

The original MATLAB code that AlphaData was ported from, kept unchanged for
reference. Nothing here is run by the Python program. How the Python version
relates to it (formula parity, fixes, renamed outputs, additions) is explained
in [SYSTEM_BOOK.md, Chapter 5](../SYSTEM_BOOK.md#5-matlab-baseline--migration-notes).

## Files

| File | Purpose | Python counterpart |
|---|---|---|
| `main_script.m` | Loads the data and runs `statisticalData` on `clock` (original file name not recorded) | `main.py` |
| `statisticalData.m` | Statistics, outliers, K-S test, three figures | `statistical_data.py`, `ks_test.py`, `dashboards.py` |
| `WeightedMean.m` | Weighted mean (WM) | `weighted_mean.py` |
| `AbsolutePairwiseDifference.m` | APD (Sₙ) | `absolute_pairwise_difference.py` |
| `loadExcel.m` | Reads the Excel file into the struct `test` | **Not available**; replaced by `load_excel.py` |

## Known issues in the original code

Fixed in the Python version (details in
[Chapter 5.3](../SYSTEM_BOOK.md#53-fixes-made-during-the-port)):

- `main_script.m` overwrites the `clock` data with random numbers
  (`test.p1 = 70 + randn(...)`) and never shows `h0` or `p_normal`.
- `statisticalData.m` labels the first figure's legend wrongly (four lines,
  three labels), and divides by zero when APD is 0.

## Running the files in MATLAB

`main_script.m` calls the missing `loadExcel`, so it doesn't run as is. Either add
the original `loadExcel.m` here, or replace the `loadExcel` line with your own
loading code, e.g. for a sheet laid out like `reference_data.xlsx` (this example
is **not** part of the original code):

```matlab
T = readtable('reference_data.xlsx', 'Range', 'B3');
test.p1 = T.clock;
test.p2 = T.p70;
```

**Checking parity with the Python version:**

1. Remove the line `test.p1 = 70 + randn(...)` from `main_script.m`.
2. Run `main_script.m` and `python main.py <file>.xlsx` on the same Excel file.
3. Compare `average`, `Median`, `WM`, `sigma`, `APD`, `h0` and `p_normal` with the
   Python console output (`p_normal` is the K-S p-value there).
