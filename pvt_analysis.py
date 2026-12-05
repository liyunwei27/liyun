"""
HCI Assignment 3 - Task 1: PVT-B data analysis
Usage:  python pvt_analysis.py pvtb.data.2026-xxxx.txt

PsyToolkit pvtb data file: one line per trial, whitespace-separated
  col 1  trial count
  col 2  outcome: 1 = correct, 2 = too early, 3 = too slow (lapse; RT still recorded), 0 = too early (1-100 ms)
  col 3  random delay (ISI, ms)
  col 4  total time elapsed (ms)
  col 5  RT from trial start (ms)
  col 6  RT from counter onset (ms; 0 if responded too early)
  col 7-10  running average RT, trial count, lapses, commissions
"""
import sys
import math
import numpy as np

FALSE_START_MS = 100   # RT < 100 ms  -> false start (assignment handout)
LAPSE_MS = 500         # RT >= 500 ms -> lapse (assignment handout; lecture slide says > 500)


def load(path):
    rows = []
    with open(path, encoding="utf-8", errors="ignore") as f:
        for line in f:
            parts = line.split()
            try:
                nums = [float(p) for p in parts]
            except ValueError:
                continue            # skip headers / comments
            if len(nums) >= 6:
                rows.append(nums)
    if not rows:
        sys.exit("No valid data lines found. Check the file format.")
    return np.array(rows)


def mean_recip_of(rts_ms):
    return float(np.mean(1000.0 / rts_ms)) if len(rts_ms) else float("nan")


def analyse(data):
    outcome = data[:, 1].astype(int)
    rt = data[:, 5]

    total = len(data)
    false_start = (outcome == 0) | (outcome == 2) | ((rt > 0) & (rt < FALSE_START_MS))
    # code 3 = too slow; PsyToolkit still records its RT. Only a missing RT (or >= 30 s) is a true timeout.
    timeout = (outcome == 3) & ((rt <= 0) | (rt >= 30000))
    responded = ~false_start & ~timeout & (rt > 0)       # stimulus seen and responded
    rts = rt[responded]

    lapse = responded & (rt >= LAPSE_MS)
    n_lapses = int(lapse.sum() + timeout.sum())          # timeouts are also lapses
    n_false = int(false_start.sum())
    n_valid_stimuli = int(responded.sum() + timeout.sum())
    n_valid_trials = int((responded & ~lapse).sum())      # 100 <= RT < 500

    recip = 1000.0 / rts                                  # 1/s
    k = max(1, int(round(0.10 * len(rts))))
    rts_sorted = np.sort(rts)

    basic = {
        "Total trials": total,
        "Valid trials (100 <= RT < 500 ms)": n_valid_trials,
        "Error trials - false starts (RT < 100 ms)": n_false,
        "Error trials - lapses (RT >= 500 ms, incl. timeouts)": n_lapses,
    }
    metrics = {
        "1/RT (1/s)": mean_recip_of(rts),
        "1/RT500 (1/s)": mean_recip_of(rts[rts < LAPSE_MS]),
        "1/RT variability, P90-P10 (1/s)": float(np.percentile(recip, 90) - np.percentile(recip, 10)),
        "Fastest 10% 1/RT (1/s)": mean_recip_of(rts_sorted[:k]),
        "Slowest 10% 1/RT (1/s)": mean_recip_of(rts_sorted[-k:]),
        "Lapses, sqrt(x)+sqrt(x+1)": math.sqrt(n_lapses) + math.sqrt(n_lapses + 1),
        "False RT (%)": 100.0 * n_false / n_valid_stimuli if n_valid_stimuli else float("nan"),
    }
    extra = {
        "Raw lapse count": n_lapses,
        "Mean RT (ms), for reference": float(np.mean(rts)),
        "Median RT (ms), for reference": float(np.median(rts)),
        "Trials used for 10% metrics": k,
    }
    return basic, metrics, extra


def show(title, d):
    print(f"\n{title}")
    print("-" * 62)
    for name, v in d.items():
        val = f"{v:.3f}" if isinstance(v, float) else str(v)
        print(f"{name:<50}{val:>12}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python pvt_analysis.py pvtb.data.2026-xxxx.txt")
    basic, metrics, extra = analyse(load(sys.argv[1]))
    show("Table 1. Basic trial statistics", basic)
    show("Table 2. Seven standard PVT metrics", metrics)
    show("Supplementary", extra)
