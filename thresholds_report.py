"""Thresholds & outliers report (Excel).

Written on every run (default: <input name>_thresholds.xlsx next to the input):

  Thresholds  one row per parameter: centre, spread, lower/upper acceptance
              limits, outlier count and the normality result behind the limits
  Outliers    one row per flagged value: serial, parameter, measured value,
              the limit it exceeded and by how much
  Info        source file, date, the rules used and how to read the limits

Limits:
  continuous  WM +/- 3 * APD          (sigma instead of APD when APD = 0)
  discrete    mode +/- max(3*sigma, 1)  -> acceptable whole values in between
"""

import math
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

from statistical_data import KS_ALPHA, OUTLIER_FACTOR, SW_ALPHA

HEADER_FILL = PatternFill("solid", fgColor="F4F3EF")
OUTLIER_FILL = PatternFill("solid", fgColor="F7DCDC")


# --------------------------------------------------------------------------- #
# Tables
# --------------------------------------------------------------------------- #
def limits(st):
    """(centre, spread, lower, upper, rule) for a ContinuousStats / DiscreteStats."""
    if st.kind == "continuous":
        return (st.wm, st.scale, st.band_low, st.band_high,
                f"WM ± {OUTLIER_FACTOR}·{st.scale_name}")
    return (st.mode, st.sigma, st.mode - st.band, st.mode + st.band,
            f"mode ± max({OUTLIER_FACTOR}·sigma, 1)")


def thresholds_table(results, order, skipped=()):
    """One row per parameter, in display order; skipped parameters at the end."""
    rows = []
    for name in order:
        st = results[name]
        centre, spread, lower, upper, rule = limits(st)
        count = int(st.outliers.sum())
        row = {
            "Parameter": name,
            "Type": st.kind,
            "Valid samples": st.n,
            "Missing / text": st.missing,
        }
        if st.kind == "continuous":
            row.update({
                "Centre": centre, "Centre method": "WM",
                "Spread": spread, "Spread method": st.scale_name,
                "Mean": st.average, "Sigma": st.sigma,
                "Lower limit": lower, "Upper limit": upper,
                "Acceptable range": f"{lower:.3f} … {upper:.3f}",
                "Rule": rule,
            })
        else:
            low_ok, high_ok = math.ceil(lower - 1e-9), math.floor(upper + 1e-9)
            row.update({
                "Centre": centre, "Centre method": "mode",
                "Spread": spread, "Spread method": "sigma",
                "Mean": np.nan, "Sigma": st.sigma,
                "Lower limit": lower, "Upper limit": upper,
                "Acceptable range": f"{low_ok:g} … {high_ok:g} (whole values)",
                "Rule": rule,
            })
        row.update({
            "Outliers": count,
            "Outlier %": count / st.n if st.n else np.nan,
            "Expected outliers (normal)": st.expected_outliers if st.kind == "continuous" else np.nan,
            "More outliers than expected?": _excess_text(st),
            "Mode share": st.mode_share if st.kind == "discrete" else np.nan,
            "K-S D": st.ks_statistic if st.kind == "continuous" else np.nan,
            "K-S p-value": st.ks_p if st.kind == "continuous" else np.nan,
            "Normal? (K-S)": _normal_text(st, "ks_h0"),
            "S-W units tested": st.sw_n if st.kind == "continuous" else np.nan,
            "S-W W": st.sw_statistic if st.kind == "continuous" else np.nan,
            "S-W p-value": st.sw_p if st.kind == "continuous" else np.nan,
            "Normal? (S-W)": _normal_text(st, "sw_h0"),
            "Note": _note(st),
        })
        rows.append(row)
    for name, reason in skipped:
        rows.append({"Parameter": name, "Type": "skipped", "Note": reason})
    return pd.DataFrame(rows)


def outliers_table(test, results, order, serial_column="serial"):
    """One row per (unit, parameter) outside its limits."""
    serials = test[serial_column].astype(str).to_numpy()
    rows = []
    for name in order:
        st = results[name]
        centre, spread, lower, upper, _rule = limits(st)
        values = test[name].to_numpy(dtype=float)
        for i in np.flatnonzero(st.outliers):
            value = values[i]
            above = value > upper
            limit = upper if above else lower
            rows.append({
                "SN": serials[i],
                "Sample #": i + 1,  # row order, as on the dashboards' x-axis
                "Parameter": name,
                "Measured value": value,
                "Lower limit": lower,
                "Upper limit": upper,
                "Exceeded": "above upper limit" if above else "below lower limit",
                "Limit exceeded": limit,
                "Beyond limit by": abs(value - limit),
                "Robust z": (value - centre) / spread if spread else np.nan,
            })
    table = pd.DataFrame(rows, columns=[
        "SN", "Sample #", "Parameter", "Measured value", "Lower limit", "Upper limit",
        "Exceeded", "Limit exceeded", "Beyond limit by", "Robust z"])
    if table.empty:
        return table.assign(**{"Parameters failed (this unit)": [], "Failed count": []})
    # Every parameter each unit failed, so multi-parameter failures stand out.
    failed = table.groupby("Sample #")["Parameter"].agg(", ".join)
    table["Parameters failed (this unit)"] = table["Sample #"].map(failed)
    table["Failed count"] = table["Sample #"].map(table.groupby("Sample #").size())
    return table.sort_values(["Failed count", "Sample #", "Parameter"],
                             ascending=[False, True, True]).reset_index(drop=True)


# --------------------------------------------------------------------------- #
# Excel writer
# --------------------------------------------------------------------------- #
def write_report(path, test, results, order, source, skipped=(), serial_column="serial"):
    """Write the Thresholds / Outliers / Info sheets; returns the path."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    thresholds = thresholds_table(results, order, skipped)
    outliers = outliers_table(test, results, order, serial_column)

    with pd.ExcelWriter(path, engine="openpyxl") as writer:
        thresholds.to_excel(writer, sheet_name="Thresholds", index=False)
        if outliers.empty:
            pd.DataFrame({"SN": ["No outliers detected"]}).to_excel(
                writer, sheet_name="Outliers", index=False)
        else:
            outliers.to_excel(writer, sheet_name="Outliers", index=False)
        _info_frame(source, len(test), thresholds, outliers).to_excel(
            writer, sheet_name="Info", index=False, header=False)

        _format_sheet(writer.sheets["Thresholds"], thresholds,
                      percent=("Outlier %", "Mode share"),
                      integer=("Valid samples", "Missing / text", "Outliers", "S-W units tested"),
                      pvalue=("K-S p-value", "S-W p-value"),
                      highlight="Outliers")
        if not outliers.empty:
            _format_sheet(writer.sheets["Outliers"], outliers,
                          integer=("Sample #", "Failed count"))
        else:
            _format_sheet(writer.sheets["Outliers"], pd.DataFrame({"SN": []}))
        info = writer.sheets["Info"]
        info.column_dimensions["A"].width = 26
        info.column_dimensions["B"].width = 110
        for cell in info["A"]:
            cell.font = Font(bold=True)
        for row in info.iter_rows():
            for cell in row:
                cell.alignment = Alignment(wrap_text=True, vertical="top")
    return path


def _info_frame(source, rows, thresholds, outliers):
    units = outliers["SN"].nunique() if not outliers.empty else 0
    lines = [
        ("Source file", source),
        ("Generated", datetime.now().strftime("%Y-%m-%d %H:%M")),
        ("Units in file", rows),
        ("Outlier values", len(outliers)),
        ("Units with outliers", units),
        ("Continuous limits",
         f"WM ± {OUTLIER_FACTOR}·APD. WM = gap-weighted mean, APD = Rousseeuw–Croux Sn "
         "(robust spread). When APD = 0, sigma is used instead (see the Note column)."),
        ("Discrete limits",
         f"mode ± max({OUTLIER_FACTOR}·sigma, 1), for integer parameters such as noise. "
         "A neighbour of the mode (one step) is never an outlier."),
        ("Normality tests",
         f"Two tests per continuous parameter. Kolmogorov-Smirnov (alpha = {KS_ALPHA}): "
         "the original MATLAB baseline, values standardised with WM and APD; it rarely "
         "raises false alarms but misses most real departures from normality. "
         f"Shapiro-Wilk (alpha = {SW_ALPHA}): the primary normality check, run on the "
         "healthy units only (those inside the limits; 'S-W units tested'), so defective "
         "units can't make it reject. It detects skewed or flat healthy populations far "
         "better than K-S. Both report a p-value: how often a truly normal "
         "sample would deviate at least this much (not the probability that the data is "
         "normal). Normality is rejected when the p-value is below 0.05. "
         "'yes' = normality not rejected, 'no' = rejected. "
         "Discrete parameters are not tested."),
        ("When the tests disagree",
         "S-W 'no' with K-S 'yes' is the common case: the healthy units are not normal "
         "(skewed or flat) and K-S lacks the power to see it. Trust S-W and check the Q-Q "
         "plot. See the README chapter 'Methodological evolution'."),
        ("More outliers than expected?",
         "A normal process puts 0.27% of units outside the limits ('Expected outliers'). "
         "'yes' means more units were flagged than a normal process explains (binomial "
         "p < 0.05): either many units are defective, or the healthy units have heavy "
         "tails. One batch can't tell these apart - verify the flagged units (retest or "
         "failure analysis) before relying on the limits."),
        ("How to read the limits",
         "These are statistical acceptance thresholds: what is normal for the measured "
         "population, not product specification limits. For normal data the continuous "
         "band holds about 99.7% of units; if a parameter is not normal, treat its limits "
         "with care. Limits from small samples (under ~30 units) are unreliable."),
        ("Outliers sheet",
         "One row per unit and parameter outside the limits. 'Robust z' = distance from "
         "the centre in units of the spread; 'Parameters failed (this unit)' lists every "
         "parameter that unit failed."),
    ]
    return pd.DataFrame(lines)


def _format_sheet(ws, frame, percent=(), integer=(), pvalue=(), highlight=None):
    columns = list(frame.columns)
    for c, name in enumerate(columns, start=1):
        cell = ws.cell(row=1, column=c)
        cell.font = Font(bold=True)
        cell.fill = HEADER_FILL
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        width = max([len(str(name))] + [len(_display(v)) for v in frame[name]]) + 2
        ws.column_dimensions[get_column_letter(c)].width = min(max(width, 9), 48)
        number_format = ("0.0%" if name in percent else "0" if name in integer
                         else "[<0.001]0.0E+00;0.000" if name in pvalue else "0.000")
        for r in range(2, len(frame) + 2):
            cell = ws.cell(row=r, column=c)
            if isinstance(cell.value, float):
                cell.number_format = number_format
    if highlight in columns:
        c = columns.index(highlight) + 1
        for r in range(2, len(frame) + 2):
            cell = ws.cell(row=r, column=c)
            if isinstance(cell.value, (int, float)) and cell.value > 0:
                cell.fill = OUTLIER_FILL
    ws.freeze_panes = "B2"
    if columns:
        ws.auto_filter.ref = ws.dimensions


def _display(value):
    if isinstance(value, float):
        return "" if np.isnan(value) else f"{value:.3f}"
    return str(value)


def _excess_text(st):
    if st.kind == "discrete":
        return "n/a (discrete)"
    if not st.outliers.any():
        return "no"
    return f"{'yes' if st.flag_excess else 'no'} (p = {st.flag_p:.2g})"


def _normal_text(st, field):
    if st.kind == "discrete":
        return "n/a (discrete)"
    h0 = getattr(st, field)
    if np.isnan(h0):
        return "not tested"
    return "no (rejected)" if h0 else "yes (not rejected)"


def _note(st):
    notes = []
    if st.kind == "continuous" and st.scale_name != "APD":
        notes.append("APD = 0, limits use sigma")
    if st.kind == "continuous" and st.sw_h0 == 1:
        notes.append("healthy units not normal by Shapiro-Wilk - check the Q-Q plot "
                     "before relying on the limits")
    if st.kind == "continuous" and st.flag_excess:
        notes.append(f"more outliers than expected ({int(st.outliers.sum())} vs "
                     f"{st.expected_outliers:.2f}) - verify the flagged units")
    if st.n < 30:
        notes.append(f"only {st.n} samples - limits unreliable")
    return "; ".join(notes)
