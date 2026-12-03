#!/usr/bin/env python3
"""KREW A3: KRE holdings snapshot (State Street daily file) and changes vs 10/09 (REGINALD's saved file) and 6/30 (SEC N-PORT, REGINALD's saved copy).
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/2026-12-02_holdings/build.py [--fetch]
REGINALD's files are read in place, never edited."""
import sys, pathlib, pandas as pd
D = pathlib.Path(__file__).resolve().parent; ROOT = D.parents[3]
NEW = D / "source" / "holdings-daily-us-en-kre.xlsx"
OCT = ROOT / "AGENTS/REGINALD/domain/sources/2026-10-12_KRE_holdings/holdings-daily-us-en-kre.xlsx"
NPORT = ROOT / "AGENTS/REGINALD/domain/sources/2026-10-12_KRE_basket_study/KRE-nport-2026-06-30-holdings.csv"
if "--fetch" in sys.argv:
    import urllib.request
    urllib.request.urlretrieve("https://www.ssga.com/library-content/products/fund-data/etfs/us/holdings-daily-us-en-kre.xlsx", NEW)
def ssga(p):
    raw = pd.read_excel(p, header=None); asof = str(raw.iloc[2, 1])
    h = pd.read_excel(p, header=4); h = h[h["Weight"].apply(lambda x: isinstance(x, (int, float)))].dropna(subset=["Weight"])
    h["Identifier"] = h["Identifier"].astype(str).str.strip()
    return asof, h
out = []
a_new, new = ssga(NEW); a_oct, old = ssga(OCT)
def summ(tag, asof, h):
    eq = h[h["Ticker"].notna() & (h["Ticker"].astype(str).str.len() <= 6)]
    t10 = h.sort_values("Weight", ascending=False).head(10)
    out.append(f"{tag} {asof}: {len(h)} lines, top-10 weight {t10.Weight.sum():.3f}%, max {h.Weight.max():.3f}% ({h.sort_values('Weight').iloc[-1].Ticker}), min equity {eq.Weight.min():.3f}%, median {eq.Weight.median():.3f}%")
    return t10
t10n = summ("State Street daily", a_new, new); summ("State Street daily (REGINALD's copy)", a_oct, old)
new.sort_values("Weight", ascending=False).to_csv(D / "holdings_2026-12-01.csv", index=False)
k = "Identifier"
ins = new[~new[k].isin(old[k])]; outs = old[~old[k].isin(new[k])]
out.append(f"vs 10/09: names in {len(ins)}: {', '.join(f'{r.Ticker} {r.Weight:.3f}%' for r in ins.itertuples())}")
out.append(f"vs 10/09: names out {len(outs)}: {', '.join(f'{r.Ticker} {r.Weight:.3f}%' for r in outs.itertuples())}")
m = new.merge(old[[k, "Weight"]], on=k, suffixes=("", "_1009"))
m["chg"] = m.Weight - m.Weight_1009
out.append("largest weight gains vs 10/09: " + ", ".join(f"{r.Ticker} {r.Weight_1009:.3f}->{r.Weight:.3f}" for r in m.nlargest(5, "chg").itertuples()))
out.append("largest weight losses vs 10/09: " + ", ".join(f"{r.Ticker} {r.Weight_1009:.3f}->{r.Weight:.3f}" for r in m.nsmallest(5, "chg").itertuples()))
np_ = pd.read_csv(NPORT, dtype=str); np_["pctVal"] = np_.pctVal.astype(float)
eqn = np_[np_.assetCat == "EC"]
out.append(f"N-PORT 2026-06-30: {len(eqn)} equity lines, top-10 equity weight {eqn.pctVal.nlargest(10).sum():.3f}% (percent of net assets; other lines: {', '.join(np_[np_.assetCat!='EC'].title.str[:40])})")
cus = new[k].str[:9]
ins6 = new[~cus.isin(eqn.cusip) & (new.Ticker.astype(str) != '-')]; out6 = eqn[~eqn.cusip.isin(cus)]
out.append(f"vs 6/30 N-PORT (by CUSIP): in {len(ins6)}: {', '.join(str(t) for t in ins6.Ticker)}; out {len(out6)}: {', '.join(out6.name.str[:30])}")
out.append("top 10 on 12/01: " + ", ".join(f"{r.Ticker} {r.Weight:.3f}" for r in t10n.itertuples()))
out.append("cash/fund lines 12/01: " + ", ".join(f"{r.Name} {r.Weight:.3f}%" for r in new[new.Ticker.astype(str) == "-"].itertuples()))
out.append("note: Columbia Financial appears in both but under a new CUSIP (197641103 on 6/30, 197914104 on 12/01), so it shows as one in and one out by CUSIP")
(D / "SUMMARY.txt").write_text("\n".join(out) + "\n"); print("\n".join(out))
