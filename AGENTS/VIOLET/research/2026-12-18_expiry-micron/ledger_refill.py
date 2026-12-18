#!/usr/bin/env python3
"""One-session ledger catch-up for 12/16 and 12/17 (and the CFTC rows). Sources: Cboe History files saved by this
session (argv[1] = folder), Cboe VX settlement CSV, CFTC public reporting service. Appends only; no row is rewritten."""
import csv, datetime as d, subprocess, sys, json, urllib.request, urllib.parse
from pathlib import Path
V = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(V / "scripts"))
import backfill as bf, cftc_cot as cot
src = Path(sys.argv[1]); days = ["2026-12-16", "2026-12-17"]
now = d.datetime.now(d.timezone.utc).isoformat(timespec="seconds")
# 1. VX_DAILY: Cboe pass only (no vendor pass), then same-date settlements
hdr, rows = bf.load_existing(); before = {k: dict(v) for k, v in rows.items()}
hist, failed = bf.fetch_all_cboe(); assert not failed, failed
bf.backfill_spot_cboe(rows, today="2026-12-18", hist=hist, failed=set())
setl = {"2026-12-16": (22.8234, 22.8999), "2026-12-17": (20.7277, 21.2989)}   # VX/F7, VX/G7
for k in days:
    f, g = setl[k]; p = round((g / f - 1) * 100, 3)
    rows[k].update(m1m2_strict_pct=p, m1m2_adj_pct=p, m1_symbol="VX/F7", m2_symbol="VX/G7", m1m2_settle_date=k)
chg = [k for k in before if {a: str(b) for a, b in before[k].items()} != {a: str(b) for a, b in rows[k].items()}]
print("older VX_DAILY rows changed:", [(k, {a: (before[k][a], rows[k][a]) for a in before[k] if str(before[k][a]) != str(rows[k][a])}) for k in chg])
bf.write_merged(hdr, rows)
# 2. IMPLIED_CORR
def last(sym, col="CLOSE"):
    with open(src / f"{sym}.csv") as f:
        return {d.datetime.strptime(r["DATE"], "%m/%d/%Y").date().isoformat(): float(r[col]) for r in csv.DictReader(f)}
c1, c3, c30 = last("COR1M"), last("COR3M"), last("COR30D"); p = V / "workbook/IMPLIED_CORR.tsv"
have = {l.split("\t")[0] for l in p.read_text().splitlines()}
with open(p, "a") as f:
    for k in days:
        if k in have: continue
        vx = float(rows[k]["vix"])
        f.write("\t".join(map(str, [k, round(c1[k], 2), round(c3[k], 2), round(c30[k], 2), vx, round(vx / (c1[k] / 100) ** .5, 1), "", "SETTLE", now,
            "Cboe History files; constituent_vol_est is DERIVED VIX/sqrt(rho), first-order, DIRECTION-ONLY"])) + "\n")
# 3. CFTC
q = urllib.parse.urlencode({"$where": "cftc_contract_market_code='1170E1' AND report_date_as_yyyy_mm_dd >= '2026-12-01'", "$order": "report_date_as_yyyy_mm_dd"})
api = json.load(urllib.request.urlopen(urllib.request.Request("https://publicreporting.cftc.gov/resource/gpe5-46if.json?" + q, headers={"User-Agent": "research-bot/1.0"}), timeout=30))
M = {"dealer": ("dealer_positions_long_all", "dealer_positions_short_all"), "asset_mgr": ("asset_mgr_positions_long", "asset_mgr_positions_short"),
     "lev_money": ("lev_money_positions_long", "lev_money_positions_short"), "other": ("other_rept_positions_long", "other_rept_positions_short"), "nonrept": ("nonrept_positions_long_all", "nonrept_positions_short_all")}
led = cot.normalize_loaded(cot.load_existing()); known = {r["report_date"]: r for r in led}; new = []
for a in api:
    r = {"report_date": a["report_date_as_yyyy_mm_dd"][:10], "open_interest": int(a["open_interest_all"])}
    for c, (l, s) in M.items(): r[f"{c}_long"], r[f"{c}_short"] = int(a[l]), int(a[s]); r[f"{c}_net"] = r[f"{c}_long"] - r[f"{c}_short"]
    if r["report_date"] in known: assert all(known[r["report_date"]][k] == v for k, v in r.items()), r
    else: new.append(r)
allr = led + new; cot.compute_all_percentiles(allr)
with open(cot.COT_TSV, "a") as f:
    for r in new: f.write("\t".join(str(r.get(c, "") if r.get(c) is not None else "") for c in cot.OUTPUT_HEADER) + "\n")
print("CFTC overlap rows match; added", [(r["report_date"], r["lev_money_net"], r["lev_money_net_pct3y"], r["dealer_net"], r["dealer_net_pct3y"], r["asset_mgr_net"], r["asset_mgr_net_pct3y"], r["flag"]) for r in new])
