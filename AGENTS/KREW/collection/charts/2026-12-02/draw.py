#!/usr/bin/env python3
"""KRE chart set, drawn by script from saved files only (never by hand).
Rebuild (repo root): .venv/bin/python -I AGENTS/KREW/collection/charts/2026-12-02/draw.py [--prices <csv>] [--marks <tsv>] [--fill-close YYYY-MM-DD=PRICE]
Inputs: A1's yahoo_daily_full.csv (multi-ticker, unadjusted Close) and workbook/CHART_MARKS.tsv. Draws ONLY OPEN ledger markings, labelled with
their IDs, plus other desks' levels labelled with owner and date (HENRY bands, REGINALD REG-T-01). Averages: 20/50/200-day simple averages of closes.
Default fill: 12/02 close 68.45 (vendor quote, regularMarketTime 16:00 ET; the 12/02 bar was not in the saved file)."""
import sys, re, hashlib, pathlib
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
HERE = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in HERE.parents if (p / ".git").exists())
arg = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
PX = pathlib.Path(arg("--prices", ROOT / "AGENTS/KREW/collection/2026-12-02_price-history/source/yahoo_daily_full.csv"))
MK = pathlib.Path(arg("--marks", ROOT / "AGENTS/KREW/workbook/CHART_MARKS.tsv"))
FILL = arg("--fill-close", "2026-12-02=68.45")
raw = pd.read_csv(PX, header=[0, 1], index_col=0, parse_dates=True)
q = pd.DataFrame({"Close": raw["Close"]["KRE"], "Volume": raw["Volume"]["KRE"]})
if FILL:
    d, v = FILL.split("="); d = pd.Timestamp(d)
    if d not in q.index or pd.isna(q.loc[d, "Close"]): q.loc[d, ["Close", "Volume"]] = [float(v), np.nan]
q = q.dropna(subset=["Close"]).sort_index()
for n in (20, 50, 200): q[f"sma{n}"] = q.Close.rolling(n).mean()
mk = pd.read_csv(MK, sep="\t", comment="#", dtype=str)
mk = mk[mk.ID.str.startswith("CM-") & mk.Status.str.startswith("OPEN")]
OWNER = [(65, "HENRY band <65 (HENRY STATUS 12/02)"), (62, "HENRY band <62 (HENRY STATUS 12/02)"), (60, "HENRY band <60 · REGINALD REG-T-01 <60 (12/02)")]
anchors = lambda r: [(pd.Timestamp(a.split("@")[0]), float(a.split("@")[1])) for a in r.Anchors.split("; ")]
def place(labels, lo, hi, minsep):
    labels = sorted(labels, key=lambda t: t[0]); out = []; last = -1e9
    for y, txt, col in labels:
        yy = max(y, last + minsep); out.append((yy, y, txt, col)); last = yy
    return out
def draw(df, fname, title, weekly):
    fig, (a, b) = plt.subplots(2, 1, figsize=(14, 8.5), sharex=True, gridspec_kw={"height_ratios": [4, 1]})
    a.plot(df.index, df.Close, color="black", lw=1.1, label="KRE close (unadjusted)")
    for n, col in ((20, "tab:blue"), (50, "tab:orange"), (200, "tab:red")):
        a.plot(df.index, df[f"sma{n}"], color=col, lw=0.9, label=f"{n}-day average")
    x0, x1 = df.index[0], df.index[-1]; ylo = df.Close.min() * 0.95; yhi = df.Close.max() * 1.04
    labels = []
    for _, r in mk.iterrows():
        ps = anchors(r); col = {"high": "green", "low": "purple", "zone": "gray", "trend line": "teal"}.get(r.Kind, "gold")
        if r.Kind == "trend line":
            (t0, p0), (t1, p1) = ps[0], ps[-1]; idx = q.index
            i0, i1 = idx.get_loc(t0), idx.get_loc(t1); slope = (p1 - p0) / (i1 - i0)
            xs = idx[i0:]; ys = p0 + slope * (np.arange(len(xs)))
            m = xs >= x0
            if m.any(): a.plot(xs[m], ys[m], color=col, lw=1, ls="-."); labels.append((ys[-1], f"{r.ID} trend {ys[-1]:.2f} on {xs[-1].date()}", col))
            continue
        lo, hi = min(p for _, p in ps), max(p for _, p in ps)
        if hi < ylo or lo > yhi: continue
        if hi - lo < 0.02: a.axhline(lo, color=col, lw=0.9, ls="--")
        else: a.axhspan(lo, hi, color=col, alpha=0.22)
        labels.append(((lo + hi) / 2, f"{r.ID} {r.Kind} {lo:g}" + (f"-{hi:g}" if hi - lo >= 0.02 else ""), col))
    for lvl, txt in OWNER:
        if ylo <= lvl <= yhi: a.axhline(lvl, color="firebrick", lw=0.7, ls=":"); labels.append((lvl, txt, "firebrick"))
    a.set_ylim(ylo, yhi)
    for yy, y, txt, col in place(labels, ylo, yhi, (yhi - ylo) * 0.03):
        a.annotate(txt, xy=(1.0, y), xycoords=("axes fraction", "data"), xytext=(1.015, yy), textcoords=("axes fraction", "data"), fontsize=7, va="center", ha="left", color=col, annotation_clip=False,
                   arrowprops=dict(arrowstyle="-", color=col, lw=0.5) if abs(yy - y) > 1e-9 else None)
    a.set_title(title, fontsize=11); a.legend(loc="upper left", fontsize=8); a.grid(alpha=0.25)
    b.bar(df.index, df.Volume / 1e6, color="steelblue", width=4 if weekly else 0.8)
    b.set_ylabel("weekly volume (M)" if weekly else "volume (M)"); b.grid(alpha=0.25)
    fig.text(0.01, 0.005, f"Source: Yahoo daily bars via yfinance (unadjusted), {PX.name}; 12/02 close {FILL} from the vendor quote.\nMarkings: workbook/CHART_MARKS.tsv (OPEN rows, drawn 2026-12-02, hindsight until tested); dotted red = other desks' levels. Last close {df.Close.iloc[-1]:.2f} on {df.index[-1].date()}.", fontsize=7)
    fig.tight_layout(rect=(0, 0.035, 0.78, 1)); fig.savefig(HERE / fname, dpi=110); plt.close(fig)
daily = q.iloc[-260:]
draw(daily, "kre_daily_1y.png", f"KRE daily, about 1 year to {daily.index[-1].date()}", False)
w = q.resample("W-FRI").agg({"Close": "last", "Volume": "sum", "sma20": "last", "sma50": "last", "sma200": "last"}).dropna(subset=["Close"])
wk = w[w.index >= w.index[-1] - pd.DateOffset(years=5)]
wk.index = wk.index[:-1].append(pd.DatetimeIndex([q.index[-1]]))  # partial last week: stamp it with the real last date, not the coming Friday
draw(wk, "kre_weekly_5y.png", f"KRE weekly closes, 5 years to {wk.index[-1].date()} (last week partial) (averages are the DAILY 20/50/200-day, sampled weekly)", True)
sha = lambda p: hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
(HERE / "inputs.txt").write_text(f"prices {PX.relative_to(ROOT)} sha256 {sha(PX)}\nmarks {MK.relative_to(ROOT)} sha256 {sha(MK)}\nfill {FILL}\n"
    f"kre_daily_1y.png sha256 {sha(HERE/'kre_daily_1y.png')}\nkre_weekly_5y.png sha256 {sha(HERE/'kre_weekly_5y.png')}\n")
print((HERE / "inputs.txt").read_text())
print("sma20/50/200 on last day:", {n: round(q[f'sma{n}'].iloc[-1], 2) for n in (20, 50, 200)})
