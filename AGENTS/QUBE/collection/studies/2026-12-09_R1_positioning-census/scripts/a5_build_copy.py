#!/usr/bin/env python3
# COPY of collection/2026-12-02_A5_short-data/scripts/build.py for overnight R1 (2026-12-09); one change: the daily-file lookback cap 60 -> 400 calendar days. Writes into this study folder only.
"""A5 — QQQ short interest (FINRA, twice monthly) and daily short-sale VOLUME (FINRA Reg SHO, consolidated NMS file).
Rebuild (repo root): .venv/bin/python -I AGENTS/QUBE/collection/<folder>/scripts/build.py [--days 25]
⚠️ Two different things: SHORT INTEREST = shares held short at a settlement date (a position, published ~8 business days
later). SHORT-SALE VOLUME = shares sold short that day (a flow; includes market-maker hedging; NOT a position). Never mix them.
Sources: api.finra.org consolidatedShortInterest (public, no login); cdn.finra.org/equity/regsho/daily/CNMSshvol<date>.txt.
"""
import sys, json, time, urllib.request, pathlib, datetime as dt
import pandas as pd
HERE = pathlib.Path(__file__).resolve().parents[1]; SRC = HERE / "sources"; SRC.mkdir(exist_ok=True)
UA = {"User-Agent": "QUBE research script", "Accept": "application/json", "Content-Type": "application/json"}
NDAYS = int(sys.argv[sys.argv.index("--days") + 1]) if "--days" in sys.argv else 25
out = []
def say(s): print(s); out.append(str(s))
say(f"A5 build run {dt.datetime.now().isoformat(timespec='seconds')} ET box")
rows = []
for y in range(2016, dt.date.today().year + 1):
    body = json.dumps({"limit": 100, "compareFilters": [{"compareType": "equal", "fieldName": "symbolCode", "fieldValue": "QQQ"}],
                       "dateRangeFilters": [{"fieldName": "settlementDate", "startDate": f"{y}-01-01", "endDate": f"{y}-12-31"}]}).encode()
    raw = urllib.request.urlopen(urllib.request.Request(
        "https://api.finra.org/data/group/otcMarket/name/consolidatedShortInterest", data=body, headers=UA), timeout=60).read()
    got = json.loads(raw) if raw.strip() else []          # an empty body = no rows for that year (the dataset's coverage starts later)
    if not got: say(f"  {y}: no rows returned")
    rows += got; time.sleep(0.3)
(SRC / "finra_short_interest_QQQ.json").write_text(json.dumps(rows))
si = pd.DataFrame(rows)[["settlementDate", "currentShortPositionQuantity", "averageDailyVolumeQuantity", "daysToCoverQuantity", "changePercent", "revisionFlag"]]
si = si.drop_duplicates("settlementDate", keep="last").sort_values("settlementDate"); si.to_csv(HERE / "short_interest_QQQ.csv", index=False)
say(f"SHORT INTEREST (position): {len(si)} settlement dates {si.settlementDate.iloc[0]} .. {si.settlementDate.iloc[-1]}")
for _, x in si.tail(8).iterrows():
    say(f"  {x.settlementDate}  short {x.currentShortPositionQuantity/1e6:6.1f}M sh  days-to-cover {x.daysToCoverQuantity}  chg {x.changePercent}%")
s = si.currentShortPositionQuantity
say(f"  latest vs history since {si.settlementDate.iloc[0][:4]}: {100*(s < s.iloc[-1]).mean():.0f}th percentile; max {s.max()/1e6:.1f}M on {si.settlementDate.iloc[s.values.argmax()]}")
say("  (shares short as % of shares outstanding not computed: the fund's own daily share count is not held; see A4)")
vol = []; d = dt.date.today()
while len(vol) < NDAYS and d > dt.date.today() - dt.timedelta(400):  # R1 copy: 60 -> 400 calendar days for a one-year percentile
    d -= dt.timedelta(1)
    if d.weekday() > 4: continue
    u = f"https://cdn.finra.org/equity/regsho/daily/CNMSshvol{d:%Y%m%d}.txt"
    try: txt = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA["User-Agent"]}), timeout=30).read().decode()
    except Exception as e: continue
    line = next((l for l in txt.splitlines() if l.split("|")[1:2] == ["QQQ"]), None)
    if line:
        (SRC / "regsho_QQQ_lines.txt").open("a").write(line + "\n")
        f = line.split("|"); vol.append(dict(date=str(d), short_volume=float(f[2]), short_exempt=float(f[3]), total_volume_reported=float(f[4])))
    time.sleep(0.2)
v = pd.DataFrame(vol).sort_values("date"); v["short_volume_ratio_pct"] = (100 * v.short_volume / v.total_volume_reported).round(1)
v.to_csv(HERE / "short_sale_volume_QQQ_daily.csv", index=False)
say(f"\nSHORT-SALE VOLUME (daily flow, FINRA-reported venues only; NOT short interest): {len(v)} days {v.date.iloc[0]} .. {v.date.iloc[-1]}")
for _, x in v.tail(10).iterrows(): say(f"  {x.date}  short-sale volume {x.short_volume/1e6:5.1f}M of {x.total_volume_reported/1e6:5.1f}M reported = {x.short_volume_ratio_pct}%")
say(f"  ratio over the window: median {v.short_volume_ratio_pct.median():.1f}%, min {v.short_volume_ratio_pct.min()}%, max {v.short_volume_ratio_pct.max()}%")
say("  'total volume' here is FINRA-reported off-exchange/TRF volume, not consolidated tape volume (A1 has tape volume).")
(HERE / "summary.txt").write_text("\n".join(out) + "\n")
