#!/usr/bin/env python3
"""QUBE SET 2B item 3: daily QQQ options VOLUME and put/call VOLUME ratio from OCC's public volume query.

Run (repo root): .venv/bin/python -I AGENTS/QUBE/collection/options/scripts/occ_volume_history.py
Writes a NEW folder AGENTS/QUBE/collection/options/occ_history_<run date>_<HHMM>/ (raw monthly CSVs + daily table).

Source: https://marketdata.theocc.com/volume-query (reportType=M, symbolType=U, symbol=QQQ, all account types,
all products, calls and puts). OCC serves only the last two years ("Report date cannot be prior to 2 years"), so
the history starts in the earliest month it accepts. Cboe's longer history is not used: Cboe has blocked this
machine since 2026-11-20 (root Data Hygiene, Blocked sites). One request per month, 1 s apart, by curl under its own client string (Python-urllib's default got 403).

Definitions (written 2026-12-02 22:5x ET before the first run's output was read):
  * Daily volume = sum of OCC `quantity` over every row of that activity date: all QQQ option roots (QQQ and the
    adjusted 1QQQ/2QQQ/4QQQ roots, also reported separately), all exchanges, all account types (C customer,
    F firm, M market maker). ⚠️ Summing account types likely counts each side of a trade once (a customer buy
    against a market-maker sell = 2), i.e. about twice the contracts traded: UNVERIFIED. The ratio and the
    percentile below are unaffected by a constant factor; levels are quoted as "OCC side-count".
  * Put/call volume ratio = puts / calls, same sum.
  * Percentile of the latest day = share of days in the window with a value <= the latest (inclusive), n stated.
  * Account-type columns are saved for the record only. They are NOT flow: no initiator, no opening or closing,
    no buyer or seller is inferred from them.
"""
import datetime as dt, io, pathlib, subprocess, sys, time
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[5]
BASE = ROOT / "AGENTS" / "QUBE" / "collection" / "options"
URL = ("https://marketdata.theocc.com/volume-query?format=csv&volumeQueryType=O&symbolType=U&symbol=QQQ"
       "&accountType=ALL&productKind=ALL&porc=BOTH&reportType=M&reportDate={d}")

now = dt.datetime.now()
OUT = BASE / f"occ_history_{now:%Y-%m-%d_%H%M}"
if OUT.exists():
    sys.exit(f"STOP: {OUT} exists")
(OUT / "raw").mkdir(parents=True)
lines = []
def say(s=""):
    print(s); lines.append(str(s))

months, y, m = [], now.year, now.month
for _ in range(26):
    months.append(dt.date(y, m, 1)); m -= 1
    if m == 0: y, m = y - 1, 12
frames, refused = [], []
for d in sorted(months):
    # curl, under its own default client string: OCC answered Python-urllib's default with 403 on 2026-12-02
    # 22:45 ET and curl with 200. No browser string is faked; if curl is refused too, the run stops.
    res = subprocess.run(["curl", "-s", "-f", "-m", "60", URL.format(d=d.strftime("%Y%m%d"))], capture_output=True, text=True)
    if res.returncode != 0:
        sys.exit(f"STOP: OCC refused or failed for {d:%Y-%m} (curl rc {res.returncode}); no workaround (root Data Hygiene)")
    body = res.stdout
    if not body.startswith("quantity"):
        refused.append(f"{d:%Y-%m}: {body.strip()[:80]}"); time.sleep(1); continue
    (OUT / "raw" / f"occ_QQQ_{d:%Y-%m}.csv").write_text(body)
    f = pd.read_csv(io.StringIO(body), usecols=range(7))
    frames.append(f); time.sleep(1)
say(f"OCC volume history run {now.isoformat(timespec='seconds')} local (ET box); months fetched {len(frames)}; not served: {len(refused)}")
for r in refused: say(f"  not served {r}")

a = pd.concat(frames)
a["date"] = pd.to_datetime(a.actdate, format="%m/%d/%Y")
a["root"] = a.symbol.where(a.symbol == "QQQ", "adjusted")
g = a.pivot_table(index="date", columns="porc", values="quantity", aggfunc="sum").fillna(0)
g.columns = ["call" if c == "C" else "put" for c in g.columns]
g["total"] = g.call + g.put; g["pc_ratio"] = g.put / g.call
acct = a.pivot_table(index="date", columns="actype", values="quantity", aggfunc="sum").fillna(0).add_prefix("acct_")
adj = a[a.root == "adjusted"].groupby("date").quantity.sum().rename("adjusted_roots")
daily = g.join(acct).join(adj).fillna(0)
daily.to_csv(OUT / "qqq_options_volume_daily_occ.csv")

last = daily.index.max(); n = len(daily)
say(f"Window {daily.index.min():%Y-%m-%d} .. {last:%Y-%m-%d}, {n} activity days (OCC side-count; see docstring)")
L = daily.loc[last]
pct = lambda col: 100.0 * (daily[col] <= L[col]).mean()
say(f"Latest day {last:%Y-%m-%d}: total {int(L.total):,} (pctile {pct('total'):.0f} of {n}); calls {int(L.call):,}, puts {int(L.put):,}; "
    f"put/call {L.pc_ratio:.2f} (pctile {pct('pc_ratio'):.0f} of {n})")
say(f"Window medians: total {int(daily.total.median()):,}; put/call {daily.pc_ratio.median():.2f}")
say("\nLast 10 days:")
say(daily[["call", "put", "total", "pc_ratio"]].tail(10).round(2).to_string())
mo = daily.resample("MS")[["call", "put", "total"]].mean().round(0)
mo["pc_ratio"] = (daily.resample("MS").put.sum() / daily.resample("MS").call.sum()).round(2)
say("\nMonthly average daily volume and put/call:")
say(mo.to_string())
(OUT / "summary.txt").write_text("\n".join(lines) + "\n")
print(f"\nwrote {OUT.relative_to(ROOT)}")
