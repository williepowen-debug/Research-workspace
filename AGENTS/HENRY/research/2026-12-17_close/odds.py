"""Base rates for the forward view to Fri 12/18 (ONE session after 12/17). 12/17 closes are vendor bars (S&P provisional until FRED)."""
import io, subprocess, numpy as np, pandas as pd, yfinance as yf
def ser(t):
    c = yf.Ticker(t).history(period="max", auto_adjust=False)["Close"].dropna(); c.index = [i.date() for i in c.index]; return c
def run(name, c, line):
    last = c.iloc[-1]; need = line/last-1; r = c.pct_change(); v = r.rolling(20).std(); n = v.iloc[-1]
    df = pd.DataFrame({"p1": c.shift(-1)/c-1, "v": v}).dropna(); m = df[(df.v > n*.8) & (df.v < n*1.25)]
    up = df[r.reindex(df.index) > 0.025]
    print(f"{name}: {c.index[-1]} {last:.2f}, line {line}, needs {100*need:+.2f}%, 20d vol {100*n:.2f}% | next close under: all {100*(df.p1 < need).mean():.1f}% (n={len(df)}), vol-matched {100*(m.p1 < need).mean():.1f}% (n={len(m)}), after a +2.5% day {100*(up.p1 < need).mean():.1f}% (n={len(up)}); normal {100*(np.random.default_rng(0).normal(0, n, 200000) < need).mean():.1f}%")
run("KRE under 60 on 12/18", ser("KRE"), 60.0)
run("S&P under 7,037.04 on 12/18", ser("^GSPC"), 7037.04)
h = pd.read_csv(io.StringIO(subprocess.run(["curl", "-s", "--max-time", "30", "https://fred.stlouisfed.org/graph/fredgraph.csv?id=BAMLH0A0HYM2&cosd=2023-01-01"], capture_output=True, text=True).stdout))
h.columns = ["d", "v"]; h.v = pd.to_numeric(h.v, errors="coerce")*100; h = h.dropna().set_index("d").v
d = pd.concat([h.shift(-i)-h for i in (1, 2)], axis=1).dropna(); need = 400-h.iloc[-1]; lev = d[h.reindex(d.index) >= 340]
print(f"HY last {h.index[-1]} {h.iloc[-1]:.0f}; over 400 in the next 2 cells needs > {need:.0f}bp: all {100*(d.max(axis=1) > need).mean():.0f}% (n={len(d)}); from 340+ {100*(lev.max(axis=1) > need).mean():.0f}% (n={len(lev)})")
