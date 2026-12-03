"""4A build: rank the eligible Nasdaq universe at the 2026-11-30 reference date and apply the selection rules.
Run from the repository root: .venv/bin/python -I AGENTS/QUBE/collection/reconstitution/2026-12/scripts/build.py
Inputs: sources/screener_nasdaq_*.json and sources/ndx_constituents_*.json (latest of each), Yahoo daily bars.
Method: README § QUBE's method. Proxies are flagged in the output, never silently applied.
"""
import json, pathlib, re, sys
import pandas as pd, yfinance as yf

D = pathlib.Path(__file__).resolve().parents[1]
SRC, OUT = D / "sources", D / "out"
REF = "2026-11-30"
SEASON_BY = "2026-08-31"

scr_path = sorted(SRC.glob("screener_nasdaq_*.json"))[-1]
mem_path = sorted(SRC.glob("ndx_constituents_*.json"))[-1]
rows = json.loads(scr_path.read_text())["data"]["rows"]
members = {r["symbol"] for r in json.loads(mem_path.read_text())["data"]["data"]["rows"]}

def num(x):
    try: return float(str(x).replace("$", "").replace(",", ""))
    except: return float("nan")

NONCOMMON = re.compile(r"(?<!American )Depositary Share|Preferred|Perpetual|Convertible|\bUnits?\b|Warrant|\bRights?\b|"
                       r"\bNotes?\b|Tangible Equity|Debenture|Subordinated Notes", re.I)
def company_key(name):
    k = re.split(r" Class [A-Z]\b| Series [A-Z]\b| Common| Capital Stock| Ordinary| American Depositary| New York Registry| ADS\b", name)[0]
    return re.sub(r"[.,]", "", k).strip().lower()

df = pd.DataFrame(rows)
df["mcap_scr"] = df["marketCap"].map(num)
df["last_scr"] = df["lastsale"].map(num)
df = df[(df.mcap_scr > 0) & (df.last_scr > 0)].copy()
df["noncommon"] = df["name"].str.contains(NONCOMMON)
df = df[~df.noncommon | df.symbol.isin(members)].copy()
df["reit"] = df["industry"].str.contains("Real Estate Investment Trust", case=False, na=False)
df["fin"] = df["sector"].eq("Finance")
df["adr"] = df["name"].str.contains(r"American Depositary|New York Registry|\bADS\b", regex=True)
df["shares_scr"] = df.mcap_scr / df.last_scr
df["co"] = df["name"].map(company_key)

# candidate set: every member, plus the 220 largest securities (pre-exclusion) by the screener's value
cand = df[df.symbol.isin(members) | df.mcap_scr.rank(ascending=False).le(220)].copy()
tick = sorted(cand.symbol.str.replace("/", "-"))
px = yf.download(tick, start="2026-06-01", end="2026-12-03", auto_adjust=False, progress=False, group_by="ticker", threads=True)

recs = []
for _, r in cand.iterrows():
    t = r.symbol.replace("/", "-")
    try:
        h = px[t].dropna(subset=["Close"])
    except KeyError:
        h = pd.DataFrame()
    if h.empty:
        recs.append(dict(symbol=r.symbol, close_ref=float("nan"), close_scr_date=float("nan"), first_bar="", advt3m=float("nan"), dv20=float("nan"))); continue
    h.index = pd.to_datetime(h.index).strftime("%Y-%m-%d")
    upto = h[h.index <= REF]
    close_ref = float(upto.Close.iloc[-1]) if len(upto) and upto.index[-1] == REF else float("nan")
    dv = (upto.Close * upto.Volume)
    recs.append(dict(symbol=r.symbol, close_ref=close_ref, close_last=float(h.Close.iloc[-1]), last_bar=h.index[-1],
                     first_bar=h.index[0], advt3m=float(dv[upto.index > "2026-08-31"].mean()) if len(dv) else float("nan"),
                     dv20=float(dv.tail(20).mean()) if len(dv) else float("nan")))
cand = cand.merge(pd.DataFrame(recs), on="symbol", how="left")
# shares backed out of the screener at its last price; check that price against Yahoo's last close
cand["scr_vs_yahoo_last_pct"] = (cand.last_scr / cand.close_last - 1) * 100
cand["mcap_ref"] = cand.shares_scr * cand.close_ref
cand["member"] = cand.symbol.isin(members)

# one row per company: value = mean over its classes (the screener quotes each class at whole-company shares)
g = cand.groupby("co").agg(
    tickers=("symbol", lambda s: " ".join(sorted(s))), name=("name", "first"), member=("member", "max"),
    sector=("sector", "first"), industry=("industry", "first"), country=("country", "first"), ipoyear=("ipoyear", "first"),
    adr=("adr", "max"), fin=("fin", "max"), reit=("reit", "max"), mcap_ref=("mcap_ref", "mean"), mcap_scr=("mcap_scr", "mean"),
    first_bar=("first_bar", "min"), advt3m=("advt3m", "sum"), dv20=("dv20", "sum"),
    px_check=("scr_vs_yahoo_last_pct", lambda s: s.abs().max()), n_classes=("symbol", "size")).reset_index()

def flags(r):
    f = []
    if r.fin: f.append("FIN(screener sector Finance; ICB not checked)")
    if r.reit: f.append("REIT(screener industry)")
    if r.adr: f.append("ADR(type and listed-ADR value not measured)")
    if r.first_bar and r.first_bar > "2026-06-01" and r.first_bar > SEASON_BY: f.append(f"NEW LISTING first bar {r.first_bar}: seasoning fails; IPO/fast-entry rule decides")
    elif r.first_bar and r.first_bar > "2026-06-01": f.append(f"listed {r.first_bar}: seasoning check by hand")
    if pd.isna(r.mcap_ref): f.append("NO 11/30 CLOSE")
    if r.px_check > 2: f.append(f"screener price vs Yahoo last close differs {r.px_check:.1f}%")
    if r.advt3m < 5e6: f.append("ADVT under $5M")
    return "; ".join(f)
g["flags"] = g.apply(flags, axis=1)
g["eligible_auto"] = ~(g.fin | g.reit) & g.mcap_ref.notna() & ~(g.first_bar > SEASON_BY)
el = g[g.eligible_auto].sort_values("mcap_ref", ascending=False).reset_index(drop=True)
el["rank"] = el.index + 1
g = g.merge(el[["co", "rank"]], on="co", how="left")
g.sort_values(["rank", "mcap_ref"], ascending=[True, False]).to_csv(OUT / "ranking_all.csv", index=False)

# selection, steps 1-4 (step 3's previous-reconstitution leg UNKNOWN: shown both ways)
sel = set(el[el["rank"] <= 75].co)
sel |= set(el[(el["rank"] <= 100) & el.member].co)
s3 = el[(el["rank"].between(101, 125)) & el.member & ~el.co.isin(sel)]
for c in s3.co:  # step 3 stops once the index holds 100
    if len(sel) >= 100: break
    sel.add(c)
for _, r in el[(el["rank"] <= 100) & ~el.member & ~el.co.isin(sel)].iterrows():
    if len(sel) >= 100: break
    sel.add(r.co)
mem_cos = set(g[g.member].co)
adds = el[el.co.isin(sel - mem_cos)]
drops = g[g.co.isin(mem_cos - sel)]
print(f"screener {scr_path.name}; members {mem_path.name} ({len(members)} securities, {len(mem_cos)} companies)")
print(f"eligible ranked: {len(el)}; selected {len(sel)}; step-3 retained (101-125, prior-top-100 leg ASSUMED met): {', '.join(s3.tickers)}")
cols = ["rank", "tickers", "name", "mcap_ref", "member", "flags"]
fmt = lambda x: x.assign(mcap_ref=(x.mcap_ref / 1e9).round(1)).to_string(index=False, columns=cols, max_colwidth=60)
print("\nPREDICTED ADDITIONS (mechanical, before hand checks):\n" + fmt(adds))
print("\nPREDICTED REMOVALS (mechanical, before hand checks):\n" + fmt(drops.sort_values("mcap_ref", ascending=False)))
print("\nRANKS 60-135 of the eligible list:\n" + fmt(el[el["rank"].between(60, 135)]))
print("\nEXCLUDED companies in the top 200 by value (fin/REIT/new listing/no close):\n" +
      fmt(g[~g.eligible_auto].sort_values("mcap_ref", ascending=False).head(40)))
