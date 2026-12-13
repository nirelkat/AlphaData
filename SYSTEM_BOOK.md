# AlphaData – System Book

The full reference manual for AlphaData: statistical analysis of electronic
product metrics (distributions, normality and acceptance thresholds). It
documents how to use the tool, how every number it reports is calculated, and
why the analysis is built the way it is.

For a short overview and the commands to get started, see the
[README](README.md).

## Table of Contents

- [1. Project overview & architecture](#1-project-overview--architecture)
  - [1.1 Purpose](#11-purpose)
  - [1.2 What it does](#12-what-it-does)
  - [1.3 Quick start](#13-quick-start)
  - [1.4 Running on your own data](#14-running-on-your-own-data)
  - [1.5 Command-line usage](#15-command-line-usage)
  - [1.6 Input format](#16-input-format)
  - [1.7 Parameters](#17-parameters)
  - [1.8 Architecture](#18-architecture)
  - [1.9 Dashboards and navigation](#19-dashboards-and-navigation)
  - [1.10 Thresholds & outliers report](#110-thresholds--outliers-report)
  - [1.11 Dashboard export](#111-dashboard-export)
  - [1.12 Sample data generator](#112-sample-data-generator)
- [2. Statistical methodology & robust estimators](#2-statistical-methodology--robust-estimators)
  - [2.1 Notation and why robust estimators](#21-notation-and-why-robust-estimators)
  - [2.2 Mean, median, standard deviation](#22-mean-median-standard-deviation)
  - [2.3 Weighted Mean (WM)](#23-weighted-mean-wm)
  - [2.4 APD – Absolute Pairwise Difference (Rousseeuw–Croux Sₙ)](#24-apd--absolute-pairwise-difference-rousseeuwcroux-sₙ)
  - [2.5 Outliers and acceptance thresholds](#25-outliers-and-acceptance-thresholds)
  - [2.6 Skewness and excess kurtosis](#26-skewness-and-excess-kurtosis)
  - [2.7 Discrete parameters (noise)](#27-discrete-parameters-noise)
  - [2.8 Histogram bins and density curves](#28-histogram-bins-and-density-curves)
  - [2.9 Q-Q plot](#29-q-q-plot)
  - [2.10 Correlation heatmap (Spearman ρ)](#210-correlation-heatmap-spearman-ρ)
  - [2.11 Robust z-scores (overview box plot)](#211-robust-z-scores-overview-box-plot)
- [3. Normality testing – mathematical foundations](#3-normality-testing--mathematical-foundations)
  - [3.1 Why normality matters for the thresholds](#31-why-normality-matters-for-the-thresholds)
  - [3.2 Kolmogorov-Smirnov test](#32-kolmogorov-smirnov-test)
    - [3.2.1 The question it answers](#321-the-question-it-answers)
    - [3.2.2 Why it compares cumulative distributions, not histograms](#322-why-it-compares-cumulative-distributions-not-histograms)
    - [3.2.3 The test statistic D: the largest gap](#323-the-test-statistic-d-the-largest-gap)
    - [3.2.4 Worked example: clock in reference_data.xlsx](#324-worked-example-clock-in-reference_dataxlsx)
    - [3.2.5 Why one yardstick works for every distribution](#325-why-one-yardstick-works-for-every-distribution)
    - [3.2.6 From D to a p-value](#326-from-d-to-a-p-value)
    - [3.2.7 The decision: h0](#327-the-decision-h0)
    - [3.2.8 What the KS test is sensitive to, and what it misses](#328-what-the-ks-test-is-sensitive-to-and-what-it-misses)
    - [3.2.9 How this program's setup affects the test](#329-how-this-programs-setup-affects-the-test)
    - [3.2.10 How reliable is it here? (simulation)](#3210-how-reliable-is-it-here-simulation)
    - [3.2.11 Reading the result together with the plots](#3211-reading-the-result-together-with-the-plots)
    - [3.2.12 Other assumptions to keep in mind](#3212-other-assumptions-to-keep-in-mind)
  - [3.3 Shapiro-Wilk test](#33-shapiro-wilk-test)
    - [3.3.1 The question it answers](#331-the-question-it-answers)
    - [3.3.2 The intuition: two ways to measure the spread](#332-the-intuition-two-ways-to-measure-the-spread)
    - [3.3.3 The W statistic](#333-the-w-statistic)
    - [3.3.4 A geometric view: W measures how straight the Q-Q plot is](#334-a-geometric-view-w-measures-how-straight-the-q-q-plot-is)
    - [3.3.5 Worked example: clock in reference_data.xlsx](#335-worked-example-clock-in-reference_dataxlsx)
    - [3.3.6 From W to a p-value](#336-from-w-to-a-p-value)
    - [3.3.7 The decision: h0 for Shapiro–Wilk](#337-the-decision-h0-for-shapirowilk)
    - [3.3.8 Reading Shapiro–Wilk with the Q-Q plot](#338-reading-shapirowilk-with-the-q-q-plot)
    - [3.3.9 Strengths and caveats](#339-strengths-and-caveats)
- [4. Methodological evolution: why we added Shapiro-Wilk](#4-methodological-evolution-why-we-added-shapiro-wilk)
  - [4.1 The starting point: K-S only](#41-the-starting-point-k-s-only)
  - [4.2 How to judge a normality test: Type I and Type II errors](#42-how-to-judge-a-normality-test-type-i-and-type-ii-errors)
  - [4.3 The experiment](#43-the-experiment)
  - [4.4 Results](#44-results)
  - [4.5 Why K-S misses so much here](#45-why-k-s-misses-so-much-here)
  - [4.6 Why Shapiro–Wilk closes the gap](#46-why-shapirowilk-closes-the-gap)
  - [4.7 The second finding: defective units fool Shapiro-Wilk on all units](#47-the-second-finding-defective-units-fool-shapiro-wilk-on-all-units)
  - [4.8 Refinement: screen first, then test](#48-refinement-screen-first-then-test)
  - [4.9 The decision: K-S + Shapiro-Wilk on the healthy units](#49-the-decision-k-s--shapiro-wilk-on-the-healthy-units)
  - [4.10 Remaining limitations](#410-remaining-limitations)
- [5. MATLAB baseline & migration notes](#5-matlab-baseline--migration-notes)
  - [5.1 The original MATLAB code](#51-the-original-matlab-code)
  - [5.2 Formula parity](#52-formula-parity)
  - [5.3 Fixes made during the port](#53-fixes-made-during-the-port)
  - [5.4 Naming and output changes](#54-naming-and-output-changes)
  - [5.5 Additions beyond the MATLAB baseline](#55-additions-beyond-the-matlab-baseline)

---

## 1. Project overview & architecture

### 1.1 Purpose

This project aims to conduct an **exploratory data analysis on electronic product
metrics** to understand their statistical distribution, evaluate whether they
follow a normal distribution, and set clear acceptance thresholds for quality
assurance.

How the tool serves each of these three goals:

| Goal | How it is addressed |
|---|---|
| **Understand each metric's distribution** | One dashboard page per metric: data in production order, histogram with a smoothed density curve, cumulative distribution and summary statistics. Robust statistics (WM, APD) describe the bulk of the data without being pulled by a few bad units |
| **Evaluate normality** | Two tests per continuous metric: **Shapiro–Wilk on the healthy units** (primary; the units outside the limits are screened out first, so defective units can't distort it) and **Kolmogorov–Smirnov** (the baseline test, kept for comparability with earlier analyses). Read together with the Q-Q plot, skewness and kurtosis. See [Chapter 3](#3-normality-testing--mathematical-foundations) and [Chapter 4](#4-methodological-evolution-why-we-added-shapiro-wilk) |
| **Set acceptance thresholds** | Data-driven limits per metric: **WM ± 3·APD** for continuous metrics and **mode ± max(3σ, 1)** for integer metrics such as `noise`. The limits and every unit outside them (by serial number) are saved to an Excel [thresholds & outliers report](#110-thresholds--outliers-report) |

The acceptance thresholds here are **statistical**. They describe what is normal
for the population that was measured, not what the product specification allows.
They are only as trustworthy as the normality assessment behind them (see
[3.1 Why normality matters for the thresholds](#31-why-normality-matters-for-the-thresholds)).

### 1.2 What it does

Reads an Excel sheet of product measurements (serial number + 5 parameters) and,
for every parameter:

1. detects whether it is **continuous** or **discrete** (integer-valued);
2. computes classic and robust statistics, acceptance limits and outliers;
3. for continuous parameters, runs two normality tests: **Kolmogorov–Smirnov**
   on all units and **Shapiro–Wilk** on the healthy units (inside the limits).

The results are shown in one dashboard window (a page per parameter plus an
executive summary), printed to the console, and saved to an Excel thresholds &
outliers report. Dashboard pages can be saved as PNG or PDF.

### 1.3 Quick start

```bash
pip install -r requirements.txt
```

```bash
python create_dummy_excel.py
```

```bash
python main.py sample_measurements.xlsx
```

The first command installs the dependencies. The second creates a 60-row test
file. The third prints the statistics to the console, writes
`sample_measurements_thresholds.xlsx` next to the input file and opens the
dashboard window.

These commands use **generated test data**. To analyse your own measurements, see
[1.4 Running on your own data](#14-running-on-your-own-data).

### 1.4 Running on your own data

The program analyses **exactly the file you name** after `main.py`. There is no
file name inside the code, and nothing is generated or picked automatically.

**1. Prepare the file.** An Excel workbook with a header row containing `serial`
(or `SN`), `clock`, `p70`, `p140`, `noise` and `sfdr`, then one row per unit in
production or test order. The table may start anywhere on the sheet, the columns
may be in any order, extra columns are ignored, and blank or text cells count as
missing. Details: [1.6 Input format](#16-input-format).

**2. Run it on that file:**

```bash
python main.py my_batch.xlsx
```

If the file is in another folder, give the full path, in quotes if it contains
spaces:

```bash
python main.py "C:\QA\Lot 42\my_batch.xlsx"
```

If the data is not on the first worksheet, add `--sheet "Sheet name"`.

**3. What gets written:**

| File | When | Notes |
|---|---|---|
| Your input file | Never changed | Only read |
| `my_batch_thresholds.xlsx`, next to the input | Every run | Named after the input, so each dataset gets its own report. **Overwritten** on the next run of the same file; use `--report FILE` to keep versions ([1.10](#110-thresholds--outliers-report)) |
| Dashboard pages (PNG / PDF) | Only with `--export DIR`, or when you click **Save PNG** / **Save PDF** | Window saves go to `my_batch_dashboards/` next to the input ([Saving pages](#saving-pages)) |

**4. What to look at first:**
- **Outliers sheet** of the report: the serial numbers of the units outside the
  limits, units that failed several parameters first.
- **Thresholds sheet:** `Normal? (S-W)` says whether the limits can be trusted,
  and the Note column warns about small samples and other issues
  ([4.9](#49-the-decision-k-s--shapiro-wilk-on-the-healthy-units)).

The test-data generator is not involved when you analyse real data.

### 1.5 Command-line usage

| Option | Meaning |
|---|---|
| `excel_file` | The measurement workbook (required) |
| `--sheet NAME` | Worksheet name or index (default: the first sheet) |
| `--export DIR` | Save every dashboard page to `DIR` |
| `--format pdf\|png\|both` | Format for `--export` (default `pdf`). PDF export also writes `<name>_report.pdf` with all pages in one file |
| `--no-show` | Don't open the window (for batch export) |
| `--report FILE` | Where to write the thresholds & outliers report (default: `<excel name>_thresholds.xlsx` next to the input file) |
| `--no-report` | Don't write the report |

Example: export a full PDF report without opening the window.

```bash
python main.py reference_data.xlsx --export reports --no-show
```

Reproduce the error-rate experiment of
[Chapter 4](#4-methodological-evolution-why-we-added-shapiro-wilk) (takes about
a minute):

```bash
python simulate_normality_tests.py
```

### 1.6 Input format

The layout follows `reference_data.xlsx`: a header row with `serial`, `clock`,
`p70`, `p140`, `noise`, `sfdr`, then one row per product.

- **Table position:** the table may start anywhere on the sheet (the reference
  starts at cell B3). The loader finds it by the `serial` (or `SN`) header cell.
- **Columns:** matched by header name (case-insensitive), so their order doesn't
  matter.
- **Bad cells:** blank or text cells (e.g. `N/A`) in parameter columns are treated
  as missing and ignored.
- **Serial numbers:** kept as text, so leading zeros (`020`) survive.

### 1.7 Parameters

| Column   | Typical values                    | Type | Notes |
|----------|-----------------------------------|------|-------|
| `serial` | `256`, `201`, `020`, …            | –    | Header may also be `SN` |
| `clock`  | 11 … 15 (mean ≈ 13)               | continuous | 2 decimal places |
| `p70`    | −20.0 … −19.1 (mean −19.63)       | continuous | 2 decimal places |
| `p140`   | −20.2 … −19.2 (mean −19.66)       | continuous | 2 decimal places |
| `noise`  | −105 … −104                       | discrete   | Whole numbers, very low spread |
| `sfdr`   | 54.2 … 58.2 (mean 56.2)           | continuous | 2 decimal places |

`reference_data.xlsx` is a small sample of real measurements, kept in the
repository as a baseline reference.

The type is **detected automatically**, not hard-coded (see
[2.7 Discrete parameters](#27-discrete-parameters-noise)).

### 1.8 Architecture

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
| `ks_test.py` | Kolmogorov–Smirnov normality test, standardised with WM and APD (baseline, [3.2](#32-kolmogorov-smirnov-test)) |
| `shapiro_wilk_test.py` | Shapiro–Wilk normality test, and selection of the healthy units it runs on ([3.3](#33-shapiro-wilk-test)) |
| `dashboards.py` | Page drawing, the single-window viewer with navigation, Save and export |
| `thresholds_report.py` | Thresholds & outliers Excel report |
| `simulate_normality_tests.py` | Error-rate experiment behind [Chapter 4](#4-methodological-evolution-why-we-added-shapiro-wilk) |
| `create_dummy_excel.py` | Test data generator |
| `reference_data.xlsx` | Real reference measurements |
| `matlab_reference/` | The original MATLAB code this project was ported from ([Chapter 5](#5-matlab-baseline--migration-notes)) |

### 1.9 Dashboards and navigation

#### One window, six pages

All results open in **a single window** that shows one page at a time. A
navigation bar along the bottom switches pages:

```
[<]  [clock] [p70] [p140] [sfdr] [noise] [Summary]  [>]     [Save PNG] [Save PDF]
```

| Control | Action |
|---|---|
| Page buttons | Jump straight to that page; the current page is highlighted in blue |
| `<` / `>` | Previous / next page (wraps around at either end) |
| ← / → or Page Up / Page Down | Previous / next page |
| Home / End | First / last page |
| `1` … `6` | Jump to page 1 … 6 |
| **Save PNG** / **Save PDF** | Save the page currently shown (see [Saving pages](#saving-pages)) |

Page order:
1. Continuous parameters, in sheet order: `clock`, `p70`, `p140`, `sfdr`.
2. Discrete parameters: `noise`.
3. Executive summary.

The display order doesn't change the dataset's column order. The window title
and the page footer show the current page (e.g. `page 2/6`).

#### Continuous parameter page

A 2 × 2 grid of plots with a statistics panel on the right:

| Plot | What it shows |
|---|---|
| **Data vs. sample** | Every measurement in row order. Shows the mean and WM lines, the shaded outlier band WM ± 3·APD, and outliers in red labelled with their serial number |
| **Histogram** | Automatic bin width (see [2.8](#28-histogram-bins-and-density-curves)), a smoothed density curve (KDE) and the normal curve N(WM, APD) |
| **Empirical CDF vs. normal** | The data's cumulative distribution against the normal CDF used in the K-S test. The title shows the K-S statistic D and p-value |
| **Normal Q-Q plot** | Ordered data against normal quantiles, with a reference line WM + APD·z. The title shows the Shapiro–Wilk result for the healthy units (red outliers are excluded from it) |

The **statistics panel** lists:
- **sample:** valid and missing counts;
- **location:** mean, median, WM;
- **spread:** σ, APD, min/max;
- **shape:** skewness, excess kurtosis;
- **outliers:** the band, count and serials;
- **normality, Kolmogorov–Smirnov:** D, p-value and `h0` (all units);
- **normality, Shapiro–Wilk, healthy units:** units tested, W, p-value and `h0`.

#### Discrete parameter page

Used for integer-valued data such as `noise`:

| Plot | What it shows |
|---|---|
| **Data vs. sample** | Measurements in row order with whole-number y-ticks and the mode line. Side bars show how many samples sit at each value. Clusters of off-mode readings or a drift (e.g. readings moving from −104 to −105) are visible directly |
| **Value counts** | One bar per value, labelled `value: count (percent)`, e.g. `−104: 45 (75%)`. The mode is orange; outlier values are red |
| **Cumulative distribution** | Percentage of samples at or below each value |
| **Frequency distribution** | Table of value, count, share and cumulative share. The mode row and outlier rows are highlighted |

The **statistics panel** lists:
- the mode and its share;
- the off-mode share;
- the number of distinct values;
- the median, min/max and σ;
- outliers.

Mean, WM and APD aren't shown, and no normality test is run (see
[2.7](#27-discrete-parameters-noise)).

#### Executive summary page

| Element | What it shows |
|---|---|
| **Continuous parameters table** | n, mean, median, WM, σ, APD, skewness, **K-S p and verdict, S-W p (healthy units) and verdict**, outlier count. A rejected normality test is shaded orange; parameters with outliers are shaded red |
| **Discrete parameters table** | n, mode, mode share, off-mode share, distinct values, outlier count |
| **Correlation heatmap** | Spearman rank correlation between all 5 parameters (blue = negative, red = positive) |
| **Overview box plot** | All parameters on one scale as robust z-scores, so their spreads and outliers can be compared. Dotted lines at ±3 mark the outlier threshold of the continuous parameters |

#### Saving pages

- **From the window:** **Save PNG** / **Save PDF** save the page currently shown.
  - Files go to `<excel name>_dashboards/` next to the Excel file, or to the
    `--export` folder if one was given.
  - Names follow the page, e.g. `sample_measurements_05_noise.png`.
  - The navigation bar isn't included in the saved file. A confirmation appears
    in the window's top-right corner.
- **All pages at once, without the window:** use `--export DIR` (see
  [1.5 Command-line usage](#15-command-line-usage)).
- **Manual:** the standard matplotlib toolbar save icon also works, but it saves
  the window as shown, navigation bar included.

### 1.10 Thresholds & outliers report

Every run writes an Excel workbook with the acceptance limits and the units that
fall outside them. By default it is saved next to the input file as
`<excel name>_thresholds.xlsx` (e.g. `sample_measurements_thresholds.xlsx`).
Use `--report FILE` to choose another location or `--no-report` to skip it.

The workbook has three sheets.

#### Sheet `Thresholds`: one row per parameter

Continuous parameters come first, then discrete ones. A parameter with no numeric
data appears as `skipped`, with the reason in the Note column.

| Column | Continuous parameters | Discrete parameters (`noise`) |
|---|---|---|
| Parameter, Type | Name; `continuous` | Name; `discrete` |
| Valid samples, Missing / text | Numeric cells used; blank or text cells ignored | Same |
| Centre (Centre method) | WM | Mode |
| Spread (Spread method) | APD (σ if APD = 0) | σ |
| Mean, Sigma | For comparison with the robust values | Sigma only |
| **Lower limit, Upper limit** | WM − 3·APD, WM + 3·APD | mode − max(3σ, 1), mode + max(3σ, 1) |
| **Acceptable range** | `lower … upper` | The whole values inside the limits, e.g. `-105 … -103 (whole values)` |
| Rule | `WM ± 3·APD` (or `WM ± 3·sigma`) | `mode ± max(3·sigma, 1)` |
| Outliers, Outlier % | Units outside the limits (highlighted when above 0) | Same |
| Mode share | – | Fraction of units at the mode |
| K-S D, K-S p-value, Normal? (K-S) | Kolmogorov–Smirnov result (all units) | `n/a (discrete)` |
| S-W units tested, S-W W, S-W p-value, Normal? (S-W) | Shapiro–Wilk result on the healthy units (inside the limits) | `n/a (discrete)` |
| Note | E.g. `APD = 0, limits use sigma`, `healthy units not normal by Shapiro-Wilk - check the Q-Q plot before relying on the limits`, `only 6 samples - limits unreliable` (under 30 samples) | Same |

#### Sheet `Outliers`: one row per flagged value

| Column | Meaning |
|---|---|
| SN | Serial number of the unit |
| Sample # | Position in the input sheet (row order), as on the dashboards' x-axis |
| Parameter | The parameter that failed |
| Measured value | The unit's value |
| Lower limit, Upper limit | That parameter's limits |
| Exceeded | `above upper limit` or `below lower limit` |
| Limit exceeded | The limit that was crossed |
| Beyond limit by | How far past the limit, in the parameter's units |
| Robust z | (value − centre) / spread: how many spreads from the centre |
| Parameters failed (this unit) | Every parameter this unit failed, e.g. `clock, p140` |
| Failed count | How many parameters this unit failed |

Rows are sorted with units that failed the most parameters first. If nothing is
flagged, the sheet says `No outliers detected`.

#### Sheet `Info`

Source file, date, number of units and outliers, the rules behind the limits, the
two normality tests and what to do when they disagree.

#### How to use the limits

- **They are statistical, not specification limits.** They describe what is
  usual for the units measured: a unit outside them is unusual compared with
  its peers. Whether it is *defective* is a separate engineering decision.
- **Check normality first.** For normal data the continuous band holds about
  99.7% of units. If `Normal? (S-W)` is `no` (the healthy units aren't normal),
  or the Q-Q plot bends, the band's coverage is different. See
  [3.1 Why normality matters for the thresholds](#31-why-normality-matters-for-the-thresholds)
  and the decision table in
  [4.9](#49-the-decision-k-s--shapiro-wilk-on-the-healthy-units).
- **Use enough units.** Limits from fewer than ~30 units are flagged as
  unreliable in the Note column. The 6-unit `reference_data.xlsx` gets this note
  on every parameter.

### 1.11 Dashboard export

`--export DIR` saves every page (`--format png`, `pdf` or `both`) without any
clicking; PDF export also writes one combined `<name>_report.pdf`. Single pages
can be saved from the window with **Save PNG** / **Save PDF** (see
[Saving pages](#saving-pages)).

### 1.12 Sample data generator

`create_dummy_excel.py` writes a **simulated** test file, `sample_measurements.xlsx`:
random values shaped like the real data, for trying out the tool. It uses the
same layout as `reference_data.xlsx` (table at B3, columns `serial`, `clock`,
`p70`, `p140`, `noise`, `sfdr`) and has 60 rows by default.

**When the file exists.** It is created **only when you run the generator**;
`main.py` never runs it, it only reads the file you name. Generated files are not
stored in the repository (`.gitignore`), so a fresh copy of the project has no
sample file until you generate one.

The distributions:
- **`clock`:** normal with mean 13.0 and std 0.9, kept between 11 and 15 (values
  outside are redrawn), rounded to 2 decimal places;
- **`p70`, `p140`, `sfdr`:** normal distributions modelled on the reference data,
  rounded to 2 decimal places;
- **`noise`:** whole numbers, mostly −104, some −105, and occasionally −103.

The edge cases:
- an outlier in `clock` (row 4, value 20.00);
- blank cells in `clock` and `p140`;
- a text entry (`N/A`) in `p70`;
- serials with leading zeros (e.g. `020`).

```bash
python create_dummy_excel.py
```

| Option | Meaning | Default |
|---|---|---|
| `output` (first argument) | File to write | `sample_measurements.xlsx` |
| `--rows N` | Number of units | 60 |
| `--seed S` | Random seed | 42 |

**Same seed, same file; new seed, new dataset.** The random values come from a
generator started with the seed, so the default always produces exactly the same
60 rows. Any other seed gives **new random values from the same distributions**:
a new dataset that is similar, but not identical. Give each one its own file
name so it doesn't overwrite another:

```bash
python create_dummy_excel.py batch_A.xlsx --seed 1
```

```bash
python create_dummy_excel.py batch_B.xlsx --seed 2 --rows 120
```

Then analyse it like any other file, e.g. `python main.py batch_A.xlsx`.

**What changes and what stays.** Between seeds, the measured values and the serial
numbers change. The planted test cases stay in the same rows (row 4 `clock` =
20.00, blanks in rows 11 and 26, `N/A` in row 13), so every generated file still
exercises the same edge cases.

**Changing the distributions.** To generate data with a different shape, edit the
constants at the top of `create_dummy_excel.py`:

| Constant | Controls |
|---|---|
| `CLOCK_MEAN`, `CLOCK_STD`, `CLOCK_RANGE` | `clock`: mean, spread and allowed range |
| `NORMAL_SPECS` | Mean and spread of `p70`, `p140`, `sfdr` |
| `NOISE_VALUES`, `NOISE_PROBABILITIES` | Possible `noise` values and how often each occurs |
| `OUTLIER_ROW`, `OUTLIER_VALUE`, `BLANK_CELLS`, `TEXT_CELLS` | The planted test cases |

Each parameter is drawn independently, so generated files have no real
relationships between parameters: correlations on the summary page are random
noise.

---

## 2. Statistical methodology & robust estimators

### 2.1 Notation and why robust estimators

Notation: x₁, …, xₙ are the valid (numeric) values of one parameter;
x(1) ≤ x(2) ≤ … ≤ x(n) are the same values sorted.

Production data often contains a few bad units. Classic statistics (mean, σ) are
pulled toward them, which hides exactly the units QA wants to find: one extreme
value inflates σ so much that its own ±3σ band swallows it. The tool therefore
builds its limits on **robust** estimators: WM for the centre and APD for the
spread. Both describe the bulk of the data and are barely moved by a few
extreme units.

### 2.2 Mean, median, standard deviation

```math
\bar{x} = \frac{1}{n}\sum_{i=1}^{n} x_i
\qquad\qquad
\sigma = \sqrt{\frac{1}{n-1}\sum_{i=1}^{n} \left(x_i - \bar{x}\right)^2}
```

The median is the middle sorted value (the average of the two middle values when
n is even). The mean and σ react strongly to outliers; the median, WM and APD
don't.

### 2.3 Weighted Mean (WM)

WM is a robust centre that gives the most weight to where the data is
**densest**. It walks through the sorted values and looks at each neighbouring
pair x(i), x(i+1), for i = 1 … n−1:

| Symbol | Formula | Meaning |
|---|---|---|
| mᵢ | (x(i) + x(i+1)) / 2 | Midpoint of the pair |
| gᵢ | x(i+1) − x(i) | Gap between the pair (never negative, the values are sorted) |
| wᵢ | 1 / gᵢ, or **200** when gᵢ = 0 | Weight of the midpoint |
| WM | Σ wᵢ·mᵢ / Σ wᵢ | Weighted average of the midpoints |

The same in mathematical notation:

```math
m_i = \frac{x_{(i)} + x_{(i+1)}}{2}
```

```math
g_i = x_{(i+1)} - x_{(i)}
```

```math
w_i =
\begin{cases}
  \dfrac{1}{g_i} & \text{if } g_i > 0 \\[6pt]
  200            & \text{if } g_i = 0 \;\text{(identical values)}
\end{cases}
```

```math
\mathrm{WM} = \frac{\sum_{i=1}^{n-1} w_i \, m_i}{\sum_{i=1}^{n-1} w_i}
```

- **Close pairs dominate.** Tightly packed values (small gaps) carry large weights;
  an isolated outlier sits next to a large gap and barely counts.
- **Identical values get weight 200.** A gap of 0 would give an infinite weight.
  Only those weights are replaced; no other weight is capped.
- **Why 200 is safe:** all measurements are rounded to **2 decimal places**, so
  every non-zero gap is at least 0.01 and its weight at most 1 / 0.01 = 100.
  Identical values (200) therefore always carry the highest weight. If the data
  ever has finer precision, gaps below 0.005 would get weights above 200 and this
  value should be revisited.
- **Small samples:** WM can be pulled toward a single close pair. In the 6-row
  reference file, 14.9 and 15.01 sit close together, which puts `clock`'s WM
  (14.48) well above its mean (13.84).

### 2.4 APD – Absolute Pairwise Difference (Rousseeuw–Croux Sₙ)

APD is a robust measure of spread: an outlier-resistant replacement for σ. It is
computed in three steps:

| Step | Formula | Meaning |
|---|---|---|
| 1 | dᵢ = median of \|xᵢ − xⱼ\| over all j ≠ i | For each value xᵢ: the typical distance to all the other values |
| 2 | m = median of d₁, …, dₙ | The typical value of those distances |
| 3 | APD = 1.1926 · m | Scaled so that APD equals σ on average for normal data |

The same in mathematical notation:

```math
d_i = \underset{j \neq i}{\mathrm{med}} \; \lvert x_i - x_j \rvert
```

```math
m = \underset{i}{\mathrm{med}} \; d_i
```

```math
\mathrm{APD} = S_n = c \cdot m, \qquad c = 1.1926
```

**Example** with the five values 1, 2, 3, 4 and 100 (100 is an outlier):

| xᵢ | Distances to the other values | dᵢ (median) |
|---|---|---|
| 1 | 1, 2, 3, 99 | 2.5 |
| 2 | 1, 1, 2, 98 | 1.5 |
| 3 | 2, 1, 1, 97 | 1.5 |
| 4 | 3, 2, 1, 96 | 2.5 |
| 100 | 99, 98, 97, 96 | 97.5 |

m = median(2.5, 1.5, 1.5, 2.5, 97.5) = 2.5, so APD = 1.1926 × 2.5 = **2.98**.
The outlier only affects its own row, and the median ignores that row. The
standard deviation of the same five values is 43.6, inflated by the single
outlier.

Properties:
- **Breakdown point of 50%:** almost half the data can be replaced by arbitrary
  values before APD is ruined. A single outlier would ruin σ.
- **Unlike the MAD** (median absolute deviation), Sₙ doesn't assume the data is
  symmetric around a centre.

Reference: Rousseeuw & Croux (1993), *Alternatives to the Median Absolute
Deviation*, JASA 88(424). This code uses the ordinary median for both steps and
excludes j = i. The paper's low/high-median variant gives nearly identical values.

#### 2.4.1 When APD is 0 (console warning)

If more than half of the values are identical, most pairwise distances are 0,
so both medians are 0 and **APD = 0**. An outlier band of WM ± 3·0 would have zero
width: every value different from WM would be flagged. The K-S test would also
divide by zero.

The program then:
- prints a warning: `UserWarning: APD of '<name>' is 0.0 (too many identical
  values); using sigma = … for outliers and the normality test`. Many terminals
  and IDEs show warnings in red;
- uses **σ instead of APD** for the outlier band, the K-S test and the normal
  curves. Shapiro–Wilk needs neither (see [3.3](#33-shapiro-wilk-test)). The page labels change accordingly, e.g. "Outliers (WM ± 3·sigma)";
- still reports APD itself as 0.

This only applies to **continuous** parameters. Integer data such as `noise` is
detected as discrete and never uses APD, so it doesn't produce this warning.

### 2.5 Outliers and acceptance thresholds

- **Continuous:** a value is an outlier when it lies outside WM ± 3·APD. For
  normal data that band covers about 99.7% of values.
- **Discrete:** a value is an outlier when |x − mode| > max(3σ, 1). The minimum of
  1 means a neighbour of the mode (e.g. −105 when the mode is −104) is never
  flagged, because one step is ordinary measurement jitter.

Outliers are listed by serial number on each page and in the console.

### 2.6 Skewness and excess kurtosis

Both use the bias-corrected sample formulas (SciPy `skew` / `kurtosis` with
`bias=False`):

- **Skewness:** 0 for symmetric data. Positive means a longer right tail; negative
  means a longer left tail.
- **Excess kurtosis:** 0 for a normal distribution. Positive means heavier tails
  (more extreme values); negative means lighter tails, e.g. flat or two-peaked
  data.

Both are **sensitive to outliers**. In the sample file, the single `clock` value of
20.00 raises its skewness to about 4. Read them together with the Q-Q plot.

### 2.7 Discrete parameters (`noise`)

A parameter is treated as **discrete** when every value is a whole number **and**
it has at most 15 distinct values (`MAX_DISCRETE_LEVELS` in
`statistical_data.py`). Integer data with a wide spread is better described by
the continuous statistics.

- **Mode:** the most frequent value. On a tie, the value closest to the median
  wins.
- **Mode share / off-mode share:** the fraction of samples at the mode, and its
  complement.

Why discrete parameters get separate treatment:
- **Mean, WM and APD mislead.** With most readings identical, APD is 0 and the
  mean lands between possible values (e.g. −104.22).
- **Normality tests don't apply.** Neither K-S nor Shapiro–Wilk is run: whole
  numbers with many ties can never look like a smooth normal curve, so both tests
  would reject almost automatically.
- **The outlier rule respects the resolution.** |x − mode| > max(3σ, 1) never
  flags the value one step from the mode.

### 2.8 Histogram bins and density curves

- **Bin width** uses NumPy's `auto` rule: the narrower of two widths, so the bins
  adapt to each parameter's spread and sample size. The rule used is shown in the
  plot title.
  - **Freedman–Diaconis:** 2·IQR / n^(1/3); robust to outliers.
  - **Sturges:** range / (log₂ n + 1); suited to small samples.
- **KDE** (kernel density estimate, orange): a smoothed histogram from SciPy's
  `gaussian_kde`, scaled to counts. It shows the true shape, e.g. two peaks or a
  long tail.
- **Normal curve** (green, dashed): a normal distribution with mean WM and
  standard deviation APD, the same one the K-S test uses. Where the KDE and this
  curve differ, the data isn't normal.

### 2.9 Q-Q plot

The sorted values x(i) are plotted against the matching standard-normal quantiles
z. Normal data follows the line WM + APD·z.

| Pattern | Meaning |
|---|---|
| Points on the line | Normal-looking data |
| Both ends curve away from the line in opposite directions | Heavy tails |
| Points bend away on one side | Skew |
| A single point far from the line | Outlier |

The Shapiro–Wilk statistic W is essentially a number for how straight this plot
is (see [3.3.4](#334-a-geometric-view-w-measures-how-straight-the-q-q-plot-is)).

### 2.10 Correlation heatmap (Spearman ρ)

Spearman correlation is the Pearson correlation of the **ranks**. It measures
whether two parameters rise or fall together, without assuming a straight-line
relationship. It also isn't distorted by single outliers, and it works for the
integer `noise` column.

Values run from −1 (perfectly opposite) through 0 (unrelated) to +1 (perfectly
together). Pairs are computed on rows where both values exist; fewer than 3 shared
rows gives "n/a".

### 2.11 Robust z-scores (overview box plot)

Each parameter is put on a common, unitless scale:

- **continuous:** z = (x − WM) / APD;
- **discrete:** z = (x − mode) / σ.

On this scale every parameter is centred at 0 with comparable spread, and outliers
of the continuous parameters lie beyond ±3.

---

## 3. Normality testing – mathematical foundations

### 3.1 Why normality matters for the thresholds

The acceptance band WM ± 3·APD is meaningful because, **for normal data**, it
contains 99.73% of units. That means about 0.16 good units flagged per 60 measured,
essentially none.

If a metric is not normal, that promise breaks:
- **Heavy tails:** more good units fall outside the band (false rejects), or the
  band ends up too wide to catch real defects.
- **Skew:** the band is too tight on one side and too loose on the other.

This is why the normality assessment comes before trusting the thresholds. The
program runs two normality tests on every continuous parameter: the
[Kolmogorov–Smirnov test](#32-kolmogorov-smirnov-test) on all units, kept as the
baseline, and the
[Shapiro–Wilk test](#33-shapiro-wilk-test) on the healthy units, the primary
check. [Chapter 4](#4-methodological-evolution-why-we-added-shapiro-wilk)
explains why both are there. Read either result together with the Q-Q plot,
skewness and kurtosis.


How the two tests relate:

| | Kolmogorov–Smirnov (K-S) | Shapiro–Wilk (S-W) |
|---|---|---|
| Role | Baseline, kept for comparability with earlier analyses | Primary normality check |
| Units tested | All units | The **healthy** units, inside WM ± 3·APD |
| What it compares | The data's cumulative curve with N(WM, APD) | The sorted values with the values a normal sample should have |
| Statistic | D: the largest vertical gap (0 = perfect) | W: a squared-correlation-like number (1 = perfect) |
| Needs a centre and spread first? | Yes, WM and APD from the same data | Not for W itself (it doesn't depend on location or scale); WM and APD only decide which units count as healthy |
| Strength at our sample sizes | Very few false alarms | Detects skewed or flat healthy populations; defective units don't affect it |
| Weakness | Misses most real departures | Hardly sees heavy tails of the healthy units (their far values are screened out with the defects) |
| Outputs | D, p-value, `h0` | W, p-value, `h0` |

### 3.2 Kolmogorov-Smirnov test

This section explains what the K-S test does step by step, how to read its
outputs (the statistic D, the p-value and `h0`), and where it can mislead you.

#### 3.2.1 The question it answers

*"If this metric really followed a normal distribution, would a sample like mine
be unusual?"*

The test never proves that data is normal. It can only find evidence that it
**isn't**. Formally it weighs two hypotheses:

| Hypothesis | Statement |
|---|---|
| H₀ (null) | The values come from a normal distribution with mean WM and standard deviation APD |
| H₁ (alternative) | They come from some other distribution |

#### 3.2.2 Why it compares cumulative distributions, not histograms

A histogram depends on the choice of bins: the same data can look normal with one
bin width and lumpy with another. The **cumulative distribution function (CDF)**
needs no such choice. For any value x it gives the fraction of values ≤ x, a curve
that rises from 0 to 1.

The KS test compares two CDFs:

- **Empirical CDF Fₙ (the data):** a staircase. Sort the n values; the curve jumps
  up by 1/n at each one. After the i-th smallest value it stands at i/n.
- **Reference CDF Φ (the model):** the smooth S-shaped CDF of the normal
  distribution. Each value is first standardised as zᵢ = (xᵢ − WM) / APD, so the
  reference is the standard normal.

If the data is normal, the staircase hugs the S-curve and the gaps between them
are small. You can see both curves in the *Empirical CDF vs. normal* plot on every
continuous page.

#### 3.2.3 The test statistic D: the largest gap

```math
D_n = \sup_{z} \left| F_n(z) - \Phi(z) \right|
```

D is the **largest vertical distance** between the two curves anywhere on the
axis. It is a fraction: D = 0.105 means that at some value the data and the model
disagree by 10.5 percentage points about how much of the population lies below it.

The staircase only changes at the data points, and Φ only rises, so the largest
gap must occur right at a step: just before it or just after it. That makes D
easy to compute exactly. With the values sorted, z(1) ≤ … ≤ z(n):

```math
D^{+} = \max_{i} \left( \frac{i}{n} - \Phi\left(z_{(i)}\right) \right)
\qquad
D^{-} = \max_{i} \left( \Phi\left(z_{(i)}\right) - \frac{i-1}{n} \right)
\qquad
D_n = \max\left(D^{+},\, D^{-}\right)
```

- **D⁺:** the data has more values below a point than the model expects (the
  staircase is **above** the curve).
- **D⁻:** the data has fewer (the staircase is **below** the curve).

#### 3.2.4 Worked example: `clock` in `reference_data.xlsx`

The six `clock` values have WM = 14.476 and APD = 0.727. Each value is
standardised, and the staircase is compared with Φ just before and just after its
step:

| i | Serial | clock | z = (x − WM)/APD | Φ(z) | Staircase before step, (i−1)/n | Staircase after step, i/n | Gap after = i/n − Φ | Gap before = Φ − (i−1)/n |
|---|---|---|---|---|---|---|---|---|
| 1 | 201 | 11.80 | −3.678 | 0.000 | 0.000 | 0.167 | 0.167 | 0.000 |
| 2 | 144 | 12.30 | −2.991 | 0.001 | 0.167 | 0.333 | **0.332** | −0.165 |
| 3 | 931 | 14.40 | −0.104 | 0.458 | 0.333 | 0.500 | 0.042 | 0.125 |
| 4 | 450 | 14.60 | +0.170 | 0.568 | 0.500 | 0.667 | 0.099 | 0.068 |
| 5 | 020 | 14.90 | +0.583 | 0.720 | 0.667 | 0.833 | 0.113 | 0.053 |
| 6 | 256 | 15.01 | +0.734 | 0.769 | 0.833 | 1.000 | 0.231 | −0.065 |

D⁺ = 0.332 (at serial 144) and D⁻ = 0.125, so **D = 0.332**.

In words: 2 of the 6 units (33%) have a clock of 12.30 or less, but the fitted
normal model expects only 0.1% of units that low. The question is whether a
33-point disagreement is surprising for a sample of only six. Section [3.2.6](#326-from-d-to-a-p-value) answers
it.

#### 3.2.5 Why one yardstick works for every distribution

D would be useless if its typical size depended on the distribution being tested.
It doesn't, thanks to the **probability integral transform**: if X really follows
a continuous distribution with CDF F, then F(X) is uniformly distributed between 0
and 1. Under H₀, the values Φ(zᵢ) therefore behave like n uniform random numbers,
whatever distribution was hypothesised.

So the behaviour of D when H₀ is true depends **only on n**. That is why one table
of critical values (or one formula) serves every KS test. The test is
**distribution-free**.

#### 3.2.6 From D to a p-value

**p-value.** The p-value answers: *if the data really were normal, how often would
a sample of this size show a gap at least as large as the one observed?*

```math
p = P\left(D_n \ge D_{\text{observed}} \mid H_0\right)
```

**Exact computation.** SciPy computes this from the **exact** distribution of Dₙ
for the actual n (the `kstwo` distribution), so it is valid for small samples too.

**Large-n approximation.** For large n, √n·Dₙ follows the Kolmogorov
distribution:

```math
P\left(\sqrt{n}\, D_n \le t\right) \;\longrightarrow\; 1 - 2\sum_{k=1}^{\infty} (-1)^{k-1} e^{-2k^2 t^2}
```

This gives the familiar rule of thumb: at α = 0.05 the critical gap is about
1.36 / √n.

**Critical values (exact).** H₀ is rejected at α = 0.05 when D exceeds:

| n | 6 | 10 | 20 | 30 | 60 | 100 | 200 |
|---|---|---|---|---|---|---|---|
| Critical D | 0.519 | 0.409 | 0.294 | 0.242 | 0.172 | 0.134 | 0.095 |

**Worked example, continued.** For the six `clock` values, D = 0.332 is well
below the critical 0.519, and p = 0.428: about 43% of genuinely normal samples of
six would show a gap this large. So `h0 = 0`, normality is not rejected.

Note how much room small samples get. With six values, the curves may disagree by
up to 52 percentage points before the test objects.

#### 3.2.7 The decision: `h0`

| `h0` | Condition | Meaning |
|---|---|---|
| `1` | `p < 0.05` | Normality **rejected**: a gap this large would be rare (under 5%) if the data were normal |
| `0` | `p ≥ 0.05` | Normality **not rejected**: the data is *compatible* with normal. That isn't proof that it is normal |

α = 0.05 is the false-alarm rate you accept, and two kinds of mistake are
possible:

| | Data really normal | Data really not normal |
|---|---|---|
| `h0 = 1` (reject) | **False alarm** (type I error). Happens at most α = 5% of the time | Correct detection |
| `h0 = 0` (don't reject) | Correct | **Missed departure** (type II error). Common with small n, see [3.2.10](#3210-how-reliable-is-it-here-simulation) |

The chance of correctly detecting a non-normal metric is called the test's
**power**. It grows with sample size and with how far the data departs from normal.

#### 3.2.8 What the KS test is sensitive to, and what it misses

**It looks hardest at the middle of the distribution.** The random wobble of the
staircase is largest at the median and small in the tails. Its standard deviation
at a point where the true CDF equals F is √(F(1−F)/n). For n = 60:

| Position | Typical wobble of the staircase |
|---|---|
| Median (F = 0.5) | 0.065 |
| 1% / 99% tail (F = 0.01 / 0.99) | 0.013 |

D treats a 0.03 gap the same wherever it occurs. In the tails, a gap of 0.03 is
already more than twice the normal wobble, a strong sign, yet it is far below the
critical 0.172. **Tail problems such as too many extreme units are what KS detects
worst**, and in quality assurance those are often what matters most.

**A single outlier barely moves D.** One value can shift the staircase by at most
1/n (0.017 for n = 60). The KS test is therefore no outlier detector; that is the
job of the WM ± 3·APD band.

#### 3.2.9 How this program's setup affects the test

- **The reference normal is fitted to the same data.** WM and APD are estimated
  from the values being tested, so the model curve is already pulled toward the
  data. D comes out smaller than it would against an independently known
  distribution, and the p-values are **too large**, making the test conservative.
  The textbook correction for this situation (estimated mean and σ) is the
  **Lilliefors test**. The program keeps the uncorrected baseline so results
  stay comparable with earlier analyses.
- **Robust centre and spread.** Using WM and APD instead of mean and σ keeps
  outliers from distorting the model curve. Outliers then show up as large z
  values (serials 201 and 144 above sit at z ≈ −3.7 and −3.0).
- **APD = 0 fallback.** If APD is 0, σ is used instead (see
  [When APD is 0](#241-when-apd-is-0-console-warning)).
- **Not used for discrete data.** The test assumes continuous data. Integer
  metrics such as `noise` have many tied values, so their staircase moves in a
  few big jumps and the test would reject almost automatically. It is skipped
  for them.

#### 3.2.10 How reliable is it here? (simulation)

This question turned out to be decisive for the project. Measuring the test's
real error rates on samples of known shape showed that, in this program's setup,
K-S almost never raises a false alarm but **misses most real departures from
normality**: with 60 units it missed 83.6% of skewed and 99.4% of heavy-tailed
samples. The experiment, the full error-rate table and the comparison with
Shapiro–Wilk are in
[Chapter 4](#4-methodological-evolution-why-we-added-shapiro-wilk). This finding
is why the program now also runs the [Shapiro–Wilk test](#33-shapiro-wilk-test).

#### 3.2.11 Reading the result together with the plots

| KS result | Q-Q plot / histogram | Conclusion |
|---|---|---|
| `h0 = 1` | Clear curve or skew | Not normal. Treat the 3·APD thresholds with care |
| `h0 = 1` | Looks straight, large n | Possibly a small deviation that a large sample can detect; judge whether it matters in practice |
| `h0 = 0` | Straight line, symmetric histogram, skewness and kurtosis near 0 | Consistent with normal |
| `h0 = 0` | Curved ends, long tail, or skewness/kurtosis far from 0 | Probably **not** normal; the test lacked power ([3.2.10](#3210-how-reliable-is-it-here-simulation)). Check Shapiro–Wilk |
| `h0 = 0` | Few samples (under ~20) | Inconclusive; collect more data |

#### 3.2.12 Other assumptions to keep in mind

- **Independent, identically distributed samples.** The test assumes every unit
  comes from the same, unchanging process. A drift over production order (visible
  in the *Data vs. sample* plot) breaks this. A mixture of two batches can look
  "not normal" even when each batch is normal.
- **Several tests at once.** Four continuous metrics are tested, each with a 5%
  false-alarm risk. Even if all four are perfectly normal, the chance that at least
  one gets `h0 = 1` by luck is 1 − 0.95⁴ ≈ 18.5% (less in practice here, because
  this setup is conservative).
- **Sample size.** With very few units the test can hardly reject anything. With
  very many it flags deviations too small to matter.

### 3.3 Shapiro-Wilk test

The Shapiro–Wilk test (Shapiro & Wilk, 1965) is the program's primary normality
check. Its outputs are the statistic **W**, the **p-value**, and the decision
**h0** at α = 0.05, shown on each continuous page, on the summary page and in the
report.

**Which units it tests.** In this program Shapiro–Wilk runs on the **healthy
units only**: the units inside WM ± 3·APD. The flagged units are screened out
first. On all units, a single defective unit is enough for Shapiro–Wilk to reject
normality, but the question that matters for the limits is whether the *healthy*
population is normal. Sections 3.3.1–3.3.7 describe the test itself, whichever
values it is given; [4.7–4.8](#47-the-second-finding-defective-units-fool-shapiro-wilk-on-all-units)
explain why it is applied to the healthy units.

#### 3.3.1 The question it answers

*"Could these values come from **some** normal distribution, whatever its mean
and standard deviation?"*

| Hypothesis | Statement |
|---|---|
| H₀ (null) | The values come from a normal distribution with unknown mean and standard deviation |
| H₁ (alternative) | They come from some other distribution |

Unlike the K-S setup in this program, nothing has to be estimated before the
test: Shapiro–Wilk tests the normal **shape** directly.

#### 3.3.2 The intuition: two ways to measure the spread

Shapiro–Wilk estimates the spread of the data twice and compares the results:

1. **From the order of the values.** If the data is normal, the sorted values
   x(1) ≤ … ≤ x(n) sit at predictable relative positions: for n = 60 the smallest
   is expected about 2.3 standard deviations below the centre, the next one
   slightly less, and so on. A weighted combination of the sorted values, which
   compares the largest with the smallest, the second-largest with the
   second-smallest, and so on, then gives an estimate of σ that is only right
   **if the data really is normal**.
2. **The ordinary way:** the sum of squared deviations from the mean, which
   estimates σ for any distribution.

If the data is normal, the two estimates agree and W is close to 1. If the shape
is wrong (a long tail, a skew, a flat shape or extreme values), the order-based
estimate disagrees with the ordinary one and W drops.

#### 3.3.3 The W statistic

```math
W = \frac{\left( \sum_{i=1}^{n} a_i \, x_{(i)} \right)^2}{\sum_{i=1}^{n} \left( x_i - \bar{x} \right)^2}
```

- **Numerator:** the squared order-based estimate. The weights aᵢ come from the
  expected values m of the sorted values of a standard normal sample, and their
  covariance matrix V:

```math
a = \frac{V^{-1} m}{\sqrt{m^{\top} V^{-1} V^{-1} m}}
```

- **Denominator:** (n − 1)·s², the ordinary sum of squares.
- **Range:** 0 < W ≤ 1. W = 1 only for data that lines up perfectly with normal
  expectations.

The weights are antisymmetric (aᵢ = −a(n+1−i)), so the numerator is a weighted
sum of **differences between opposite ends** of the sorted data:

```math
\sum_{i=1}^{n} a_i \, x_{(i)} = \sum_{i=1}^{\lfloor n/2 \rfloor} a_{n+1-i} \left( x_{(n+1-i)} - x_{(i)} \right)
```

The outermost pair gets the largest weight. That is why Shapiro–Wilk reacts to
the tails, where QA limits live, and why a single extreme unit changes W a lot.

W is unchanged if every value is shifted or multiplied by a constant. The test
therefore needs no estimated centre or spread, and avoids the problem that makes
the K-S setup conservative ([3.2.9](#329-how-this-programs-setup-affects-the-test)).

#### 3.3.4 A geometric view: W measures how straight the Q-Q plot is

The Q-Q plot draws the sorted values against the normal scores m. For normal data
the points fall on a straight line. W behaves like the **squared correlation** of
those points (its close relative, the Shapiro–Francia statistic, is exactly that
squared correlation):

| W | Q-Q plot |
|---|---|
| Close to 1 | Points on a straight line |
| Clearly below 1 | Points bend away: a curve (skew), an S-shape (heavy or light tails), or one point far off (outlier) |

So W is a single number for what the eye judges in the Q-Q plot, and the Q-Q plot
shows **why** W is low.

#### 3.3.5 Worked example: `clock` in `reference_data.xlsx`

The six sorted values are 11.80, 12.30, 14.40, 14.60, 14.90, 15.01, with mean
13.835 and sum of squares Σ(x − x̄)² = 9.917. For n = 6 the published weights are
a₆ = 0.6431, a₅ = 0.2806, a₄ = 0.0875:

| Pair | Difference | Weight | Contribution |
|---|---|---|---|
| x(6) − x(1) = 15.01 − 11.80 | 3.21 | 0.6431 | 2.0644 |
| x(5) − x(2) = 14.90 − 12.30 | 2.60 | 0.2806 | 0.7296 |
| x(4) − x(3) = 14.60 − 14.40 | 0.20 | 0.0875 | 0.0175 |
| **Sum** | | | **2.8114** |

W = 2.8114² / 9.917 = 7.904 / 9.917 = **0.797** (SciPy: 0.797, p = 0.055).

The two low values (11.80 and 12.30) sit far from the four between 14.4 and 15.0.
The order-based estimate of the spread is then much smaller than the ordinary
one, so W is well below 1. With p = 0.055 the test only just fails to reject
normality, while the K-S test on the same six values gives p = 0.428
([3.2.6](#326-from-d-to-a-p-value)).

**One extreme unit.** In `sample_measurements.xlsx` (59 valid `clock` values) the
planted value 20.00 (serial 361) gives W = 0.664 and p ≈ 2·10⁻¹⁰: normality
rejected. Without that one unit, W = 0.972 and p = 0.20: not rejected. K-S passes
the version with the unit (p = 0.50). This is exactly why the program runs
Shapiro–Wilk on the healthy units: for this file it reports W = 0.972, p = 0.20
on 58 of the 59 units, with unit 361 listed as an outlier
([4.8](#48-refinement-screen-first-then-test)).

#### 3.3.6 From W to a p-value

The distribution of W under H₀ has no simple formula. SciPy (`scipy.stats.shapiro`)
uses **Royston's algorithm** (AS R94, 1995), valid for 3 ≤ n ≤ 5000:

1. **Transform W** so that the result is approximately normal. For n ≥ 12:

```math
y = \ln\left(1 - W\right)
```

   For 4 ≤ n ≤ 11 a slightly different transform, y = −ln(γ − ln(1 − W)), is
   used, with γ depending on n. For n = 3 the p-value is exact.

2. **Standardise** with a mean μ(n) and standard deviation σ(n) that Royston
   fitted as polynomials in ln n:

```math
z = \frac{y - \mu(n)}{\sigma(n)}
```

3. **The p-value** is the upper tail of the standard normal distribution:

```math
p = 1 - \Phi(z)
```

A **small W** gives a large y, a large z, and therefore a **small p**. Typical
values of W depend on n: small samples naturally give lower W even for normal
data. Judge the result by p, not by W alone.

#### 3.3.7 The decision: `h0` for Shapiro–Wilk

| `h0` | Condition | Meaning |
|---|---|---|
| `1` | `p < 0.05` | Normality **rejected**: the sorted values don't line up the way normal data does |
| `0` | `p ≥ 0.05` | Normality **not rejected**: the data is compatible with a normal distribution. Still not proof |

#### 3.3.8 Reading Shapiro–Wilk with the Q-Q plot

| S-W result | Q-Q plot | Conclusion |
|---|---|---|
| `h0 = 0` | Straight line | Consistent with normal; the ±3·APD limits can be used as intended |
| `h0 = 1` | Smooth curve or S-shape | Genuinely not normal (skew or tails). Treat the limits with care |
| `h0 = 0` | Straight line, plus a few red points far off it | The healthy units are normal; the far units are flagged as outliers and are not part of the test. Look them up in the Outliers sheet |
| `h0 = 1` | Looks straight, very large n | A deviation too small to see; judge whether it matters in practice |
| `h0 = 0` | Few samples (under ~20) | Weak evidence either way; collect more data |

#### 3.3.9 Strengths and caveats

- **Uses all the data.** Every sorted value contributes, weighted by where a
  normal sample would place it, instead of the single largest gap that K-S uses.
- **No fitted parameters.** Location and scale invariance means the p-value keeps
  its intended false-alarm rate (about 5%, see
  [Chapter 4](#4-methodological-evolution-why-we-added-shapiro-wilk)).
- **Sensitive to extreme units.** On all units, one outlier can be enough to
  reject normality. That is why the program applies it only to the healthy units
  (inside WM ± 3·APD). The price: the far values of a heavy-tailed healthy
  population are screened out too, so the test hardly sees heavy tails
  ([4.8](#48-refinement-screen-first-then-test)).
- **Very large samples** detect deviations too small to matter.
- **Resolution.** Values rounded to 0.01 create ties. This is harmless while the
  spread is much larger than the rounding step, which is true for all continuous
  parameters here. Integer `noise` is not tested.
- **Sample size range:** computed for n ≥ 3; SciPy's p-value is reliable up to
  n = 5000.

---

## 4. Methodological evolution: why we added Shapiro-Wilk

This chapter records how the normality assessment evolved, and the evidence
behind it.

### 4.1 The starting point: K-S only

The project originally tested normality with the Kolmogorov–Smirnov test alone,
with each value standardised by the robust centre WM and spread APD of the same
sample, z = (x − WM) / APD. This set-up is kept unchanged as the baseline, so
results stay comparable with earlier analyses (its origin is described in
[Chapter 5](#5-matlab-baseline--migration-notes)).

The project's purpose (evaluate normality, then set thresholds that are only
meaningful for normal data) raised a question the test had never been asked:
**how often is it wrong on samples like ours?**

### 4.2 How to judge a normality test: Type I and Type II errors

| | Metric really normal | Metric really **not** normal |
|---|---|---|
| Test says "not normal" (`h0 = 1`) | **Type I error**, false positive. Should happen at the chosen α = 5% | Correct detection. Its rate is the test's **power** |
| Test says "normal" (`h0 = 0`) | Correct | **Type II error**, false negative: a non-normal metric passes. Rate = 1 − power |

What each error costs in QA:
- **Type I (false alarm):** a well-behaved metric is flagged as non-normal and
  investigated unnecessarily. Annoying, but safe.
- **Type II (missed departure):** a skewed or heavy-tailed metric is accepted as
  normal, and its ±3·APD limits are trusted although their 99.7% coverage
  doesn't hold. Good units get rejected, or real defects slip through. This is
  the **costlier** error for this project.

A useful test keeps Type I near α **and** keeps Type II low.

### 4.3 The experiment

Error rates can't be read off one dataset, because the true shape of real data is
unknown. They are measured by simulation:

1. Draw random lots whose true shape is known, on the `clock` scale (around
   13, spread about 0.9):
   - **normal** healthy units, to measure the Type I error;
   - **skewed** (log-normal), **heavy-tailed** (Student t, 3 degrees of freedom)
     and **flat** (uniform) healthy units, to measure the Type II error;
   - **normal healthy units plus 1 or 3 defective units** (6 to 9 spreads from
     the centre), to measure false alarms caused by defects
     ([4.7](#47-the-second-finding-defective-units-fool-shapiro-wilk-on-all-units)).
2. Round every value to 2 decimal places, like the real measurements.
3. Run each lot through `statistical_data()`, the same code the analysis uses,
   and record whether each test rejects normality at α = 0.05: K-S, Shapiro–Wilk
   on all units (the first set-up) and Shapiro–Wilk on the healthy units (the
   program's test today).
4. Repeat 2000 times per shape and sample size: n = 6 (like
   `reference_data.xlsx`), 20, and 60 (a typical lot).

```bash
python simulate_normality_tests.py --reps 2000 --seed 2026
```

### 4.4 Results

"Rejects" is how often the test said "not normal". The question each test should
answer is whether the **healthy** units are normal. So when the healthy units are
normal (with or without defective units), a rejection is a Type I error; when
they are not normal, the rejection rate is the power, and the Type II error is
100% minus it. The two "defective unit" scenarios are discussed in
[4.7](#47-the-second-finding-defective-units-fool-shapiro-wilk-on-all-units).

With 3 defective units in a lot of 6, half the lot is defective: more than the
robust estimators can absorb, so that row is not meaningful.

| True shape of the lot | n | K-S rejects | S-W all units rejects | S-W healthy units rejects | Error measured |
|---|---|---|---|---|---|
| Normal | 6 | 0.1% | 4.2% | 1.4% | Type I (false alarm) |
| Normal | 20 | 2.8% | 5.1% | 2.8% | Type I (false alarm) |
| Normal | 60 | 0.3% | 4.5% | 2.1% | Type I (false alarm) |
| Skewed (log-normal) | 6 | 0.4% | 15.5% | 2.5% | Power (Type II = 100% − value) |
| Skewed (log-normal) | 20 | 6.0% | 65.3% | 28.4% | Power (Type II = 100% − value) |
| Skewed (log-normal) | 60 | 16.4% | 98.9% | 85.9% | Power (Type II = 100% − value) |
| Heavy-tailed (t, 3 d.f.) | 6 | 0.0% | 11.4% | 1.9% | Power (Type II = 100% − value) |
| Heavy-tailed (t, 3 d.f.) | 20 | 3.3% | 32.9% | 5.0% | Power (Type II = 100% − value) |
| Heavy-tailed (t, 3 d.f.) | 60 | 0.6% | 70.3% | 4.9% | Power (Type II = 100% − value) |
| Flat (uniform) | 6 | 1.0% | 6.1% | 2.6% | Power (Type II = 100% − value) |
| Flat (uniform) | 20 | 8.3% | 20.4% | 20.2% | Power (Type II = 100% − value) |
| Flat (uniform) | 60 | 2.8% | 86.9% | 86.9% | Power (Type II = 100% − value) |
| Normal + 1 defective unit | 6 | 0.0% | 79.8% | 2.7% | Type I (false alarm) |
| Normal + 1 defective unit | 20 | 3.8% | 100.0% | 2.7% | Type I (false alarm) |
| Normal + 1 defective unit | 60 | 0.4% | 100.0% | 3.2% | Type I (false alarm) |
| Normal + 3 defective units | 6 | 0.0% | 6.6% | 6.6% | Type I (false alarm) |
| Normal + 3 defective units | 20 | 5.1% | 99.8% | 4.7% | Type I (false alarm) |
| Normal + 3 defective units | 60 | 1.1% | 100.0% | 3.0% | Type I (false alarm) |

**The first comparison, at n = 60** (Shapiro–Wilk on all units, before the
refinement in [4.8](#48-refinement-screen-first-then-test)):

| True shape | Error measured | K-S | Shapiro–Wilk (all units) |
|---|---|---|---|
| Normal | Type I (false alarm) | 0.3% | 4.5% |
| Skewed | Type II (missed) | **83.6%** | 1.1% |
| Heavy-tailed | Type II (missed) | **99.4%** | 29.7% |
| Flat | Type II (missed) | **97.2%** | 13.1% |
| | Power against skew / heavy tails / flat | 16.4% / 0.6% / 2.8% | 98.9% / 70.3% / 86.9% |

What the experiment showed:
- **K-S almost never raises a false alarm** (0.1–2.8%, below the nominal 5%).
- **But K-S has a severe Type II problem.** With 60 units it passed 83.6% of
  skewed and 99.4% of heavy-tailed samples. A K-S "normal" carried almost no
  information.
- **Shapiro–Wilk on all units keeps false alarms at the intended level**
  (4.2–5.1%) on clean normal lots and catches 98.9% of skewed and 70.3% of
  heavy-tailed samples at n = 60.
- **With 6 units, neither test can do much.** K-S rejected almost nothing;
  Shapiro–Wilk caught 6–16% of the non-normal shapes. Six units are not enough to
  judge normality.

### 4.5 Why K-S misses so much here

1. **Parameters estimated from the same sample.** The reference curve N(WM, APD)
   is fitted to the data before being compared with it, so the gap D comes out
   small and the p-value too large (the Lilliefors effect,
   [3.2.9](#329-how-this-programs-setup-affects-the-test)). The test becomes
   conservative: few false alarms, but also few detections.
2. **One number from the middle.** D is the single largest gap, which usually
   occurs near the centre of the distribution, where the staircase wobbles most.
   Tail differences, exactly what skew and heavy tails produce, rarely determine D
   ([3.2.8](#328-what-the-ks-test-is-sensitive-to-and-what-it-misses)).
3. **Robust standardisation.** WM and APD ignore the tails by design. That is
   ideal for outlier limits, but it makes the fitted curve follow the bulk of the
   data, so tail problems show up less in D.

### 4.6 Why Shapiro–Wilk closes the gap

1. **No estimation step.** W doesn't depend on location or scale, so its p-value
   keeps the intended 5% false-alarm rate.
2. **Uses every sorted value**, with the most weight on the extremes, so skew and
   tail problems change W directly.
3. **Well-documented power:** in comparative studies it is among the most
   powerful general normality tests for small and moderate samples, the sizes
   this project works with.

### 4.7 The second finding: defective units fool Shapiro-Wilk on all units

The first comparison used lots in which every unit came from the same
distribution. Real batches are different: the tool exists **because** some units
are defective. The question for the normality test is whether the **healthy**
units are normal, since the ±3·APD limits rely on that, not whether the whole
batch, defects included, is.

The defective-unit scenarios in [4.4](#44-results) show the problem (n = 60):

| Lot | K-S | Shapiro–Wilk (all units) |
|---|---|---|
| Normal healthy units, no defects | 0.3% | 4.5% |
| Normal healthy units + 1 defective unit | 0.4% | **100%** |
| Normal healthy units + 3 defective units | 1.1% | **100%** |

With a single defective unit, Shapiro–Wilk on all units rejected normality in
**every** lot, although the healthy units were perfectly normal. Its denominator
uses the ordinary mean and sum of squares, and its numerator gives the most weight
to the extreme pair, so one far unit drags W down. On all units it answers "is the
whole batch normal?", which in QA is "no" whenever a defect exists. That verdict
adds nothing to the outlier list and wrongly casts doubt on the limits.

K-S, standardised with the robust WM and APD, is not fooled by defects (0.4–1.1%).
But [4.4](#44-results) showed it is nearly blind to non-normal healthy units.
Neither set-up answered the right question.

### 4.8 Refinement: screen first, then test

The answer follows the project's robust approach: let the robust estimators
decide which units are suspect, then ask the normality question only about the
rest.

1. **Screen:** flag the units outside WM ± 3·APD (they appear in the Outliers
   sheet).
2. **Test:** run Shapiro–Wilk on the remaining, healthy units.

Results at n = 60 (from [4.4](#44-results)):

| Healthy units are … | K-S | S-W all units | **S-W healthy units** | Error measured |
|---|---|---|---|---|
| Normal, no defects | 0.3% | 4.5% | **2.1%** | Type I (false alarm) |
| Normal + 1 defective unit | 0.4% | 100% | **3.2%** | Type I (false alarm) |
| Normal + 3 defective units | 1.1% | 100% | **3.0%** | Type I (false alarm) |
| Skewed | 16.4% | 98.9% | **85.9%** | Power |
| Flat | 2.8% | 86.9% | **86.9%** | Power |
| Heavy-tailed | 0.6% | 70.3% | **4.9%** | Power |

What screening first achieves:
- **Defects no longer cause false alarms:** 2–3%, against 100% on all units.
- **Shape problems of the healthy units are still caught:** 86% of skewed and
  87% of flat populations, against 16% and 3% for K-S.

What it can't do: **heavy tails**. The far values of a heavy-tailed healthy
population fall outside the band and are screened out with the defects, so the
test sees almost nothing unusual (4.9%). This is not a weakness of one test but a
basic limit: from a single batch, "heavy-tailed healthy units" and "normal healthy
units plus a few defective ones" look the same. Only engineering verification of
the flagged units (retest, failure analysis) can settle it: if many units are
flagged and they turn out to be good, the healthy population has heavy tails and
the ±3·APD band is too tight.

**Applied to the sample file:** Shapiro–Wilk on all 59 `clock` units rejected
normality (W = 0.664, p ≈ 2·10⁻¹⁰) because of unit 361 (20.00). Screened first,
the program tests the 58 healthy units: W = 0.972, p = 0.20, normal. Unit 361 is
reported as the single outlier.

### 4.9 The decision: K-S + Shapiro-Wilk on the healthy units

| Test | Role |
|---|---|
| **Shapiro–Wilk on the healthy units** | **Primary** normality check: are the units inside the limits normal, so that the ±3·APD band holds as a 99.7% band? |
| **Kolmogorov–Smirnov** | **Baseline**, unchanged from the project's original method, so results stay comparable with earlier analyses ([Chapter 5](#5-matlab-baseline--migration-notes)) |

Shapiro–Wilk on all units is no longer reported: its only message, "there are
outliers", is already in the Outliers sheet.

Reading the results together:

| K-S | S-W (healthy units) | Interpretation | Action |
|---|---|---|---|
| normal | normal | Healthy units consistent with normal | Use the limits; review the flagged units in the Outliers sheet |
| normal | **not normal** | The common case: the healthy units are skewed or flat, and K-S lacks the power to see it | Trust S-W. Treat the limits with care; check the Q-Q plot and histogram |
| **not normal** | **not normal** | The healthy population is clearly not normal | Treat the limits with care; investigate the process (drift, mixed batches) |
| **not normal** | normal | Rare: one of K-S's few false alarms, or a gap in the middle of the distribution | Rely on S-W; look at the CDF plot |

K-S is kept for comparison: if it disagrees with Shapiro–Wilk, trust
Shapiro–Wilk ([4.5](#45-why-k-s-misses-so-much-here)). Discrete parameters such as
`noise` get neither test ([2.7](#27-discrete-parameters-noise)).

### 4.10 Remaining limitations

- **Heavy tails versus defects.** One batch can't tell heavy-tailed healthy units
  from a few defective ones, and Shapiro–Wilk on the healthy units hardly sees
  heavy tails (4.9% at n = 60). Many flagged units are the hint; verifying them
  answers it.
- **Sample size.** With fewer than ~20 units both tests have little power. The
  report flags limits from fewer than 30 units as unreliable.
- **Screening depends on the band.** The healthy units are defined by WM ± 3·APD.
  If the robust estimators break down (about half the lot defective), so does
  the screening.
- **Several metrics at once.** With four continuous metrics, each tested at 5%,
  the chance of at least one false alarm is about 1 − 0.95⁴ ≈ 18.5%, even if all
  are normal (less in practice, because screening makes the test slightly
  conservative).
- **Independence.** Both tests assume every unit comes from the same stable
  process. Drift over production order or mixed batches breaks this; check the
  *Data vs. sample* plot.

---

## 5. MATLAB baseline & migration notes

AlphaData started as a MATLAB project and was ported to Python. This chapter
collects everything that relates to the original MATLAB code: what was kept
exactly, what was fixed during the port, what was renamed, and what was added.
The original scripts are listed in [`matlab_reference/`](matlab_reference/README.md).

### 5.1 The original MATLAB code

The baseline consisted of four pieces, kept unchanged as `.m` files in
[`matlab_reference/`](matlab_reference/README.md), where they are also listed with
notes:

| MATLAB file | What it did |
|---|---|
| Main script (`main_script.m`) | Loaded the data (`loadExcel`), took `clock = test.p1` and `p70 = test.p2`, and called `statisticalData` for `clock` (the call for `p70` was commented out) |
| `statisticalData.m` | Mean, median, WM, σ, APD, outliers outside WM ± 3·APD, the K-S test, and three figures: data vs. sample, histogram, CDF vs. normal |
| `WeightedMean.m` | The gap-weighted mean, with `weights(weights == Inf) = 200` |
| `AbsolutePairwiseDifference.m` | APD: 1.1926 × the median of each value's median distance to the others |
| `loadExcel.m` | **Not available.** Reconstructed as `load_excel.py` (see 5.3) |

The Python functions were ported line by line from this code, but they have not
been run side by side with MATLAB. If the MATLAB environment is available,
running one Excel file through both and comparing the console output is the
definitive parity check ([`matlab_reference/README.md`](matlab_reference/README.md)
describes how).

### 5.2 Formula parity

These calculations follow the MATLAB code exactly:

| Quantity | MATLAB | Python | Notes |
|---|---|---|---|
| Mean, median | `mean(x,"omitnan")`, `median(x,"omitnan")` | `statistical_data.py` | Missing values ignored, as in MATLAB |
| σ | `std(x,"omitnan")` | `statistical_data.py` | Sample standard deviation (n − 1), as in MATLAB |
| WM | `WeightedMean.m` | `weighted_mean.py` | Same rule: only gaps of exactly 0 get weight **200** (`weights(weights == Inf) = 200`); no other weight is capped. Valid because measurements are rounded to 0.01, so other weights are at most 100 ([2.3](#23-weighted-mean-wm)) |
| APD (Sₙ) | `AbsolutePairwiseDifference.m` | `absolute_pairwise_difference.py` | Same: inner median over j ≠ i, outer median, × 1.1926 ([2.4](#24-apd--absolute-pairwise-difference-rousseeuwcroux-sₙ)) |
| Outliers | `I = (x > WM+3*APD) \| (x < WM-3*APD)` | `statistical_data.py` | Same band; σ replaces APD when APD = 0 (see 5.3) |
| K-S test | `[h0, p_normal] = kstest((x - WM)/APD)` | `ks_test.py` | Same standardisation z = (x − WM) / APD, tested against N(0, 1) at α = 0.05; `h0 = 1` means normality rejected, like MATLAB's `h` |

The K-S test is kept **unchanged**, including fitting WM and APD on the same data
without a Lilliefors correction, so that results stay comparable with analyses made
with the MATLAB version ([3.2.9](#329-how-this-programs-setup-affects-the-test)).

### 5.3 Fixes made during the port

Problems found in the MATLAB code, and how the Python version handles them:

| MATLAB issue | Effect | Python |
|---|---|---|
| `test.p1 = 70 + randn(size(test.p1)); % to be removed` | Replaced the real `clock` data with random numbers, so every result was computed on fake data | Removed |
| Four lines plotted, three legend labels (`legend('data','mean','WM')`) | Outliers were labelled "mean", the mean line "WM", and the WM line had no label | Every element labelled correctly |
| Only 5 of the 7 outputs requested | `h0` and `p_normal` were computed but never shown | Both normality results are shown everywhere |
| APD = 0 when over half the values are identical | Zero-width outlier band (every value ≠ WM flagged) and division by zero in `kstest` | σ is used instead, with a warning ([2.4.1](#241-when-apd-is-0-console-warning)) |
| No guard for an empty column or fewer than 2 values | Crashes or unexplained NaN | Clear error or explicit NaN; the column is skipped |
| `M` grown inside the APD loop | Slow for large inputs | Preallocated |
| CDF legend "Standard Normal CDF" | The curve is the normal CDF with mean WM and spread APD | Labelled "normal CDF (WM, APD)" |
| Variables `range` and `clock` | Shadowed MATLAB built-ins | Renamed |
| `loadExcel.m` missing | No way to read the data | `load_excel.py`: finds the table by its `serial` (or `SN`) header anywhere on the sheet and reads the columns **by name** |
| Fixed histogram bin width (`'BinWidth',0.5`) | About 3 bars for `p70` / `p140`, too coarse | Automatic bin width ([2.8](#28-histogram-bins-and-density-curves)) |

**Column mapping.** The MATLAB script used positions: `test.p1` was named `clock`
and `test.p2` was named `p70`. In the reference Excel file the column order is
different, so Python reads every column by its header name (`clock`, `p70`,
`p140`, `noise`, `sfdr`) instead.

### 5.4 Naming and output changes

| MATLAB | Python | Why |
|---|---|---|
| `p_normal` | **K-S p-value** (`ks_p` in the code) | The old name suggests "the probability that the data is normal", which a p-value is not ([3.2.6](#326-from-d-to-a-p-value)). The new name matches the **S-W p-value** of the Shapiro–Wilk test |
| `h0` | `h0` (`ks_h0` in the code), shown per test | Same meaning: 1 = normality rejected; Shapiro–Wilk has its own `h0` |
| `statisticalData` | `statistical_data()` | Python naming |
| `WeightedMean`, `AbsolutePairwiseDifference` | `weighted_mean()`, `absolute_pairwise_difference()` | Python naming |
| `test.p1`, `test.p2` | `clock`, `p70`, `p140`, `noise`, `sfdr` | Named columns instead of positions |
| Outputs `average, Median, WM, sigma, APD` | Fields `average, median, wm, sigma, apd` | One result object per parameter |
| Three figures per parameter | One dashboard page per parameter, all in one window | Same three plots, plus a Q-Q plot and a statistics panel |

### 5.5 Additions beyond the MATLAB baseline

| Addition | Where |
|---|---|
| All five parameters analysed in one run | `main.py` |
| Automatic detection and dedicated handling of discrete parameters (`noise`): mode, shares, frequency table, mode ± max(3σ, 1) | [2.7](#27-discrete-parameters-noise) |
| **Shapiro–Wilk test on the healthy units**, as the primary normality check | [3.3](#33-shapiro-wilk-test), [Chapter 4](#4-methodological-evolution-why-we-added-shapiro-wilk) |
| Skewness, excess kurtosis, Q-Q plot, smoothed density curve | [2.6](#26-skewness-and-excess-kurtosis), [2.9](#29-q-q-plot), [2.8](#28-histogram-bins-and-density-curves) |
| Outliers listed by serial number, with robust z | [2.5](#25-outliers-and-acceptance-thresholds), [1.10](#110-thresholds--outliers-report) |
| Interactive single-window dashboard with navigation and PNG / PDF export | [1.9](#19-dashboards-and-navigation), [1.11](#111-dashboard-export) |
| Executive summary page: tables, correlation heatmap, overview box plot | [1.9](#19-dashboards-and-navigation) |
| Excel thresholds & outliers report | [1.10](#110-thresholds--outliers-report) |
| Test data generator and the normality-test simulation | [1.12](#112-sample-data-generator), [4.3](#43-the-experiment) |
