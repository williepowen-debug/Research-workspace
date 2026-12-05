"""Q31 (defined in collection/QUESTIONS.md, commit 019b9f1405, BEFORE this run): slow trend readings and deep further falls.
S1 Ken French Banks EW daily 1926-2026 (DEWEY folder, read only); S2 KRE total return (Yahoo closes + dividends), descriptive.
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-04_Q31/run.py"""
import pathlib, importlib.util, math, numpy as np, pandas as pd
D = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in D.parents if (p / ".git").exists())
spec = importlib.util.spec_from_file_location("dewey_build", ROOT / "AGENTS/DEWEY/research/2026-12-03_bank-portfolio-long-history/build.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
ew = m.load_ff()["EW"]; s = pd.Series({d: r for d, r in ew}); s.index = pd.to_datetime(s.index, format="%Y%m%d"); s = s.sort_index().astype(float)
S1 = (1 + s).cumprod()
k = pd.read_csv(ROOT / "AGENTS/KREW/collection/prices/KRE.csv", index_col=0, parse_dates=True)
S2 = ((k.Close + k.Dividends.fillna(0)) / k.Close.shift()).fillna(1).cumprod()
out = []; P = lambda *a: out.append(" ".join(str(x) for x in a))
def table(lvl):
    v = lvl.values; n = len(v); pos = pd.Series(np.arange(n), index=lvl.index)
    me = pos.groupby([lvl.index.year, lvl.index.month]).last().values  # position of each month-end
    rows = []
    for j, i in enumerate(me):
        if j < 12: continue
        x = v[i]; t12 = x < v[me[j - 12]]; ma10 = x < np.mean([v[me[q]] for q in range(j - 9, j + 1)])
        r = {"date": lvl.index[i], "T12": t12, "MA10": ma10, "BOTH": t12 and ma10}
        if i + 21 < n:
            w = v[i + 1:i + 22]; r["A105"] = w.min() <= x * (1 - 0.105); r["A3"] = w.min() <= x * 0.97; r["R21"] = v[i + 21] / x - 1
        if i + 63 < n:
            w = v[i + 1:i + 64]; r["B10_63"] = w.min() <= x * 0.90; r["R63"] = v[i + 63] / x - 1
        rows.append(r)
    T = pd.DataFrame(rows).set_index("date")
    for c in ("A105", "A3", "B10_63", "R21", "R63"): T[c] = T[c].astype(float)  # bug fix 21:2x ET: object-dtype numpy bools summed by OR, so every count read 1
    for c in ("T12", "MA10", "BOTH"): T[c] = T[c].astype(bool)
    return T
def z2(h1, n1, h0, n0):
    p = (h1 + h0) / (n1 + n0); se = math.sqrt(p * (1 - p) * (1 / n1 + 1 / n0)) if 0 < p < 1 else float("nan")
    return (h1 / n1 - h0 / n0) / se if se == se and se > 0 else float("nan")
def runs(flag): f = flag.astype(int).values; return int(((f[1:] == 1) & (f[:-1] == 0)).sum() + (f[0] == 1))
def grade(T, name, reading):
    t = T.dropna(subset=["A105"]); d = t[t[reading]]; o = t[~t[reading]]
    h1, n1, h0, n0 = int(d.A105.sum()), len(d), int(o.A105.sum()), len(o)
    diff = h1 / n1 - h0 / n0 if n1 else float("nan"); z = z2(h1, n1, h0, n0) if n1 and n0 else float("nan")
    H = t[t.index >= "1990-01-01"]; hd = H[H[reading]]; ho = H[~H[reading]]
    hh1, hn1, hh0, hn0 = int(hd.A105.sum()), len(hd), int(ho.A105.sum()), len(ho)
    hdiff = hh1 / hn1 - hh0 / hn0 if hn1 else float("nan")
    if n1 < 30: lab = "TOO FEW TO SAY"
    elif abs(z) < 2: lab = "NO EDGE"
    elif z >= 3 and hn1 >= 10 and hdiff == hdiff and np.sign(hdiff) == np.sign(diff) and abs(hdiff) >= abs(diff) / 2: lab = "TESTED, INFORMATIVE"
    else: lab = "INCONCLUSIVE"
    P(f"\n[{name}] {reading} DOWN vs other month-ends, primary = close 10.5%+ below within 21 sessions")
    P(f"  pooled {t.index[0].date()} to {t.index[-1].date()}: DOWN {h1}/{n1} = {100*h1/n1:.1f}% (runs {runs(t[reading])}) vs other {h0}/{n0} = {100*h0/n0:.1f}%; diff {100*diff:+.1f} pts; z {z:+.2f}")
    P(f"  held back 1990-01 on: DOWN {hh1}/{hn1} = {100*hh1/max(hn1,1):.1f}% vs other {hh0}/{hn0} = {100*hh0/max(hn0,1):.1f}%; diff {100*hdiff:+.1f} pts (half of pooled = {50*diff:+.1f})")
    if hn1 and hh0 and hn0 - hh0 and hn1 - hh1:
        orr = (hh1 / (hn1 - hh1)) / (hh0 / (hn0 - hh0)); P(f"  held-back odds ratio {orr:.2f}")
    if lab == "TESTED, INFORMATIVE":  # fragility: one hit fewer in the DOWN arm, pooled
        zf = z2(h1 - 1, n1, h0, n0); P(f"  fragility: one DOWN hit removed -> z {zf:+.2f} ({'FRAGILE' if zf < 3 else 'not fragile'})")
    P(f"  LABEL: {lab}")
    for col, lab2 in (("A3", "3% within 21"), ("B10_63", "10% within 63")):
        tt = T.dropna(subset=[col]); a = tt[tt[reading]][col]; b = tt[~tt[reading]][col]
        P(f"  descriptive {lab2}: DOWN {100*a.mean():.1f}% ({len(a)}) vs other {100*b.mean():.1f}% ({len(b)})")
    for col in ("R21", "R63"):
        tt = T.dropna(subset=[col]); allm = tt[col].mean(); a = tt[tt[reading]][col]
        P(f"  descriptive {col} minus all-month mean: DOWN {100*(a.mean()-allm):+.2f} pts (median DOWN {100*a.median():+.2f}%, all {100*tt[col].median():+.2f}%)")
    return lab
T1 = table(S1); T2 = table(S2)
P("Q31 run", pd.Timestamp.now(tz="America/New_York").strftime("%Y-%m-%d %H:%M %Z"), "| definition commit 019b9f1405")
P(f"S1 Banks EW: {S1.index[0].date()} to {S1.index[-1].date()}; month-ends with a reading {len(T1)}; with a complete 21-session window {T1.A105.notna().sum()}")
P(f"S2 KRE TR: {S2.index[0].date()} to {S2.index[-1].date()}; month-ends with a reading {len(T2)}; complete windows {T2.A105.notna().sum()}")
P("Unconditional primary rate, S1:", f"{100*T1.A105.dropna().mean():.1f}%", "| S2:", f"{100*T2.A105.dropna().mean():.1f}%")
labels = {}
for rd in ("MA10", "T12", "BOTH"): labels[rd] = grade(T1, "S1 banks", rd)
P("\n--- S2 KRE, descriptive only ---")
for rd in ("MA10", "T12", "BOTH"): grade(T2, "S2 KRE", rd)
P("\nCurrent state: S1 last month-end", T1.index[-1].date(), dict(T1.iloc[-1][["T12", "MA10", "BOTH"]]), "| S2 last month-end", T2.index[-1].date(), dict(T2.iloc[-1][["T12", "MA10", "BOTH"]]))
P("LABELS (S1 graded):", labels)
T1.to_csv(D / "months_S1.csv"); T2.to_csv(D / "months_S2.csv")
(D / "RESULT.txt").write_text("\n".join(out) + "\n"); print("\n".join(out))
