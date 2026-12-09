"""Oil-in-yen proxy, repaired (DOCKET line 1400 piece 4; plan
research/outputs/2026-09-18_oil-in-yen-rebenchmark-plan.md, Phases 1 and 3).

Two objects, never merged (plan §3 Phase 3):
  (a) the FORWARD PROXY  = an oil price x USD/JPY, in yen per barrel;
  (b) the REALIZED MEASURE = MOF customs crude value / volume, Japan's landed
      cost (CIF), in yen per barrel. (b) is ground truth for (a).

What this module adds (2026-12-08):
  * the realized measure in yen per barrel, from workbook/TRADE_BALANCE.tsv,
    one row per month (highest customs stage, then latest pull);
  * the gross deviation of landed cost against TWO references on the same
    t-1..t-2 cargo-lag window: the vendor front-month futures average (the
    old basis) and the EIA physical spot Brent (FRED DCOILBRENTEU);
  * the measured baseline wedge from the high-Middle-East months (ME share of
    crude volume >= 85%) and the EXCESS over it (Phase 1), unattributed;
  * the WTI test for the US-crude slate: re-pricing the METI US share off WTI
    LOWERS the reference, so it can only RAISE the excess (sign check);
  * the forward read: today's proxy and a landed-cost range calibrated by the
    measured wedges (Phase 3), for the import bill.

No gate, threshold or registered figure is moved here. VECTOR-5 leg (b)
(oil-in-yen >= 18,000 yen/bbl) is defined on the forward-proxy basis; this
module reports both bases side by side and never re-scales it.

Freight is never invented (plan §3 Phase 2): it stays inside the residual.
The Dubai leg is not built: no clean free Dubai series (plan §3 says STOP).
"""
import csv
import math
import pathlib
import statistics

BBL_PER_KL = 6.29            # same constant as trade_balance_japan.py
HIGH_ME = 0.85               # the plan's high-ME regime cut (ME share < 85% from 2026-04)
STAGE_RANK = {"sokuho": 4, "kakusoku": 5, "kakuho": 6, "kakukakuho": 7}

# METI refinery-receipt basis, US share of Japan's crude receipts. BRENT read
# these at the METI primary: AGENTS/BRENT/research/2026-09-18_news-catchup/REPORT.md
# item 1 (KB-SAM-255). Customs and METI bases are NEVER blended: months without a
# METI figure carry no US share, only the customs non-ME share as an upper bound.
METI_US_SHARE = {"2026-06": 0.323, "2026-07": 0.370}

SAM_DIR = pathlib.Path(__file__).resolve().parents[2]
TB_TSV = SAM_DIR / "workbook" / "TRADE_BALANCE.tsv"


def _f(x):
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) else None


def dedupe(rows):
    """One row per month: highest customs stage, ties broken by latest Pulled."""
    best = {}
    for r in rows:
        m = r.get("Month")
        if not m:
            continue
        key = (STAGE_RANK.get(r.get("Stage", ""), 0), r.get("Pulled", ""))
        if m not in best or key > best[m][0]:
            best[m] = (key, r)
    return {m: v[1] for m, v in sorted(best.items())}


def load_trade_balance(path=TB_TSV):
    with open(path, newline="", encoding="utf-8") as fh:
        return dedupe(list(csv.DictReader(fh, delimiter="\t")))


def realized(row):
    """Landed crude cost from customs: yen/bbl, $/bbl at the month's USDJPY
    average, and the Middle East share of crude VOLUME (customs basis)."""
    val_b, vol = _f(row.get("Crude_Val_B")), _f(row.get("Crude_Vol_kKL"))
    fx = _f(row.get("USDJPY_avg"))
    me = _f(row.get("ME_Crude_Vol_kKL"))
    if not val_b or not vol:
        return None
    yen_bbl = val_b * 1e9 / (vol * 1000.0 * BBL_PER_KL)
    return {
        "yen_bbl": yen_bbl,
        "usd_bbl": yen_bbl / fx if fx else None,
        "usdjpy": fx,
        "me_share": (me / vol) if me is not None else None,
        "vol_kkl": vol,
        "val_b": val_b,
    }


def lag_months(ym):
    """The t-2 and t-1 months for statistic month ym (the script's cargo lag)."""
    y, m = (int(p) for p in ym.split("-"))
    out = []
    for back in (2, 1):
        yy, mm = y, m - back
        while mm < 1:
            mm += 12
            yy -= 1
        out.append(f"{yy}-{mm:02d}")
    return out


def lag_avg(monthly, ym):
    """Mean of the two lag-month averages; None unless both months exist.
    (Mean of monthly means; the script's own Brent_avg_lag is a mean of daily
    closes over the same window. They differ by day-count weighting only.)"""
    vals = [monthly.get(k) for k in lag_months(ym)]
    if any(v is None for v in vals):
        return None
    return sum(vals) / 2.0


def deviation(landed_usd, reference_usd):
    if landed_usd is None or not reference_usd:
        return None
    return landed_usd / reference_usd - 1.0


def table(tb, futures_m, spot_m, wti_spot_m):
    """Per-month rows: landed cost against each reference on the lag window."""
    rows = []
    for ym, r in tb.items():
        z = realized(r)
        if not z:
            continue
        fut, spot, wti = (lag_avg(futures_m, ym), lag_avg(spot_m, ym),
                          lag_avg(wti_spot_m, ym))
        us = METI_US_SHARE.get(ym)
        slate = None
        if us is not None and spot is not None and wti is not None:
            slate = (1 - us) * spot + us * wti
        rows.append({
            "month": ym, "stage": r.get("Stage"),
            **z,
            "fut_lag": fut, "spot_lag": spot, "wti_lag": wti,
            "dev_fut": deviation(z["usd_bbl"], fut),
            "dev_spot": deviation(z["usd_bbl"], spot),
            "us_share_meti": us,
            "nonme_customs": (1 - z["me_share"]) if z["me_share"] is not None else None,
            "slate_ref": slate,
            "dev_slate": deviation(z["usd_bbl"], slate),
            "regime": ("HIGH_ME" if (z["me_share"] or 0) >= HIGH_ME else "LOW_ME")
                      if z["me_share"] is not None else "UNKNOWN",
        })
    return rows


def regime_stats(rows, key, regime):
    xs = [r[key] for r in rows if r["regime"] == regime and r.get(key) is not None]
    if not xs:
        return None
    return {"n": len(xs), "mean": statistics.mean(xs),
            "sd": statistics.stdev(xs) if len(xs) > 1 else None}


def forward(oil_usd, usdjpy, wedges):
    """Today's proxy (oil x USDJPY) and a landed-cost range for each wedge."""
    proxy = oil_usd * usdjpy
    return {"proxy_yen_bbl": proxy,
            "landed": {k: proxy * (1 + w) for k, w in wedges.items() if w is not None}}


def bill_b(yen_bbl, vol_kkl):
    """Monthly crude bill in billions of yen at a given volume (thousand kl)."""
    return yen_bbl * vol_kkl * 1000.0 * BBL_PER_KL / 1e9


# ------------------------------------------------------------ ledger-only basis
def ledger_deviations(tb):
    """Gross deviation per month on the ledger's OWN columns (Crude_USD_bbl vs
    Brent_avg_lag, the vendor futures daily mean over t-1..t-2) with the
    customs ME share. Needs no network: this is what the release print uses."""
    out = []
    for ym, r in tb.items():
        cost, lag = _f(r.get("Crude_USD_bbl")), _f(r.get("Brent_avg_lag"))
        vol, me = _f(r.get("Crude_Vol_kKL")), _f(r.get("ME_Crude_Vol_kKL"))
        if cost is None or not lag or not vol or me is None:
            continue
        share = me / vol
        out.append({"month": ym, "dev": cost / lag - 1.0, "me_share": share,
                    "regime": "HIGH_ME" if share >= HIGH_ME else "LOW_ME"})
    return out


def excess_line(dev, devs, exclude_month=None):
    """Phase 1 print: gross deviation net of the measured high-ME baseline.
    The baseline excludes the month being printed so a new print never
    calibrates against itself."""
    base = [d["dev"] for d in devs
            if d["regime"] == "HIGH_ME" and d["month"] != exclude_month]
    if len(base) < 3 or dev is None:
        return None
    mean = statistics.mean(base)
    return (f"excess {(dev - mean) * 100:+.1f}pp over the measured high-ME baseline "
            f"{mean * 100:+.1f}% (n={len(base)}); ⚠️ UNATTRIBUTED: futures-vs-physical "
            f"basis, freight, war risk and contract timing are not separated "
            f"(research/outputs/2026-12-08_oil-in-yen/PROXY.md)")


# ------------------------------------------------------------ fetchers (network)
def fred_monthly(series_id, start="2025-01-01", timeout=30):
    """Monthly means of a FRED daily series (EIA spot oil). Returns
    ({YYYY-MM: mean}, last_observation_date) or ({}, None) on any failure."""
    import urllib.request
    url = (f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series_id}"
           f"&cosd={start}")
    try:
        with urllib.request.urlopen(url, timeout=timeout) as resp:
            text = resp.read().decode("utf-8")
    except Exception:
        return {}, None
    acc, last = {}, None
    for r in csv.DictReader(text.splitlines()):
        v = _f(r.get(series_id))
        d = r.get("observation_date", "")
        if v is None or len(d) < 7:
            continue
        acc.setdefault(d[:7], []).append(v)
        last = d
    return {k: sum(v) / len(v) for k, v in acc.items()}, last


def yf_monthly(ticker, start="2025-01-01"):
    """Monthly means of the vendor's daily closes (continuous front month for
    futures: rolls are inside the average by definition of a front-month mean)."""
    try:
        import yfinance as yf
        h = yf.Ticker(ticker).history(start=start)["Close"]
    except Exception:
        return {}
    if not len(h):
        return {}
    return h.groupby(h.index.strftime("%Y-%m")).mean().to_dict()


LEDGER_PATH = SAM_DIR / "workbook" / "OIL_IN_YEN.tsv"
LEDGER_COLS = ["Month", "Stage", "ME_share_pct", "Landed_USD_bbl", "Landed_JPY_bbl",
               "USDJPY_avg", "Fut_lag_USD", "Dev_fut_pct", "Spot_lag_USD",
               "Dev_spot_pct", "WTI_spot_lag_USD", "US_share_METI_pct",
               "Slate_ref_USD", "Dev_slate_pct", "Regime"]


def _fmt(v, nd=1, pct=False):
    if v is None:
        return ""
    return f"{v * 100:.{nd}f}" if pct else f"{v:.{nd}f}"


def write_ledger(rows, refreshed, spot_last, path=LEDGER_PATH):
    """Rewrite the ledger from its sources (customs + EIA spot + vendor)."""
    head = [
        f"# LIVE ledger. Last real data refresh: {refreshed}. Built by "
        "scripts/trade_balance_japan.py --oil-in-yen --write (lib/oil_in_yen.py) from "
        "workbook/TRADE_BALANCE.tsv (MOF customs, highest stage per month), FRED "
        f"DCOILBRENTEU / DCOILWTICO (EIA spot, last obs {spot_last}) and vendor BZ=F "
        "monthly means. Lag window t-1..t-2. Cadence: EVENT-DRIVEN (each customs "
        "release). Method and limits: research/outputs/2026-12-08_oil-in-yen/PROXY.md",
    ]
    lines = ["\t".join(LEDGER_COLS)]
    for r in rows:
        lines.append("\t".join([
            r["month"], r["stage"] or "", _fmt(r["me_share"], pct=True),
            _fmt(r["usd_bbl"]), _fmt(r["yen_bbl"], 0), _fmt(r["usdjpy"], 2),
            _fmt(r["fut_lag"], 2), _fmt(r["dev_fut"], pct=True),
            _fmt(r["spot_lag"], 2), _fmt(r["dev_spot"], pct=True),
            _fmt(r["wti_lag"], 2), _fmt(r["us_share_meti"], pct=True),
            _fmt(r["slate_ref"], 2), _fmt(r["dev_slate"], pct=True), r["regime"],
        ]))
    path.write_text("\n".join(head + lines) + "\n", encoding="utf-8")
    return path


# ------------------------------------------------------------ CLI report
def live_quotes():
    """Vendor last prices for the forward proxy: the PINNED named Brent month
    (BRENT's graded-contract rule, resolved by AGENTS/BRENT/scripts/brent_pin.py),
    WTI front and USDJPY. Intraday until the close; returns {} on failure.

    2026-12-09 repair: this read the continuous BZ=F ticker while the docstring said
    "named front month"; the vendor rolled BZ=F to March (BZH27) on 12/9 while BRENT's
    pin is February (BZG27) to 12/30, so the proxy silently switched contracts. Now the
    pin is resolved; if it cannot be named, Brent is UNAVAILABLE (no BZ=F fallback,
    BRENT's L23 rule), and the reason is returned under "BZ_reason"."""
    out = {}
    try:
        import importlib.util
        root = pathlib.Path(__file__).resolve().parents[4]
        spec = importlib.util.spec_from_file_location(
            "brent_pin", root / "AGENTS" / "BRENT" / "scripts" / "brent_pin.py")
        bp = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(bp)
        info, why = bp.resolve()
    except Exception as e:
        info, why = None, f"pin resolver failed: {e}"
    try:
        import yfinance as yf
        if info:
            out["BZ_symbol"] = info["symbol"]
            out["BZ"] = float(yf.Ticker(info["symbol"]).fast_info["last_price"])
        else:
            out["BZ_reason"] = why
        for sym in ("CL=F", "USDJPY=X"):
            out[sym] = float(yf.Ticker(sym).fast_info["last_price"])
    except Exception:
        return out
    return out


def latest_landed(rows):
    """The newest realized landed-cost row (MOF customs) for display beside every
    VECTOR-5 leg (b) reading (WQ-863 A, Will 2026-12-09 11:09 ET)."""
    return rows[-1] if rows else None


def report(write=False, refreshed=None):
    tb = load_trade_balance()
    fut = yf_monthly("BZ=F")
    spot, spot_last = fred_monthly("DCOILBRENTEU")
    wti, _ = fred_monthly("DCOILWTICO")
    rows = table(tb, fut, spot, wti)
    print("  OIL-IN-YEN — landed cost (MOF customs) vs references on the t-1..t-2 window")
    print(f"  EIA spot via FRED last obs: {spot_last or 'UNAVAILABLE'}")
    print("  Month    ME%   $landed  ¥landed/bbl  fut-lag  dev   spot-lag  dev   US%(METI) slate  dev")
    for r in rows:
        p = lambda v, f: (f.format(v) if v is not None else "  -  ")
        print(f"  {r['month']}  {p(r['me_share'] and r['me_share'] * 100, '{:4.1f}')}  "
              f"{p(r['usd_bbl'], '{:6.1f}')}  {r['yen_bbl']:10,.0f}  "
              f"{p(r['fut_lag'], '{:6.1f}')} {p(r['dev_fut'] and r['dev_fut'] * 100, '{:+5.1f}')}  "
              f"{p(r['spot_lag'], '{:6.1f}')} {p(r['dev_spot'] and r['dev_spot'] * 100, '{:+5.1f}')}  "
              f"{p(r['us_share_meti'] and r['us_share_meti'] * 100, '{:5.1f}')} "
              f"{p(r['slate_ref'], '{:6.1f}')} {p(r['dev_slate'] and r['dev_slate'] * 100, '{:+5.1f}')}")
    stats = {}
    for key in ("dev_fut", "dev_spot"):
        for reg in ("HIGH_ME", "LOW_ME"):
            st = regime_stats(rows, key, reg)
            stats[(key, reg)] = st
            if st:
                sd = f"{st['sd'] * 100:.1f}" if st["sd"] is not None else "-"
                print(f"  {key:8s} {reg:7s} n={st['n']:2d} mean {st['mean'] * 100:+5.1f}% sd {sd}pp")
    q = live_quotes()
    bz, fx = q.get("BZ"), q.get("USDJPY=X")
    last = latest_landed(rows)
    landed_txt = (f"Japan landed import cost {last['month']} ({last['stage']}, MOF customs): "
                  f"¥{last['yen_bbl']:,.0f}/bbl (${last['usd_bbl']:.1f})" if last else
                  "Japan landed import cost: UNAVAILABLE")
    if bz and fx:
        lo = stats.get(("dev_fut", "LOW_ME"))
        hi = stats.get(("dev_fut", "HIGH_ME"))
        fw = forward(bz, fx, {"high-ME wedge": hi and hi["mean"],
                              "low-ME wedge": lo and lo["mean"]})
        print(f"  Forward proxy now (vendor last, intraday until the close): Brent {q['BZ_symbol']} "
              f"${bz:.2f} x USDJPY {fx:.2f} = ¥{fw['proxy_yen_bbl']:,.0f}/bbl "
              f"(VECTOR-5 leg (b) line ¥18,000 is on THIS basis)")
        print(f"    beside it (WQ-863 A): {landed_txt}")
        for k, v in fw["landed"].items():
            print(f"    landed-cost equivalent at the {k}: ¥{v:,.0f}/bbl")
    else:
        print(f"  Forward proxy: live quotes UNAVAILABLE ({q.get('BZ_reason') or 'vendor'})")
        print(f"    beside it (WQ-863 A): {landed_txt}")
    if write:
        p = write_ledger(rows, refreshed or "UNKNOWN", spot_last)
        print(f"  Ledger written: {p}")
    return rows
