#!/usr/bin/env python3
"""QQQ chart set, drawn by script from saved files only (never by hand).
Rebuild (repo root): .venv/bin/python -I AGENTS/QUBE/collection/charts/2026-12-02/draw.py [--prices <csv>] [--marks <tsv>] [--fill-close YYYY-MM-DD=PRICE]
Inputs: A1's yahoo_QQQ.csv (unadjusted daily) and workbook/CHART_MARKS.tsv. Draws ONLY ledger markings, each labelled
with its ID; averages are 20/50/200-day simple averages of closes. Writes qqq_daily_1y.png, qqq_weekly_5y.png and
inputs.txt (sha256 of every input). Default fill: the 12/02 close 666.26 (vendor quote at 16:00 ET; the bar was blank).
"""
import sys, re, hashlib, pathlib
import pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
HERE = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in HERE.parents if (p / ".git").exists())
arg = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
PX = pathlib.Path(arg("--prices", ROOT / "AGENTS/QUBE/collection/2026-12-02_A1_price-history/sources/yahoo_QQQ.csv"))
MK = pathlib.Path(arg("--marks", ROOT / "AGENTS/QUBE/workbook/CHART_MARKS.tsv"))
FILL = arg("--fill-close", "2026-12-02=666.26")
q = pd.read_csv(PX, index_col=0, parse_dates=True)
if FILL:
    d, v = FILL.split("="); 
    if pd.isna(q.loc[d, "Close"]): q.loc[d, "Close"] = float(v)
q = q.dropna(subset=["Close"])
for n in (20, 50, 200): q[f"sma{n}"] = q.Close.rolling(n).mean()
mk = pd.read_csv(MK, sep="\t", comment="#", dtype=str)
mk = mk[mk.ID.str.startswith("CM-") & mk.Status.str.startswith("OPEN")]
def band(r):
    if r.Kind == "gap":
        m = re.search(r"gap ([\d.]+)-([\d.]+)", r.Notes or ""); return float(m.group(1)), float(m.group(2))
    ps = [float(x) for x in re.findall(r"@([\d.]+)", r.Anchors)]; return min(ps), max(ps)
def draw(df, fname, title, vol_scale):
    fig, (a, b) = plt.subplots(2, 1, figsize=(14, 8.5), sharex=True, gridspec_kw={"height_ratios": [4, 1]})
    a.plot(df.index, df.Close, color="black", lw=1.1, label="QQQ close (unadjusted)")
    for n, col in ((20, "tab:blue"), (50, "tab:orange"), (200, "tab:red")):
        a.plot(df.index, df[f"sma{n}"], color=col, lw=0.9, label=f"{n}-day average")
    x0, x1 = df.index[0], df.index[-1]
    for _, r in mk.iterrows():
        if r.Kind == "average": continue
        lo, hi = band(r); col = {"high": "green", "low": "purple", "zone": "gray", "gap": "gold"}[r.Kind]
        if hi - lo < 0.01: a.axhline(lo, color=col, lw=0.9, ls="--")
        else: a.axhspan(lo, hi, color=col, alpha=0.18 if r.Kind == "zone" else 0.35)
        a.text(x1, (lo + hi) / 2, f" {r.ID} {r.Kind} {lo:g}" + (f"-{hi:g}" if hi - lo >= 0.01 else ""), fontsize=7, va="center", ha="left", color=col)
    a.set_title(title, fontsize=11); a.legend(loc="upper left", fontsize=8); a.grid(alpha=0.25)
    lo = df.Close.min() * 0.97; hi = df.Close.max() * 1.03; a.set_ylim(lo, hi)
    b.bar(df.index, df.Volume / vol_scale, color="steelblue", width=0.8 if "daily" in fname else 4)
    b.set_ylabel("volume (M)" if vol_scale == 1e6 else "weekly volume (M)"); b.grid(alpha=0.25)
    fig.text(0.01, 0.005, f"Source: Yahoo daily bars via yfinance (unadjusted), {PX.name}; markings: workbook/CHART_MARKS.tsv (OPEN rows; all drawn 2026-12-02, hindsight until tested). Last close {df.Close.iloc[-1]:.2f} on {df.index[-1].date()}.", fontsize=7)
    fig.tight_layout(rect=(0, 0.02, 0.9, 1)); fig.savefig(HERE / fname, dpi=110); plt.close(fig)
daily = q.iloc[-260:]
draw(daily, "qqq_daily_1y.png", f"QQQ daily, about 1 year to {daily.index[-1].date()}", 1e6)
w = q.resample("W-FRI").agg({"Close": "last", "Volume": "sum", "sma20": "last", "sma50": "last", "sma200": "last"}).dropna(subset=["Close"])
wk = w[w.index >= w.index[-1] - pd.DateOffset(years=5)]
draw(wk, "qqq_weekly_5y.png", f"QQQ weekly closes, 5 years to week of {wk.index[-1].date()} (averages are the DAILY 20/50/200-day, sampled weekly)", 1e6)
sha = lambda p: hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
(HERE / "inputs.txt").write_text(f"prices {PX.relative_to(ROOT)} sha256 {sha(PX)}\nmarks {MK.relative_to(ROOT)} sha256 {sha(MK)}\nfill {FILL}\n"
    f"qqq_daily_1y.png sha256 {sha(HERE/'qqq_daily_1y.png')}\nqqq_weekly_5y.png sha256 {sha(HERE/'qqq_weekly_5y.png')}\n")
print((HERE / "inputs.txt").read_text())
