"""PROME 12/12 follow-up: does a short-rate / slope term take the December residual?
Baseline = the 12/11 three-factor sketch (KRE daily return on SPY, IWM-SPY, d10Y in points; fit 8/04-11/30).
Added: d2Y (FRED DGS2, points) -> equivalent to adding the 2s10s change. Second witness: vendor ^IRX (13-week bill) through 12/11.
Targets: KRE; G4 = equal-weight TFC, USB, PNC, FITB (GIBBS); control GSMS = equal-weight GS, MS."""
import sys, datetime as dt, numpy as np, pandas as pd, yfinance as yf
sys.path.insert(0, '/home/willi/Research-workspace/FORGE/tools/market-data')
import fetch
print("pulled", dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
T = ["KRE","SPY","IWM","^TNX","^IRX","TFC","USB","PNC","FITB","GS","MS"]
D = {}
for t in T:
    h = yf.Ticker(t).history(start="2026-07-25", end="2026-12-12", auto_adjust=True)
    h.index = [x.strftime("%Y-%m-%d") for x in h.index]; D[t] = h["Close"]
px = pd.DataFrame(D)
def fred(sid):
    r = fetch.fred_fetch(sid, limit=120)
    obs = r if isinstance(r, list) else r.get("observations", r)
    s = {}
    for o in obs:
        try: s[o["date"]] = float(o["value"])
        except Exception: pass
    return pd.Series(s).sort_index()
d2 = fred("DGS2"); d10f = fred("DGS10")
print("FRED DGS2 last", d2.index[-1], d2.iloc[-1], "| DGS10 last", d10f.index[-1], d10f.iloc[-1])
for k in ["2026-11-27","2026-11-30","2026-12-04","2026-12-08","2026-12-09","2026-12-10"]:
    print(f"  {k}: DGS2 {d2.get(k)} DGS10 {d10f.get(k)} 2s10s {None if d2.get(k) is None else round((d10f.get(k)-d2.get(k))*100)}bp | ^TNX {px['^TNX'].get(k):.3f} ^IRX {px['^IRX'].get(k):.3f}")
print(f"  2026-12-11: ^TNX {px['^TNX'].get('2026-12-11'):.3f} ^IRX {px['^IRX'].get('2026-12-11'):.3f} (FRED no 12/11 cell)")
r = px.pct_change()
X = pd.DataFrame({"spy": r["SPY"], "iwm_spy": r["IWM"]-r["SPY"], "d10": px["^TNX"].diff(),
                  "d2": d2.reindex(px.index).diff(), "dirx": px["^IRX"].diff()})
Y = {"KRE": r["KRE"], "G4": r[["TFC","USB","PNC","FITB"]].mean(axis=1), "GSMS": r[["GS","MS"]].mean(axis=1)}
def fit(y, cols, a="2026-08-04", b="2026-11-30"):
    d = pd.concat([y.rename("y"), X[cols]], axis=1).loc[a:b].dropna()
    A = np.column_stack([np.ones(len(d))] + [d[c] for c in cols]); beta = np.linalg.lstsq(A, d["y"], rcond=None)[0]
    res = d["y"] - A @ beta
    return beta, res.std(), len(d)
def oos(y, cols, beta, a, b):
    d = pd.concat([y.rename("y"), X[cols]], axis=1).loc[a:b].dropna()
    A = np.column_stack([np.ones(len(d))] + [d[c] for c in cols]); pred = A @ beta
    return d["y"].sum()*100, pred.sum()*100, (d["y"]-pred).sum()*100, len(d)
specs = {"base3": ["spy","iwm_spy","d10"], "plus_d2 (FRED)": ["spy","iwm_spy","d10","d2"], "plus_^IRX": ["spy","iwm_spy","d10","dirx"]}
for name, y in Y.items():
    print(f"\n== {name}")
    for sname, cols in specs.items():
        beta, sd, n = fit(y, cols)
        coef = " ".join(f"{c}={b:+.4f}" for c, b in zip(["const"]+cols, beta))
        for (a, b) in [("2026-12-01","2026-12-10"), ("2026-12-01","2026-12-11")]:
            if sname == "plus_d2 (FRED)" and b == "2026-12-11": continue
            act, pred, res, m = oos(y, cols, beta, a, b)
            print(f"  {sname:16s} fit n={n} sd={sd*100:.2f}% | {a}->{b} n={m}: actual {act:+.2f} pred {pred:+.2f} resid {res:+.2f} | {coef}")
