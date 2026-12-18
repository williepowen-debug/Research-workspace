"""How unusual is KRE's lag behind big banks (KBWB) and SPY over the last day and the last three? DESCRIPTIVE, looked at after the 12/18 close; not pre-registered, grades nothing.
Run from the repo root after routine.py: .venv/bin/python -I <this file>"""
import pathlib, pandas as pd
R = next(p for p in pathlib.Path(__file__).resolve().parents if (p / ".git").exists()); P = R / "AGENTS/KREW/collection/prices"
ld = lambda t: pd.read_csv(P / f"{t}.csv", index_col=0, parse_dates=True)
r = pd.DataFrame({t: (lambda s: ((s.Close + s.Dividends) / s.Close.shift(1) - 1) * 100)(ld(t)) for t in ("KRE", "KBE", "KBWB", "IWM", "SPY")})["2012":].dropna()
print("last three sessions:\n" + r.tail(3).round(2).to_string())
for b in ("KBWB", "SPY", "IWM"):
    for n in (1, 3):
        g = (r.KRE - r[b]).rolling(n).sum().dropna(); print(f"KRE minus {b}, {n} session(s): {g.iloc[-1]:+.2f} points, rank {(g <= g.iloc[-1]).sum()} of {len(g)} from the worst ({(g < g.iloc[-1]).mean():.1%} worse)")
g = (r.KRE - r.KBWB).rolling(3).sum().dropna(); bad = g[g <= g.iloc[-1]]; print("three-session lags as bad or worse:", {str(k.date()): round(v, 2) for k, v in bad.items()})
d = r[(r.KBWB >= .9) & (r.KRE < 0)]; print(f"KBWB up 0.9% or more: {(r.KBWB >= .9).sum()} days; KRE down on {len(d)} of them")
q = [x for x in r.index if x.month in (3, 6, 9, 12) and x.weekday() == 4 and 15 <= x.day <= 21 and x < r.index[-1]]
e = (r.KRE - r.KBWB)[q]; print(f"quarterly third Fridays before today: {len(q)}; KRE minus KBWB mean {e.mean():+.2f}, KRE behind on {(e < 0).sum()}; all days mean {(r.KRE - r.KBWB).mean():+.2f}, behind on {((r.KRE - r.KBWB) < 0).mean():.0%}")
m = [x for x in q if x.month == 12]; print("Decembers:", {str(x.date()): round(e[x], 2) for x in m})
