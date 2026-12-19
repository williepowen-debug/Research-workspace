#!/usr/bin/env python3
"""
HENRY Credit Early-Warning Monitor
===================================
Tracks the two signals that lead the HY OAS headline (which gaps, not grinds):

  1. CCC/HY DISPERSION  — the distressed tail (CCC) vs the index (HY). When CCC
     refuses to compress with HY, dispersion widens *underneath* a calm headline.
     This is the "trap loading" gauge. Source: FRED (live, no key needed).

  2. HY FUND-FLOW PROXY — HY ETF (HYG/JNK) price + volume + relative-to-IG (LQD).
     True flow data (ICI/Lipper/EPFR) isn't free/API-able; the robust public
     proxies are: ETF total return (price plus distributions, issuer table first) turning negative, down-moves on volume surges
     (redemption pressure), and HY underperforming IG (HYG/LQD falling = the
     income bid stepping back). Source: yfinance.

Why these and not HY OAS itself: the income bid keeps HY pinned tight until it
suddenly breaks, so the headline is the LAST thing to move. Dispersion + flows
crack first. See HENRY STATUS "BOTTOM LINE" + MEMORY (2026-06-09).

Usage:
  python3 scripts/credit_monitor.py            # human-readable block
  python3 scripts/credit_monitor.py --json     # JSON for agents
  python3 scripts/credit_monitor.py --days 60  # longer FRED lookback

Run from anywhere; paths are resolved relative to the script.
Requires: yfinance (in repo .venv), internet for FRED + yfinance.
"""

import json
import subprocess
import sys
from datetime import datetime, timedelta, timezone

# --- FRED series (OAS, in percent; multiply by 100 for bps) ---
FRED_SERIES = {
    "HY":  "BAMLH0A0HYM2",   # US High Yield index OAS (blended — BB/B dominate, masks the tail)
    "BB":  "BAMLH0A1HYBB",   # BB OAS (quality junk — the healthy top of HY)
    "CCC": "BAMLH0A3HYC",    # US CCC & lower OAS (the distressed tail)
}
# Primary bifurcation gauge = CCC - BB (distressed vs quality, NO overlap).
# CCC-HY dilutes the signal because HY *contains* CCC. See Will 2026-06-09 catch:
# blended HY tightened -52bps/yr while CCC WIDENED +27bps — a 9-month K-shaped split
# the index hid. Track the CCC-BB gap + ratio trajectory, not just the headline.

# --- ETF proxies ---
HY_ETFS = ["HYG", "JNK"]     # high-yield bond ETFs
IG_ETF = "LQD"               # investment-grade ETF (relative benchmark)

# --- Thresholds (calibratable; see THRESHOLDS note at bottom) ---
HY_OAS_YELLOW = 320          # bps — range-break above the tight band -> confirms bid giving way
DISPERSION_5D_WIDEN = 25     # bps — CCC-BB gap widening this much over 5d = acute tail stress
DISPERSION_63D_WIDEN = 40    # bps — CCC-BB gap widening this much over ~3mo = sustained bifurcation
                             # (ran ~+21bps/quarter through early 2026; +40 = a clear acceleration)
HYG_5D_DROP = -1.5           # % — HYG 5-day return below this = price stress
VOL_SURGE = 1.3              # x — latest volume vs 20d avg above this = flow/redemption pressure
HYG_LQD_5D_DROP = -0.75      # % — HY underperforming IG by this over 5d = credit-quality risk-off


FRED_LAST_STATUS = None


def fetch_fred_series(series_id, days):
    """Pull a FRED series as [(date, value_float)] via the public CSV endpoint (no API key).

    Shells out to curl — this environment's urllib times out on FRED while curl
    works reliably (validated 2026-06-09)."""
    cosd = (datetime.now(timezone.utc) - timedelta(days=days)).strftime("%Y-%m-%d")
    url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series_id}&cosd={cosd}"
    proc = subprocess.run(["curl", "-s", "--max-time", "30", "-w", "\n%{http_code}", url],
                          capture_output=True, text=True)
    text, _, code = proc.stdout.rpartition("\n")
    global FRED_LAST_STATUS
    # 2026-10-21: during site maintenance FRED serves an HTML page with HTTP 200, which
    # parsed as zero rows and read as "no data". Name the real cause instead.
    # 2026-12-19: a 403 block page was reported as "DOWN". A refusal is a stop (root
    # CLAUDE.md, Blocked sites), so the HTTP status is read and named.
    head = text.lstrip()[:400].lower()
    if proc.returncode != 0:
        FRED_LAST_STATUS = f"FRED unreachable (curl exit {proc.returncode})"
    elif code.startswith("5"):
        FRED_LAST_STATUS = f"FRED source DOWN — HTTP {code}"
    elif code != "200":
        FRED_LAST_STATUS = f"FRED REFUSED — HTTP {code}; this is a stop, no further request this session"
    elif head.startswith("<") or "<html" in head:
        FRED_LAST_STATUS = ("FRED source DOWN — served an HTML page, not CSV (site maintenance)"
                            if "maintenance" in text.lower() else
                            "FRED served an HTML page, not CSV (HTTP 200) — possible challenge; "
                            "read it as a stop until checked")
    else:
        FRED_LAST_STATUS = None
    if FRED_LAST_STATUS:
        return []
    rows = []
    for line in text.strip().splitlines()[1:]:  # skip header
        parts = line.split(",")
        if len(parts) != 2:
            continue
        date, val = parts[0].strip(), parts[1].strip()
        if val in ("", "."):
            continue
        try:
            rows.append((date, float(val)))
        except ValueError:
            continue
    return rows


def n_ago(rows, n):
    """Value n observations before the last (0 = latest). Returns (date, val) or None."""
    if len(rows) > n:
        return rows[-1 - n]
    return None


def build_dispersion(days):
    """Compute the credit bifurcation gauge from live FRED data.

    PRIMARY = CCC - BB (distressed vs quality junk). SECONDARY = CCC - HY (legacy).
    Trajectory is multi-month (5d/20d/63d) because the bifurcation is a quarters-long
    trend, not a daily wiggle — a 5d-only read misses it entirely (Will 6/9 catch)."""
    pulled = {}
    for tier in ("HY", "BB", "CCC"):
        pulled[tier] = fetch_fred_series(FRED_SERIES[tier], days)
        if not pulled[tier]:  # stop at the first failure: never ask a refusing site again
            return {"error": FRED_LAST_STATUS or "FRED returned no data"}
    hy, bb, ccc = pulled["HY"], pulled["BB"], pulled["CCC"]

    def bps(rows, n=0):
        v = n_ago(rows, n)
        return round(v[1] * 100) if v else None

    hy_bps, bb_bps, ccc_bps = bps(hy), bps(bb), bps(ccc)
    gap_bb = ccc_bps - bb_bps              # PRIMARY bifurcation gauge
    gap_hy = ccc_bps - hy_bps              # legacy (diluted — HY contains CCC)
    ratio_bb = round(ccc_bps / bb_bps, 2) if bb_bps else None
    ratio_hy = round(ccc_bps / hy_bps, 2) if hy_bps else None

    def gap_bb_at(n):
        c, b = bps(ccc, n), bps(bb, n)
        return (c - b) if (c is not None and b is not None) else None

    g5, g20, g63 = gap_bb_at(5), gap_bb_at(20), gap_bb_at(63)
    chg5 = (gap_bb - g5) if g5 is not None else None
    chg20 = (gap_bb - g20) if g20 is not None else None
    chg63 = (gap_bb - g63) if g63 is not None else None
    ccc_63 = (ccc_bps - bps(ccc, 63)) if bps(ccc, 63) is not None else None
    bb_63 = (bb_bps - bps(bb, 63)) if bps(bb, 63) is not None else None

    flags = []
    if hy_bps > HY_OAS_YELLOW:
        flags.append(f"HY OAS {hy_bps} > {HY_OAS_YELLOW} YELLOW — range break, bid giving way")
    if chg5 is not None and chg5 >= DISPERSION_5D_WIDEN:
        flags.append(f"CCC-BB gap +{chg5}bps over 5d — acute tail stress")
    if chg63 is not None and chg63 >= DISPERSION_63D_WIDEN:
        flags.append(f"BIFURCATION: CCC-BB gap +{chg63}bps over ~3mo — sustained K-shaped widening")
    if ccc_63 is not None and bb_63 is not None and ccc_63 > 0 and bb_63 <= 0:
        flags.append(f"CCC widening (+{ccc_63}/3mo) while BB flat/tighter ({bb_63:+d}) — bifurcation signature")

    return {
        "hy_oas_bps": hy_bps, "bb_oas_bps": bb_bps, "ccc_oas_bps": ccc_bps,
        "hy_date": hy[-1][0], "ccc_date": ccc[-1][0],
        "gap_bb": gap_bb, "ratio_bb": ratio_bb,         # PRIMARY
        "gap_hy": gap_hy, "ratio_hy": ratio_hy,         # legacy
        "gap_bb_5d_chg": chg5, "gap_bb_20d_chg": chg20, "gap_bb_63d_chg": chg63,
        "ccc_63d_chg": ccc_63, "bb_63d_chg": bb_63,
        "flags": flags,
    }


# --- Distributions (repair 2026-12-09, Will's 12/02 catch, LESSONS [Data] ex-date rule) ---
# A bond fund's price move across its ex-date is not a return. The vendor's dividend
# history lagged the 12/01 ex-date by 8+ days, so the issuer's table is read first and
# the vendor's is the fallback. All three funds pay monthly, ex on the first trading day
# of the month: a window that crosses such a day with no known distribution is reported
# CANNOT-EVALUATE, never as a price-only return.
ISHARES_PAGES = {
    "HYG": "https://www.ishares.com/us/products/239565/ishares-iboxx-high-yield-corporate-bond-etf",
    "LQD": "https://www.ishares.com/us/products/239566/ishares-iboxx-investment-grade-corporate-bond-etf",
}
BROWSER_UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
              "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")


SITE_STOPS = __import__("pathlib").Path(__file__).resolve().parents[3] / "PROME" / "registry" / "SITE_STOPS.md"
BLOCK_MARKERS = ("captcha", "access denied", "are you a robot", "challenge-platform",
                 "cf-chl", "request blocked", "bot activity")


def _host_stopped(host):
    """True if the fleet stop list names this host under NEVER or STOPPED (read-only)."""
    try:
        txt = SITE_STOPS.read_text(encoding="utf-8")
    except OSError:
        return False
    live = []
    for sec in txt.split("\n## ")[1:]:
        if sec.startswith(("NEVER", "STOPPED")):
            live.append(sec.lower())
    return any(host in sec for sec in live)


def issuer_distributions(ticker):
    """{date: amount} from the issuer page's Ex-Date and Total Distribution arrays.
    Returns ({}, reason) when unavailable; never raises (independent read 12/09: the parse
    loop sat outside the try). A block or challenge page is reported as a possible STOP."""
    import html as _html
    import math as _math
    import re as _re
    from datetime import date as _date
    url = ISHARES_PAGES.get(ticker)
    if not url:
        return {}, "no issuer reader for this fund"
    if _host_stopped("ishares.com"):
        return {}, "ishares.com is on PROME/registry/SITE_STOPS.md; not contacted"
    try:
        r = subprocess.run(["curl", "-s", "-L", "--max-time", "20", "-A", BROWSER_UA,
                            "-w", "\n__HTTP__%{http_code}", url],
                           capture_output=True, timeout=30)
        raw = r.stdout.decode("utf-8", "replace")
        body, sep, code = raw.rpartition("\n__HTTP__")
        if not sep:  # no status trailer: status unknown, page judged on its content alone
            body, code = raw, "unknown"
        if (code not in ("200", "unknown")
                or (len(body) < 200000 and any(m in body[:20000].lower() for m in BLOCK_MARKERS))):
            return {}, (f"issuer page refused or challenged (HTTP {code}): POSSIBLE STOP, "
                        "name it in GAPS for SITE_STOPS")
        t = _html.unescape(body)

        def arr(label):
            m = _re.search(r'"(?:label|name|title)"\s*:\s*"' + label + r'"[^{}]*?"value"\s*:\s*(\[[^\]]*\])', t)
            return json.loads(m.group(1)) if m else None
        ex, amt = arr("Ex-Date"), arr("Total Distribution")
        if not ex or not amt or len(ex) != len(amt):
            return {}, "issuer page carried no readable distribution arrays"
        out = {}
        for d, a in zip(ex, amt):
            d = str(d)
            v = float(a)
            if not _math.isfinite(v) or v <= 0:
                return {}, f"issuer amount not a positive number ({a!r}); issuer table ignored"
            out[_date(int(d[:4]), int(d[4:6]), int(d[6:8]))] = v
        return out, None
    except Exception as e:  # noqa: BLE001 — any parse failure falls back; the month check fails closed
        return {}, f"issuer page unreadable ({type(e).__name__}: {e})"


def total_return_stats(dates, closes, divs):
    """Pure: dates (list of date), closes (list of float, raw price), divs {date: amount}.
    Returns (tr_index list, unknown_ex set): tr_index[i] is the total-return index;
    unknown_ex holds first-trading-days-of-month with no known distribution."""
    tr = [1.0]
    for i in range(1, len(closes)):
        tr.append(tr[-1] * (closes[i] + divs.get(dates[i], 0.0)) / closes[i - 1])
    unknown = set()
    for i in range(1, len(dates)):
        if dates[i].month != dates[i - 1].month and dates[i] not in divs:
            unknown.add(dates[i])
    return tr, unknown


def window_pct(dates, tr, unknown, n):
    """% total return over the last n sessions, or (None, reason) if the window
    crosses an ex-date whose distribution is unknown."""
    if len(tr) <= n:
        return None, "short history"
    lo, hi = len(tr) - 1 - n, len(tr) - 1
    bad = [d for d in dates[lo + 1:hi + 1] if d in unknown]
    if bad:
        return None, f"ex-date {bad[0].isoformat()} in window, distribution unknown"
    return round((tr[hi] / tr[lo] - 1) * 100, 2), None


def build_flows():
    """Compute the HY fund-flow proxy from ETF total return, volume and relative action."""
    import yfinance as yf

    def etf_stats(ticker):
        hist = yf.Ticker(ticker).history(period="30d", auto_adjust=False)
        if hist.empty:
            return {"error": "no data"}
        # after the bell the vendor's in-progress daily row can carry a NaN close
        hist = hist[hist["Close"].notna()]
        if hist.empty:
            return {"error": "no non-NaN closes"}
        dates = [ts.date() for ts in hist.index]
        closes = [float(c) for c in hist["Close"]]
        divs = {d: float(v) for d, v in zip(dates, hist["Dividends"]) if v and v == v}
        issuer, why = issuer_distributions(ticker)
        # sanity: a monthly distribution above 5% of the price is not one (wrong table read)
        if issuer and any(v > 0.05 * closes[-1] for v in issuer.values()):
            issuer, why = {}, "issuer amounts implausible (over 5% of price); issuer table ignored"
        if issuer:
            # issuer wins by MONTH, not by date: one payment dated differently by vendor and
            # issuer must not count twice (independent read 12/09, imprecise 2)
            months = {(d.year, d.month) for d in issuer}
            divs = {d: v for d, v in divs.items() if (d.year, d.month) not in months}
            divs.update({d: v for d, v in issuer.items() if d in set(dates)})
        tr, unknown = total_return_stats(dates, closes, divs)
        d1, r1 = window_pct(dates, tr, unknown, 1)
        d5, r5 = window_pct(dates, tr, unknown, 5)
        vols = hist["Volume"]
        vol_avg20 = float(vols.tail(20).mean())
        vol_x = round(float(vols.iloc[-1]) / vol_avg20, 2) if vol_avg20 else None
        notes = [r for r in (r1, r5) if r and r != "short history"]
        return {"price": round(closes[-1], 2), "d1_pct": d1, "d5_pct": d5,
                "vol_x_20d": vol_x, "basis": "total return (issuer distributions first)",
                "dist_source": (f"issuer, latest ex-date {max(issuer).isoformat()}" if issuer
                                else f"vendor only ({why})"),
                "window_notes": sorted(set(notes)), "_tr": tr, "_dates": dates,
                "_unknown": unknown}

    out = {}
    for t in HY_ETFS:
        out[t] = etf_stats(t)
    out[IG_ETF] = etf_stats(IG_ETF)

    # HY-vs-IG relative: HYG/LQD total-return ratio, 5d (HY underperforming = credit risk-off)
    rel_5d, rel_note = None, None
    hyg, lqd = out.get("HYG"), out.get(IG_ETF)
    if hyg and lqd and "_tr" in hyg and "_tr" in lqd:
        if hyg["d5_pct"] is None or lqd["d5_pct"] is None:
            rel_note = "HYG/LQD 5d CANNOT-EVALUATE: " + "; ".join(hyg["window_notes"] + lqd["window_notes"])
        elif hyg["_dates"][-6:] != lqd["_dates"][-6:]:
            rel_note = "HYG/LQD 5d CANNOT-EVALUATE: session dates differ"
        else:
            rel_5d = round(((1 + hyg["d5_pct"] / 100) / (1 + lqd["d5_pct"] / 100) - 1) * 100, 2)

    flags = []
    for t in HY_ETFS:
        s = out[t]
        if s.get("d5_pct") is not None and s["d5_pct"] <= HYG_5D_DROP:
            flags.append(f"{t} 5d {s['d5_pct']}% total return <= {HYG_5D_DROP}% — price stress")
        if (s.get("vol_x_20d") is not None and s["vol_x_20d"] >= VOL_SURGE
                and s.get("d1_pct") is not None and s["d1_pct"] < 0):
            flags.append(f"{t} volume {s['vol_x_20d']}x 20d avg on a down day — redemption-pressure proxy")
    if rel_5d is not None and rel_5d <= HYG_LQD_5D_DROP:
        flags.append(f"HYG/LQD {rel_5d}% over 5d — HY underperforming IG, income bid stepping back")

    # strip the raw series before returning
    for t in out:
        for k in ("_tr", "_dates", "_unknown"):
            out[t].pop(k, None)
    return {"etfs": out, "hyg_lqd_5d_pct": rel_5d, "hyg_lqd_note": rel_note, "flags": flags}


def run(days=140):  # ≈95 trading obs — enough for the 63-obs (~3mo) bifurcation lookback
    disp = build_dispersion(days)
    flows = build_flows()
    all_flags = disp.get("flags", []) + flows.get("flags", [])
    # A failed instrument is not a calm market (2026-10-21: FRED maintenance page
    # returned no data and HYG came back NaN, yet the readout said "credit calm").
    failures = []
    if "error" in disp:
        failures.append(f"dispersion: {disp['error']}")
    for t, s in flows.get("etfs", {}).items():
        p = s.get("price")
        if "error" in s:
            failures.append(f"{t}: {s['error']}")
        elif p is None or p != p:  # NaN check
            failures.append(f"{t}: price missing/NaN")
        if "POSSIBLE STOP" in str(s.get("dist_source", "")):
            failures.append(f"{t}: {s['dist_source']}")
        for n in s.get("window_notes", []):
            failures.append(f"{t}: {n}")
    if flows.get("hyg_lqd_note"):
        failures.append(flows["hyg_lqd_note"])
    return {
        "as_of": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "dispersion": disp,
        "flows": flows,
        "alert": bool(all_flags),
        "flags": all_flags,
        "cannot_evaluate": failures,
    }


def fmt(report):
    d = report["dispersion"]
    f = report["flows"]
    L = []
    L.append("=" * 60)
    L.append(f"  HENRY CREDIT EARLY-WARNING MONITOR  ·  {report['as_of']}")
    L.append("=" * 60)
    if "error" in d:
        L.append(f"  DISPERSION: ERROR — {d['error']}")
    else:
        L.append("  CREDIT BIFURCATION (quality BB vs distressed CCC — the K-shape)")
        L.append(f"    BB  {d['bb_oas_bps']}bps   B-tier quality junk (healthy top)")
        L.append(f"    HY  {d['hy_oas_bps']}bps   blended index [{d['hy_date']}] (masks the tail)")
        L.append(f"    CCC {d['ccc_oas_bps']}bps   distressed tail [{d['ccc_date']}]")
        traj = ""
        if d['gap_bb_5d_chg'] is not None:
            traj = (f"   Δgap 5d {d['gap_bb_5d_chg']:+}  20d {d['gap_bb_20d_chg']:+}"
                    + (f"  ~3mo {d['gap_bb_63d_chg']:+}" if d['gap_bb_63d_chg'] is not None else ""))
        L.append(f"    → GAP (CCC-BB) {d['gap_bb']}bps   ratio {d['ratio_bb']}x{traj}")
        if d.get('ccc_63d_chg') is not None and d.get('bb_63d_chg') is not None:
            L.append(f"    → 3mo trend: CCC {d['ccc_63d_chg']:+}bps  vs  BB {d['bb_63d_chg']:+}bps"
                     + ("   ← diverging (bifurcation)" if d['ccc_63d_chg'] > 0 >= d['bb_63d_chg'] else ""))
    L.append("")
    L.append("  HY FUND-FLOW PROXY (ETF price / volume / vs IG)")
    for t in HY_ETFS + [IG_ETF]:
        s = f["etfs"].get(t, {})
        if "error" in s:
            L.append(f"    {t:4} ERROR — {s['error']}")
        else:
            pct = lambda v: "n/a" if v is None else f"{v:+}%"
            L.append(f"    {t:4} ${s['price']}   1d {pct(s['d1_pct'])}   5d {pct(s['d5_pct'])}   vol {s['vol_x_20d']}x20d   [distributions: {s.get('dist_source')}]")
    L.append("    (returns are TOTAL return: price plus any distribution with its ex-date in the window)")
    if f["hyg_lqd_5d_pct"] is not None:
        L.append(f"    HYG/LQD (HY vs IG, total return) 5d: {f['hyg_lqd_5d_pct']:+}%")
    L.append("")
    if report["flags"]:
        L.append("  ⚠ FLAGS:")
        for fl in report["flags"]:
            L.append(f"    → {fl}")
    if report.get("cannot_evaluate"):
        L.append("  ⛔ CANNOT-EVALUATE — instrument failed; absence of flags is NOT an all-clear:")
        for fl in report["cannot_evaluate"]:
            L.append(f"    → {fl}")
    elif not report["flags"]:
        L.append("  ✓ No flags — credit calm, dispersion stable, income bid intact.")
    L.append("=" * 60)
    return "\n".join(L)


def main():
    args = sys.argv[1:]
    days = 140  # ≈100 trading obs — covers the 63-obs (~3mo) bifurcation lookback
    if "--days" in args:
        days = int(args[args.index("--days") + 1])
    report = run(days)
    if "--json" in args:
        print(json.dumps(report, indent=2))
    else:
        print(fmt(report))


if __name__ == "__main__":
    main()
