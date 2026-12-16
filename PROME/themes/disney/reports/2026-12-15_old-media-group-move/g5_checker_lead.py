"""Test of the crowding checker's lead CC4 (post hoc; added after PROME relayed it at about 23:25 ET).
Usage: /home/willi/Research-workspace/.venv/bin/python g5_checker_lead.py <dir>
Model: DIS daily log return = a + b1*RSP + b2*XLK + b3*PEER (equal-weight peer basket), fitted on
2026-01-05 to 2026-10-05 (out of sample) or on the episode itself (in sample); applied to 2026-10-07..12-14.
'Own' = Disney's summed log return minus the fitted factor part (the intercept counts as own).
Peer baskets: the checker's (CHTR, CMCSA, FOXA, TKO, OMC) and this report's B1 and B2."""
import sys, numpy as np, pandas as pd
d = sys.argv[1] if len(sys.argv) > 1 else "."
px = pd.read_csv(f"{d}/raw_g1_closes.csv", index_col=0, parse_dates=True).dropna(how="all")
lr = np.log1p(px.pct_change())
baskets = {"checker CHTR,CMCSA,FOXA,TKO,OMC": ["CHTR","CMCSA","FOXA","TKO","OMC"],
           "B1": ["CMCSA","CHTR","FOXA","NWSA","NXST","SIRI","AMCX","TKO"], "B2": ["CMCSA","CHTR","FOXA","NWSA","TKO"]}
E = lr.loc["2026-10-07":"2026-12-14"]; F = lr.loc["2026-01-05":"2026-10-05"]
lines = [f"Disney summed log return, episode: {100*E['DIS'].sum():.1f} log points"]
for name, B in baskets.items():
    lines.append(f"peer basket {name}: equal-weight price change 10-06 to 12-14 {100*((1+px.pct_change().loc['2026-10-07':'2026-12-14', B].mean(axis=1)).prod()-1):+.1f}%")
    for fitlab, W in [("fit 2026-01-05 to 10-05 (out of sample)", F), ("fit on episode (IN SAMPLE, over-reads)", E)]:
        for factors in (["RSP","XLK"], ["RSP","XLK","PEER"]):
            X = pd.DataFrame({"RSP": W["RSP"], "XLK": W["XLK"], "PEER": W[B].mean(axis=1)})[factors]
            y = W["DIS"]; m = y.notna() & X.notna().all(axis=1)
            A = np.column_stack([np.ones(m.sum()), X[m].values]); beta = np.linalg.lstsq(A, y[m].values, rcond=None)[0]
            XE = pd.DataFrame({"RSP": E["RSP"], "XLK": E["XLK"], "PEER": E[B].mean(axis=1)})[factors]
            parts = {f: 100*beta[i+1]*XE[f].sum() for i, f in enumerate(factors)}
            own = 100*E["DIS"].sum() - sum(parts.values())
            lines.append(f"  {fitlab}, factors {'+'.join(factors)}: betas " + ", ".join(f"{f} {beta[i+1]:.2f}" for i, f in enumerate(factors))
                         + " | parts " + ", ".join(f"{f} {v:+.1f}" for f, v in parts.items()) + f" | own {own:.1f} of {100*E['DIS'].sum():.1f}")
print("\n".join(lines)); open(f"{d}/raw_g5_checker_lead.txt", "w").write("\n".join(lines) + "\n")
