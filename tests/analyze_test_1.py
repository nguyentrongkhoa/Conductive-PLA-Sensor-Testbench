#!/usr/bin/env python3
"""
Evaluation of Test 1: voltage divider with a 10 kOhm resistor at the bottom
(to GND) and the strain gauge (DMS) on top.

    V_SUPPLY ---[ R_DMS ]---+---[ R_FIXED = 10k ]--- GND
                            |
                         V_meas  (the values in the CSV files)

    V_meas = V_SUPPLY * R_FIXED / (R_DMS + R_FIXED)
 => R_DMS  = R_FIXED * (V_SUPPLY - V_meas) / V_meas

For each CSV file it computes:
  R_DMS(t), R_min, R_max, span (max - min), mean, standard deviation,
  relative resistance change dR/R0 in % (R0 = mean of the first samples),
  and the maximum relative change in %. It saves a plot (PNG) and a
  summary table (CSV).

IMPORTANT: set V_SUPPLY to the actual supply voltage of the divider
           (command line --vsupply or the constant below).

Usage:
    python analyze_test_1.py                       # all dms_*_test_1.csv in the script folder
    python analyze_test_1.py --vsupply 3.3 --fs 100   # fs = samples per second
    python analyze_test_1.py dms_1_test_1.csv --baseline 100 --no-show
"""
import argparse
import glob
import os
import sys

import numpy as np
import pandas as pd

# ------------------------------- Settings ------------------------------------
V_SUPPLY = 4.0        # V    supply voltage of the divider (supplied by Waveform generator of the Analog Discovery 3)
R_FIXED = 10_000.0    # Ohm  fixed resistor at the bottom
FS = 1.0              # Hz   sampling rate 
BASELINE_N = 50       # number of initial samples used for R0 (unloaded state)
PATTERN = "dms_*_test_2.csv"
# -----------------------------------------------------------------------------


def read_voltage(path):
    """Read a single-column CSV (blank lines and decimal commas are tolerated)."""
    with open(path, "r", encoding="utf-8-sig") as f:
        tokens = f.read().replace(";", " ").replace(",", ".").split()
    values = []
    for t in tokens:
        try:
            values.append(float(t))
        except ValueError:
            pass  # skip headers etc.
    return np.asarray(values, dtype=float)


def divider_to_resistance(v_meas, v_supply, r_fixed):
    """R_DMS from the voltage across the lower (fixed) resistor."""
    v = np.where(v_meas > 0, v_meas, np.nan)  # avoid division by zero
    return r_fixed * (v_supply - v) / v


def analyze(path, v_supply, r_fixed, fs, baseline_n):
    v = read_voltage(path)
    if v.size == 0:
        print(f"[skipped] {os.path.basename(path)}: file contains no measurement values.")
        return None
    if np.nanmax(v) >= v_supply:
        print(f"[warning] {os.path.basename(path)}: measured voltage >= V_SUPPLY "
              f"({np.nanmax(v):.3f} V >= {v_supply} V) -> check V_SUPPLY!")

    r = divider_to_resistance(v, v_supply, r_fixed)
    n0 = max(1, min(baseline_n, r.size))
    r0 = np.nanmean(r[:n0])
    rel = (r - r0) / r0 * 100.0  # in %

    t = np.arange(v.size) / fs  # time axis in seconds
    i_min, i_max = int(np.nanargmin(r)), int(np.nanargmax(r))

    res = {
        "file": os.path.basename(path),
        "samples": v.size,
        "V_min_V": np.nanmin(v),
        "V_max_V": np.nanmax(v),
        "R0_Ohm": r0,
        "R_min_Ohm": r[i_min],
        "R_max_Ohm": r[i_max],
        "R_span_Ohm": r[i_max] - r[i_min],
        "R_mean_Ohm": np.nanmean(r),
        "R_std_Ohm": np.nanstd(r),
        "dR_R0_min_%": np.nanmin(rel),
        "dR_R0_max_%": np.nanmax(rel),
        "dR_R0_span_%": np.nanmax(rel) - np.nanmin(rel),
        "dR_R0_max_abs_%": np.nanmax(np.abs(rel)),
    }
    return res, t, v, r, rel, n0, i_min, i_max


def plot(path, data, fs, show):
    import matplotlib.pyplot as plt

    res, t, v, r, rel, n0, i_min, i_max = data
    xlabel = "Time in s"
    fig, ax = plt.subplots(3, 1, figsize=(10, 9), sharex=True)
    fig.suptitle(res["file"])

    ax[0].plot(t, v, lw=0.8)
    ax[0].set_ylabel("V_meas (across 10 kΩ) in V")
    ax[0].grid(alpha=0.3)

    ax[1].plot(t, r, lw=0.8, label="R_DMS")
    ax[1].axhline(res["R0_Ohm"], color="gray", ls="--", lw=0.8,
                  label=f"R0 = {res['R0_Ohm']:.0f} Ω")
    ax[1].axvspan(t[0], t[n0 - 1], color="gray", alpha=0.15, label="Baseline")
    ax[1].plot(t[i_max], r[i_max], "r^", label=f"max = {res['R_max_Ohm']:.0f} Ω")
    ax[1].plot(t[i_min], r[i_min], "gv", label=f"min = {res['R_min_Ohm']:.0f} Ω")
    ax[1].set_ylabel("R_DMS in Ω")
    ax[1].set_title(f"Span = {res['R_span_Ohm']:.0f} Ω", fontsize=10)
    ax[1].legend(loc="best", fontsize=8)
    ax[1].grid(alpha=0.3)

    ax[2].plot(t, rel, lw=0.8, color="tab:orange")
    ax[2].axhline(0, color="gray", lw=0.8)
    ax[2].set_ylabel("ΔR / R0 in %")
    ax[2].set_xlabel(xlabel)
    ax[2].set_title(f"max |ΔR/R0| = {res['dR_R0_max_abs_%']:.2f} %  "
                    f"(min {res['dR_R0_min_%']:.2f} %, max {res['dR_R0_max_%']:.2f} %)",
                    fontsize=10)
    ax[2].grid(alpha=0.3)

    fig.tight_layout()
    out = os.path.splitext(path)[0] + "_plot.png"
    fig.savefig(out, dpi=150)
    print(f"  Plot saved: {os.path.basename(out)}")
    if show:
        plt.show()
    plt.close(fig)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="*", help="CSV files (default: dms_*_test_1.csv)")
    ap.add_argument("--vsupply", type=float, default=V_SUPPLY, help="supply voltage in V")
    ap.add_argument("--rfixed", type=float, default=R_FIXED, help="fixed resistor in Ohm")
    ap.add_argument("--fs", type=float, default=FS, help="sampling rate in Hz (samples per second)")
    ap.add_argument("--baseline", type=int, default=BASELINE_N,
                    help="number of initial samples used for R0")
    ap.add_argument("--no-show", action="store_true", help="only save plots, do not show them")
    args = ap.parse_args()

    if args.no_show:
        import matplotlib
        matplotlib.use("Agg")

    files = args.files or sorted(glob.glob(os.path.join(here, PATTERN)))
    if not files:
        sys.exit("No CSV files found.")

    print(f"V_SUPPLY = {args.vsupply} V, R_FIXED = {args.rfixed:.0f} Ω, "
          f"fs = {args.fs} Hz, baseline = first {args.baseline} samples\n")
    if args.fs == FS:
        print("[note] using the default sampling rate; pass --fs or edit FS "
              "so the time axis is correct.\n")
    rows = []
    for f in files:
        print(f"Evaluating: {os.path.basename(f)}")
        data = analyze(f, args.vsupply, args.rfixed, args.fs, args.baseline)
        if data is None:
            continue
        res = data[0]
        rows.append(res)
        print(f"  R_min = {res['R_min_Ohm']:.1f} Ω | R_max = {res['R_max_Ohm']:.1f} Ω | "
              f"span = {res['R_span_Ohm']:.1f} Ω")
        print(f"  R0 = {res['R0_Ohm']:.1f} Ω | max |ΔR/R0| = {res['dR_R0_max_abs_%']:.2f} % "
              f"(min {res['dR_R0_min_%']:.2f} %, max {res['dR_R0_max_%']:.2f} %)")
        plot(f, data, args.fs, show=not args.no_show)

    if rows:
        out = os.path.join(here, "test_1_summary.csv")
        pd.DataFrame(rows).to_csv(out, index=False, float_format="%.4f")
        print(f"\nSummary saved: {os.path.basename(out)}")


if __name__ == "__main__":
    main()
