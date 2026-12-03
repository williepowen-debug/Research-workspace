"""4H intraday shape. Rules: ../README.md (committed before this script ran).
Run from the repository root: .venv/bin/python -I AGENTS/QUBE/collection/intraday/scripts/run.py
"""
import pathlib, datetime as dt
import numpy as np, pandas as pd, yfinance as yf

D = pathlib.Path(__file__).resolve().parents[1]; OUT = D / "out"; C = D.parent
stamp = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
d = yf.download("QQQ", start="1999-03-01", end=dt.date.today().isoformat(), auto_adjust=True, progress=False)
d.columns = d.columns.get_level_values(0); d.index = pd.to_datetime(d.index); d = d[d.index >= "1999-03-10"]
on = d.Open / d.Close.shift(1) - 1; se = d.Close / d.Open - 1
print(f"run {stamp} ET; QQQ adjusted daily {d.index[0].date()} .. {d.index[-1].date()} ({len(d)} sessions)")
print(f"\n1. $1 HELD ONLY OVERNIGHT vs ONLY IN THE SESSION")
for lo in ("1999-03-10", "2004-01-01", "2016-01-01"):
    o, s = (1 + on.loc[lo:].dropna()).prod(), (1 + se.loc[lo:]).prod()
    print(f"  from {lo}: overnight ${o:.2f}, session ${s:.2f}, buy-and-hold ${d.Close.iloc[-1] / d.Close.loc[lo:].iloc[0]:.2f}")
yr = pd.DataFrame({"overnight_pct": on.groupby(on.index.year).apply(lambda x: ((1 + x.dropna()).prod() - 1) * 100),
                   "session_pct": se.groupby(se.index.year).apply(lambda x: ((1 + x).prod() - 1) * 100)}).round(2)
yr.to_csv(OUT / "overnight_session_by_year.csv")
print("  by year (overnight / session, %): " + "; ".join(f"{y} {r.overnight_pct:+.1f}/{r.session_pct:+.1f}" for y, r in yr.iterrows()))
print(f"  years with overnight > session: {(yr.overnight_pct > yr.session_pct).sum()} of {len(yr)}")

ev = pd.read_csv(C / "events/EVENT_DAYS.tsv", sep="\t"); ev["d"] = pd.to_datetime(ev.reaction_session)
print("\n2. ON EVENT DAYS (3B reaction sessions; medians, %)")
evd = set(ev.d)
base = pd.DataFrame({"on": on, "se": se}).loc["2015":]
nb = base[~base.index.isin(evd)]
print(f"  non-event days since 2015: n={len(nb)} overnight {nb.on.median()*100:+.3f} |abs| {nb.on.abs().median()*100:.3f}; session {nb.se.median()*100:+.3f} |abs| {nb.se.abs().median()*100:.3f}")
for cls, g in ev.groupby("event_class"):
    x = base.reindex(g.d).dropna()
    print(f"  {cls}: n={len(x)} overnight {x.on.median()*100:+.3f} |abs| {x.on.abs().median()*100:.3f}; session {x.se.median()*100:+.3f} |abs| {x.se.abs().median()*100:.3f}")

print("\n3. FIRST AND LAST HALF HOUR (Yahoo 5-minute bars, regular session)")
m = yf.download("QQQ", period="60d", interval="5m", auto_adjust=False, prepost=False, progress=False)
m.columns = m.columns.get_level_values(0); m.index = m.index.tz_convert("America/New_York")
m = m.between_time("09:30", "15:55"); m.to_csv(OUT / "bars_5m.csv")
rows = []
for day, g in m.groupby(m.index.date):
    if len(g) < 70: continue  # skip half days / gaps
    hi, lo = g.High.max(), g.Low.min(); f, l = g.between_time("09:30", "09:55"), g.between_time("15:30", "15:55")
    rows.append(dict(day=day, hi_first=f.High.max() >= hi, lo_first=f.Low.min() <= lo, hi_last=l.High.max() >= hi, lo_last=l.Low.min() <= lo,
                     vol_first=f.Volume.sum() / g.Volume.sum() * 100, vol_last=l.Volume.sum() / g.Volume.sum() * 100,
                     open5=float(g.Open.iloc[0]), close5=float(g.Close.iloc[-1])))
t = pd.DataFrame(rows); t.to_csv(OUT / "halfhour.csv", index=False)
n = len(t)
print(f"  sessions {n} ({t.day.min()} .. {t.day.max()}); full sessions only")
print(f"  high or low of the day printed in 09:30-10:00: {((t.hi_first | t.lo_first).mean()*100):.0f}% of sessions; in 15:30-16:00: {((t.hi_last | t.lo_last).mean()*100):.0f}%")
print(f"  share of session volume: first half hour median {t.vol_first.median():.1f}% (mean {t.vol_first.mean():.1f}); last half hour median {t.vol_last.median():.1f}% (mean {t.vol_last.mean():.1f}); an even spread would be 7.7%")

print("\n4. WHAT THE VENDOR'S DAILY OPEN AND CLOSE ARE (before 2026-12-07)")
du = yf.download("QQQ", period="90d", auto_adjust=False, progress=False); du.columns = du.columns.get_level_values(0)
du.index = pd.to_datetime(du.index).date
t["d_open"] = t.day.map(du.Open); t["d_close"] = t.day.map(du.Close)
t["open_diff"] = (t.d_open - t.open5).round(4); t["close_diff"] = (t.d_close - t.close5).round(4)
t[["day", "d_open", "open5", "open_diff", "d_close", "close5", "close_diff"]].to_csv(OUT / "vendor_open_close_check.csv", index=False)
for k, lab in (("open_diff", "daily Open vs first 5-minute bar open (09:30)"), ("close_diff", "daily Close vs last 5-minute bar close (15:55-16:00)")):
    x = t[k].dropna()
    print(f"  {lab}: n={len(x)}, exact {int((x.abs() < 0.005).sum())}, within $0.05 {int((x.abs() <= 0.05).sum())}, median |diff| ${x.abs().median():.3f}, max |diff| ${x.abs().max():.2f}")
print("  12/02 daily Close (Yahoo, unadjusted) vs Invesco's published closing price: see 4D (both 666.26).")
