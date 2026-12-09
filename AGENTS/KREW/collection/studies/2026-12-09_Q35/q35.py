"""Q35 (QUESTIONS.md, aacf1f0452): was the 12/04 redemption KRE alone? KBE, XLF (State Street), KRE; IAT two-date read."""
import pathlib, numpy as np, pandas as pd
H = pathlib.Path(__file__).resolve().parent; out = []
def say(s=""): print(s); out.append(s)
def load(t):
    nh = pd.read_excel(H / "source" / f"navhist_{t}.xlsx", header=3).iloc[:, :4]; nh.columns = ["Date","NAV","Shares","TNA"]
    nh["Date"] = pd.to_datetime(nh.Date, format="%d-%b-%Y", errors="coerce")
    for c in ("NAV","Shares","TNA"): nh[c] = pd.to_numeric(nh[c].astype(str).str.replace(",", ""), errors="coerce")
    nh = nh.dropna().set_index("Date").sort_index()
    if t == "kre" and nh.loc["2014-10-07","Shares"] == 39302585: nh.loc["2014-10-07","Shares"] = round(nh.loc["2014-10-07","TNA"] / nh.loc["2014-10-07","NAV"])
    return nh
say("Q35 run. Counts dated D carry the orders of D-1 (Q34).")
res = {}
for t in ("kre", "kbe", "xlf"):
    nh = load(t); s = nh.Shares; p = s.pct_change() * 100
    hist = p[(p.index >= "2012-01-03") & (p.index < "2026-12-02") & (s.shift(1) >= 1e6)].dropna()
    lo1, lo5, hi95 = hist.quantile([.01, .05, .95])
    say(f"{t.upper()}: latest count {s.index[-1].date()}; own one-day % history n {len(hist)}: 1st pct {lo1:+.2f}%, 5th {lo5:+.2f}%, 95th {hi95:+.2f}%")
    w = p.loc["2026-12-02":]
    for dt, v in w.items():
        say(f"    {dt.date()} shares {s.loc[dt]/1e6:8.2f}M  change {v:+7.2f}%  ({s.loc[dt]-s.shift(1).loc[dt]:+,.0f})  percentile {(hist < v).mean()*100:5.1f}")
    res[t] = dict(w=p.loc["2026-12-03":], lo1=lo1, lo5=lo5, hi95=hi95)
iat0, iat1 = 10_800_000, 10_750_000
say(f"IAT (iShares page, current count only): 10,800,000 as of Dec 02 -> 10,750,000 as of Dec 08 = {(iat1/iat0-1)*100:+.2f}% (two dates, no history)")
say("KBWB, QABA, IWM: UNAVAILABLE (no dated share history in any source KREW uses)")
kre404 = res["kre"]["w"].loc["2026-12-04"]
only = kre404 < res["kre"]["lo1"] and not (res["kbe"]["w"] < res["kbe"]["lo5"]).any() and not (res["xlf"]["w"] < res["xlf"]["lo5"]).any()
wrap = (res["kbe"]["w"] > res["kbe"]["hi95"]).any() or (iat1 / iat0 - 1) > 0.05
broad = (res["xlf"]["w"] < res["xlf"]["lo5"]).any()
labs = [n for n, c in (("ONLY KRE", only), ("CHANGE OF WRAPPER", wrap), ("BROAD RISK CUT", broad)) if c]
say("CLASSES THAT APPLY: " + (", ".join(labs) if labs else "none of the three") + "  (IWM unavailable; XLF is the only non-bank fund)")
(H / "RESULT.txt").write_text("\n".join(out) + "\n")
