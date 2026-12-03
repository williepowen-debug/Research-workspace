"""4G sister funds. Rules: ../README.md (committed before this script ran).
Run from the repository root: .venv/bin/python -I AGENTS/QUBE/collection/sisters/scripts/run.py
"""
import pathlib, re, html, datetime as dt, urllib.request
import numpy as np, pandas as pd, yfinance as yf

D = pathlib.Path(__file__).resolve().parents[1]; OUT = D / "out"; C = D.parent
stamp = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
F = ["QQQ", "QQQM", "QQQE", "QQEW", "QQQJ", "XLK", "SMH", "TQQQ", "SQQQ"]
PAGES = {"QQQ": "https://www.invesco.com/qqq-etf/en/home.html", "QQQM": "https://www.invesco.com/us/financial-products/etfs/product-detail?audienceType=Investor&ticker=QQQM",
         "QQQE": "https://www.direxion.com/product/direxion-nasdaq-100-equal-weighted-index-shares", "QQEW": "https://www.ftportfolios.com/Retail/Etf/EtfSummary.aspx?Ticker=QQEW",
         "QQQJ": "https://www.invesco.com/us/financial-products/etfs/product-detail?audienceType=Investor&ticker=QQQJ", "XLK": "https://www.ssga.com/us/en/intermediary/etfs/the-technology-select-sector-spdr-fund-xlk",
         "SMH": "https://www.vaneck.com/us/en/investments/semiconductor-etf-smh/", "TQQQ": "https://www.proshares.com/our-etfs/leveraged-and-inverse/tqqq",
         "SQQQ": "https://www.proshares.com/our-etfs/leveraged-and-inverse/sqqq"}
print(f"run {stamp} ET")
print("\n1. CONSTRUCTION (issuer page meta description where it answers a plain client string; else Yahoo summary, labelled)")
for t in F:
    src, line = "", ""
    try:
        raw = urllib.request.urlopen(urllib.request.Request(PAGES[t], headers={"User-Agent": "QUBE research script"}), timeout=20).read().decode("utf-8", "replace")
        m = re.search(r'<meta[^>]+(?:name|property)="(?:og:)?description"[^>]+content="([^"]{30,})"', raw, re.I)
        if m: src, line = f"issuer page 200 ({PAGES[t]})", html.unescape(m.group(1)).strip()
        else: src = f"issuer page 200 but no description tag ({PAGES[t]})"
    except Exception as e:
        src = f"issuer page REFUSED/FAILED: {str(e)[:60]} ({PAGES[t]})"
    if not line:
        s = (yf.Ticker(t).info.get("longBusinessSummary") or "").strip()
        line = s.split(". ")[0][:300]; src += "; line from Yahoo's summary (vendor copy)"
    print(f"  {t}: {line[:300]}\n      [{src}]")

px = yf.download(F, start="2005-01-01", end=dt.date.today().isoformat(), auto_adjust=True, progress=False)["Close"]
px.index = pd.to_datetime(px.index); px = px.loc[:px["QQQ"].last_valid_index()]
px.to_csv(OUT / "closes_adjusted.csv")
last = px.index[-1]
print(f"\n2. RELATIVE RETURN to {last.date()} (Yahoo adjusted closes), fund minus QQQ in pp")
rows = []
for n in (21, 63, 252):
    a = px.iloc[-1 - n]; b = px.iloc[-1]; ret = (b / a - 1) * 100
    for t in F:
        rows.append(dict(window=n, fund=t, ret=ret[t], minus_qqq=ret[t] - ret["QQQ"],
                         ratio_to_qqq=ret[t] / ret["QQQ"] if t in ("TQQQ", "SQQQ") else np.nan))
rr = pd.DataFrame(rows); rr.round(2).to_csv(OUT / "relative_returns.csv", index=False)
print(rr.pivot(index="fund", columns="window", values="ret").round(2).add_prefix("ret_").join(
      rr.pivot(index="fund", columns="window", values="minus_qqq").round(2).add_prefix("minusQQQ_")).loc[F].to_string())
print("  TQQQ and SQQQ return / QQQ return: " + "; ".join(f"{n}s TQQQ {rr[(rr.window==n)&(rr.fund=='TQQQ')].ratio_to_qqq.iloc[0]:.2f}x, SQQQ {rr[(rr.window==n)&(rr.fund=='SQQQ')].ratio_to_qqq.iloc[0]:.2f}x" for n in (21, 63, 252)))

print("\n3. SHARE-COUNT CHANGE (Yahoo shares-outstanding history, vendor)")
for t in F:
    try:
        s = yf.Ticker(t).get_shares_full(start=(last - pd.Timedelta(days=400)).date().isoformat())
        s.index = pd.to_datetime(s.index).tz_localize(None); s = s[~s.index.duplicated(keep="last")].sort_index()
        out = []
        for n in (21, 63, 252):
            d0 = px.index[-1 - n]; a = s[:d0]; b = s[:last]
            out.append(f"{n}s {((b.iloc[-1]/a.iloc[-1]-1)*100):+.1f}%" if len(a) and len(b) else f"{n}s n/a")
        print(f"  {t}: latest {s.iloc[-1]:,.0f} on {s.index[-1].date()}; " + ", ".join(out))
    except Exception as e:
        print(f"  {t}: no vendor share history ({str(e)[:50]})")

print("\n4. CAP WEIGHT vs EQUAL WEIGHT AT PAST QQQ TROUGHS (QQEW/QQQ 63-session change; QQQ next 63 sessions)")
ep = pd.read_csv(C / "episodes/EPISODES.tsv", sep="\t")
ep = ep[(ep.series == "QQQ") & (ep.trough >= "2006-06-01")]
q, e = px["QQQ"], px["QQEW"]; ratio = e / q
rows = []
for tr in ep.trough:
    t = pd.Timestamp(tr)
    if t not in px.index: continue
    i = px.index.get_loc(t)
    gap = (ratio.iloc[i] / ratio.iloc[i - 63] - 1) * 100
    fwd = (q.iloc[i + 63] / q.iloc[i] - 1) * 100 if i + 63 < len(q) else np.nan
    rows.append(dict(trough=tr, qqew_qqq_63s=gap, qqq_fwd63=fwd, arm="LAGGING" if gap < 0 else "LEADING"))
g = pd.DataFrame(rows); g.round(2).to_csv(OUT / "troughs_equal_vs_cap.csv", index=False)
print(g.round(2).to_string(index=False))
done = g.dropna(subset=["qqq_fwd63"])
for arm in ("LAGGING", "LEADING"):
    x = done[done.arm == arm].qqq_fwd63
    print(f"  {arm}: n={len(x)} median fwd63 {x.median():.2f}%")
nl, nd = (done.arm == "LAGGING").sum(), (done.arm == "LEADING").sum()
diff = done[done.arm == "LAGGING"].qqq_fwd63.median() - done[done.arm == "LEADING"].qqq_fwd63.median()
lab = "TOO FEW TO SAY" if min(nl, nd) < 5 else ("TESTED, INFORMATIVE" if abs(diff) >= 5 else "TESTED, NO EDGE")
print(f"  Reading (pre-stated): {lab} (lagging {nl}, leading {nd}; difference {diff:.2f} pp)")
now = (ratio.iloc[-1] / ratio.iloc[-64] - 1) * 100
print(f"  Today: QQEW/QQQ 63-session change {now:.2f}% at {last.date()} (equal weight {'LAGGING' if now < 0 else 'LEADING'})")
