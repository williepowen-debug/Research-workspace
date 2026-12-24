#!/usr/bin/env python3
"""KREW A5: KRE short interest (FINRA consolidated, twice monthly) against official shares outstanding; FINRA Reg SHO daily short-sale VOLUME.
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/2026-12-24_short-interest/build.py [--fetch] [--no-daily]  (copied 2026-12-09 from 2026-12-02_short-interest/; only change: --no-daily; copied 2026-12-24, NAV path changed)
Short-sale VOLUME is not short interest: it counts short sales printed that day on FINRA facilities (TRF/ADF/ORF), not exchange volume, and not positions."""
import sys, json, time, pathlib, datetime as dt, urllib.request, pandas as pd
D = pathlib.Path(__file__).resolve().parent; S = D / "source"
SIJ = S / "finra_consolidatedShortInterest_KRE.json"
NAV = D.parent / "routine" / "2026-12-23" / "source" / "kre_navhist.xlsx"  # changed 2026-12-24: the 12/02 copy ends before the 12/15 settlement
YH = D.parent / "2026-12-02_price-history" / "source" / "yahoo_daily_full.csv"
if "--fetch" in sys.argv:
    body = json.dumps({"limit": 5000, "compareFilters": [{"compareType": "equal", "fieldName": "symbolCode", "fieldValue": "KRE"}]}).encode()
    rq = urllib.request.Request("https://api.finra.org/data/group/otcMarket/name/consolidatedShortInterest", data=body, headers={"Content-Type": "application/json", "Accept": "application/json"})
    SIJ.write_bytes(urllib.request.urlopen(rq, timeout=60).read())
    for d in ([] if "--no-daily" in sys.argv else pd.bdate_range("2026-10-01", dt.date.today())):  # --no-daily added 2026-12-09: the daily Reg SHO history is held in 2026-12-02_regsho-daily/
        f = S / f"CNMSshvol{d:%Y%m%d}.txt"
        if f.exists(): continue
        try: f.write_bytes(urllib.request.urlopen(f"https://cdn.finra.org/equity/regsho/daily/CNMSshvol{d:%Y%m%d}.txt", timeout=60).read()); time.sleep(0.5)
        except Exception as e: print("no file", d.date(), e)
out = []
si = pd.DataFrame(json.load(open(SIJ)))
si["settlementDate"] = pd.to_datetime(si.settlementDate); si = si.sort_values("settlementDate").set_index("settlementDate")
nav = pd.read_excel(NAV, header=3); nav["Date"] = pd.to_datetime(nav["Date"], format="%d-%b-%Y", errors="coerce")
so = nav.dropna(subset=["Date"]).set_index("Date").sort_index()["Shares Outstanding"]
si["shares_out"] = so.reindex(si.index, method="ffill")
si["si_pct_of_shares"] = (si.currentShortPositionQuantity / si.shares_out * 100).round(1)
t = si[["currentShortPositionQuantity", "shares_out", "si_pct_of_shares", "daysToCoverQuantity", "averageDailyVolumeQuantity", "revisionFlag"]]
t.to_csv(D / "short_interest_vs_shares.csv")
last = t.iloc[-1]; ratio = t.si_pct_of_shares
out.append(f"FINRA KRE short interest: {len(t)} settlement dates {t.index[0].date()}..{t.index[-1].date()}")
out.append(f"latest {t.index[-1].date()}: {last.currentShortPositionQuantity:,.0f} shares short vs {last.shares_out:,.0f} outstanding = {last.si_pct_of_shares}%; days to cover {last.daysToCoverQuantity}")
out.append(f"short interest as % of shares: max {ratio.max()}% on {ratio.idxmax().date()}; latest is percentile {(ratio < last.si_pct_of_shares).mean()*100:.1f} of {len(ratio)}; median {ratio.median()}%")
out.append("settlement dates at or above 100%: " + ", ".join(f"{d.date()} {v}%" for d, v in ratio[ratio >= 100].items()))
out.append("highest short positions (shares): " + ", ".join(f"{d.date()} {v/1e6:.1f}M" for d, v in t.currentShortPositionQuantity.nlargest(5).items()))
out.append("last 10: " + "; ".join(f"{d.date()} {r.currentShortPositionQuantity/1e6:.1f}M ({r.si_pct_of_shares}%)" for d, r in t.tail(10).iterrows()))
# Reg SHO daily short-sale volume
rows = []
for f in sorted(S.glob("CNMSshvol*.txt")):
    x = pd.read_csv(f, sep="|", dtype={"Symbol": str}); x = x[x.Symbol == "KRE"]
    if len(x): rows.append(x.iloc[0])
if rows:
    v = pd.DataFrame(rows); v["Date"] = pd.to_datetime(v.Date.astype(str)); v = v.set_index("Date")
    v["short_share_of_finra_volume_pct"] = (v.ShortVolume / v.TotalVolume * 100).round(1)
    if YH.exists():
        y = pd.read_csv(YH, header=[0, 1], index_col=0, parse_dates=True)["Volume"]["KRE"]
        v["consolidated_volume_yahoo"] = y.reindex(v.index); v["finra_share_of_consolidated_pct"] = (v.TotalVolume / v.consolidated_volume_yahoo * 100).round(1)
    v.to_csv(D / "regsho_daily_short_volume_KRE.csv")
    out.append(f"Reg SHO daily (FINRA facilities only), {len(v)} sessions {v.index[0].date()}..{v.index[-1].date()}: short share of FINRA-reported volume median {v.short_share_of_finra_volume_pct.median()}%, range {v.short_share_of_finra_volume_pct.min()}..{v.short_share_of_finra_volume_pct.max()}%; 11/13-11/20 mean {v.loc['2026-11-13':'2026-11-20'].short_share_of_finra_volume_pct.mean():.1f}%")
(D / "SUMMARY.txt").write_text("\n".join(out) + "\n"); print("\n".join(out))
