"""Context for the 12/17 credit cell: how unusual is HY -18bp, its sign on up days, and base rates after such a day. FRED HY history is about 3 years only."""
import io, subprocess, numpy as np, pandas as pd, yfinance as yf
from concurrent.futures import ThreadPoolExecutor
def fred(s):
    t = subprocess.run(["curl", "-s", "--max-time", "40", f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={s}&cosd=2000-01-01"], capture_output=True, text=True).stdout
    d = pd.read_csv(io.StringIO(t)); d.columns = ["d", s]; d.d = pd.to_datetime(d.d)
    return pd.to_numeric(d.set_index("d")[s], errors="coerce").dropna()
def px(t):
    c = yf.Ticker(t).history(period="max", auto_adjust=False)["Close"].dropna(); c.index = pd.to_datetime([i.date() for i in c.index]); return c[:"2026-12-17"]
with ThreadPoolExecutor(3) as ex:
    hy, bb, b, ccc = [x*100 for x in ex.map(fred, ["BAMLH0A0HYM2", "BAMLH0A1HYBB", "BAMLH0A2HYB", "BAMLH0A3HYC"])]
spx, kre = px("^GSPC"), px("KRE")
d = hy.diff().dropna().round(1)
print(f"HY series {hy.index[0].date()} to {hy.index[-1].date()}, n={len(hy)}; 12/17 change {d.iloc[-1]:.0f}bp")
print("ten largest one-day narrowings:", [(str(i.date()), v) for i, v in d.nsmallest(10).items()])
print("2026 largest narrowings:", [(str(i.date()), v) for i, v in d["2026"].nsmallest(5).items()])
for n, s in [("BB", bb), ("B", b), ("CCC", ccc)]:
    e = s.diff().dropna().round(1); print(n, f"12/17 {s.iloc[-1]:.0f}, change {e.iloc[-1]:.0f}; days as large or larger: {(e <= e.iloc[-1]).sum()} of {len(e)}")
print(f"retraced from 12/15 high: {hy.iloc[-1]-391:.0f} of the {391-360}bp widening since 12/08 (360)")
r = spx.pct_change()*100; j = pd.concat([r, d, hy], axis=1, keys=["r", "d", "hy"]).dropna()
up = j[j.r > 2]; print("S&P up over 2% days inside the HY history:\n", up.round(2).to_string())
up0 = j[j.r > 0]; print(f"all up days: HY wider on {100*(up0.d > 0).mean():.0f}% (n={len(up0)}); up over 1%: {100*(j[j.r > 1].d > 0).mean():.0f}% (n={(j.r > 1).sum()})")
H = 9  # sessions 12/18 to 12/31: 18,21,22,23,24,28,29,30,31
def touch(c, line, h, mask=None):
    need = line/c.iloc[-1]-1; m = pd.concat([c.shift(-i) for i in range(1, h+1)], axis=1).min(axis=1, skipna=False)/c-1
    v = c.pct_change().rolling(20).std(); df = pd.concat([m, v], axis=1, keys=["m", "v"]).dropna(); k = v.iloc[-1]
    vm = df[(df.v > .8*k) & (df.v < 1.25*k)]; out = f"needs {100*need:+.2f}%: all {100*(df.m < need).mean():.0f}% (n={len(df)}), vol-matched {100*(vm.m < need).mean():.0f}% (n={len(vm)})"
    if mask is not None:
        q = df[mask.reindex(df.index).fillna(False)]; out += f", event set {100*(q.m < need).mean():.0f}% (n={len(q)})"
    return out
dd = spx/spx.cummax()-1; ev = (spx.pct_change() > .025) & (dd.shift(1) < -.08)
print(f"S&P a close under 7,037.04 within {H} sessions of 12/17 (event = up 2.5%+ from 8%+ below peak):", touch(spx, 7037.04, H, ev))
print(f"KRE a close under 60 within {H} sessions:", touch(kre, 60, H))
w = pd.concat([hy.shift(-i) for i in range(1, 10)], axis=1).max(axis=1, skipna=False)-hy; w = w.dropna(); need = 400-hy.iloc[-1]; a = w[hy.reindex(w.index) >= 340]
print(f"HY over 400 in the next 9 cells needs > {need:.0f}bp: all {100*(w > need).mean():.0f}% (n={len(w)}), from 340+ {100*(a > need).mean():.0f}% (n={len(a)})")
