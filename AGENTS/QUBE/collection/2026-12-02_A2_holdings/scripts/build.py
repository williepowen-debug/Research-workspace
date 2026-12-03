#!/usr/bin/env python3
"""A2 — QQQ holdings and weights, dated, from two free sources.
Rebuild (repo root): .venv/bin/python -I AGENTS/QUBE/collection/<folder>/scripts/build.py [--accession 0001067839-26-000035]
 1. SEC N-PORT-P of Invesco QQQ Trust, Series 1 (CIK 1067839): every holding, value, % of net assets, shares, at the
    report period end (PRIMARY, but dated: the quarter end, published ~60 days later). Declared SEC contact (scripts/sec_contact.py).
 2. Nasdaq's public Nasdaq-100 constituent list (api.nasdaq.com/api/quote/list-type/nasdaq100): today's members with
    FULL company market cap. Cap share is NOT the index weight (the index is modified-cap weighted).
 3. Drift estimate: N-PORT shares x latest Yahoo close, renormalized. ESTIMATE: ignores rebalances, membership and share
    changes after the report date.
Invesco's own holdings endpoint refused automated requests (HTTP 406, 2026-12-02) and is not used (blocked-sites rule).
"""
import sys, json, re, urllib.request, pathlib, datetime as dt, xml.etree.ElementTree as ET
import pandas as pd
HERE = pathlib.Path(__file__).resolve().parents[1]; SRC = HERE / "sources"; SRC.mkdir(exist_ok=True)
ROOT = next(p for p in HERE.parents if (p / ".git").exists()); sys.path.append(str(ROOT / "scripts"))
from sec_contact import sec_ua
H = {"User-Agent": sec_ua("Research QUBE {}")}
ACC = sys.argv[sys.argv.index("--accession") + 1] if "--accession" in sys.argv else "0001067839-26-000035"
out = []
def say(s): print(s); out.append(str(s))
say(f"A2 build run {dt.datetime.now().isoformat(timespec='seconds')} ET box; accession {ACC}")
url = f"https://www.sec.gov/Archives/edgar/data/1067839/{ACC.replace('-','')}/primary_doc.xml"
raw = urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=60).read()
(SRC / f"nport_{ACC}.xml").write_bytes(raw)
root = ET.fromstring(raw); ns = {"n": root.tag.split("}")[0].strip("{")}
g = lambda e, p: (e.find(p, ns).text if e.find(p, ns) is not None else None)
per = g(root, ".//n:genInfo/n:repPdDate"); net = float(g(root, ".//n:fundInfo/n:netAssets"))
rows = []
for s in root.findall(".//n:invstOrSec", ns):
    rows.append(dict(name=g(s, "n:name"), title=g(s, "n:title"), cusip=g(s, "n:cusip"), balance=float(g(s, "n:balance") or 0),
                     units=g(s, "n:units"), val_usd=float(g(s, "n:valUSD") or 0), pct_nav=float(g(s, "n:pctVal") or 0),
                     asset_cat=g(s, "n:assetCat"), issuer_cat=g(s, "n:issuerCat")))
np_ = pd.DataFrame(rows).sort_values("pct_nav", ascending=False)
say(f"N-PORT report period end {per}; net assets ${net/1e9:,.1f}B; {len(np_)} rows; pct sum {np_.pct_nav.sum():.3f}")
# map names to tickers via Nasdaq list
nq = urllib.request.urlopen(urllib.request.Request("https://api.nasdaq.com/api/quote/list-type/nasdaq100",
     headers={"User-Agent": "QUBE research script", "Accept": "application/json"}), timeout=30).read()
(SRC / "nasdaq_ndx_constituents.json").write_bytes(nq)
nd = json.loads(nq)["data"]; con = pd.DataFrame(nd["data"]["rows"])
con["mcap"] = con.marketCap.str.replace(",", "").replace("", "0").astype(float)
# Nasdaq lists GOOG and GOOGL each at Alphabet's WHOLE market cap: count Alphabet once (denominator excludes GOOG)
con["cap_share_pct"] = 100 * con.mcap / con.loc[con.symbol != "GOOG", "mcap"].sum()
say(f"Nasdaq list dated '{nd.get('date')}', {len(con)} securities (100 companies; GOOG/GOOGL both listed at Alphabet's whole cap), total full market cap ${con.loc[con.symbol != 'GOOG', 'mcap'].sum()/1e12:,.2f}T")
def norm(x): return re.sub(r"[^A-Z0-9]", "", re.sub(r"\b(INC|CORP|CORPORATION|CO|LTD|PLC|NV|SA|AG|HOLDINGS?|CLASS [A-C]|COMMON STOCK|ORDINARY SHARES|ADR|AMERICAN DEPOSITARY SHARES|THE|COM|NEW|GROUP|PLATFORMS|TECHNOLOGIES|TECHNOLOGY)\b", "", (x or "").upper()))[:10]
con["key"] = con.companyName.map(norm)
np_["key"] = np_.name.map(norm)
ALIAS = {"Seagate Technology Holdings PLC": "STX", "QUALCOMM Inc.": "QCOM", "Shopify Inc.": "SHOP", "ASML Holding N.V.": "ASML",
         "Fastenal Co.": "FAST", "Microchip Technology Inc.": "MCHP", "Copart, Inc.": "CPRT"}  # exact N-PORT names the normalizer missed (checked by hand 2026-12-02)
np_["key"] = [(con.loc[con.symbol == ALIAS[n], "key"].iloc[0] if n in ALIAS and (con.symbol == ALIAS[n]).any() else k) for n, k in zip(np_.name, np_.key)]
m = np_.merge(con[con.symbol != "GOOG"][["symbol", "key", "cap_share_pct", "lastSalePrice"]], on="key", how="left")
cls_c = m.title.fillna("").str.contains("Class C") & (m.symbol == "GOOGL")   # Alphabet's two lines: Class C is GOOG
m.loc[cls_c, "symbol"] = "GOOG"; m.loc[cls_c, "cap_share_pct"] = float(con.loc[con.symbol == "GOOG", "cap_share_pct"].iloc[0])
say(f"name match N-PORT -> Nasdaq ticker: {m.symbol.notna().sum()} of {len(m)} rows (unmatched listed in holdings_nport.csv with blank symbol)")
# drift-updated weights using latest Yahoo close for matched equities
import yfinance as yf
syms = sorted(set(m.symbol.dropna()))
px = yf.download([s.replace(".", "-") for s in syms], period="10d", auto_adjust=False, progress=False)["Close"]
lastpx = {s: px[s.replace(".", "-")].dropna() for s in syms}
m["px_last"] = m.symbol.map(lambda s: round(float(lastpx[s].iloc[-1]), 4) if isinstance(s, str) and len(lastpx[s]) else None)
m["px_date"] = m.symbol.map(lambda s: str(lastpx[s].index[-1].date()) if isinstance(s, str) and len(lastpx[s]) else None)
eq = m[m.symbol.notna() & m.px_last.notna()].copy()
eq["val_now"] = eq.balance * eq.px_last
eq["w_est_now_pct"] = 100 * eq.val_now / eq.val_now.sum()
m = m.merge(eq[["cusip", "w_est_now_pct"]], on="cusip", how="left")
m.to_csv(HERE / "holdings_nport.csv", index=False)
con.drop(columns=["key"]).to_csv(HERE / "constituents_nasdaq.csv", index=False)
say(f"latest Yahoo close dates used: {sorted(set(eq.px_date))}")
for _, r in eq[eq.px_date != eq.px_date.max()].iterrows(): say(f"  ⚠️ stale vendor price: {r.symbol} last close {r.px_date} ({r['name']}); its drift weight uses that stale price")
say(f"N-PORT non-equity rows (cash collateral funds, futures) excluded from the drift estimate: {', '.join(m[m.asset_cat != 'EC'].name.fillna('N/A'))}")
CHIPS = ["NVDA","AVGO","AMD","QCOM","TXN","MU","AMAT","LRCX","KLAC","ADI","INTC","MRVL","NXPI","MCHP","ON","ASML","ARM","GFS","SNDK"]  # semiconductor makers and equipment; EDA software and storage hardware excluded
top = eq.sort_values("w_est_now_pct", ascending=False)
say("\nTop 15 (N-PORT % of net assets at period end | drift estimate now | Nasdaq full-cap share):")
for _, r in top.head(15).iterrows():
    say(f"  {r.symbol:6s} {r.pct_nav:6.2f}% | {r.w_est_now_pct:6.2f}% | {r.cap_share_pct:6.2f}%   {r['name']}")
for col, lbl in (("pct_nav", f"N-PORT {per}"), ("w_est_now_pct", "drift estimate now")):
    s = eq.sort_values(col, ascending=False)
    say(f"{lbl}: top-10 share {s[col].head(10).sum():.2f}%; chips ({len(CHIPS)} named: {','.join(CHIPS)}) {eq[eq.symbol.isin(CHIPS)][col].sum():.2f}%; names over 4.5%: {s[s[col]>4.5][col].sum():.2f}% ({(s[col]>4.5).sum()} names)")
cs = con[con.symbol != "GOOG"].sort_values("cap_share_pct", ascending=False)
say(f"Nasdaq full-cap shares: top-10 {cs.cap_share_pct.head(10).sum():.2f}%; chips {con[con.symbol.isin(CHIPS)].cap_share_pct.sum():.2f}%")
only_np = sorted(set(eq.symbol) - set(con.symbol)); only_nq = sorted(set(con.symbol) - set(m.symbol.dropna()))
say(f"membership: N-PORT equity rows with no match on today's Nasdaq list: {', '.join(m[(m.asset_cat == 'EC') & m.symbol.isna()].name) or 'none'}; on Nasdaq list, not matched in N-PORT: {only_nq or 'none'}")
(HERE / "summary.txt").write_text("\n".join(out) + "\n")
