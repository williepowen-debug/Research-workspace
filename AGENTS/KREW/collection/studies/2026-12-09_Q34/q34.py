"""Q34 (collection/QUESTIONS.md, aacf1f0452): which trading day does a State Street share-count change belong to?"""
import pathlib, numpy as np, pandas as pd
from scipy.stats import spearmanr
H = pathlib.Path(__file__).resolve().parent; C = H.parents[1]
out = []
def say(s=""): print(s); out.append(s)
nh = pd.read_excel(H / "kre_navhist_2026-12-08.xlsx", header=3).iloc[:, :4]; nh.columns = ["Date","NAV","Shares","TNA"]
nh["Date"] = pd.to_datetime(nh.Date, format="%d-%b-%Y", errors="coerce"); nh = nh.dropna().set_index("Date").sort_index()
assert nh.loc["2014-10-07","Shares"] == 39302585; nh.loc["2014-10-07","Shares"] = round(nh.loc["2014-10-07","TNA"] / nh.loc["2014-10-07","NAV"])
k = pd.read_csv(C / "prices" / "KRE.csv", parse_dates=["Date"]).set_index("Date")
relvol = k.Volume / k.Volume.rolling(21).median().shift(1)
ret = (k.Close + k.Dividends) / k.Close.shift(1) - 1
df = pd.DataFrame({"SO": nh.Shares}).join(pd.DataFrame({"rv": relvol, "ret": ret}), how="inner")
df["x"] = df.SO.diff().abs() / df.SO.shift(1); df["sx"] = df.SO.diff() / df.SO.shift(1)
for L in (-1, 1, 2): df[f"rv_{L}"] = df.rv.shift(L)   # rv_1 = relvol on D-1 (trading days common to both files)
df["ret_1"] = df.ret.shift(1)
d = df[(df.index >= "2012-01-03") & (df.index <= "2026-12-07")].dropna()
say(f"Q34 run. {len(d)} days {d.index[0].date()} to {d.index[-1].date()} (State Street count dated D; Yahoo volume)")
def rho(z, a, b): return spearmanr(z[a], z[b])[0]
def delta(z): return rho(z, "x", "rv_1") - rho(z, "x", "rv")
r0, r1, r2, rp = rho(d,"x","rv"), rho(d,"x","rv_1"), rho(d,"x","rv_2"), rho(d,"x","rv_-1")
say(f"rho(size of change D, relvol D) {r0:+.3f}; with relvol D-1 {r1:+.3f}; D-2 {r2:+.3f}; D+1 {rp:+.3f}")
rng = np.random.default_rng(34); n = len(d); B = 20; nb = int(np.ceil(n / B)); ds = []
idx = np.arange(n)
for _ in range(2000):
    st = rng.integers(0, n - B, nb); sel = np.concatenate([idx[s:s+B] for s in st])[:n]
    ds.append(delta(d.iloc[sel]))
lo, hi = np.percentile(ds, [2.5, 97.5]); D = delta(d)
h1, h2 = d[d.index < "2020-01-01"], d[d.index >= "2020-01-01"]; D1, D2 = delta(h1), delta(h2)
say(f"Delta = rho(D-1) - rho(D) = {D:+.3f}, 95% block-bootstrap interval {lo:+.3f} to {hi:+.3f}; 2012-2019 {D1:+.3f} (n {len(h1)}); 2020-2026 {D2:+.3f} (n {len(h2)})")
if lo > 0 and D1 >= D/2 and D2 >= D/2: ans = "D-1: a count dated D carries the orders of the prior session"
elif hi < 0 and D1 <= D/2 and D2 <= D/2: ans = "D: a count dated D carries that session's orders"
else: ans = "UNKNOWN"
say("ANSWER: " + ans)
say(f"Signed (descriptive): Spearman(share change % D, KRE return D) {rho(d,'sx','ret'):+.3f}; with return D-1 {rho(d,'sx','ret_1'):+.3f}")
t = d.reindex(d.x.nlargest(20).index)
say(f"20 largest changes: relvol higher on D-1 than on D in {(t.rv_1 > t.rv).sum()} of 20")
for dt, r in t.sort_index().iterrows(): say(f"   {dt.date()}  change {r.sx*100:+6.1f}%  relvol D-1 {r.rv_1:4.2f}  D {r.rv:4.2f}")
e = df.loc["2026-12-01":"2026-12-08"]
say("Around 12/04: " + "; ".join(f"{i.date()} shares {r.SO/1e6:.2f}M chg {r.sx*100:+.1f}% relvol {r.rv:.2f} ret {r.ret*100:+.2f}%" for i, r in e.iterrows()))
(H / "RESULT.txt").write_text("\n".join(out) + "\n")
