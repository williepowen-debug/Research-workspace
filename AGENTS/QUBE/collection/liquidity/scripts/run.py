#!/usr/bin/env python3
"""4D: QQQ liquidity and trading cost, per the rules in ../README.md (commit f3c143ce2f, written before any data).

Run from the repository root (after pull.py):
    .venv/bin/python -I AGENTS/QUBE/collection/liquidity/scripts/run.py [--stamp 20261203T1432Z]

Inputs (every one named and hashed in the output):
  * Invesco's own published files for QQQ and QQQM, saved by pull.py in ../sources/ (the issuer).
  * collection/prices/QQQ.csv: Yahoo daily bars, close not adjusted for dividends (one vendor).
  * ../sources/<stamp>_yahoo_QQQM_daily.csv: Yahoo daily bars for QQQM (one vendor).
  * collection/episodes/EPISODES.tsv: QQQ rows' trough dates.
  * collection/2026-12-02_A4_flows/net_assets_nport.csv: the fund's quarter-end net assets from its SEC N-PORT filings.
Outputs: ../out/*.csv and ../out/run.txt (everything printed below).
Descriptive only: no test, no threshold, no rule. Each figure is labelled REPORTED-ONLY (the publisher's own figure,
read as published) or REPRODUCED (computed here from the named inputs).
"""
import argparse
import datetime as dt
import hashlib
import html
import json
import pathlib
import re
import subprocess
import sys

import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parents[1]
ROOT = HERE.parents[3]
COLL = HERE.parent
SRC, OUT = HERE / "sources", HERE / "out"
OUT.mkdir(exist_ok=True)
LINES = []


def p(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    LINES.append(s)


def sha(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


def rel(path):
    return str(pathlib.Path(path).resolve().relative_to(ROOT))


def pct(x, q):
    return float(np.percentile(np.asarray(x, dtype=float), q))  # numpy default (linear interpolation)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stamp", help="pull stamp in ../sources (default: the latest manifest)")
    a = ap.parse_args()
    mfs = sorted(SRC.glob("*_MANIFEST.json"))
    if not mfs:
        sys.exit("no pull manifest in sources/: run pull.py first")
    mf = SRC / f"{a.stamp}_MANIFEST.json" if a.stamp else mfs[-1]
    man = json.loads(mf.read_text())
    stamp = man["pull_stamp"]
    run_date = subprocess.run(["date"], capture_output=True, text=True).stdout.strip()
    p(f"4D QQQ liquidity and trading cost. Run: {run_date} (system `date`).")
    p(f"Pull stamp {stamp}; manifest {rel(mf)}; client string \"{man['client_string']}\"; "
      f"Invesco stopped: {man['invesco_stopped'] or 'no (every issuer request answered HTTP 200)'}")
    p("")
    p("SOURCES")
    for r in man["requests"]:
        p(f"  {r['status']}  {r['pulled_utc']}  {r['file'] or '-'}  sha256 {r['sha256'][:16]}  {r['url']}")
    F = lambda name: SRC / f"{stamp}_{name}"
    J = lambda name: json.loads(F(name).read_text())

    qqq_csv = COLL / "prices" / "QQQ.csv"
    epi_tsv = COLL / "episodes" / "EPISODES.tsv"
    nport_csv = COLL / "2026-12-02_A4_flows" / "net_assets_nport.csv"
    qqqm_csv = F("yahoo_QQQM_daily.csv")
    for f in (qqq_csv, epi_tsv, nport_csv, qqqm_csv):
        p(f"  input {rel(f)}  sha256 {sha(f)[:16]}")
    p("")

    q = pd.read_csv(qqq_csv, parse_dates=["Date"]).set_index("Date").sort_index()
    m = pd.read_csv(qqqm_csv, parse_dates=["Date"]).set_index("Date").sort_index()
    m = m[m["Volume"] > 0]
    px = {"QQQ": J("invesco_QQQ_prices.json"), "QQQM": J("invesco_QQQM_prices.json")}
    fd = {"QQQ": J("invesco_QQQ_funddetails.json"), "QQQM": J("invesco_QQQM_funddetails.json")}

    # ---------------- 12/02 bar basis ----------------
    last = q.index[-1]
    p("1. BASIS OF THE LAST BAR")
    p(f"  QQQ.csv last bar {last.date()}: close {q['Close'].iloc[-1]:.2f}, volume {int(q['Volume'].iloc[-1]):,} (Yahoo).")
    p(f"  Invesco prices file, effective {px['QQQ']['effectiveDate']}: closing price {px['QQQ']['closingPrice']}, "
      f"previous-day trading volume {px['QQQ']['previousDayTradingVolume']:,} (REPORTED-ONLY).")
    same = abs(q['Close'].iloc[-1] - px['QQQ']['closingPrice']) < 0.005 and str(last.date()) == px['QQQ']['effectiveDate']
    p(f"  Basis of the {last.date()} bar: {'settled regular-session close (equals the issuer closing price for that date)' if same else 'NOT CONFIRMED against the issuer'}; "
      f"volumes differ by {int(q['Volume'].iloc[-1]) - px['QQQ']['previousDayTradingVolume']:,} shares "
      f"({(q['Volume'].iloc[-1] / px['QQQ']['previousDayTradingVolume'] - 1) * 100:+.2f}%), vendor against issuer. "
      "No overnight-session bar is in the data (it ends 12/02).")
    p("")

    # ---------------- dollar volume ----------------
    q["dv"] = q["Close"] * q["Volume"]
    m["dv"] = m["Close"] * m["Volume"]
    p("2. DOLLAR VOLUME (close x volume, Yahoo, one vendor) - REPRODUCED")
    for tk, d in (("QQQ", q), ("QQQM", m)):
        p(f"  {tk}: 20-session average to {d.index[-1].date()} ${d['dv'].iloc[-20:].mean() / 1e9:,.2f}B "
          f"({d.index[-20].date()} to {d.index[-1].date()}); 252-session average ${d['dv'].iloc[-252:].mean() / 1e9:,.2f}B "
          f"({d.index[-252].date()} to {d.index[-1].date()}); 20-session average volume {d['Volume'].iloc[-20:].mean() / 1e6:,.1f}M shares.")
    yr = q.groupby(q.index.year).agg(sessions=("dv", "size"), first=("dv", lambda s: s.index.min().date()),
                                     last=("dv", lambda s: s.index.max().date()), median_dv=("dv", "median"))
    yr["ratio_to_prior_year"] = yr["median_dv"] / yr["median_dv"].shift(1)
    yr.index.name = "year"
    yr.to_csv(OUT / "dollar_volume_by_year.csv", float_format="%.4f")
    p("  QQQ median daily dollar volume by calendar year (1999 starts 03-10; 2026 ends 12-02; "
      "1999-2003 carries the collection's QQQ/^NDX integrity caveat):")
    p("  year  sessions  median $B  ratio to prior year")
    for y, r in yr.iterrows():
        rr = "" if pd.isna(r["ratio_to_prior_year"]) else f"{r['ratio_to_prior_year']:.2f}"
        p(f"  {y}  {r['sessions']:>8}  {r['median_dv'] / 1e9:9.2f}  {rr:>6}")
    # issuer's 30-day average volume against Yahoo
    i30 = px["QQQ"]["30dayAverageTradingVolume"]
    y30s = q["Volume"].iloc[-30:].mean()
    y30c = q.loc[q.index > last - pd.Timedelta(days=30), "Volume"].mean()
    p(f"  Cross-check: Invesco's 30-day average trading volume {i30:,} (REPORTED-ONLY, window not defined in the file); "
      f"Yahoo last 30 sessions {y30s:,.0f}; Yahoo last 30 calendar days {y30c:,.0f} (REPRODUCED).")
    p("")

    # ---------------- premium / discount ----------------
    p("3. PREMIUM OR DISCOUNT TO NAV (Invesco's published daily history: closing bid/ask midpoint against NAV)")
    pdd, stats = {}, {}
    cal = {"QQQ": set(q.index), "QQQM": set(m.index)}
    for tk in ("QQQ", "QQQM"):
        j = J(f"invesco_{tk}_premdisc_history.json")
        rows = [r for per in j["premiumDiscounts"].values() for r in per]
        s = pd.Series({pd.Timestamp(r["effectiveDate"]): r["bidAskMidpointPremiumDiscountPercentage"] * 100 for r in rows}).sort_index()
        n_all = len(s)
        s = s[[d in cal[tk] for d in s.index]]  # the file fills weekends and holidays forward; trading days only
        pdd[tk] = s
        st = dict(first=s.index.min().date(), last=s.index.max().date(), n=len(s), n_calendar_rows=n_all,
                  median_bp=s.median(), p5_bp=pct(s, 5), p95_bp=pct(s, 95), min_bp=s.min(), min_date=s.idxmin().date(),
                  max_bp=s.max(), max_date=s.idxmax().date(), beyond_25bp=int((s.abs() > 25).sum()),
                  above_25bp=int((s > 25).sum()), below_minus25bp=int((s < -25).sum()),
                  periods="; ".join(x["label"] for x in j["premiumDiscountPeriods"]))
        stats[tk] = st
        p(f"  {tk}: span {st['first']} to {st['last']} ({st['n']} trading days of {n_all} calendar rows; periods published: {st['periods']}).")
        p(f"    median {st['median_bp']:+.2f} bp; 5th percentile {st['p5_bp']:+.2f} bp; 95th percentile {st['p95_bp']:+.2f} bp; "
          f"lowest {st['min_bp']:+.2f} bp on {st['min_date']}; highest {st['max_bp']:+.2f} bp on {st['max_date']}; "
          f"days beyond +/-25 bp: {st['beyond_25bp']} ({st['above_25bp']} above, {st['below_minus25bp']} below). "
          "Daily values REPORTED-ONLY; statistics REPRODUCED.")
        p(f"    Latest single day published (prices file, {px[tk]['effectiveDate']}): "
          f"{px[tk]['bidAskMidpointPremiumDiscountPercentage'] * 100:+.2f} bp (midpoint {px[tk]['bidAskMidpoint']}, NAV {px[tk]['nav']}) - REPORTED-ONLY.")
    both = pd.DataFrame({"QQQ_bp": pdd["QQQ"], "QQQM_bp": pdd["QQQM"]})
    both.index.name = "date"
    both.to_csv(OUT / "premium_discount_daily.csv", float_format="%.4f")
    pd.DataFrame(stats).T.to_csv(OUT / "premium_discount_summary.csv")

    epi = pd.read_csv(epi_tsv, sep="\t")
    epi = epi[epi["series"] == "QQQ"]
    tr = []
    for t in epi["trough"]:
        td = pd.Timestamp(t)
        inside = pdd["QQQ"].index.min() <= td <= pdd["QQQ"].index.max()
        v = pdd["QQQ"].get(td, np.nan) if inside else np.nan
        if inside or td >= pd.Timestamp("2024-01-01"):
            tr.append(dict(trough=t, inside_span=inside, QQQ_premdisc_bp=v))
    trdf = pd.DataFrame(tr)
    trdf.to_csv(OUT / "premium_discount_troughs.csv", index=False, float_format="%.4f")
    p("  QQQ value on the episode trough dates (EPISODES.tsv, QQQ rows; troughs from 2024 shown):")
    for _, r in trdf.iterrows():
        txt = f"{r['QQQ_premdisc_bp']:+.2f} bp (REPORTED-ONLY)" if r["inside_span"] else "outside the published span (no value)"
        p(f"    {r['trough']}: {txt}")

    p("  Reproduction of Invesco's published frequency table (QQQ, trading days, days above / below NAV):")
    fq = J("invesco_QQQ_premdisc_frequency.json")
    rngs = {"q3": ("2026-07-01", "2026-09-30", "09/30/2026"), "q2": ("2026-04-01", "2026-06-30", "06/30/2026"),
            "q1": ("2026-01-01", "2026-03-31", "03/31/2026"), "y25": ("2025-01-01", "2025-12-31", "Year ended 2025"),
            "q4_25": ("2025-10-01", "2025-12-31", "12/31/2025")}
    frows = []
    for k, (a0, a1, lab) in rngs.items():
        s = pdd["QQQ"][a0:a1]
        prem = next(x for x in fq["frequencyDaysAtPremium"] if x["periodLabel"] == lab)
        disc = next(x for x in fq["frequencyDaysAtDiscount"] if x["periodLabel"] == lab)
        pub_above = sum(prem[f"range{i}"] for i in range(1, 7))
        pub_below = sum(disc[f"range{i}"] for i in range(1, 7))
        frows.append(dict(period=lab, issuer_days_in_period=prem["daysInPeriod"], trading_days_here=len(s),
                          issuer_above=pub_above, here_above=int((s > 0).sum()), issuer_below=pub_below,
                          here_below=int((s < 0).sum()), here_zero=int((s == 0).sum()),
                          issuer_below_0_26_to_0_50pct=disc["range2"], here_below_minus25bp=int((s < -25).sum())))
    fdf = pd.DataFrame(frows)
    fdf.to_csv(OUT / "frequency_table_check.csv", index=False)
    for _, r in fdf.iterrows():
        p(f"    {r['period']}: issuer {r['issuer_days_in_period']} days, above {r['issuer_above']}, below {r['issuer_below']} "
          f"(sum {r['issuer_above'] + r['issuer_below']}) | "
          f"here {r['trading_days_here']} days, above {r['here_above']}, below {r['here_below']}, zero {r['here_zero']}")
    p("    (Same issuer data counted two ways: a consistency check, not an independent validation.)")
    p("")

    # ---------------- spread ----------------
    p("4. MEDIAN BID-ASK SPREAD (Invesco's published figure; QUBE computes no spread from quotes)")
    spread = {}
    for tk in ("QQQ", "QQQM"):
        page = html.unescape(F(f"invesco_{tk}_product_page.html").read_text(encoding="utf-8", errors="replace"))
        mt = re.search(r'"medianBidAskSpread":\{"fieldType":"([^"]+)","tooltip":"(.*?)","text":"([^"]+)"', page)
        unit, tip, label = (mt.group(1), mt.group(2), mt.group(3)) if mt else ("?", "?", "?")
        v = px[tk]["medianBidAskSpread"]
        close = px[tk]["closingPrice"]
        tick_bp = 0.01 / close * 1e4
        spread[tk] = dict(value=v, unit=unit, date=px[tk]["effectiveDate"], tick_bp=tick_bp)
        p(f"  {tk}: \"{label}\" = {v} (field type: {unit}; published as {v:.2f}%, i.e. two decimals of a percent: "
          f"{v * 100:.1f} bp, true value between {max(v - 0.005, 0) * 100:.1f} and {(v + 0.005) * 100:.1f} bp), "
          f"effective {px[tk]['effectiveDate']} - REPORTED-ONLY.")
        p(f"    One cent at the {px[tk]['effectiveDate']} close ${close}: {tick_bp:.3f} bp (REPRODUCED arithmetic). "
          f"Published value {v}% means a median under {(v + 0.005):.3f}% = {(v + 0.005) * close / 100:.4f} dollars a share at that close.")
    p(f"  Window, in the issuer's words (QQQ page tooltip): \"{tip}\"")
    p("")

    # ---------------- turnover ----------------
    p("5. TURNOVER (daily volume / shares outstanding)")
    navh = J("invesco_QQQ_nav_history.json")["lineChartData"][0]["data"]
    nav = pd.Series({pd.Timestamp(dt.datetime.strptime(r["date"], "%m/%d/%Y")): r["value"] for r in navh}).sort_index()
    na = pd.read_csv(nport_csv, parse_dates=["period_end"])
    pts = []
    for _, r in na.iterrows():
        d = r["period_end"]
        if d in nav.index:
            pts.append(dict(date=d, shares=r["net_assets_usd"] / nav[d], basis="derived: N-PORT net assets / Invesco NAV",
                            net_assets=r["net_assets_usd"], nav=nav[d]))
    pub_d = pd.Timestamp(px["QQQ"]["effectiveDate"])
    pts.append(dict(date=pub_d, shares=float(px["QQQ"]["sharesOutstanding"]), basis="published: Invesco prices file",
                    net_assets=fd["QQQ"]["shareclassTotalNetAssets"], nav=px["QQQ"]["nav"]))
    so = pd.DataFrame(pts).sort_values("date").reset_index(drop=True)
    so.to_csv(OUT / "shares_outstanding_points.csv", index=False, float_format="%.4f")
    p(f"  Shares outstanding points: {len(so) - 1} quarter ends {so['date'].iloc[0].date()} to {so['date'].iloc[-2].date()} "
      "derived from the fund's N-PORT net assets divided by Invesco's NAV on that date (REPRODUCED), plus Invesco's published "
      f"{pub_d.date()} figure {int(px['QQQ']['sharesOutstanding']):,} (REPORTED-ONLY). Invesco publishes no daily history of shares outstanding in the files read.")
    p(f"  Consistency: Invesco 12/02 net assets / NAV = {fd['QQQ']['shareclassTotalNetAssets'] / px['QQQ']['nav']:,.0f} shares vs published {int(px['QQQ']['sharesOutstanding']):,}.")
    for _, r in so.tail(5).iterrows():
        p(f"    {r['date'].date()}: {r['shares'] / 1e6:,.1f}M shares ({r['basis']})")
    # each trading day takes the nearest point in time (rule: 'otherwise the nearest published figure, named')
    days = q.loc[so["date"].min():].index
    idx = np.abs(days.values[:, None] - so["date"].values[None, :]).argmin(axis=1)
    to = pd.DataFrame({"volume": q.loc[days, "Volume"].values, "shares_used": so["shares"].values[idx],
                       "shares_point_date": so["date"].dt.date.values[idx], "shares_basis": so["basis"].values[idx]}, index=days)
    to["turnover_pct"] = to["volume"] / to["shares_used"] * 100
    to["turnover_20s_avg_pct"] = to["turnover_pct"].rolling(20).mean()
    to.index.name = "date"
    to.to_csv(OUT / "turnover_daily.csv", float_format="%.5f")
    r20 = to["turnover_20s_avg_pct"].dropna()
    now = r20.iloc[-1]
    pr = (r20 <= now).mean() * 100
    p(f"  20-session average turnover to {r20.index[-1].date()}: {now:.2f}% of shares a day "
      f"(shares used: {to['shares_point_date'].iloc[-1]}, {to['shares_basis'].iloc[-1]}) - REPRODUCED.")
    p(f"  Percentile of that value among all {len(r20):,} 20-session averages from {r20.index[0].date()} to {r20.index[-1].date()}: "
      f"{pr:.1f} (share of readings at or below it). Range: low {r20.min():.2f}% ({r20.idxmin().date()}), "
      f"high {r20.max():.2f}% ({r20.idxmax().date()}), median {r20.median():.2f}%.")
    p("  Caveat: shares outstanding move daily with creations and redemptions; between quarter ends the nearest point is used, "
      "so a daily turnover figure can be off by the change in shares since that point.")
    p("")

    # ---------------- QQQ vs QQQM ----------------
    p("6. QQQ AGAINST QQQM")
    exp = {}
    for tk in ("QQQ", "QQQM"):
        page = html.unescape(F(f"invesco_{tk}_product_page.html").read_text(encoding="utf-8", errors="replace"))
        mt = re.search(r'"productListFieldValueMap":\{"ticker":"' + tk + r'".*?"managementFee":"([^"]*)".*?"totalExpenseRatio":"([^"]*)","netExpenseRatio":"([^"]*)"', page)
        exp[tk] = dict(mgmt=mt.group(1), total=mt.group(2), net=mt.group(3)) if mt else dict(mgmt="?", total="?", net="?")
    pulled = {r["file"]: r["pulled_utc"] for r in man["requests"]}
    rows = []
    for tk, d in (("QQQ", q), ("QQQM", m)):
        rows.append(dict(fund=tk,
                         net_expense_ratio_pct=exp[tk]["net"], total_expense_ratio_pct=exp[tk]["total"],
                         expense_source=f"Invesco product page read {pulled.get(f'{stamp}_invesco_{tk}_product_page.html')} (no effective date on the field)",
                         net_assets_usd=fd[tk]["shareclassTotalNetAssets"], net_assets_date=fd[tk]["shareclassTotalNetAssetsEffectiveDate"],
                         shares_outstanding=px[tk]["sharesOutstanding"],
                         median_spread_pct=px[tk]["medianBidAskSpread"], spread_date=px[tk]["effectiveDate"],
                         dv20_usd=d["dv"].iloc[-20:].mean(), dv20_end=d.index[-1].date(),
                         premdisc_median_bp=stats[tk]["median_bp"], premdisc_p5_bp=stats[tk]["p5_bp"], premdisc_p95_bp=stats[tk]["p95_bp"],
                         premdisc_span=f"{stats[tk]['first']} to {stats[tk]['last']}", premdisc_days=stats[tk]["n"]))
    cmp_ = pd.DataFrame(rows)
    cmp_.to_csv(OUT / "qqq_vs_qqqm.csv", index=False, float_format="%.4f")
    p("  fund  net expense  net assets ($B, date)   median spread (date)   20-sess $ volume  prem/disc median [p5, p95] bp (span)")
    for _, r in cmp_.iterrows():
        p(f"  {r['fund']:<5} {r['net_expense_ratio_pct']}%       {r['net_assets_usd'] / 1e9:8.2f} ({r['net_assets_date']})   "
          f"{r['median_spread_pct']}% ({r['spread_date']})        ${r['dv20_usd'] / 1e9:6.2f}B         "
          f"{r['premdisc_median_bp']:+.2f} [{r['premdisc_p5_bp']:+.2f}, {r['premdisc_p95_bp']:+.2f}] ({r['premdisc_span']})")
    p("  Labels: expense ratio, net assets, spread REPORTED-ONLY (issuer); dollar volume REPRODUCED (Yahoo); "
      "premium/discount statistics REPRODUCED from the issuer's daily values.")
    p(f"  Ratio QQQ/QQQM: net assets {cmp_['net_assets_usd'].iloc[0] / cmp_['net_assets_usd'].iloc[1]:.1f}x; "
      f"20-session dollar volume {cmp_['dv20_usd'].iloc[0] / cmp_['dv20_usd'].iloc[1]:.1f}x.")
    p("")

    # ---------------- retail order context (figures only) ----------------
    p("7. FIGURES FOR THE TERRY PARAGRAPH (REPRODUCED arithmetic on the figures above)")
    c = px["QQQ"]["closingPrice"]
    v20 = q["Volume"].iloc[-20:].mean()
    for sh in (1, 100, 1000):
        p(f"  {sh:>5} shares: ${sh * c:,.0f} at the 12/02 close; half of a one-cent spread = ${sh * 0.005:,.2f}; "
          f"share of the 20-session average daily volume = {sh / v20 * 100:.6f}%; "
          f"of an average minute (390 a session) = {sh / (v20 / 390) * 100:.4f}%.")
    w = max(abs(stats['QQQ']['p5_bp']), abs(stats['QQQ']['p95_bp']))
    p(f"  Premium/discount 5th-95th range at the close: {stats['QQQ']['p5_bp']:+.2f} to {stats['QQQ']['p95_bp']:+.2f} bp "
      f"= ${stats['QQQ']['p5_bp'] / 1e4 * c:+.3f} to ${stats['QQQ']['p95_bp'] / 1e4 * c:+.3f} a share at the 12/02 close.")
    (OUT / "run.txt").write_text("\n".join(LINES) + "\n")
    print(f"\nwrote {rel(OUT)}/ (run.txt and {len(list(OUT.glob('*.csv')))} CSV tables)")


if __name__ == "__main__":
    main()
