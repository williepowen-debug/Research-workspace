#!/usr/bin/env python3
"""Rebuild of the 10/01 CARL-DR-3 cohort cuts (recipe steps 3-5 of the 10/01 report) and RED-25's one test.

  python dr3.py reproduce   # rebuilt vs published figures, arg = close | HH:MM bar; rc 1 on gate FAIL
  python dr3.py select      # choose the 10/01 intraday bar by the ACCEPTANCE.md rule, writes reproduction.json
  python dr3.py red25       # PREMIUM minus MID permutation p; REFUSES unless the gate passed

Units: log-return points x100. Seed 7, 20,000 shuffles, two-sided, pooled over the two groups tested.
"""
import json, pathlib, sys
import numpy as np, pandas as pd
from cohorts import COHORTS, NAMES
H = pathlib.Path(__file__).parent; D = H / "data"
SEED, NSHUF = 7, 20_000
EST = ("2023-01-03", "2025-07-23")
CARL = ("2025-07-25", "2026-07-24"); EXT = ("2025-07-25", "2026-10-01"); YTD = ("2026-01-01", "2026-10-01")
FAC = ["MKT", "SIZE", "VALUE", "MOM", "LOWVOL", "QUALITY", "RATES"]

def load(last_row="close"):
    px = pd.read_csv(D / "prices_daily_adj.csv", index_col=0, parse_dates=True)
    if last_row != "close":     # replace the 10/01 close with an hourly bar OPEN (ET label)
        h = pd.read_csv(D / "prices_hourly_open_20261001_ET.csv", index_col=0)
        px.loc["2026-10-01"] = h.loc[last_row].reindex(px.columns)
    r = np.log(px).diff() * 100
    y = pd.read_csv(D / "DGS10_pull.csv", index_col=0, parse_dates=True).iloc[:, 0]
    y = pd.to_numeric(y, errors="coerce").dropna()[:"2026-09-29"]   # last DGS10 print available on 10/01
    y = y.reindex(px.index).ffill()
    F = pd.DataFrame({"MKT": r.SPY, "SIZE": r.IWM - r.SPY, "VALUE": r.IWD - r.IWF, "MOM": r.MTUM - r.SPY,
                      "LOWVOL": r.USMV - r.SPY, "QUALITY": r.QUAL - r.SPY, "RATES": y.diff() * 100})
    return r, F

def betas(r, F, w):
    out = {}
    for n in NAMES:
        d = pd.concat([r[n].rename("y"), F], axis=1).loc[w[0]:w[1]].dropna()
        if len(d) < 60: continue
        X = np.column_stack([np.ones(len(d)), d[FAC]])
        out[n] = np.linalg.lstsq(X, d.y.to_numpy(), rcond=None)[0][1:]
    return pd.DataFrame(out, index=FAC).T

def raw(r, w):
    s = r.loc[w[0]:w[1]]
    return (s[NAMES].sum(min_count=1) - s["^GSPC"].sum()).dropna()

def resid(r, F, est, w):
    b = betas(r, F, est); fs = F.loc[w[0]:w[1]].sum()
    act = r.loc[w[0]:w[1], b.index].sum(); expl = b @ fs
    return act - expl, act, expl, fs

def cuts(r, F):
    return {"C0_CARL": raw(r, CARL), "C0_EXT": raw(r, EXT), "C0_YTD": raw(r, YTD),
            "C1": resid(r, F, EST, CARL)[0], "C1b": resid(r, F, EST, EXT)[0], "C2": resid(r, F, CARL, CARL)[0]}

def med(s, g): return float(s.reindex(COHORTS[g]).dropna().median())

def perm(s, a, b):
    x, y = (s[COHORTS[g]].to_numpy() for g in (a, b))      # KeyError if a label is missing
    obs = np.median(x) - np.median(y); pool = np.concatenate([x, y]); rng = np.random.default_rng(SEED); k = 0
    for _ in range(NSHUF):
        q = rng.permutation(pool)
        k += abs(np.median(q[:len(x)]) - np.median(q[len(x):])) >= abs(obs) - 1e-12
    return float(obs), k / NSHUF

PUB = {  # PREMIUM, VALUE, MID, LOWINC medians; VALUE-MID p; PREM-MID gap
 "C0_CARL": (-23.0, -9.9, -15.4, -18.2, .72, -7.6), "C0_EXT": (-19.9, -19.8, -32.9, -26.7, .28, 13.0),
 "C0_YTD": (-25.6, -16.5, -22.4, -30.1, .39, -3.3), "C1": (-36.1, -5.3, -33.1, -59.4, .001, -3.0),
 "C1b": (-45.7, -6.3, -41.7, -62.4, .001, -4.1), "C2": (-23.6, -3.0, -26.6, -45.7, .022, 3.0)}
PUBN = {"AZO": (-3.4, -26.2, -22.8), "ORLY": (-6.3, -11.6, -5.3), "YETI": (35.4, 31.4, -4.0), "WSM": (52.9, 24.2, -28.7)}
PUBF = {"MKT": 16.4, "SIZE": 11.1, "VALUE": 16.5, "MOM": 9.0, "LOWVOL": -11.7, "QUALITY": -0.2, "RATES": 26}

def reproduce(last_row):
    r, F = load(last_row); c = cuts(r, F); fails = []; rows = []
    print(f"10/01 row = {last_row}; CARL window trading days = {len(r.loc[CARL[0]:CARL[1]])}")
    for k, s in c.items():
        tol = .5 if k in ("C0_CARL", "C1", "C2") else 1.5
        m = {g: med(s, g) for g in COHORTS}; gap, p = perm(s, "VALUE", "MID"); P = PUB[k]
        for g, t in zip(("PREMIUM", "VALUE", "MID"), P):
            if abs(m[g] - t) > tol + .05: fails.append(f"{k} {g} {m[g]:+.2f} vs {t}")
        if abs(p - P[4]) > (.02 if P[4] >= .28 else .01): fails.append(f"{k} p {p} vs {P[4]}")
        rows.append(dict(cut=k, **{g: round(m[g], 2) for g in m}, VM_gap=round(gap, 2), VM_p=p, PM_gap=round(m["PREMIUM"] - m["MID"], 2), n=len(s)))
        print(f"{k:8}" + "".join(f" {g[:4]} {m[g]:+6.1f}({t:+.1f})" for g, t in zip(("PREMIUM", "VALUE", "MID", "LOWINC"), P)) + f"  V-M {gap:+.1f} p={p:.4f}({P[4]})  P-M {m['PREMIUM']-m['MID']:+.1f}({P[5]:+.1f})")
    e, a, x, fs = resid(r, F, EST, CARL)
    for n, t in PUBN.items():
        v = (x[n], a[n], e[n]); print(f"{n:5} explained/actual/residual " + " ".join(f"{q:+.1f}({u:+.1f})" for q, u in zip(v, t)))
        if any(abs(q - u) > .55 for q, u in zip(v, t)): fails.append(f"{n} attribution {np.round(v, 2)} vs {t}")
    print("factors " + " ".join(f"{f} {fs[f]:+.1f}({t})" for f, t in PUBF.items()))
    for f, t in PUBF.items():
        if abs(fs[f] - t) > (1.0 if f == "RATES" else .25): fails.append(f"factor {f} {fs[f]:.2f} vs {t}")
    err = sum(abs(q[g] - t) for q in rows if q["cut"] in ("C0_EXT", "C0_YTD", "C1b") for g, t in zip(("PREMIUM", "VALUE", "MID"), PUB[q["cut"]]))
    perr = sum(abs(q["VM_p"] - PUB[q["cut"]][4]) for q in rows if q["cut"] in ("C0_EXT", "C0_YTD", "C1b"))
    print(f"10/1-cut total abs error: medians {err:.2f} pts over 9 cells, p {perr:.3f} over 3")
    print("GATE", "FAIL " + "; ".join(fails) if fails else "PASS")
    return dict(last_row=last_row, median_abs_err=round(err, 2), p_abs_err=round(perr, 4), gate="FAIL" if fails else "PASS", fails=fails, rows=rows)

if __name__ == "__main__":
    mode = sys.argv[1]; out = H / "reproduction.json"
    if mode == "reproduce":
        last = sys.argv[2] if len(sys.argv) > 2 else "close"
        res = reproduce(last)
        (H / f"reproduction_{last.replace(':', '')}.json").write_text(json.dumps(res, indent=1)); sys.exit(res["gate"] != "PASS")
    elif mode == "select":      # ACCEPTANCE.md rule: passing bar, smallest total abs error (p in points x100)
        rs = [json.loads((H / f"reproduction_{b}.json").read_text()) for b in ("0930", "1030", "1130", "1230")]
        ok = [q for q in rs if q["gate"] == "PASS"]
        for q in rs: print(q["last_row"], q["gate"], q["median_abs_err"], q["p_abs_err"], q["fails"])
        if not ok: sys.exit("NO BAR PASSES")
        best = min(ok, key=lambda q: q["median_abs_err"] + 100 * q["p_abs_err"])
        out.write_text(json.dumps(best, indent=1)); print("SELECTED", best["last_row"])
    elif mode == "red25":
        g = json.loads(out.read_text())
        if g["gate"] != "PASS": sys.exit("REFUSED: reproduction gate did not pass; RED-25 test not run")
        r, F = load(g["last_row"]); lines = ["cut\tprem_minus_mid_median_gap\tp_two_sided\tn_premium\tn_mid\tshuffles\tseed"]
        for k, s in cuts(r, F).items():
            gap, p = perm(s, "PREMIUM", "MID"); lines.append(f"{k}\t{gap:+.2f}\t{p:.4f}\t11\t13\t{NSHUF}\t{SEED}")
        (H / "red25_result.tsv").write_text("\n".join(lines) + "\n"); print("\n".join(lines))
