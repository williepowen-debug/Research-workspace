"""Q36 (QUESTIONS.md, aacf1f0452): did the underlying bank stocks show a selling footprint after the 12/04 redemption?"""
import pathlib, numpy as np, pandas as pd
from scipy.stats import spearmanr
H = pathlib.Path(__file__).resolve().parent; C = H.parents[1]; out = []
def say(s=""): print(s); out.append(s)
h = pd.read_csv(C / "2026-12-02_holdings" / "holdings_2026-12-01.csv"); h = h[h.Ticker.str.match(r"^[A-Z.]+$", na=False)].set_index("Ticker")
cl, vo = {}, {}
for t in h.index:
    d = pd.read_csv(H / "source_full" / f"{t}.csv", index_col=0); d.index = pd.to_datetime(d.index.str[:10])
    cl[t], vo[t] = d.Close, d.Volume
cl, vo = pd.DataFrame(cl).sort_index(), pd.DataFrame(vo).sort_index()
k = pd.read_csv(C / "prices" / "KRE.csv", parse_dates=["Date"]).set_index("Date")
kret = ((k.Close + k.Dividends) / k.Close.shift(1) - 1)
nh = pd.read_excel(C / "studies" / "2026-12-09_Q35" / "source" / "navhist_kre.xlsx", header=3).iloc[:, :3]; nh.columns = ["Date","NAV","Shares"]
nh["Date"] = pd.to_datetime(nh.Date, format="%d-%b-%Y", errors="coerce"); so = nh.dropna().set_index("Date").Shares.sort_index().astype(float)
dso = so.diff()
days = cl.index; base_end = pd.Timestamp("2026-11-12"); bi = days.get_loc(base_end)
base = days[bi - 59: bi + 1]
mdv = (cl.loc[base] * vo.loc[base]).median(); mvol = vo.loc[base].median()
P = h["Shares Held"] * cl.loc[base_end] / mdv
ok = P.notna() & (mvol > 0); P = P[ok]
say(f"Q36 run. {ok.sum()} of {len(h)} holdings usable; base window {base[0].date()} to {base[-1].date()} (60 sessions)")
say(f"Pressure (KRE slice / median daily dollar volume): median {P.median():.2f} days of trading, 90th pct {P.quantile(.9):.2f}, max {P.max():.2f} ({P.idxmax()})")
ret = cl.pct_change()
def stats(d):
    av = np.log(vo.loc[d, P.index] / mvol[P.index]); er = ret.loc[d, P.index] - kret.loc[d]
    m = av.notna() & er.notna() & np.isfinite(av)
    return spearmanr(P[m], av[m])[0], spearmanr(P[m], er[m])[0]
def nextcount(d):
    nd = dso.index[dso.index > d]
    return dso.loc[nd[0]] if len(nd) else np.nan
null_days = [d for d in base if abs(dso.get(d, 0)) <= 4e6 and abs(nextcount(d)) <= 4e6]   # v2
N = pd.DataFrame([stats(d) for d in null_days], columns=["sv","sr"], index=null_days)
mv, sv, mr, sr = N.sv.mean(), N.sv.std(), N.sr.mean(), N.sr.std()
say(f"Null: {len(N)} ordinary sessions; S_vol mean {mv:+.3f} sd {sv:.3f}; S_ret mean {mr:+.3f} sd {sr:.3f}")
kv = k.Volume; kmed = kv.rolling(60).median()
before = days[days < "2026-11-13"]
candA = [d for lim in (5e5, 1e6) for d in before[::-1] if abs(dso.get(d, 9e9)) <= lim and abs(nextcount(d)) <= lim and abs(kv.loc[d] / kmed.loc[d] - 1) <= 0.2]   # v2
A = candA[0]
yr = kv.loc["2025-11-13":"2026-11-12"]
candB = [d for d in yr.sort_values(ascending=False).index if d in dso.index and abs(dso.loc[d]) <= 1e6 and abs(nextcount(d)) <= 1e6]   # v2
B = candB[0]
say(f"Control A (ordinary): {A.date()} (KRE volume {kv.loc[A]/1e6:.1f}M); control B (heaviest trading, no redemption): {B.date()} (KRE volume {kv.loc[B]/1e6:.1f}M)")
def row(d, tag):
    if d not in ret.index or d not in kret.index: say(f"  {tag} {d}: no data"); return None
    a, b = stats(pd.Timestamp(d)); za, zb = (a - mv) / sv, (b - mr) / sr
    say(f"  {tag:10s} {pd.Timestamp(d).date()}  KRE {kret.loc[d]*100:+.2f}% vol {kv.loc[d]/1e6:5.1f}M | S_vol {a:+.3f} z {za:+.2f} | S_ret {b:+.3f} z {zb:+.2f}")
    return za, zb
ev = {d: row(d, "EVENT") for d in ["2026-12-03","2026-12-04","2026-12-07"]}
row("2026-12-08", "descr.")
for d in ["2026-11-19","2026-11-20","2026-11-23"]: row(d, "11/20 ctrl")
zA = row(A, "control A")[0]; zB = row(B, "control B")[0]
passed = [d for d, z in ev.items() if z and z[0] >= 3 and z[1] < 0]
if passed and zA < 3 and zB < 3: lab = f"FOOTPRINT ({', '.join(passed)})"
elif passed and zB >= 3: lab = f"NOT SPECIFIC (event {', '.join(passed)} passes but control B z_vol {zB:+.2f})"
elif all(z[0] < 2 for z in ev.values()): lab = "NO FOOTPRINT"
else: lab = "INCONCLUSIVE"
say("LABEL: " + lab)
pd.DataFrame({"pressure": P, "median_dollar_volume": mdv[P.index]}).sort_values("pressure", ascending=False).to_csv(H / "pressure.csv")
N.to_csv(H / "null_days.csv"); (H / "RESULT.txt").write_text("\n".join(out) + "\n")
