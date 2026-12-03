#!/usr/bin/env python3
"""A4 — QQQ fund flows from the fund's own SEC filings (Invesco QQQ Trust, Series 1, CIK 1067839).
Rebuild (repo root): .venv/bin/python -I AGENTS/QUBE/collection/<folder>/scripts/build.py
N-PORT-P Part B item "monthly flows": for each of the quarter's 3 months, USD value of shares SOLD (creations),
REINVESTED and REDEEMED. Net creation = sales + reinvestment - redemption. Monthly, published ~60 days after quarter end.
Plus net assets at each quarter end. Daily shares outstanding: Invesco's site refused automated requests (HTTP 406,
2026-12-02), so the fund's own daily shares series is NOT here; one Yahoo point is printed for reference.
QQQM (Invesco NASDAQ 100 ETF) sits in a different multi-series trust; not pulled here.
"""
import sys, json, time, urllib.request, pathlib, datetime as dt, xml.etree.ElementTree as ET
import pandas as pd
HERE = pathlib.Path(__file__).resolve().parents[1]; SRC = HERE / "sources"; SRC.mkdir(exist_ok=True)
ROOT = next(p for p in HERE.parents if (p / ".git").exists()); sys.path.append(str(ROOT / "scripts"))
from sec_contact import sec_ua
H = {"User-Agent": sec_ua("Research QUBE {}")}
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=60).read()
out = []
def say(s): print(s); out.append(str(s))
say(f"A4 build run {dt.datetime.now().isoformat(timespec='seconds')} ET box")
sub = json.loads(get("https://data.sec.gov/submissions/CIK0001067839.json")); (SRC / "sec_submissions_CIK0001067839.json").write_text(json.dumps(sub))
r = sub["filings"]["recent"]
filings = [(a, d) for f, a, d in zip(r["form"], r["accessionNumber"], r["filingDate"]) if f == "NPORT-P"]
rows, na = [], []
for acc, fdate in sorted(filings, key=lambda x: x[1]):
    p = SRC / f"nport_{acc}.xml"
    if not p.exists():
        p.write_bytes(get(f"https://www.sec.gov/Archives/edgar/data/1067839/{acc.replace('-','')}/primary_doc.xml")); time.sleep(0.25)
    root = ET.fromstring(p.read_bytes()); ns = {"n": root.tag.split("}")[0].strip("{")}
    per = root.find(".//n:genInfo/n:repPdDate", ns).text
    na.append(dict(period_end=per, filed=fdate, net_assets_usd=float(root.find(".//n:fundInfo/n:netAssets", ns).text)))
    pe = pd.Timestamp(per)
    for k, tag in enumerate(("mon1Flow", "mon2Flow", "mon3Flow")):
        e = root.find(f".//n:{tag}", ns)
        if e is None: continue
        month = (pe - pd.offsets.MonthEnd(2 - k)).to_period("M")
        a = {x: float(e.attrib.get(x, "nan")) for x in ("sales", "reinvestment", "redemption")}
        rows.append(dict(month=str(month), **a, net_creation=a["sales"] + a["reinvestment"] - a["redemption"], from_filing=acc, period_end=per))
fl = pd.DataFrame(rows).drop_duplicates("month", keep="last").sort_values("month"); fl.to_csv(HERE / "monthly_flows_nport.csv", index=False)
nav = pd.DataFrame(na).drop_duplicates("period_end", keep="last").sort_values("period_end"); nav.to_csv(HERE / "net_assets_nport.csv", index=False)
say(f"{len(filings)} N-PORT-P filings; months with flow data: {fl.month.iloc[0]} .. {fl.month.iloc[-1]} ({len(fl)})")
say("\nLast 12 months, $B (sales = creations; net = sales + reinvestment - redemption):")
for _, x in fl.tail(12).iterrows(): say(f"  {x.month}  created {x.sales/1e9:7.1f}  redeemed {x.redemption/1e9:7.1f}  net {x.net_creation/1e9:+7.1f}")
ann = fl.assign(year=fl.month.str[:4]).groupby("year").net_creation.sum() / 1e9
say("\nNet creations by calendar year, $B (partial years marked by month count):")
cnt = fl.assign(year=fl.month.str[:4]).groupby("year").size()
for y, v in ann.items(): say(f"  {y}: {v:+.1f} ({cnt[y]} months)")
say("\nNet assets at quarter ends, $B: " + "; ".join(f"{x.period_end} {x.net_assets_usd/1e9:,.0f}" for _, x in nav.tail(8).iterrows()))
import yfinance as yf
i = yf.Ticker("QQQ").info
say(f"\nReference only (vendor, one point, basis unstated by vendor): Yahoo sharesOutstanding {i.get('sharesOutstanding')}, totalAssets {i.get('totalAssets')}")
(HERE / "summary.txt").write_text("\n".join(out) + "\n")
