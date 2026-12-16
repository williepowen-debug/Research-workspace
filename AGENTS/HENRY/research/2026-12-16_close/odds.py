"""Base rates behind the forward view to Fri 12/18 (two sessions after 12/16). Empirical, unconditional and volatility-matched."""
import sys, numpy as np, pandas as pd, yfinance as yf, io, subprocess
def ser(t):
    c = yf.Ticker(t).history(period="max", auto_adjust=False)["Close"].dropna(); c.index = [i.date() for i in c.index]; return c
def run(name, c, line, kind):
    last = c.iloc[-1]; need = line/last-1
    r = c.pct_change(); v20 = r.rolling(20).std(); now = v20.iloc[-1]
    p1 = c.shift(-1)/c-1; p2 = c.shift(-2)/c-1
    df = pd.DataFrame({"p1": p1, "p2": p2, "v": v20}).dropna()
    f = (lambda d: (d[["p1", "p2"]].min(axis=1) < need).mean()) if kind == "any_under" else (lambda d: (d.p2 < need).mean())
    m = df[(df.v > now*0.8) & (df.v < now*1.25)]
    print(f"{name}: last {c.index[-1]} {last:.2f}, line {line}, needs {100*need:+.2f}%, 20d daily vol {100*now:.2f}% | {kind}: all {100*f(df):.0f}% (n={len(df)}), vol-matched {100*f(m):.0f}% (n={len(m)})")
    # normal check
    z = np.random.default_rng(0).normal(0, now, (200000, 2)); a = (1+z).cumprod(axis=1)-1
    q = (a.min(axis=1) < need).mean() if kind == "any_under" else (a[:, 1] < need).mean()
    print(f"   driftless normal at that vol: {100*q:.0f}%")
k = ser("KRE"); s = ser("^GSPC")
run("KRE <60 at least one close", k, 60.0, "any_under")
run("S&P under 7037.04 on 12/18", s, 7037.04, "end_under")
h = pd.read_csv(io.StringIO(subprocess.run(["curl", "-s", "--max-time", "30", "https://fred.stlouisfed.org/graph/fredgraph.csv?id=BAMLH0A0HYM2&cosd=2023-01-01"], capture_output=True, text=True).stdout))
h.columns = ["d", "v"]; h.v = pd.to_numeric(h.v, errors="coerce")*100; h = h.dropna().set_index("d").v
print("HY last cells", h.tail(5).to_dict())
d = pd.concat([h.shift(-i)-h for i in (1, 2, 3)], axis=1).dropna(); need = 400-h.iloc[-1]
lev = d[h.reindex(d.index) >= 340]
print(f"HY over 400 within 3 cells: needs > {need:.0f}bp; all {100*(d.max(axis=1) > need).mean():.0f}% (n={len(d)}); from a level of 340+ {100*(lev.max(axis=1) > need).mean():.0f}% (n={len(lev)})")
