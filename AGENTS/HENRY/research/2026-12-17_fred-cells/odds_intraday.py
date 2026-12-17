"""Base rates to Fri 12/18 from an INTRADAY 12/17 vendor last (labelled, not a close). History ends 12/16."""
import io, subprocess, numpy as np, pandas as pd, yfinance as yf
from datetime import datetime
from zoneinfo import ZoneInfo
now = lambda: datetime.now(ZoneInfo("America/New_York")).strftime("%Y-%m-%d %H:%M:%S ET")
def ser(t):
    c = yf.Ticker(t).history(period="max", auto_adjust=False)["Close"].dropna(); c.index = [i.date() for i in c.index]
    return c[[d < datetime(2026, 12, 17).date() for d in c.index]]
def intra(t): return float(yf.Ticker(t).fast_info["last_price"])
for t in ["^GSPC", "KRE", "RSP", "^VIX", "SMH", "KBWB", "HYG"]:
    c = ser(t); p = intra(t); print(f"{t} INTRADAY vendor last {now()} {p:.2f} ({100*(p/c.iloc[-1]-1):+.2f}% vs 12/16 {c.iloc[-1]:.2f})")
def run(name, t, line):
    c = ser(t); p = intra(t); r = c.pct_change(); v = r.rolling(20).std(); n = v.iloc[-1]; need = line/p-1
    p1 = c.shift(-1)/c-1; df = pd.DataFrame({"p1": p1, "v": v}).dropna(); m = df[(df.v > n*.8) & (df.v < n*1.25)]
    print(f"{name}: from {p:.2f} to {line} needs {100*need:+.2f}%; ONE full session ahead under line: all {100*(df.p1 < need).mean():.0f}% (n={len(df)}), vol-matched {100*(m.p1 < need).mean():.0f}% (n={len(m)}); 20d daily vol {100*n:.2f}%")
run("KRE under 60 on Fri 12/18, if Thu closes at the intraday level", "KRE", 60.0)
run("S&P under 7,037.04 on Fri 12/18, if Thu closes at the intraday level", "^GSPC", 7037.04)
h = pd.read_csv(io.StringIO(subprocess.run(["curl", "-s", "--max-time", "30", "https://fred.stlouisfed.org/graph/fredgraph.csv?id=BAMLH0A0HYM2&cosd=2023-01-01"], capture_output=True, text=True).stdout))
h.columns = ["d", "v"]; h.v = pd.to_numeric(h.v, errors="coerce")*100; h = h.dropna().set_index("d").v
d = pd.concat([h.shift(-i)-h for i in (1, 2)], axis=1).dropna(); need = 400-h.iloc[-1]; lev = d[h.reindex(d.index) >= 340]
print(f"HY last {h.index[-1]} {h.iloc[-1]:.0f}; over 400 within 2 cells (12/17, 12/18) needs > {need:.0f}bp: all {100*(d.max(axis=1) > need).mean():.0f}% (n={len(d)}); from 340+ {100*(lev.max(axis=1) > need).mean():.0f}% (n={len(lev)})")
