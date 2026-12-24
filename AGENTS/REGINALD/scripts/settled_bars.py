#!/usr/bin/env python3
"""Settled daily closes only — the one filter every REGINALD settled-close grade goes through.

A yfinance daily bar for TODAY (US/Eastern) is never a settled close: during the session it
carries the in-progress last trade (10/9 10:26 ET: FLG 'close' $11.25, counted below RED), and
hours after the bell it can still read Close=NaN with partial volume (10/9 20:3x ET). Both
are excluded here, as is any NaN bar on an earlier date. Excluded bars are returned so the
caller prints them as NOT GRADED instead of dropping them silently.

Usage (repo root), ONE ticker per run:
  .venv/bin/python3 AGENTS/REGINALD/scripts/settled_bars.py WAL [--days 10]   # + Nasdaq cross-check
  .venv/bin/python3 AGENTS/REGINALD/scripts/settled_bars.py --selftest
The span is the last N settled dates found on EITHER route, so neither route's own gaps can shorten it
(repair 2026-12-24, PROME reader ledger F1 to F3: a gap at the old end used to print "agree" and exit 0).
Exit (CLI): 0 = N settled dates, each with a close on both routes, all agreeing ·
            2 = a route failed, the routes disagree, a date is missing or NaN on one route, fewer than N
                dates came back, or the arguments are wrong. Grade nothing from such a run without naming
                the single route used.
Limit: a session missing on BOTH routes is not detected.
"""
import json
import math
import sys
import urllib.request
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

ET = ZoneInfo("America/New_York")


def settled_closes(closes, now=None):
    """closes: pandas Series (DatetimeIndex) of daily Close -> (settled Series, [(date, reason)])."""
    today = (now or datetime.now(ET)).date()
    excluded, keep = [], []
    for ts, v in closes.items():
        d = ts.date()
        if d >= today:
            excluded.append((d, f"today's bar ({'NaN' if v != v else f'{float(v):.2f}'}) — not settled"))
            keep.append(False)
        elif v is None or (isinstance(v, float) and math.isnan(v)) or v != v:
            excluded.append((d, "Close is NaN — incomplete bar"))
            keep.append(False)
        else:
            keep.append(True)
    return closes[keep], excluded


def yf_closes(ticker, start):
    import yfinance as yf
    return yf.Ticker(ticker).history(start=start, auto_adjust=False)["Close"]


def nasdaq_closes(ticker, start, end, limit=60):
    """Second, independent route -> {date: close}. Raises on failure."""
    out = {}
    for cls in ("stocks", "etf"):
        url = (f"https://api.nasdaq.com/api/quote/{ticker}/historical?assetclass={cls}"
               f"&fromdate={start}&todate={end}&limit={limit}")
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
        d = json.load(urllib.request.urlopen(req, timeout=25))
        rows = ((d.get("data") or {}).get("tradesTable") or {}).get("rows") or []
        for r in rows:
            out[datetime.strptime(r["date"], "%m/%d/%Y").date()] = float(r["close"].replace("$", "").replace(",", ""))
        if out:
            return out
    return out


def compare(yahoo, nan_dates, nasdaq, days, today):
    """Last `days` settled dates on either route -> ([(date, yahoo, nasdaq, note)], problem count)."""
    span = sorted(d for d in set(yahoo) | set(nan_dates) | set(nasdaq) if d < today)[-days:]
    rows, bad = [], 0
    for d in span:
        y, n = yahoo.get(d), nasdaq.get(d)
        if y is None:
            note = "NaN on Yahoo" if d in nan_dates else "MISSING on Yahoo"
        elif n is None:
            note = "MISSING on Nasdaq"
        else:
            note = "agree" if abs(n - y) < 0.005 else "DISAGREE"
        bad += note != "agree"
        rows.append((d, y, n, note))
    return rows, bad + (len(span) < days)


def selftest():
    import pandas as pd
    now = datetime(2026, 10, 9, 20, 30, tzinfo=ET)
    idx = pd.to_datetime(["2026-10-07", "2026-10-08", "2026-10-09"])
    cases = [
        ("evening: today's bar NaN -> excluded", pd.Series([11.30, 11.35, float("nan")], index=idx), [11.30, 11.35], 1),
        ("intraday: today's bar has a value -> still excluded", pd.Series([11.30, 11.35, 11.25], index=idx), [11.30, 11.35], 1),
        ("earlier NaN bar -> excluded", pd.Series([11.30, float("nan"), 11.25], index=idx), [11.30], 2),
        ("all settled -> nothing excluded", pd.Series([11.30, 11.35], index=idx[:2]), [11.30, 11.35], 0),
    ]
    fails = 0
    for name, s, want_vals, want_excl in cases:
        got, excl = settled_closes(s, now)
        ok = [round(float(v), 2) for v in got] == want_vals and len(excl) == want_excl
        fails += not ok
        print(f"  {'PASS' if ok else 'FAIL'}  kept {len(got)} excluded {len(excl)}  {name}")
    # Whole-CLI cases: main() with both routes and the clock replaced, asserting exit code and printed words.
    import contextlib
    import io
    days = [d.date() for d in pd.bdate_range("2026-11-02", "2026-12-28") if (d.month, d.day) not in ((11, 26), (12, 25))]
    at = lambda m, d, h=8: datetime(2026, m, d, h, 30, tzinfo=ET)  # noqa: E731
    D = lambda m, d: datetime(2026, m, d).date()  # noqa: E731

    def run(argv, now, drop_y=(), nan_y=(), drop_n=(), bump_n=(), only_y=None, fail_n=False):
        def yahoo(t, start):
            ds = [d for d in days if start <= d.isoformat() and d <= now.date() and d not in drop_y]
            ds = ds[-only_y:] if only_y else ds
            return pd.Series([float("nan") if d in nan_y else 60.0 for d in ds], index=pd.to_datetime(ds), dtype=float)

        def nasdaq(t, start, end, limit=60):
            if fail_n:
                raise OSError("down")
            ds = [d for d in days if start <= d.isoformat() <= end and d not in drop_n][-limit:]
            return {d: 60.01 if d in bump_n else 60.0 for d in ds}
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rc = main(argv, now, yahoo, nasdaq)
        return rc, out.getvalue()

    K, mon = ["KRE"], at(12, 28)
    cli = [
        ("clean -> 0", run(K, mon), 0, "agree"),
        ("clean, 100 days asked, too few came back -> 2", run(["KRE", "--days", "100"], mon), 2, "only "),
        ("clean, 30 days -> 0", run(["KRE", "--days", "30"], mon), 0, "agree"),
        ("12/22 reproduction, latest day gone on Yahoo -> 2", run(K, at(12, 23), drop_y=[D(12, 22)]), 2, "2026-12-22       --   nasdaq    60.00   MISSING on Yahoo"),
        ("gap in the middle -> 2", run(K, mon, drop_y=[D(12, 18)]), 2, "MISSING on Yahoo"),
        ("reader's F1: gap at the old end, 12/11 seen 12/28 -> 2", run(K, mon, drop_y=[D(12, 11)]), 2, "2026-12-11       --"),
        ("Yahoo returns one bar only -> 2", run(K, mon, only_y=1), 2, "MISSING on Yahoo"),
        ("NaN at the old end -> 2", run(K, mon, nan_y=[D(12, 11)]), 2, "NaN on Yahoo"),
        ("gap on Nasdaq -> 2", run(K, mon, drop_n=[D(12, 21)]), 2, "MISSING on Nasdaq"),
        ("one cent apart -> 2", run(K, mon, bump_n=[D(12, 21)]), 2, "DISAGREE"),
        ("Nasdaq down -> 2", run(K, mon, fail_n=True), 2, "second route unavailable"),
        ("today on Nasdaq only, evening -> 0 and said so", run(K, at(12, 28, 20), drop_y=[D(12, 28)]), 0, "2026-12-28  NOT GRADED"),
        ("--days 0 -> 2", run(["KRE", "--days", "0"], mon), 2, "ARGUMENTS"),
        ("two tickers -> 2", run(["KRE", "WAL"], mon), 2, "ARGUMENTS"),
        ("--days before the ticker -> 0", run(["--days", "10", "KRE"], mon), 0, "KRE settled closes"),
    ]
    # every single-day Yahoo gap in the last 10 sessions, each weekday run date in the fixture from 11/30
    holes = [(r, g) for r in days if r >= D(11, 30) for g in [d for d in days if d < r][-10:]
             if run(K, datetime(r.year, r.month, r.day, 8, 30, tzinfo=ET), drop_y=[g])[0] != 2]
    cli.append((f"sweep: single-day gaps that exit 0 = {len(holes)}", (0 if not holes else 1, ""), 0, ""))
    for name, (rc, text), want, words in cli:
        ok = rc == want and words in text
        fails += not ok
        print(f"  {'PASS' if ok else 'FAIL'}  {name}")
    n = len(cases) + len(cli)
    print(f"SETTLED-BARS SELFTEST {'PASS' if not fails else 'FAIL'}: {n - fails}/{n}")
    return 1 if fails else 0


def main(argv=None, now=None, yahoo_route=yf_closes, nasdaq_route=nasdaq_closes):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv == ["--selftest"]:
        return selftest()
    try:
        days = 10
        if "--days" in argv:
            i = argv.index("--days")
            days = int(argv[i + 1])
            del argv[i:i + 2]
        if days < 1 or len(argv) != 1 or argv[0].startswith("-"):
            raise ValueError
    except (ValueError, IndexError):
        print("SETTLED 2 ARGUMENTS: give one ticker and, if used, --days of 1 or more. Nothing was checked.")
        print(__doc__)
        return 2
    ticker = argv[0].upper()
    now = now or datetime.now(ET)
    today = now.date()
    span_days = days * 2 + 14  # calendar days, enough for `days` sessions across holidays
    start = (today - timedelta(days=span_days)).isoformat()
    try:
        s, excl = settled_closes(yahoo_route(ticker, start), now)
    except Exception as e:  # noqa: BLE001
        print(f"SETTLED 2 {ticker}: yfinance route failed ({type(e).__name__}: {e}) — grade nothing")
        return 2
    try:
        nq = nasdaq_route(ticker, start, today.isoformat(), max(60, span_days))
    except Exception as e:  # noqa: BLE001
        nq, nq_err = {}, f"{type(e).__name__}: {e}"
    else:
        nq_err = None if nq else "no rows returned"
    yahoo = {ts.date(): float(v) for ts, v in s.items()}
    rows, bad = compare(yahoo, [d for d, _ in excl if d < today], nq, days, today)
    fmt = lambda v: "      --" if v is None else f"{v:8.2f}"  # noqa: E731
    print(f"{ticker} settled closes, last {days} sessions on either route: Yahoo daily bar vs Nasdaq historical:")
    for d, y, n, note in rows:
        tail = "" if note == "agree" or nq_err else " — name the single route, or grade nothing"
        print(f"  {d} {fmt(y)}   nasdaq {fmt(n)}   {note}{tail}")
    if len(rows) < days:
        print(f"  ⚠️  only {len(rows)} of the {days} sessions asked for came back")
    if s.empty:
        print("  ⚠️  no settled bar on the first route — grade nothing")
    if today in nq or any(d >= today for d, _ in excl):
        why = "; ".join(w for d, w in excl if d >= today) or "on Nasdaq only, no Yahoo bar"
        print(f"  {today}  NOT GRADED — {why}; today is never settled here")
    if nq_err:
        print(f"  ⚠️  second route unavailable ({nq_err}) — single-route closes; label them so in any grade")
    return 2 if bad or nq_err or s.empty else 0


if __name__ == "__main__":
    sys.exit(main())
