#!/usr/bin/env python3
"""Q3 per collection/QUESTIONS.md (definition 12/02; reading and implementation 8ce7379323, 12/03 09:43 ET, before this run)."""
import pathlib, numpy as np, pandas as pd
HERE = pathlib.Path(__file__).resolve().parent; C = HERE.parents[2]
x = pd.read_excel(C / "refresh_2026-12-02/source/kre_navhist.xlsx", header=3).iloc[:, :3]; x.columns = ["Date", "NAV", "Shares"]
x = x[pd.to_datetime(x.Date, format="%d-%b-%Y", errors="coerce").notna()].copy(); x["Date"] = pd.to_datetime(x.Date, format="%d-%b-%Y")
x = x.set_index("Date").sort_index().astype(float); x = x[x.index >= "2010-10-01"]
assert x.loc["2014-10-07","Shares"] == 39302585; x.loc["2014-10-07","Shares"] = 56652585.0   # CORRECTION 2026-12-08: total net assets / NAV (see ../README.md)
nav, sh = x.NAV, x.Shares
hi = nav.rolling(252, min_periods=200).max(); depth = nav / hi - 1 <= -0.10
d5 = sh / sh.shift(5) - 1; drop = d5 <= -0.15
eligible = (nav.index >= "2011-10-24")
n = len(nav); pos = np.arange(n)
fwd21 = nav.shift(-21) / nav - 1; fwd63 = nav.shift(-63) / nav - 1
fmin63 = pd.Series([nav.iloc[i + 1:i + 64].min() / nav.iloc[i] - 1 if i + 63 < n else np.nan for i in range(n)], index=nav.index)
fmax63 = pd.Series([nav.iloc[i + 1:i + 64].max() / nav.iloc[i] - 1 if i + 63 < n else np.nan for i in range(n)], index=nav.index)
complete = fwd63.notna()
def episodes(mask):
    days = list(nav.index[mask & eligible & complete]); out, last = [], None
    for dd in days:
        i = nav.index.get_loc(dd)
        if last is None or i - last > 20: out.append(dd); last = i
    return out, len(days)
L = []
def say(s): L.append(s); print(s)
say(f"Q3 run {pd.Timestamp.now(tz='America/New_York'):%Y-%m-%d %H:%M} ET; State Street NAV and shares {nav.index[0].date()} to {nav.index[-1].date()} (NAV, not total return)")
rows = []
for name, m in [("SITUATION", depth & drop), ("DEPTH", depth & (d5 > -0.15)), ("DRIFT", pd.Series(True, index=nav.index))]:
    if name == "DRIFT":
        ds = nav.index[eligible & complete]; ep = list(ds); nd = len(ds)
    else:
        ep, nd = episodes(m)
    e = pd.Index(ep)
    r = dict(arm=name, episodes=len(e), days=nd, fall5_63=(fmin63[e] <= -0.05).mean() * 100, rise5_63=(fmax63[e] >= 0.05).mean() * 100,
             med21=fwd21[e].median() * 100, med63=fwd63[e].median() * 100, up63=(fwd63[e] > 0).mean() * 100)
    rows.append(r)
    if name == "SITUATION": say("SITUATION episodes: " + ", ".join(f"{d.date()} (shares {d5[d]*100:+.1f}%, NAV {(nav[d]/hi[d]-1)*100:+.1f}% from high, fwd63 {fwd63[d]*100:+.1f}%)" for d in e))
t = pd.DataFrame(rows); t.to_csv(HERE / "arms.csv", index=False, float_format="%.3f"); say(t.round(1).to_string(index=False))
s_, d_ = t.set_index("arm").loc["SITUATION"], t.set_index("arm").loc["DEPTH"]
diff = s_.fall5_63 - d_.fall5_63
lab = "TOO FEW TO SAY" if s_.episodes < 8 else ("TESTED, INFORMATIVE" if abs(diff) >= 15 else "TESTED, NO EDGE")
say(f"further-fall rate SITUATION {s_.fall5_63:.1f}% vs DEPTH {d_.fall5_63:.1f}% (difference {diff:+.1f} pts; SITUATION n={int(s_.episodes)}) -> {lab}")
cur = nav.index[(depth & drop) & (nav.index >= "2026-11-01")]
say("2026-11 qualifying days (excluded, windows incomplete): " + (", ".join(f"{d.date()} shares {d5[d]*100:+.1f}% NAV {(nav[d]/hi[d]-1)*100:+.1f}%" for d in cur) or "none"))
(HERE / "OUTPUT.txt").write_text("\n".join(L) + "\n")
