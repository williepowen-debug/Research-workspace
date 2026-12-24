#!/usr/bin/env python3
"""
REGINALD Threshold Monitor
Two kinds of row, never mixed (repair 2026-12-16, DAEDALUS wiring sweep 17 run 6):
  REGISTERED (REG-T-01 KRE < 60, REG-T-02 WAL < 78): read on the last SETTLED regular-session close, unadjusted,
      rounded to the cent (registry/THRESHOLDS.tsv value_basis), through settled_bars.py. The live quote is printed
      beside it as "not a grade" and can never set the return code. The day's own close is graded after 16:15 ET by
      the two-route after-close read (registry/NOTES.md, REG-T-01 grading route), never by this script.
  WATCH (everything in THRESHOLDS): live quotes against context levels; none is a registered trigger.
Prints breaches and near-miss warnings (within 5%).

Usage:
  .venv/bin/python3 AGENTS/REGINALD/scripts/thresholds.py
  .venv/bin/python3 AGENTS/REGINALD/scripts/thresholds.py --selftest

Exit codes (shared boot verdict contract, repair 2026-10-30, DAEDALUS profile-refresh item 1):
  0 = every threshold ticker priced, nothing breached
  1 = ALERT: at least one BREACHED line (read the output; a REGISTERED row counts only on its settled close)
  2 = INCOMPLETE: no prices at all, or a threshold ticker has NO DATA, or yfinance missing.
      Fails closed: 2 outranks 1, because a missing price can hide a breach.
"""

import os
import sys
from datetime import datetime, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from settled_bars import ET, nasdaq_closes, settled_closes, yf_closes

try:
    import yfinance as yf
except ImportError:
    if "--selftest" not in sys.argv:
        print("  ERROR: yfinance not installed. Run: pip install yfinance")
        sys.exit(2)
    yf = None

# Thresholds: (ticker, direction, level, label)
# direction: "below" means breach when price < level, "above" means breach when price > level
THRESHOLDS = [
    # Bank stress
    ("OZK",   "below",  40.0,  "Crisis territory"),
    ("EGBN",  "below",  22.0,  "Capital raise territory"),
    # Macro
    ("BZ=F",  "above", 120.0,  "Stagflation — oil shock"),
    ("HYG",   "below",  75.0,  "HY credit stress"),
    # Also track key levels for context
    ("KRE",   "below",  65.0,  "KRE approaching prior low"),
    ("WAL",   "below",  70.0,  "WAL approaching crisis level"),
    ("WAL",   "below",  65.0,  "WAL at prior low"),
]

# Registered close-basis triggers: (id, ticker, level, label). Fire when the settled close is UNDER the level.
REGISTERED = [
    ("REG-T-01", "KRE", 60.0, "Acute regional stress"),
    ("REG-T-02", "WAL", 78.0, "WAL price stress; cause not pre-attributed"),
]
CALENDAR_REF = "SPY"  # its last settled date on Yahoo AND on Nasdaq is the date every registered ticker must also have

# Additional tickers to quote for context (no threshold, just display)
CONTEXT_TICKERS = ["SPY", "IWM", "^VIX", "^TNX", "TLT"]

WARN_PCT = 0.05  # 5% proximity warning


def get_prices(symbols):
    """Fetch current prices for a list of symbols. Returns dict of symbol -> price."""
    prices = {}
    try:
        tickers = yf.Tickers(" ".join(symbols))
        for sym in symbols:
            try:
                info = tickers.tickers[sym].info
                price = info.get("regularMarketPrice") or info.get("previousClose")
                prev = info.get("previousClose") or info.get("regularMarketPreviousClose")
                if price:
                    chg = ((price - prev) / prev * 100) if prev else 0
                    prices[sym] = {"price": price, "prev": prev, "chg": chg}
            except Exception:
                pass
    except Exception as e:
        print(f"  ERROR fetching prices: {e}")
    return prices


def get_settled(now=None, yahoo_route=yf_closes, nasdaq_route=nasdaq_closes):
    """{ticker: (date, close to the cent)} from settled bars only. A ticker without the reference date is left out.
    The reference date is confirmed on Nasdaq (repair 2026-12-24, reader finding F8): on 12/23/2026 Yahoo had dropped
    the 12/22 bars of SPY, KRE and WAL together, so 12/21 read as the latest session. No Nasdaq answer = no reference."""
    now = now or datetime.now(ET)
    start = (now.date() - timedelta(days=14)).isoformat()
    last = {}
    for sym in [CALENDAR_REF] + [r[1] for r in REGISTERED]:
        try:
            s, _ = settled_closes(yahoo_route(sym, start), now)
            last[sym] = (s.index[-1].date(), round(float(s.iloc[-1]), 2))
        except Exception as e:  # noqa: BLE001
            print(f"  {sym}: no settled bar ({type(e).__name__})")
    try:
        ref2 = max(d for d in nasdaq_route(CALENDAR_REF, start, now.date().isoformat()) if d < now.date())
    except Exception as e:  # noqa: BLE001
        print(f"  {CALENDAR_REF}: Nasdaq did not confirm the latest session ({type(e).__name__}); registered rows ungraded. Yahoo alone: {last}")
        return {}
    if CALENDAR_REF in last and last[CALENDAR_REF][0] != ref2:
        print(f"  {CALENDAR_REF}: Yahoo's last settled bar is {last[CALENDAR_REF][0]}, Nasdaq's is {ref2}; registered rows ungraded")
        return {}
    return drop_lagging(last)


def drop_lagging(last):
    """An older bar is not the latest close: drop any ticker whose last settled date is not the reference's."""
    ref = last.get(CALENDAR_REF)
    return {k: v for k, v in last.items() if k != CALENDAR_REF and ref and v[0] == ref[0]}


def check_registered(settled):
    """Registered rows on settled closes -> [(id, ticker, level, label, status, date, close, distance_pct)]."""
    out = []
    for tid, sym, level, label in REGISTERED:
        if sym not in settled:
            out.append((tid, sym, level, label, "NO DATA", None, None, None))
            continue
        d, c = settled[sym]
        status = "BREACHED" if c < level else ("WARNING" if c < level * (1 + WARN_PCT) else "CLEAR")
        out.append((tid, sym, level, label, status, d, c, (c - level) / level * 100))
    return out


def check_thresholds(prices):
    """Check all thresholds. Returns list of (ticker, level, label, status, price, distance_pct)."""
    results = []
    for ticker, direction, level, label in THRESHOLDS:
        p = prices.get(ticker)
        if not p:
            results.append((ticker, level, label, "NO DATA", None, None))
            continue

        price = p["price"]

        if direction == "below":
            if price < level:
                dist = (price - level) / level * 100
                results.append((ticker, level, label, "BREACHED", price, dist))
            elif price < level * (1 + WARN_PCT):
                dist = (price - level) / level * 100
                results.append((ticker, level, label, "WARNING", price, dist))
        elif direction == "above":
            if price > level:
                dist = (price - level) / level * 100
                results.append((ticker, level, label, "BREACHED", price, dist))
            elif price > level * (1 - WARN_PCT):
                dist = (price - level) / level * 100
                results.append((ticker, level, label, "WARNING", price, dist))

    return results


def verdict(prices, alerts, registered):
    """Exit code from what was measured: 2 INCOMPLETE > 1 ALERT > 0 clean."""
    states = [a[3] for a in alerts] + [r[4] for r in registered]
    if not prices or "NO DATA" in states:
        return 2
    return 1 if "BREACHED" in states else 0


def selftest():
    """Exercise every branch of verdict() on fixtures; rc 0 only if all pass."""
    def px(**kw):
        return {k.replace("_", "="): {"price": v, "prev": v, "chg": 0.0} for k, v in kw.items()}
    clean = dict(KRE=72.0, WAL=85.0, OZK=50.0, EGBN=33.0, BZ_F=100.0, HYG=80.0)
    d, old = datetime(2026, 12, 15).date(), datetime(2026, 12, 14).date()
    sett = dict(KRE=(d, 72.0), WAL=(d, 85.0))
    cases = [
        ("clean -> 0", px(**clean), sett, 0),
        ("KRE settled 59.99 -> 1", px(**clean), {**sett, "KRE": (d, 59.99)}, 1),
        ("KRE settled exactly 60.00 is not under 60 -> 0", px(**clean), {**sett, "KRE": (d, 60.0)}, 0),
        ("KRE settled bar missing -> 2", px(**clean), {"WAL": (d, 85.0)}, 2),
        ("KRE settled bar one session behind SPY -> 2", px(**clean), drop_lagging({"SPY": (d, 690.0), "KRE": (old, 61.55), "WAL": (d, 85.0)}), 2),
        ("no SPY reference bar -> 2", px(**clean), drop_lagging({"KRE": (d, 72.0), "WAL": (d, 85.0)}), 2),
        ("Brent 120.01 > 120 -> 1", px(**{**clean, "BZ_F": 120.01}), sett, 1),
        ("WAL settled exactly 78 is not < 78 -> 0", px(**clean), {**sett, "WAL": (d, 78.0)}, 0),
        ("OZK missing -> 2", px(**{k: v for k, v in clean.items() if k != "OZK"}), sett, 2),
        ("breach + missing -> 2 (fail closed)", px(**{k: v for k, v in clean.items() if k != "OZK"}), {**sett, "KRE": (d, 50.0)}, 2),
        ("no prices -> 2", {}, sett, 2),
    ]
    bad = 0
    for name, prices, st, want in cases:
        got = verdict(prices, check_thresholds(prices), check_registered(st))
        ok = got == want
        bad += not ok
        print(f"  {'PASS' if ok else 'FAIL'}  {name}  (got {got}, want {want})")
    # 12/16/2026 case: live 59.88 intraday over a settled 60.24. REG-T-01 stays WARNING; only the 65 watch level passes.
    live = check_thresholds(px(**{**clean, "KRE": 59.88}))
    row = check_registered({**sett, "KRE": (d, 60.24)})[0]
    ok = row[4] == "WARNING" and [(x[0], x[1]) for x in live if x[3] == "BREACHED"] == [("KRE", 65.0)]
    bad += not ok
    print(f"  {'PASS' if ok else 'FAIL'}  live 59.88 over settled 60.24 does not fire REG-T-01")
    # get_settled itself, routes replaced, clock 12/23/2026 08:30 ET
    import pandas as pd
    now = datetime(2026, 12, 23, 8, 30, tzinfo=ET)
    full = [datetime(2026, 12, n).date() for n in (18, 21, 22)]

    def settled(y_days, n_days):
        def nq(t, a, b):
            if n_days is None:
                raise OSError("down")
            return {x: 1.0 for x in n_days}
        return get_settled(now, lambda t, a: pd.Series([60.7] * len(y_days), index=pd.to_datetime(y_days)), nq)
    extra = [("both routes on 12/22 -> graded on 12/22", settled(full, full), {"KRE": (full[2], 60.7), "WAL": (full[2], 60.7)}),
             ("Yahoo dropped 12/22 for every ticker -> ungraded", settled(full[:2], full), {}),
             ("Nasdaq down -> ungraded", settled(full, None), {}),
             ("Nasdaq behind Yahoo -> ungraded", settled(full, full[:2]), {})]
    for name, got, want in extra:
        ok = got == want
        bad += not ok
        print(f"  {'PASS' if ok else 'FAIL'}  {name}")
    # a registered level must never reappear as a live-quote row
    ok = not any(t[0] == r[1] and t[2] == r[2] for t in THRESHOLDS for r in REGISTERED)
    bad += not ok
    print(f"  {'PASS' if ok else 'FAIL'}  no registered level is also a live-quote row")
    print(f"  selftest: {len(cases) + len(extra) + 2 - bad}/{len(cases) + len(extra) + 2} pass")
    return 0 if bad == 0 else 2


def main():
    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    # Collect all unique symbols
    threshold_syms = list(set(t[0] for t in THRESHOLDS))
    all_syms = list(set(threshold_syms + CONTEXT_TICKERS + [r[1] for r in REGISTERED]))

    print(f"\n{'='*70}")
    print(f"  REGINALD Threshold Monitor — {now}")
    print(f"{'='*70}")

    prices = get_prices(all_syms)

    if not prices:
        print("\n  ERROR: Could not fetch any prices. Check network.")
        return 2

    registered = check_registered(get_settled())
    print("\n  REGISTERED TRIGGERS: last settled close, unadjusted (the live quote is NOT a grade)")
    print(f"  {'-'*60}")
    for tid, sym, level, label, status, d, c, dist in registered:
        live = f"live quote ${prices[sym]['price']:.2f}, not a grade" if sym in prices else "no live quote"
        if status == "NO DATA":
            print(f"  ⚪ {tid} {sym} < ${level:.2f}: NO DATA for the latest settled session, grade nothing  ({live})")
        else:
            mark = {"BREACHED": "🔴", "WARNING": "⚠️ ", "CLEAR": "🟢"}[status]
            print(f"  {mark} {tid} {sym} < ${level:.2f}: close ${c:.2f} [{d}], {dist:+.2f}% from the level, {status}  ({live})  {label}")

    # Check watch levels (live quotes)
    alerts = check_thresholds(prices)

    breaches = [a for a in alerts if a[3] == "BREACHED"]
    warnings = [a for a in alerts if a[3] == "WARNING"]
    no_data = [a for a in alerts if a[3] == "NO DATA"]

    if breaches:
        print(f"\n  {'🔴 WATCH LEVELS PASSED (live quotes, not registered triggers)':}")
        print(f"  {'-'*60}")
        for ticker, level, label, _, price, dist in breaches:
            print(f"  🔴 {ticker:<6} ${price:>8.2f}  (threshold ${level:.0f}, {dist:+.1f}%)  {label}")

    if warnings:
        print(f"\n  {'⚠️  NEAR A WATCH LEVEL (live quotes, within 5%)':}")
        print(f"  {'-'*60}")
        for ticker, level, label, _, price, dist in warnings:
            print(f"  ⚠️  {ticker:<6} ${price:>8.2f}  (threshold ${level:.0f}, {dist:+.1f}%)  {label}")

    if not breaches and not warnings:
        print(f"\n  ✅ No watch level passed or near.")

    if no_data:
        for ticker, level, label, _, _, _ in no_data:
            print(f"  ⚪ {ticker:<6} — no data (threshold ${level:.0f}: {label})")

    # Context prices
    print(f"\n  {'CONTEXT':}")
    print(f"  {'-'*60}")
    for sym in CONTEXT_TICKERS:
        p = prices.get(sym)
        if p:
            arrow = "🟢" if p["chg"] >= 0 else "🔴"
            print(f"  {arrow} {sym:<8} ${p['price']:>10.2f}  ({p['chg']:+.2f}%)")
        else:
            print(f"  ⚪ {sym:<8} — no data")

    # Thesis tickers summary
    print(f"\n  {'THESIS TICKERS':}")
    print(f"  {'-'*60}")
    for sym in sorted(set(t[0] for t in THRESHOLDS)):
        p = prices.get(sym)
        if p:
            arrow = "🟢" if p["chg"] >= 0 else "🔴"
            print(f"  {arrow} {sym:<8} ${p['price']:>10.2f}  ({p['chg']:+.2f}%)")

    print()
    return verdict(prices, alerts, registered)


if __name__ == "__main__":
    sys.exit(selftest() if "--selftest" in sys.argv else main())
