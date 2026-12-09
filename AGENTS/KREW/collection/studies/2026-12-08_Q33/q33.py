"""Q33 (defined in collection/QUESTIONS.md, commit b5893028bb, before any outcome): does KRE's share count track its short position?
Reads 2026-12-04_short-interest-peers/source/ in place. Run: .venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-08_Q33/q33.py"""
import json, pathlib, numpy as np, pandas as pd
from scipy.stats import spearmanr, pearsonr
HERE = pathlib.Path(__file__).resolve().parent
S = HERE.parent.parent / "2026-12-04_short-interest-peers" / "source"
TICKERS = ["KRE","KBE","SPY","XBI","XHB","XLE","XLF","XLI","XLK","XLP","XLV","XLY","XME","XOP","XRT"]
out = []
def say(s=""): print(s); out.append(s)

def load(t):
    si = pd.DataFrame(json.loads((S / f"finra_si_{t}.json").read_text()))
    si["settlementDate"] = pd.to_datetime(si.settlementDate)
    si = si.sort_values("settlementDate").drop_duplicates("settlementDate", keep="last")[["settlementDate","currentShortPositionQuantity"]]
    nh = pd.read_excel(S / f"navhist_{t}.xlsx", header=3).iloc[:, :4]; nh.columns = ["Date","NAV","Shares","TNA"]
    nh["Date"] = pd.to_datetime(nh.Date, format="%d-%b-%Y", errors="coerce"); nh = nh.dropna(subset=["Date","Shares"]).sort_values("Date").reset_index(drop=True)
    return si, nh

def pairs(si, nh, shift=0):
    pos = {d: i for i, d in enumerate(nh.Date)}
    rows = []
    for d, q in zip(si.settlementDate, si.currentShortPositionQuantity):
        if d in pos and 0 <= pos[d] + shift < len(nh):
            rows.append((d, float(q), float(nh.Shares.iloc[pos[d] + shift])))
    m = pd.DataFrame(rows, columns=["date","SI","SO"]).set_index("date")
    d = m.diff().dropna(); d.columns = ["dSI","dSO"]
    return m, d

def fit(d):
    """OLS of dSO on dSI with intercept; Newey-West (Bartlett, 2 lags) t for the slope; numpy only."""
    x = d.dSI.values.astype(float); y = d.dSO.values.astype(float); n = len(y)
    X = np.column_stack([np.ones(n), x]); XtXi = np.linalg.inv(X.T @ X); b = XtXi @ X.T @ y; e = y - X @ b
    s2 = e @ e / (n - 2); t = b[1] / np.sqrt(s2 * XtXi[1, 1])
    Xe = X * e[:, None]; Sm = Xe.T @ Xe
    for L in (1, 2):
        w = 1 - L / 3; G = Xe[L:].T @ Xe[:-L]; Sm += w * (G + G.T)
    V = XtXi @ Sm @ XtXi; t_nw = b[1] / np.sqrt(V[1, 1])
    r2 = 1 - (e @ e) / ((y - y.mean()) @ (y - y.mean()))
    return dict(n=n, slope=b[1], t=t, t_nw=t_nw, r2=r2, pear=pearsonr(x, y)[0], spear=spearmanr(x, y)[0])

def fmt(f): return (f"n {f['n']}, slope {f['slope']:+.3f} shares out per share short, t {f['t']:+.2f} (Newey-West {f['t_nw']:+.2f}), "
                    f"R2 {f['r2']:.3f}, Pearson {f['pear']:+.3f}, Spearman {f['spear']:+.3f}")

si, nh = load("KRE"); m, d = pairs(si, nh)
say(f"Q33 run. KRE: {len(m)} of {len(si)} settlement dates have a State Street row on the exact date; {len(d)} changes ({m.index.min().date()} to {m.index.max().date()}).")
say(f"Levels (description only, both trend): correlation of shares short with shares outstanding {m.SI.corr(m.SO):+.3f}")
A = fit(d); say("Measure A, KRE, all: " + fmt(A))
mid = d.index[len(d)//2]
H1, H2 = fit(d[d.index < mid]), fit(d[d.index >= mid])
say(f"  first half (to {mid.date()}): " + fmt(H1)); say(f"  second half (from {mid.date()}): " + fmt(H2))
sis, nhs = load("SPY"); ms, ds = pairs(sis, nhs); P = fit(ds)
say(f"Placebo SPY: {len(ms)} of {len(sis)} dates. " + fmt(P))

c1 = A["slope"] > 0 and A["t_nw"] >= 3
halves_pos = H1["slope"] > 0 and H2["slope"] > 0
mostly = c1 and A["r2"] >= 0.50 and halves_pos and H1["r2"] >= 0.25 and H2["r2"] >= 0.25
spy_hit = P["r2"] >= 0.10 and P["t_nw"] >= 3
if mostly and spy_hit: label = "NOT SPECIFIC"
elif mostly: label = "MOSTLY READS THE SHORT POSITION"
elif c1 and 0.10 <= A["r2"] < 0.50 and halves_pos: label = "PARTLY"
elif (not c1) or A["r2"] < 0.10: label = "NO LINK"
else: label = "PARTLY NOT MET (bar conditions split; see figures)"
say(f"LABEL: {label}  [(1) slope>0 & NW t>=3: {c1}; (2) R2>=0.50: {A['r2']>=0.50}; (3) halves positive: {halves_pos}, R2 {H1['r2']:.3f} / {H2['r2']:.3f}; (4) SPY R2 {P['r2']:.3f}, NW t {P['t_nw']:+.2f}]")

# Measure B
def events(d, low=True):
    q = d.dSO.quantile(0.10 if low else 0.90)
    ev = d[d.dSO <= q] if low else d[d.dSO >= q]
    size = ev.dSO.abs().median(); rest = d.drop(ev.index)
    if low:
        hit = (ev.dSI < 0) & (ev.dSI.abs() >= 0.5 * ev.dSO.abs()); base = ((rest.dSI < 0) & (rest.dSI.abs() >= 0.5 * size)).mean()
    else:
        hit = (ev.dSI > 0) & (ev.dSI.abs() >= 0.5 * ev.dSO.abs()); base = ((rest.dSI > 0) & (rest.dSI.abs() >= 0.5 * size)).mean()
    return ev.assign(ratio=ev.dSI / ev.dSO, hit=hit), int(hit.sum()), len(ev), base, size
for low in (True, False):
    ev, k, n, base, size = events(d, low)
    say(f"Measure B, largest {'falls' if low else 'rises'} in shares outstanding (lowest/highest 10%, n {n}, median size {size/1e6:.2f}M): "
        f"shares short {'fell' if low else 'rose'} by 50%+ of the share move in {k} of {n} ({k/n:.0%}); other intervals, same test at the median size: {base:.0%}")
    for dt_, r in ev.iterrows():
        say(f"    {dt_.date()}  dSO {r.dSO/1e6:+7.2f}M  dSI {r.dSI/1e6:+7.2f}M  ratio {r.ratio:+.2f}  {'HIT' if r.hit else ''}")
    ev.to_csv(HERE / f"events_{'falls' if low else 'rises'}.csv")

say("Descriptive: KRE R2 with shares outstanding shifted k navhist rows (negative = earlier count):")
for k in range(-3, 4):
    _, dk = pairs(si, nh, k); f = fit(dk); say(f"    shift {k:+d}: n {f['n']}, slope {f['slope']:+.3f}, NW t {f['t_nw']:+.2f}, R2 {f['r2']:.3f}")
say("Descriptive: Measure A across the 15 funds held, beside median short interest as % of shares:")
rows = []
for t in TICKERS:
    a, b = load(t); mm, dd = pairs(a, b)
    if len(dd) < 20: say(f"    {t}: {len(dd)} changes, skipped"); continue
    f = fit(dd); rows.append((t, (mm.SI / mm.SO).median() * 100, f["n"], f["slope"], f["t_nw"], f["r2"]))
G = pd.DataFrame(rows, columns=["fund","median_SI_pct","n","slope","t_nw","r2"]).sort_values("median_SI_pct", ascending=False)
for r in G.itertuples(): say(f"    {r.fund:4s} median SI {r.median_SI_pct:6.1f}%  n {r.n}  slope {r.slope:+.3f}  NW t {r.t_nw:+.2f}  R2 {r.r2:.3f}")
say(f"    Spearman across funds, median SI% vs R2: {spearmanr(G.median_SI_pct, G.r2)[0]:+.2f} (15 funds, descriptive)")
G.to_csv(HERE / "funds.csv", index=False); d.to_csv(HERE / "kre_changes.csv")
(HERE / "RESULT.txt").write_text("\n".join(out) + "\n")
