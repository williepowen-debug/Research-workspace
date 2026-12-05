"""Q32 (defined in collection/QUESTIONS.md, commit e429af2db0, BEFORE this run): Q27's volatility match applied to Q31's month-ends.
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-04_Q32/run.py"""
import pathlib, importlib.util, math, numpy as np, pandas as pd
D = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in D.parents if (p / ".git").exists())
spec = importlib.util.spec_from_file_location("dewey_build", ROOT / "AGENTS/DEWEY/research/2026-12-03_bank-portfolio-long-history/build.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
ew = m.load_ff()["EW"]; s = pd.Series({d: r for d, r in ew}); s.index = pd.to_datetime(s.index, format="%Y%m%d"); s = s.sort_index().astype(float)
lvl = (1 + s).cumprod(); v = lvl.values; n = len(v)
rv = s.rolling(21).std() * np.sqrt(252) * 100   # same as Q27: std of daily returns (pct_change of the index = s)
A = pd.Series([float(v[i+1:i+22].min() <= v[i] * (1 - 0.105)) if i + 21 < n else np.nan for i in range(n)], index=lvl.index)
T = pd.read_csv(ROOT / "AGENTS/KREW/collection/studies/2026-12-04_Q31/months_S1.csv", index_col=0, parse_dates=True)
T = T[T.A105.notna()]
ok = A.notna() & rv.notna()
P = {"1927-1989": ("1927-07-01", "1989-12-31"), "1990-2026": ("1990-01-01", "2026-12-31")}
out = [f"Q32 run {pd.Timestamp.now(tz='America/New_York'):%Y-%m-%d %H:%M %Z} | definition commit e429af2db0"]
def check(reading, graded):
    rows = []
    for pn, (a, b) in P.items():
        base = pd.DataFrame({"A": A[ok], "rv": rv[ok]}).loc[a:b]
        for d in T.loc[a:b][T.loc[a:b][reading]].index:
            r0 = rv[d]; mt = base[(base.rv - r0).abs() <= 0.25 * r0]
            rows.append(dict(date=d.date(), period=pn, rv=r0, hit=T.loc[d, "A105"], expected=mt.A.mean(), matched=len(mt), uncond=base.A.mean()))
    E = pd.DataFrame(rows)
    H, Ex = E.hit.sum(), E.expected.sum(); z = (H - Ex) / math.sqrt((E.expected * (1 - E.expected)).sum())
    pool = (H - Ex) / len(E) * 100
    out.append(f"\n[{reading} DOWN{' (GRADED)' if graded else ' (descriptive)'}] cases {len(E)}: hits {int(H)}, volatility-matched expected {Ex:.2f}, unconditional expected {E.uncond.sum():.2f}; excess {pool:+.2f} pts per case; z {z:+.2f}")
    per = {}
    for pn in P:
        e = E[E.period == pn]; h, x = e.hit.sum(), e.expected.sum(); per[pn] = (h - x) / len(e) * 100
        zz = (h - x) / math.sqrt((e.expected * (1 - e.expected)).sum())
        out.append(f"  {pn}: n {len(e)}, hits {int(h)} ({h/len(e):.1%}), matched expected {x:.2f} ({x/len(e):.1%}), excess {per[pn]:+.2f} pts, z {zz:+.2f}; median case vol {e.rv.median():.1f}, median matched days {int(e.matched.median())}")
    e = E[E.period == "1990-2026"]; po = e.hit.mean(); pe = e.expected.mean(); orr = (po / (1 - po)) / (pe / (1 - pe))
    po1 = (e.hit.sum() - 1) / len(e); orf = (po1 / (1 - po1)) / (pe / (1 - pe))
    out.append(f"  1990-2026 observed {po:.2%} vs matched expected {pe:.2%}: odds ratio {orr:.2f} (one hit removed {orf:.2f})")
    if z >= 3 and per["1990-2026"] > 0 and per["1990-2026"] >= pool / 2: lab = "TESTED, INFORMATIVE"
    elif z < 2: lab = "NO EDGE"
    else: lab = "INCONCLUSIVE"
    if graded and lab == "TESTED, INFORMATIVE":
        e2 = e.copy(); i = e2[e2.hit == 1].index[0]; e2.loc[i, "hit"] = 0; E2 = pd.concat([E[E.period != "1990-2026"], e2])
        z2 = (E2.hit.sum() - E2.expected.sum()) / math.sqrt((E2.expected * (1 - E2.expected)).sum()); p2 = (E2.hit.sum() - E2.expected.sum()) / len(E2) * 100
        ex2 = (e2.hit.sum() - e2.expected.sum()) / len(e2) * 100
        still = z2 >= 3 and ex2 > 0 and ex2 >= p2 / 2
        out.append(f"  fragility (one 1990-2026 hit removed): z {z2:+.2f}, 1990-2026 excess {ex2:+.2f} vs half pooled {p2/2:+.2f} -> {'not fragile' if still else 'FRAGILE'}")
    out.append(f"  LABEL: {lab}")
    E.to_csv(D / f"cases_{reading}.csv", index=False)
    # current-like cases: calm volatility (within ±25% of KRE-equivalent is not defined for this series; show the low-vol third instead)
    q = E.rv.quantile(1/3); lo = E[E.rv <= q]
    out.append(f"  descriptive, calmest third of cases (vol <= {q:.1f}): n {len(lo)}, hits {int(lo.hit.sum())}, matched expected {lo.expected.sum():.2f}")
    return lab
labs = {"MA10": check("MA10", True), "T12": check("T12", False), "BOTH": check("BOTH", False)}
out.append(f"\nLABELS: {labs}")
(D / "RESULT.txt").write_text("\n".join(out) + "\n"); print("\n".join(out))
