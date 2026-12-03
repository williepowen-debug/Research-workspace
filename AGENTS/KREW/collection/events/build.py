#!/usr/bin/env python3
"""SET 3B event-day table, computed from saved files only (no network).

Run from the repository root:
    .venv/bin/python -I AGENTS/KREW/collection/events/build.py

Inputs: EVENT_DATES.tsv (built by build_dates.py from source/), and the SET2C Yahoo
files yahoo_KRE.csv / yahoo_SPY.csv (Adj Close, read-only).
Rule: AGENTS/KREW/collection/QUESTIONS.md § SET 3 / 3B (commit 11512196fe).
Output: EVENT_DAYS.tsv, and the printed log pasted into README.md.
"""
import csv
import hashlib
import pathlib
import statistics as st

from scipy.stats import mannwhitneyu

ROOT = pathlib.Path(__file__).resolve().parents[4]
HERE = pathlib.Path(__file__).resolve().parent
PX = ROOT / "AGENTS/KREW/collection/studies/2026-12-02_SET2C/source"
WIN_START, WIN_END = "2015-01-02", "2026-12-02"
CLASSES = ["PAYROLLS", "CPI", "FOMC", "JPM_EARN", "REGIONAL_PEAK"]
ALPHA, RATIO = 0.01, 1.25  # pre-stated: p < 0.01 (five classes, Bonferroni) AND median ratio >= 1.25


def load(sym):
    f = PX / f"yahoo_{sym}.csv"
    print(f"prices {f.name} sha256 {hashlib.sha256(f.read_bytes()).hexdigest()[:16]}")
    with f.open() as fh:
        rows = [(r["Date"], float(r["Adj Close"])) for r in csv.DictReader(fh) if r["Adj Close"]]
    out, prev = {}, None
    for d, c in rows:
        if prev is not None:
            out[d] = (c / prev - 1) * 100
        prev = c
    return out


def fmt(x, n=3):
    return f"{x:.{n}f}"


def main():
    kre, spy = load("KRE"), load("SPY")
    sessions = sorted(d for d in kre if WIN_START <= d <= WIN_END and d in spy)
    sset = set(sessions)
    print(f"window sessions with KRE and SPY returns: {len(sessions)} ({sessions[0]} to {sessions[-1]})")

    with (HERE / "EVENT_DATES.tsv").open() as fh:
        ev = list(csv.DictReader(fh, delimiter="\t"))
    days, dropped = {c: set() for c in CLASSES}, {c: [] for c in CLASSES}
    for r in ev:
        if r["confirmed"] not in ("CONFIRMED",) or not r["session_date"]:
            continue
        s = r["session_date"]
        if s > WIN_END or r["event_date"] > WIN_END:
            continue  # upcoming
        if s < WIN_START:
            continue
        if s in sset:
            days[r["class"]].add(s)
        else:
            dropped[r["class"]].append(s)

    in_any = set().union(*days.values())
    base = [d for d in sessions if d not in in_any]
    b_abs = [abs(kre[d]) for d in base]
    b_rel = [kre[d] - spy[d] for d in base]
    b_rabs = [abs(x) for x in b_rel]
    b_med, b_rmed = st.median(b_abs), st.median(b_rabs)

    cols = ["class", "count", "dropped_non_trading", "median_abs_kre_pct", "share_up", "top3",
            "median_kre_minus_spy", "mean_kre_minus_spy", "mannwhitney_p_abs", "ratio_median_abs_vs_base",
            "mannwhitney_p_rel_abs", "ratio_median_rel_abs_vs_base", "reading", "reading_rel"]
    out = []

    def top3(ds):
        t = sorted(ds, key=lambda d: -abs(kre[d]))[:3]
        return "; ".join(f"{d}: {kre[d]:+.2f}%" for d in t)

    for c in CLASSES:
        ds = sorted(days[c])
        a = [abs(kre[d]) for d in ds]
        rel = [kre[d] - spy[d] for d in ds]
        ra = [abs(x) for x in rel]
        p_abs = mannwhitneyu(a, b_abs, alternative="two-sided").pvalue
        p_rel = mannwhitneyu(ra, b_rabs, alternative="two-sided").pvalue
        r_abs, r_rel = st.median(a) / b_med, st.median(ra) / b_rmed
        read = "DIFFERS" if (p_abs < ALPHA and r_abs >= RATIO) else "NO DIFFERENCE THE SAMPLE SUPPORTS"
        read_r = "DIFFERS" if (p_rel < ALPHA and r_rel >= RATIO) else "NO DIFFERENCE THE SAMPLE SUPPORTS"
        out.append([c, len(ds), len(dropped[c]), fmt(st.median(a)), fmt(sum(x > 0 for x in (kre[d] for d in ds)) / len(ds)),
                    top3(ds), fmt(st.median(rel)), fmt(st.mean(rel)), f"{p_abs:.2g}", fmt(r_abs, 2),
                    f"{p_rel:.2g}", fmt(r_rel, 2), read, read_r])
    out.append(["BASELINE", len(base), 0, fmt(b_med), fmt(sum(kre[d] > 0 for d in base) / len(base)), top3(base),
                fmt(st.median(b_rel)), fmt(st.mean(b_rel)), "", "1.00", "", "1.00", "", ""])

    with (HERE / "EVENT_DAYS.tsv").open("w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(cols)
        w.writerows(out)

    print("\nEVENT_DAYS (KRE adjusted close-to-close, percent; rel = KRE minus SPY, percentage points)")
    for r in [cols] + out:
        print(" | ".join(str(x) for x in r))
    print(f"\nbaseline median |KRE-SPY|: {b_rmed:.3f}")
    print("\ndropped (event session not a trading day in the price file):")
    for c in CLASSES:
        print(f"  {c}: {len(dropped[c])} {sorted(dropped[c])}")
    print("\noverlap: sessions shared between classes")
    for i, a_ in enumerate(CLASSES):
        for b_ in CLASSES[i + 1:]:
            n = len(days[a_] & days[b_])
            if n:
                print(f"  {a_} & {b_}: {n}")
    print(f"sessions in at least one class: {len(in_any)}; baseline sessions: {len(base)}")

    # sensitivity (not the pre-stated test): PAYROLLS/CPI without any date in a multi-date FRED month
    print("\nsensitivity (descriptive, not the rule): PAYROLLS/CPI without any date in a multi-date FRED month")
    for c in ("PAYROLLS", "CPI"):
        extra = {r["session_date"] for r in ev if r["class"] == c and "MULTI-DATE MONTH" in r["notes"]}
        ds = sorted(d for d in days[c] if d not in extra)
        a = [abs(kre[d]) for d in ds]
        p = mannwhitneyu(a, b_abs, alternative="two-sided").pvalue
        print(f"  {c}: n={len(ds)} (removed {len(days[c]) - len(ds)}), median |KRE| {st.median(a):.3f}, "
              f"ratio {st.median(a) / b_med:.2f}, p {p:.2g}")


if __name__ == "__main__":
    main()
