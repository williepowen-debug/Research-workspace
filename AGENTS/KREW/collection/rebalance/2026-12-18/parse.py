#!/usr/bin/env python3
"""5A step 1: N-PORT XML -> long table; CUSIP -> ticker from held State Street files (12/01, 10/09) and REGINALD's 6/30 match; unmapped listed."""
import re, pathlib, pandas as pd
HERE = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in HERE.parents if (p / ".git").exists())
rows = []
for f in sorted((HERE / "source/nport").glob("nport_*.xml")):
    b = f.read_text(); d = f.stem.split("_")[1]; na = float(re.search(r"<netAssets>([^<]+)", b).group(1))
    for blk in re.findall(r"<invstOrSec>(.*?)</invstOrSec>", b, re.S):
        g = lambda k: (re.search(rf"<{k}>([^<]*)</{k}>", blk) or [None, ""])[1]
        rows.append(dict(qe=d, name=g("name"), title=g("title"), cusip=g("cusip"), balance=float(g("balance") or 0), valUSD=float(g("valUSD") or 0),
                         pctVal=float(g("pctVal") or 0), assetCat=g("assetCat"), netAssets=na))
df = pd.DataFrame(rows)
mp = {}
for x in [ROOT / "AGENTS/KREW/collection/2026-12-02_holdings/source/holdings-daily-us-en-kre.xlsx", ROOT / "AGENTS/REGINALD/domain/sources/2026-10-12_KRE_holdings/holdings-daily-us-en-kre.xlsx"]:
    h = pd.read_excel(x, header=4, dtype=str).dropna(subset=["Identifier"])
    for c, t in zip(h.Identifier, h.Ticker): mp.setdefault(c.strip(), t.strip())
r = pd.read_csv(ROOT / "AGENTS/REGINALD/domain/sources/2026-10-12_KRE_basket_study/KRE-nport-2026-06-30-holdings.csv", dtype=str).dropna(subset=["matched_oct9_symbol"])
for c, t in zip(r.cusip, r.matched_oct9_symbol): mp.setdefault(c, t)
hand = HERE / "cusip_hand_map.csv"
if hand.exists():
    for c, t in pd.read_csv(hand, dtype=str).values[:, :2]: mp[c] = t
df["ticker"] = df.cusip.map(mp)
df.to_csv(HERE / "nport_long.csv", index=False)
eq = df[df.assetCat == "EC"]
print(eq.groupby("qe").agg(lines=("cusip", "size"), pct=("pctVal", "sum"), mapped=("ticker", lambda s: s.notna().sum())).to_string())
um = eq[eq.ticker.isna()].drop_duplicates("cusip")[["cusip", "name", "qe"]]
print(f"unmapped CUSIPs: {len(um)}"); print(um.to_string(index=False))
