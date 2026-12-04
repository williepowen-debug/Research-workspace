#!/usr/bin/env python3
"""v2 2026-12-03 (CATO KR-A1, KR-A2): month-turn days from the business calendar; entry at the first KRE close on or after the publication day. v1 output kept in RESULT_v1_superseded.txt.
Q24 by the rule in collection/QUESTIONS.md § Q24 (c84b642c00, before any data pull). FRED via curl (python urllib timed out on FRED, SET 6).
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-03_Q24/run.py"""
import pathlib, subprocess, hashlib, io, math, datetime, numpy as np, pandas as pd
D = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in D.parents if (p / ".git").exists()); SRC = D / "source"
def fred(s):
    f = SRC / f"fred_{s}.csv"
    if not f.exists():
        b = subprocess.run(["curl", "-sS", "-m", "90", f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={s}"], capture_output=True, check=True).stdout
        f.write_bytes(b); (SRC / "MANIFEST.tsv").open("a").write(f"{s}\t{datetime.datetime.now().astimezone():%Y-%m-%d %H:%M %Z}\t{hashlib.sha256(b).hexdigest()}\n")
    x = pd.read_csv(f, index_col=0, parse_dates=True, na_values="."); return x.iloc[:, 0].astype(float).dropna()
s99, iorb, ioer = fred("SOFR99"), fred("IORB"), fred("IOER")
floor = pd.concat([ioer[ioer.index < "2021-07-29"], iorb[iorb.index >= "2021-07-29"]]).sort_index()
sp = ((s99 - floor.reindex(s99.index).ffill()) * 100).dropna()
import sys; sys.path.insert(0, str(ROOT / "AGENTS/KREW/collection/scripts")); import fundcal
cal = fundcal.month_turn(sp.index)  # v2: from the business calendar (CATO KR-A1)
k = pd.read_csv(ROOT / "AGENTS/KREW/collection/prices/KRE.csv", index_col=0, parse_dates=True).Close
c = k.loc["2018-04-02":]; cv = c.values; n = len(cv); H = 19
fmin = np.array([cv[i+1:i+H+1].min() / cv[i] - 1 if i + H < n else np.nan for i in range(n)])
fmax = np.array([cv[i+1:i+H+1].max() / cv[i] - 1 if i + H < n else np.nan for i in range(n)])
f19 = np.array([cv[i+H] / cv[i] - 1 if i + H < n else np.nan for i in range(n)])
O = pd.DataFrame({"A": fmin <= -0.03, "B": fmin <= -0.105, "C": fmax >= 0.019, "f19": f19}, index=c.index)[~np.isnan(fmin)]
def episodes(th):
    ok = (sp >= th) & ~cal; trig = ok & ok.shift(1, fill_value=False)
    out, last = [], None
    for d in sp.index[trig]:
        kd = c.index[c.index >= fundcal.published(d)]  # v2: first KRE close on or after SOFR99's publication day (CATO KR-A2)
        if not len(kd): continue
        kd = kd[0]; i = c.index.get_loc(kd)
        if last is None or i - last > H: out.append((d, kd, sp.loc[d])); last = i
    return out
lines = [f"SOFR99 minus IOER/IORB: {sp.index[0].date()} to {sp.index[-1].date()}, {len(sp)} days; median {sp.median():+.1f} bp; calendar days excluded {int(cal.sum())}; KRE base {O.index[0].date()} to {O.index[-1].date()}, {len(O)} days"]
lines.append(f"BASE: A {O.A.mean():.1%} B {O.B.mean():.1%} C {O.C.mean():.1%}; median 19-session {O.f19.median():+.2%}")
for th, name in ((30, "STRESS"), (15, "MILD")):
    E = episodes(th); rows = []
    for d, kd, v in E:
        if kd in O.index: x = O.loc[kd]; rows.append((d, kd, v, x.A, x.B, x.C, x.f19))
        else: rows.append((d, kd, v, None, None, None, None))
    done = [r for r in rows if r[3] is not None]; m = len(done)
    a = sum(bool(r[3]) for r in done)
    if name == "STRESS":
        p0 = O.A.mean(); pv = sum(math.comb(m, j) * p0**j * (1 - p0)**(m - j) for j in range(a, m + 1)) if m else float("nan")
        diff = (a / m - p0) * 100 if m else float("nan")
        lab = "INFORMATIVE" if m >= 8 and diff >= 15 and pv <= 0.0027 else ("NO EDGE" if m >= 8 and diff < 15 else "TOO FEW TO SAY")
        lines.append(f"STRESS (+30 bp x2, non-calendar): {len(rows)} episodes, {m} with complete windows; A {a} of {m}" + (f" ({a/m:.0%}) vs BASE {p0:.1%}, diff {diff:+.1f} pts, p {pv:.3f}" if m else "") + f" -> {lab}")
    else:
        lines.append(f"MILD (+15 bp x2, descriptive): {len(rows)} episodes, {m} complete; A {a} of {m}, B {sum(bool(r[4]) for r in done)}, C {sum(bool(r[5]) for r in done)}; median 19-session {np.median([r[6] for r in done]):+.2%}" if m else "MILD: none")
    lines.append(f"  {name} list: " + "; ".join(f"{d.date()} {v:+.0f}bp KRE {kd.date()} " + (f"A{int(r3)}B{int(r4)}C{int(r5)} 19d {r6:+.1%}" if r3 is not None else "window incomplete") for d, kd, v, r3, r4, r5, r6 in rows))
recent = sp.loc["2025-10-01":"2025-12-15"]; lines.append("Oct-Dec 2025 spread, days >= 15 bp: " + ", ".join(f"{d:%m/%d} {v:+.0f}{'c' if cal.loc[d] else ''}" for d, v in recent[recent >= 15].items()))
last = sp.tail(8); lines.append("latest: " + ", ".join(f"{d:%m/%d} {v:+.0f}{'c' if cal.loc[d] else ''}" for d, v in last.items()) + " (c = calendar day)")
(D / "RESULT.txt").write_text("\n".join(lines) + "\n"); print("\n".join(lines))
