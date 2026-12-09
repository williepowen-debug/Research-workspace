"""Q38 (QUESTIONS.md, 09733a6cd0): did KRE's holdings trade unusually heavily on 12/03 even for such a day, and more than banks KRE does not hold?"""
import pathlib, numpy as np, pandas as pd
H = pathlib.Path(__file__).resolve().parent; C = H.parents[1]; out = []
def say(s=""): print(s); out.append(s)
def load(folder, tickers):
    cl, vo = {}, {}
    for t in tickers:
        d = pd.read_csv(folder / f"{t}.csv", index_col=0); d.index = pd.to_datetime(d.index.str[:10])
        cl[t], vo[t] = d.Close, d.Volume
    return pd.DataFrame(cl).sort_index(), pd.DataFrame(vo).sort_index()
h = pd.read_csv(C / "2026-12-02_holdings" / "holdings_2026-12-01.csv"); hold = list(h[h.Ticker.str.match(r"^[A-Z.]+$", na=False)].Ticker)
ctrl = ["BAC","BNY","C","FCNCA","FITB","JPM","KEY","NTRS","PNC","USB","WFC"]
hc, hv = load(C / "studies" / "2026-12-09_Q36" / "source_full", hold)
cc, cv = load(H / "source_control", ctrl)
E = pd.Timestamp("2026-12-03")
# Part 1: PROME's fixed base
base = hv.loc["2026-08-20":"2026-11-12"]; assert len(base) == 60, len(base)
med = base.median(); ratio = hv / med
L = ratio.median(axis=1)
pct = (L < L.loc[E]).mean() * 100
exc = ((hv.loc[E] - med) * hc.loc[E]).sum(); normal = (med * hc.loc[E]).sum()
say(f"Part 1 (fixed base 2026-08-20..2026-11-12): L(12/03) {L.loc[E]:.3f}; percentile {pct:.1f} of {L.notna().sum()} sessions; "
    f"excess dollar volume ${exc/1e9:.2f}B on a normal ${normal/1e9:.2f}B")
say("   other days: " + ", ".join(f"{d} {L.loc[d]:.2f}" for d in ["2026-11-19","2026-11-20","2026-12-04","2026-12-07","2026-12-08"]))
top = L.sort_values(ascending=False).head(8); say("   top sessions: " + ", ".join(f"{d.date()} {v:.2f}" for d, v in top.items()))
v1 = abs(L.loc[E] - 1.51) <= 0.02 and abs(pct - 98) <= 2
say("   PROME's figure: " + ("VERIFIED" if v1 else "REFUTED"))
# Part 2: rolling base
def roll_L(v):
    m = v.rolling(60).median().shift(1); return (v / m).median(axis=1).where(m.notna().sum(axis=1) > 0)
Lh, Lc = roll_L(hv), roll_L(cv)
ok = Lh.notna() & Lc.notna(); Lh, Lc = Lh[ok], Lc[ok]; R = Lh / Lc
k = pd.read_csv(C / "prices" / "KRE.csv", parse_dates=["Date"]).set_index("Date")
kr = ((k.Close + k.Dividends) / k.Close.shift(1) - 1).reindex(Lh.index)
down = kr[(kr <= -0.015) & (kr.index != E)].index
say(f"Part 2 (rolling 60-session base): usable {Lh.index[0].date()} to {Lh.index[-1].date()} ({len(Lh)} sessions); comparison set {len(down)} KRE down days of 1.5% or more")
q = lambda s, p: s.loc[down].quantile(p)
say(f"   12/03: L_h {Lh.loc[E]:.3f}  L_c {Lc.loc[E]:.3f}  R {R.loc[E]:.3f}")
for nm, s in (("L_h", Lh), ("L_c", Lc), ("R", R)):
    say(f"   {nm}: down days median {s.loc[down].median():.3f}, 75th {q(s,.75):.3f}, 90th {q(s,.90):.3f}; 12/03 percentile among them {(s.loc[down] < s.loc[E]).mean()*100:.0f}; "
        f"log z {(np.log(s.loc[E]) - np.log(s.loc[down]).mean()) / np.log(s.loc[down]).std():+.2f}")
tab = pd.DataFrame({"KRE_ret_pct": kr.loc[down.union([E])] * 100, "L_h": Lh, "L_c": Lc, "R": R}).loc[down.union([E])].round(3)
tab.to_csv(H / "down_days.csv"); say(tab.to_string())
if Lh.loc[E] > q(Lh, .9) and R.loc[E] > q(R, .9): lab = "SOLD IN SIZE"
elif Lh.loc[E] <= q(Lh, .75): lab = "ORDINARY FOR THE DAY"
else: lab = "INCONCLUSIVE (" + ("L_h above the 90th but R not" if Lh.loc[E] > q(Lh, .9) else "L_h between the 75th and 90th") + ")"
say("LABEL: " + lab)
(H / "RESULT.txt").write_text("\n".join(out) + "\n")
