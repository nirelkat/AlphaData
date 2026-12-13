# AlphaData

Statistical analysis of electronic product metrics for quality assurance. AlphaData
reads a batch of measured units from Excel, models the healthy population of each
metric with robust statistics, flags the units outside it by serial number, and
checks whether the healthy units are normally distributed.

This page is the short overview. The full reference manual, with every formula,
the normality-test theory and the simulation results, is the
**[System Book](SYSTEM_BOOK.md)**.

- [Purpose](#purpose)
- [Core pipeline](#core-pipeline)
- [Quick start](#quick-start)
- [Running on real data](#running-on-real-data)
- [Outputs at a glance](#outputs-at-a-glance)
- [Project architecture](#project-architecture)

## Purpose

Exploratory data analysis of electronic product metrics to understand their
statistical distribution, evaluate whether they follow a normal distribution,
and set clear acceptance thresholds for quality assurance. In practice: find the
serial numbers of anomalous units so they are not delivered, and prioritise the
healthy ones.

The thresholds are **statistical**: they describe what is normal for the measured
batch, not what the product specification allows.

→ System Book: [1.1 Purpose](SYSTEM_BOOK.md#11-purpose)

## Core pipeline

For each of the five parameters (`clock`, `p70`, `p140`, `noise`, `sfdr`):

1. **Detect the type.** Whole numbers with at most 15 distinct values (`noise`)
   are treated as discrete; everything else as continuous.
2. **Model the healthy population with robust estimators**, which a few defective
   units barely move:
   - **WM** (weighted mean): centre, weighted toward where the data is densest;
   - **APD** (Rousseeuw–Croux Sₙ): spread, an outlier-resistant replacement for σ.
3. **Set acceptance limits and flag outliers:** **WM ± 3·APD** for continuous
   parameters, mode ± max(3σ, 1) for discrete ones. Every unit outside is listed
   by serial number.
4. **Test normality**, since the ±3·APD band only holds 99.7% of units when the
   healthy population is normal:

| Test | Units tested | Role |
|---|---|---|
| **Shapiro–Wilk** | The healthy units inside WM ± 3·APD | **Primary** check: defective units can't distort it, and it detects skewed or flat healthy populations |
| **Kolmogorov–Smirnov** | All units, standardised with WM and APD | **Baseline** from the original MATLAB implementation; rarely raises false alarms but misses most real departures |

Discrete parameters get neither test.

→ System Book: [2.3 Weighted Mean](SYSTEM_BOOK.md#23-weighted-mean-wm) ·
[2.4 APD](SYSTEM_BOOK.md#24-apd--absolute-pairwise-difference-rousseeuwcroux-sₙ) ·
[2.5 Outliers and thresholds](SYSTEM_BOOK.md#25-outliers-and-acceptance-thresholds) ·
[2.7 Discrete parameters](SYSTEM_BOOK.md#27-discrete-parameters-noise) ·
[3.2 Kolmogorov–Smirnov](SYSTEM_BOOK.md#32-kolmogorov-smirnov-test) ·
[3.3 Shapiro–Wilk](SYSTEM_BOOK.md#33-shapiro-wilk-test) ·
[4 Why these two tests](SYSTEM_BOOK.md#4-methodological-evolution-why-we-added-shapiro-wilk) ·
[5 MATLAB baseline](SYSTEM_BOOK.md#5-matlab-baseline--migration-notes)

## Quick start

```bash
pip install -r requirements.txt
```

```bash
python create_dummy_excel.py
```

```bash
python main.py sample_measurements.xlsx
```

The second command creates a simulated 60-unit test file (it exists only after
you run it). The third analyses it: statistics in the console, a report next to
the file, and the dashboard window. A different `--seed` generates a new, similar
test file, e.g. `python create_dummy_excel.py batch_A.xlsx --seed 1`.

→ System Book: [1.3 Quick start](SYSTEM_BOOK.md#13-quick-start) ·
[1.12 Sample data generator](SYSTEM_BOOK.md#112-sample-data-generator)

## Running on real data

The program analyses **exactly the file you name**; nothing is picked or
generated automatically, and your file is never modified.

```bash
python main.py my_batch.xlsx
```

**Input requirements:** an Excel sheet with a header row containing `serial` (or
`SN`), `clock`, `p70`, `p140`, `noise` and `sfdr`, then one row per unit in
production or test order. The table can start anywhere on the sheet, the columns
can be in any order, extra columns are ignored, and blank or text cells (e.g.
`N/A`) count as missing.

| Flag | Effect |
|---|---|
| `--sheet NAME` | Read another worksheet (default: the first) |
| `--export DIR` | Save every dashboard page to `DIR` (`--format pdf\|png\|both`, default `pdf`, plus one combined PDF) |
| `--report FILE` | Write the thresholds report to `FILE` instead of next to the input (`--no-report` to skip it) |
| `--no-show` | Don't open the window (for batch runs with `--export`) |

→ System Book: [1.4 Running on your own data](SYSTEM_BOOK.md#14-running-on-your-own-data) ·
[1.5 Command-line usage](SYSTEM_BOOK.md#15-command-line-usage) ·
[1.6 Input format](SYSTEM_BOOK.md#16-input-format)

## Outputs at a glance

| Output | What you get |
|---|---|
| **Console** | Statistics, both normality tests and the flagged serials per parameter, plus summary tables |
| **`<name>_thresholds.xlsx`** (next to the input, overwritten on every run) | **Thresholds:** centre, spread, lower/upper limits, outlier count and both normality results per parameter, with warnings in a Note column. **Outliers:** every flagged unit with serial number, value, the limit it crossed, robust z and all parameters it failed. **Info:** the rules and how to read them |
| **Dashboard window** | One window, six pages (`clock`, `p70`, `p140`, `sfdr`, `noise`, Summary) with page buttons and arrow keys. Each parameter page has a 2 × 2 grid of plots and a statistics panel; the summary has both tables, a correlation heatmap and an overview box plot. **Save PNG / Save PDF** saves the visible page |

→ System Book: [1.10 Thresholds & outliers report](SYSTEM_BOOK.md#110-thresholds--outliers-report) ·
[1.9 Dashboards and navigation](SYSTEM_BOOK.md#19-dashboards-and-navigation) ·
[1.11 Dashboard export](SYSTEM_BOOK.md#111-dashboard-export)

## Project architecture

```
 Excel workbook
      │   load_excel.py ........... find the table (any position), clean cells,
      ▼                             keep serials as text
 table: serial + clock, p70, p140, noise, sfdr
      │   statistical_data.py ..... analyse(): detect the type of each column
      ├── continuous ── WM (weighted_mean.py), APD (absolute_pairwise_difference.py),
      │                 limits WM ± 3·APD, skewness, kurtosis,
      │                 Kolmogorov–Smirnov test on all units (ks_test.py),
      │                 Shapiro–Wilk test on the healthy units inside the
      │                 limits (shapiro_wilk_test.py)
      └── discrete ──── mode, shares, frequency table, limits mode ± max(3σ, 1)
      ▼
 results ──► main.py ............... console summary
         ──► thresholds_report.py .. <name>_thresholds.xlsx
         ──► dashboards.py ......... one window with six pages, or --export PNG / PDF
```

| File | Purpose |
|---|---|
| `main.py` | Command line: loads the file, runs the analysis, prints results, writes the report, opens/exports dashboards |
| `load_excel.py` | Finds and reads the measurement table |
| `statistical_data.py` | Continuous and discrete statistics and automatic type detection; calls the modules below |
| `weighted_mean.py` | Weighted Mean (WM) |
| `absolute_pairwise_difference.py` | APD (Sₙ) |
| `ks_test.py` | Kolmogorov–Smirnov normality test, standardised with WM and APD (MATLAB baseline) |
| `shapiro_wilk_test.py` | Shapiro–Wilk normality test, and selection of the healthy units it runs on |
| `dashboards.py` | Page drawing, the single-window viewer with navigation, Save and export |
| `thresholds_report.py` | Thresholds & outliers Excel report |
| `simulate_normality_tests.py` | Error-rate experiment behind the choice of normality tests |
| `create_dummy_excel.py` | Test data generator |
| `reference_data.xlsx` | Real reference measurements |
| `matlab_reference/` | The original MATLAB code this project was ported from |
| `SYSTEM_BOOK.md` | Full reference manual |

→ System Book: [1.8 Architecture](SYSTEM_BOOK.md#18-architecture) ·
[5 MATLAB baseline & migration notes](SYSTEM_BOOK.md#5-matlab-baseline--migration-notes)
