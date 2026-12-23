"""QUBE stack reading per collection/QUESTIONS.md § Q19 (rules committed 9fbc24319e before the first reading).
Usage (repo root): .venv/bin/python -I AGENTS/QUBE/collection/stack/build_stack.py --out <dated folder>
  --gamma NEGATIVE|POSITIVE --gamma-src <positioning README> --events DOWN|UP|NEUTRAL --events-src "<owner, id, date, grade>"
Pulls ^VIX/^VIX3M (Yahoo) and BAMLH0A0HYM2, DGS10 (FRED) into <out>/sources; prints family leans, fire state, baseline."""
import argparse, subprocess, io, json
from pathlib import Path
import numpy as np, pandas as pd, yfinance as yf
ap = argparse.ArgumentParser()
for a in ("--out", "--gamma", "--gamma-src", "--events", "--events-src"): ap.add_argument(a, required=True)
ap.add_argument("--prev-fire-state", default="AUTO", help="AUTO (default): read the latest earlier reading.json in collection/stack/; or FIRE_DOWN/FIRE_UP/NONE to override")
A = ap.parse_args()
HERE = Path(__file__).resolve().parent; COL = HERE.parent
out = Path(A.out); src = out / "sources"; src.mkdir(parents=True, exist_ok=True)
q = pd.read_csv(COL / "prices/QQQ.csv", index_col=0, parse_dates=True).dropna(subset=["Close"])
s = pd.read_csv(COL / "prices/SMH.csv", index_col=0, parse_dates=True).dropna(subset=["Close"])
asof = q.index[-1]
c = q.Close; sma200 = c.rolling(200).mean(); sma50 = c.rolling(50).mean()
trend = ("DOWN" if c.iloc[-1] < sma200.iloc[-1] and sma50.iloc[-1] < sma50.iloc[-11] else
         "UP" if c.iloc[-1] > sma200.iloc[-1] and sma50.iloc[-1] > sma50.iloc[-11] else "NEUTRAL")
# leadership on ADJUSTED closes, as Q18 defines the chip state (fix 2026-12-04 after the independent read)
adj = yf.download(["QQQ", "SMH"], period="2y", interval="1d", auto_adjust=False, progress=False)["Adj Close"].dropna()
# 2026-12-23: Yahoo's history dropped its 12/22 bars, which shifts the 20- and 50-session windows by a session with no tell.
# A session the running price files hold and the download lacks is filled from the running close x the next session's
# adjustment factor (wrong only if that next session is an ex-date), and named in reading.json; a gap neither side can fill stops the run.
gaps = []
if adj.index[-1] == asof:
    for d_ in [x for x in q.index[-120:] if x not in adj.index]:
        nx = adj.index[adj.index > d_][0]
        if d_ not in s.index or nx not in s.index: raise SystemExit(f"STOP: {d_.date()} missing from the adjusted pull and cannot be filled from the running files")
        adj.loc[d_, ["QQQ", "SMH"]] = [q.Close[d_] * adj.loc[nx, "QQQ"] / q.Close[nx], s.Close[d_] * adj.loc[nx, "SMH"] / s.Close[nx]]
        gaps.append(str(d_.date()))
    adj = adj.sort_index()
adj.to_csv(src / "yahoo_QQQ_SMH_adjclose.csv")
if adj.index[-1] != asof: raise SystemExit(f"STOP: adjusted SMH/QQQ last date {adj.index[-1].date()} != QQQ running file {asof.date()}")
r = adj["SMH"] / adj["QQQ"]; r50 = r.rolling(50).mean(); r20 = r.iloc[-1] / r.iloc[-21] - 1
lead = "DOWN" if r.iloc[-1] < r50.iloc[-1] and r20 < 0 else "UP" if r.iloc[-1] > r50.iloc[-1] and r20 > 0 else "NEUTRAL"
last = q.iloc[-20:]; chg = q.Close.diff().iloc[-20:]
vr = last.Volume[chg < 0].mean() / last.Volume[chg > 0].mean()
flows = "DOWN" if vr >= 1.20 else "UP" if vr <= 0.83 else "NEUTRAL"
comp = [trend, lead, flows]
price = next((d for d in ("DOWN", "UP") if comp.count(d) >= 2), "NEUTRAL")
vix = yf.download(["^VIX", "^VIX3M"], period="3mo", interval="1d", auto_adjust=False, progress=False)["Close"].dropna()
vix.to_csv(src / "yahoo_VIX_VIX3M.csv")
vd = vix.index[-1]; term = vix["^VIX3M"].iloc[-1] / vix["^VIX"].iloc[-1]
posv = ("DOWN" if A.gamma == "NEGATIVE" and term < 1.00 else "UP" if A.gamma == "POSITIVE" and term >= 1.10 else "NEUTRAL")
def fred(sid):
    # 2026-12-21: FRED's chart host (fred.stlouisfed.org/graph/fredgraph.csv) is a fleet STOP since 12/19
    # (PROME/registry/SITE_STOPS.md); read the keyed data host instead, as routine.py does. One request, no retry.
    import urllib.request, urllib.parse
    root = HERE.parents[3]
    key = next(l.split("=", 1)[1].strip() for l in open(root / "FORGE/tools/market-data/.env") if l.startswith("FRED_API_KEY="))
    u = "https://api.stlouisfed.org/fred/series/observations?" + urllib.parse.urlencode({"series_id": sid, "api_key": key, "file_type": "json", "observation_start": "2025-01-01"})
    obs = json.loads(urllib.request.urlopen(u, timeout=60).read())["observations"]
    d = pd.DataFrame([(o["date"], o["value"]) for o in obs], columns=["date", "v"]); d["v"] = pd.to_numeric(d.v, errors="coerce")
    d.to_csv(src / f"fred_{sid}.csv", index=False, header=["observation_date", sid])  # no key in the saved file
    return d.dropna().set_index("date").v
hy = fred("BAMLH0A0HYM2") * 100; ten = fred("DGS10")
hych = hy.iloc[-1] - hy.iloc[-11]
credit = "DOWN" if hych >= 15 else "UP" if hych <= -15 else "NEUTRAL"
fam = {"PRICE": price, "POSITIONING_VOL": posv, "CREDIT": credit, "EVENTS": A.events}
votes = list(fam.values())
stack = next((d for d in ("DOWN", "UP") if votes.count(d) >= 3), None)
state = f"FIRE_{stack}" if stack else "NONE"
prev_src = "override"
if A.prev_fire_state == "AUTO":
    prior = []
    for f in HERE.glob("*/reading.json"):
        if f.parent.resolve() == out.resolve(): continue
        d = json.loads(f.read_text())
        if d.get("asof", "9999") < str(asof.date()): prior.append((d["asof"], str(f.parent.name), d.get("state", "NONE")))
    prev_state, prev_src = (sorted(prior)[-1][2], sorted(prior)[-1][1]) if prior else ("NONE", "no earlier reading (first stack session)")
else: prev_state = A.prev_fire_state
fire = stack is not None and prev_state != state
# baseline: ^NDX A1 ex 1999-2003, 21-session forward sign by depth bucket
nd = pd.read_csv(COL / "2026-12-02_A1_price-history/sources/yahoo_NDX.csv", index_col=0, parse_dates=True).Close.dropna()
dd = nd / nd.rolling(252, min_periods=252).max() - 1; fwd = nd.shift(-21) / nd - 1
ok = dd.notna() & fwd.notna() & (nd.index >= "1987-01-01") & ~((nd.index >= "1999-01-01") & (nd.index <= "2003-12-31"))  # 1987 start: fix 2026-12-04
bins = [-1, -0.20, -0.15, -0.10, -0.05, 1e-9]; labels = ["20%+", "15-20", "10-15", "5-10", "0-5"]
bk = pd.cut(dd[ok], bins, labels=labels)
hi252 = c.iloc[-252:].max(); depth = c.iloc[-1] / hi252 - 1
mybin = pd.cut(pd.Series([depth]), bins, labels=labels).iloc[0]
sel = fwd[ok][bk == mybin]
base = {"bucket": str(mybin), "n_days": int(len(sel)), "share_down": round(float((sel < 0).mean()), 3), "share_up": round(float((sel > 0).mean()), 3),
        "median_21d": round(float(sel.median()), 4)}
res = dict(asof=str(asof.date()), qqq_close=round(float(c.iloc[-1]), 2), depth_vs_252_high=round(float(depth), 4),
           price=dict(family=price, trend=trend, close=round(float(c.iloc[-1]), 2), sma200=round(float(sma200.iloc[-1]), 2),
                      sma50=round(float(sma50.iloc[-1]), 2), sma50_10ago=round(float(sma50.iloc[-11]), 2),
                      leadership=lead, adj_sessions_filled=gaps, smh_qqq_vs_50d=round(float(r.iloc[-1] / r50.iloc[-1] - 1), 4), smh_qqq_20d=round(float(r20), 4),
                      flows=flows, vol_down_over_up_20d=round(float(vr), 3)),
           positioning_vol=dict(family=posv, gamma=A.gamma, gamma_src=A.gamma_src, vix_asof=str(vd.date()),
                                vix=round(float(vix["^VIX"].iloc[-1]), 2), vix3m=round(float(vix["^VIX3M"].iloc[-1]), 2), vix3m_over_vix=round(float(term), 3)),
           credit=dict(family=credit, hy_oas_bp=round(float(hy.iloc[-1]), 0), hy_asof=hy.index[-1], hy_10obs_change_bp=round(float(hych), 0),
                       hy_10obs_ago=hy.index[-11], ten_year=float(ten.iloc[-1]), ten_asof=ten.index[-1]),
           events=dict(family=A.events, src=A.events_src),
           votes=fam, stack=f"{votes.count('DOWN')} of 4 DOWN, {votes.count('UP')} of 4 UP",
           state=state, prev_state_used=prev_state, prev_state_source=prev_src, fire=fire, baseline=base)
(out / "reading.json").write_text(json.dumps(res, indent=1, default=str))
print(json.dumps(res, indent=1, default=str))
