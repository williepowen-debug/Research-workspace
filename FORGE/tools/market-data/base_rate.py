#!/usr/bin/env python3
"""Shared base-rate script (WQ-904 A as amended, Will 2026-12-12 19:53 ET).

Built by DAEDALUS 2026-12-12 from KREW's `AGENTS/KREW/collection/odds/base_odds.py` (same method,
any ticker; it does not import KREW's file). Acceptance and tests:
`AGENTS/DAEDALUS/builds/base_rate_2026-12-12/`. Record of the ruling:
`PROME/proposals/2026-12-12_wq894-895-899-901-902-903-904-RULED.md` row 904.

WHAT IT MEASURES: over every historical starting day, how often a later DAILY CLOSE inside the
next H sessions was at or beyond the same percentage distance as the card's level is from the
latest close. It is NOT finishing beyond the level on a named date (printed separately as the
"finished" line), NOT an intraday touch, NOT an option making money, NOT a forecast, and it
carries no desk lean. The owning desk's line is TERRY's ask of that desk, never this script's.

Usage (any cwd; re-execs under the repository .venv through fetch.py):
  python3 FORGE/tools/market-data/base_rate.py KRE --below 60 --above 68.32 --date 2026-12-31
  python3 FORGE/tools/market-data/base_rate.py WAL --below 70 --sessions 20 --since 2012-01-01
Exit codes: 0 computed (a figure may still print INSUFFICIENT HISTORY) · 1 every figure
INSUFFICIENT HISTORY · 2 input refused or NO DATA · 3 SOURCE REFUSED (one request, no retry).
A --date with no NYSE session after the latest close is refused (rc 2), never a crash.

Amended 2026-12-12 on the independent reader's six cautions
(`PROME/reports/2026-12-12_reader-ledger_base-rate-script.md`): zero-session and over-long --date
refused; a --date that is not a session is named with the session the window really ends on; a
feed behind the last completed session is flagged; every figure line carries its own date range
and basis; one-day moves of 30% or more are listed for a second-source check. Second read, same
night (`PROME/reports/2026-12-12_reader-ledger_base-rate-amendment.md`, W1 to W7): every figure
line also carries its level, side and distance; weekend-dated series and non-positive closes are
refused (rc 2).
Amended 2026-12-16 on CATO's RC14-6 (`AGENTS/DAEDALUS/builds/base_rate_2026-12-16/`): a level that is
not a finite number is refused; a bar dated on a known closed day is dropped and named; a starting
day whose window or 21-session volatility crosses a known missing session is not counted; the years
the calendar check does not cover are stated.
"""
import argparse, math, sys, pathlib
from bisect import bisect
from datetime import date, datetime, timedelta

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import fetch  # noqa: E402  (venv self-heal; US_MARKET_HOLIDAYS; FUTURES_ROOTS)

MIN_STARTS = 500        # about two trading years of starting days
MIN_INDEPENDENT = 30    # non-overlapping windows
MAX_SESSIONS = 504      # two trading years; binds --sessions and --date alike
BIG_MOVE = 0.30         # a one-day close-to-close move this large is listed for a second-source check
CLOSE_CUTOFF_ET = (16, 30)  # a bar dated today before 16:30 ET is not a close
VM_UNIT = "window-lengths, not independent episodes"
MINIMUM_REASON = (f"Minimum for any figure: {MIN_STARTS} starting days AND {MIN_INDEPENDENT} "
                  f"non-overlapping windows. Reason: windows that overlap share most of their closes, "
                  f"so the non-overlapping count is the real sample; under {MIN_INDEPENDENT} of them a "
                  f"frequency moves by tens of points on a few episodes, and under {MIN_STARTS} starting "
                  f"days (about two trading years) the sample covers too few market conditions. "
                  f"Passing the minimum makes a figure printable, not accurate.")
LABEL = ("WHAT THESE FIGURES ARE: historical frequencies from this one price series, not a forecast "
         "and not a probability for any desk; they carry no desk lean.\n"
         "  'Reached' = some DAILY CLOSE inside the window was at or beyond the level's percentage "
         "distance. It is NOT finishing beyond the level on the named date (that is the separate "
         "'Finished' line; the two are never combined), NOT an intraday touch (intraday highs and "
         "lows are not read; touches are at least as frequent), and NOT an option making money "
         "(premium, strike, cost and implied volatility are not in it).")


class Refused(Exception):
    """Input the script does not support; rc 2."""


class SourceRefused(Exception):
    """The price source raised; rc 3; never retried."""


def check_symbol(t):
    u = t.upper()
    if u.startswith("^"):
        raise Refused(f"REFUSED '{t}': an index is not a traded price series; pass the fund or stock.")
    if "=" in u:
        raise Refused(f"REFUSED '{t}': '=' marks a continuous futures or FX series; it splices contract "
                      f"months or trades outside NYSE sessions, so a base rate on it measures roll jumps "
                      f"or the wrong calendar. Not supported.")
    if u in fetch.FUTURES_ROOTS:
        raise Refused(f"REFUSED '{t}': a bare futures root resolves to an unrelated listed name "
                      f"(fetch.py FUTURES_ROOTS). Not supported.")
    if "." in u:
        raise Refused(f"REFUSED '{t}': a '.' suffix marks a non-US listing; this script counts NYSE "
                      f"sessions and the US close only. Not supported.")


def sessions_to(last_close, target):
    """NYSE sessions after last_close through target, inclusive; holidays from fetch.py."""
    years = sorted({int(h[:4]) for h in fetch.US_MARKET_HOLIDAYS})
    if target <= last_close:
        raise Refused(f"REFUSED --date {target}: on or before the latest close {last_close}.")
    if target.year > years[-1] or last_close.year < years[0]:
        raise Refused(f"REFUSED --date {target}: fetch.py's holiday table covers {years[0]} to "
                      f"{years[-1]} only; a session count outside it would be a guess.")
    n, skipped, end, d = 0, [], None, last_close + timedelta(days=1)
    while d <= target:
        if d.weekday() < 5:
            if d.isoformat() in fetch.US_MARKET_HOLIDAYS:
                skipped.append(d.isoformat())
            else:
                n += 1
                end = d
        d += timedelta(days=1)
    if n == 0:
        raise Refused(f"REFUSED --date {target}: no NYSE session falls after the latest close "
                      f"{last_close} through {target} (weekend or holiday). Give the next session's "
                      f"date or later. No rate computed.")
    if n > MAX_SESSIONS:
        raise Refused(f"REFUSED --date {target}: {n} sessions after the latest close {last_close}; "
                      f"allowed 1 to {MAX_SESSIONS}.")
    return n, [h for h in skipped if h < end.isoformat()], end


def is_session(d):
    return d.weekday() < 5 and d.isoformat() not in fetch.US_MARKET_HOLIDAYS


def table_years():
    years = [int(h[:4]) for h in fetch.US_MARKET_HOLIDAYS]
    return min(years), max(years)


def known_missing(dates, nulls=()):
    """Sessions known to be absent between the first and last close: a session of a holiday-table year
    with no bar, or a date the source returned with a null close (closed days excepted)."""
    if not dates:
        return []
    y0, y1 = table_years()
    have = set(dates)
    miss = {d for d in nulls if dates[0] < d < dates[-1] and d not in have
            and (is_session(d) or not y0 <= d.year <= y1)}
    d, stop = max(dates[0], date(y0, 1, 1)), min(dates[-1], date(y1, 12, 31))
    while d <= stop:
        if is_session(d) and d not in have:
            miss.add(d)
        d += timedelta(days=1)
    return sorted(miss)


def crossing(dates, missing, back, ahead):
    """Indices i with a missing session between the closes at i - back and i + ahead."""
    out = set()
    for m in missing:
        p = bisect(dates, m)   # m falls between the closes at p - 1 and p
        out.update(range(max(p - ahead, 0), min(p + back, len(dates))))
    return out


def expected_latest_session(now_et):
    """The last NYSE session whose close is finished at now_et; None outside the holiday table."""
    years = {int(h[:4]) for h in fetch.US_MARKET_HOLIDAYS}
    d = now_et.date()
    if (now_et.hour, now_et.minute) < CLOSE_CUTOFF_ET:
        d -= timedelta(days=1)
    for _ in range(15):
        if d.year not in years:
            return None
        if is_session(d):
            return d
        d -= timedelta(days=1)
    return None


def pull(ticker):
    """One request for the whole daily history: closes split-adjusted, NOT dividend-adjusted."""
    import yfinance as yf
    try:
        h = yf.Ticker(ticker).history(period="max", auto_adjust=False, actions=False)
    except Exception as e:  # noqa: BLE001 — any raise is a refusal for this run
        raise SourceRefused(f"SOURCE REFUSED: Yahoo via yfinance raised {type(e).__name__} for '{ticker}' "
                            f"({str(e)[:160]}). One request was made; no retry. Use another source.")
    if h is None or h.empty or "Close" not in h:
        return [], []
    dates = [ix.date() for ix in h.index]
    return dates, [float(x) for x in h["Close"].tolist()]


def clean(dates, closes, now_et, since=None):
    """Drop null closes and an unfinished bar dated today; return series plus notes."""
    wk = [d for d in dates if d.weekday() >= 5]
    if wk:
        raise Refused(f"REFUSED: the series has {len(wk)} bar(s) dated on a weekend (first {wk[0]}); it trades "
                      f"outside NYSE sessions, so session counts and closes here would be wrong. Not supported.")
    bad = [d for d, c in zip(dates, closes) if c is not None and not math.isnan(c) and (c <= 0 or math.isinf(c))]
    if bad:
        raise Refused(f"REFUSED: {len(bad)} close(s) at or below zero or infinite (first {bad[0]}); a percentage "
                      f"move from such a close is undefined. No rate computed; use another source.")
    order = [b for a, b in zip(dates, dates[1:]) if b <= a]
    if order:
        raise Refused(f"REFUSED: {len(order)} bar(s) repeat or precede the date before them (first {order[0]}); one "
                      f"session would be counted twice or out of order. No rate computed; use another source.")
    notes, d2, c2 = [], [], []
    y0, y1 = table_years()
    closed = [d for d in dates if y0 <= d.year <= y1 and not is_session(d)]
    if closed:
        notes.append(f"CLOSED-DAY BARS dropped: {len(closed)} bar(s) dated on a day the NYSE was closed "
                     f"({', '.join(map(str, closed[:5]))}{' ...' if len(closed) > 5 else ''}); none is in any figure.")
        closes = [c for d, c in zip(dates, closes) if d not in closed]
        dates = [d for d in dates if d not in closed]
    nulls = [d for d, c in zip(dates, closes) if c is None or math.isnan(c)]
    for d, c in zip(dates, closes):
        if not (c is None or math.isnan(c)):
            d2.append(d); c2.append(c)
    if nulls:
        notes.append(f"{len(nulls)} null close(s) excluded (first {nulls[0]}).")
    if d2 and d2[-1] == now_et.date() and (now_et.hour, now_et.minute) < CLOSE_CUTOFF_ET:
        notes.append(f"Bar dated today {d2[-1]} dropped: before 16:30 ET it is not a close.")
        d2, c2 = d2[:-1], c2[:-1]
    gaps = [(a, b) for a, b in zip(d2, d2[1:]) if (b - a).days > 5]
    if gaps:
        shown = "; ".join(f"{a} to {b}" for a, b in gaps[:3])
        notes.append(f"GAPS over 5 calendar days (a source gap or a real market closure; not told "
                     f"apart here): {len(gaps)} ({shown}).")
    miss = known_missing(d2, nulls)
    if miss:
        notes.append(f"MISSING SESSIONS ({len(miss)}; no bar or a null close): "
                     f"{', '.join(map(str, miss[:5]))}{' ...' if len(miss) > 5 else ''}. A starting day whose "
                     f"window crosses one is not counted.")
    first = max(d2[0], since) if d2 and since else (d2[0] if d2 else None)
    if first and (first.year < y0 or d2[-1].year > y1):
        notes.append(f"CALENDAR LIMIT: closed days and missing sessions are checked for {y0} to {y1} only. Outside "
                     f"those years a bar on a closed day, or a session the source left out without a null row, is not "
                     f"detected and is in the counts.")
    big = [(d2[i], c2[i] / c2[i - 1] - 1) for i in range(1, len(c2))
           if abs(c2[i] / c2[i - 1] - 1) >= BIG_MOVE and (since is None or d2[i] >= since)]
    if big:
        shown = "; ".join(f"{d} {m:+.1%}" for d, m in big[-5:])
        where = f"since {since}" if since else "in the whole history"
        notes.append(f"ONE-DAY MOVES of {BIG_MOVE:.0%} or more {where}: {len(big)} (latest {min(len(big), 5)} "
                     f"shown: {shown}). Each is in the counts as a real move. A split the source failed to "
                     f"adjust looks the same: check these dates against a second source before a figure "
                     f"goes on a card. Not listed: a smaller unadjusted split (5-for-4 is -20%, 4-for-3 is -25%).")
    exp = expected_latest_session(now_et)
    if d2 and exp is None:
        notes.append(f"STALE-FEED CHECK NOT RUN: fetch.py's holiday table does not cover {now_et.year}; "
                     f"compare the latest close date below with the last trading session by hand.")
    if d2 and exp and d2[-1] < exp:
        notes.append(f"STALE FEED: the latest close is {d2[-1]} but the last completed NYSE session "
                     f"was {exp}. Every distance and window below is measured from the stale close. "
                     f"Do not put these figures on a card; re-run later or use another source. (An unscheduled "
                     f"market closure or a fund priced late would also print this.)")
    return d2, c2, notes


def realized_vol(closes, k=21):
    """Annualized k-session realized volatility in percent at each index; None until defined."""
    out = [None] * len(closes)
    r = [None] + [closes[i] / closes[i - 1] - 1 for i in range(1, len(closes))]
    for i in range(k, len(closes)):
        w = r[i - k + 1:i + 1]
        m = sum(w) / k
        out[i] = math.sqrt(sum((x - m) ** 2 for x in w) / (k - 1)) * math.sqrt(252) * 100
    return out


def rates(v, H, d, below, idx):
    """Counts over starting indices idx: (reached, finished, n). d = level/latest - 1."""
    reached = finished = 0
    for i in idx:
        w = v[i + 1:i + H + 1]
        if below:
            reached += (min(w) / v[i] - 1) <= d
            finished += (v[i + H] / v[i] - 1) <= d
        else:
            reached += (max(w) / v[i] - 1) >= d
            finished += (v[i + H] / v[i] - 1) >= d
    return reached, finished, len(idx)


def enough(n, H):
    return n >= MIN_STARTS and n // H >= MIN_INDEPENDENT


def fig(name, k, n, H, span, what, unit="non-overlapping windows", between="from"):
    """One figure line that can be copied alone: level, side, distance, count, range, basis.
    what = e.g. "$60.00 at or below, -4.06% from the latest close $62.54"."""
    return (f"{name} [{what}]: {k / n:.1%} ({k:,} of {n:,} starting days {between} {span[0]} to {span[1]}, "
            f"about {n // H:,} {unit}; counted as the same percentage move from each starting day's own "
            f"close, not as the dollar level)")


def report(ticker, dates, closes, H, levels, since, horizon_note, notes, now_et, nulls=()):
    out = [f"BASE RATE — {ticker} — historical frequency from daily closes; not a forecast; no desk lean",
           f"Source: Yahoo daily bars via yfinance (MIRROR), pulled {now_et:%Y-%m-%d %H:%M} ET; "
           f"closes split-adjusted, NOT dividend-adjusted (an ex-dividend drop counts as a fall, as it "
           f"does for a price level)."]
    out += [f"  note: {n}" for n in notes]
    last, ld = closes[-1], dates[-1]
    out.append(f"Latest close: ${last:,.2f} on {ld} (Yahoo regular-session close).")
    out.append(f"Window: {H} NYSE sessions after the latest close{horizon_note}.")
    s0 = next((i for i, d in enumerate(dates) if d >= since), len(dates)) if since else 0
    v = closes
    every = range(s0, len(v) - H)
    missing = known_missing(dates, nulls)
    cut = crossing(dates, missing, 0, H)
    idx = [i for i in every if i not in cut]
    if len(idx) < len(every):
        out.append(f"Excluded: {len(every) - len(idx):,} of {len(every):,} starting days, because their next {H} "
                   f"closes cross a known missing session, so the window is incomplete.")
    if idx:
        out.append(f"Sample: closes {dates[s0]} to {ld}; {len(idx):,} starting days (about {len(idx) // H:,} "
                   f"non-overlapping {H}-session windows). Each starting day's next {H} closes are "
                   f"compared with its own close.")
    elif every:
        out.append(f"Sample: 0 starting days: every window crosses a known missing session.")
    elif since and s0 >= len(v) - H and len(v) > H:
        out.append(f"Sample: 0 starting days: --since {since} leaves no starting day with {H} later "
                   f"closes (history {dates[0]} to {ld}, {len(v):,} closes).")
    else:
        out.append(f"Sample: 0 starting days (history {dates[0]} to {ld}, {len(v):,} closes, is not "
                   f"longer than the {H}-session window).")
    out.append(MINIMUM_REASON)
    rv = realized_vol(v)
    vol_cut = crossing(dates, missing, 21, 0)
    vol_now_cut = len(v) - 1 in vol_cut
    rv_now = None if vol_now_cut else rv[-1]
    vm = [i for i in idx if rv_now and rv[i] is not None and i not in vol_cut and abs(rv[i] - rv_now) <= 0.25 * rv_now]
    any_figure = False
    for L, below in levels:
        d = L / last - 1
        side = "AT OR BELOW" if below else "AT OR ABOVE"
        out.append("")
        out.append(f"LEVEL ${L:,.2f} {side} ({d:+.2%} from ${last:,.2f}; a level's percentage distance "
                   f"is applied to each historical starting close; ties count as reached)")
        beyond = (last <= L) if below else (last >= L)
        if not enough(len(idx), H):
            out.append(f"  INSUFFICIENT HISTORY: {len(idx):,} starting days, about {len(idx) // H:,} "
                       f"non-overlapping windows; below the minimum. No rate printed.")
            continue
        r, f, n = rates(v, H, d, below, idx)
        any_figure = True
        span = (dates[idx[0]], dates[idx[-1]])
        what = f"${L:,.2f} {side.lower()}, {d:+.2%} from the latest close ${last:,.2f}"
        reached = "Reached at some daily close inside the window"
        if beyond:
            reached = ("Reached (ALREADY BEYOND at the latest close: this counts staying beyond at "
                       "least once, not getting there) at some daily close inside the window")
        if beyond:
            out.append(f"  ALREADY BEYOND: the latest close ${last:,.2f} is already {side.lower()} ${L:,.2f}. "
                       f"The 'Reached' line below counts windows with at least one LATER close still "
                       f"{side.lower()} the level; it answers 'does it stay there at least once', not "
                       f"'does it get there'. The 'Finished' line is usually the card's question.")
        out.append("  " + fig(reached, r, n, H, span, what))
        out.append("  " + fig(f"Finished {side.lower()} the level at the window's last close "
                              f"(session {H}), a separate figure", f, n, H, span, what))
        if vol_now_cut:
            out.append("  Volatility-matched: WITHHELD. A known missing session falls inside the latest 21-session "
                       "volatility, so today's volatility cannot be matched.")
        elif rv_now is None:
            out.append("  Volatility-matched: not computed (fewer than 22 closes for a 21-session volatility).")
        elif not enough(len(vm), H):
            out.append(f"  Volatility-matched (21-session realized volatility {rv_now:.1f}, within ±25%): "
                       f"INSUFFICIENT HISTORY, {len(vm):,} starting days, about {len(vm) // H:,} "
                       f"window-lengths; no rate printed.")
        else:
            r2, f2, n2 = rates(v, H, d, below, vm)
            out.append(f"  Volatility-matched subset (starting days whose 21-session realized volatility "
                       f"was within ±25% of today's {rv_now:.1f}; scattered days, so its window count is a "
                       f"length ratio, not a count of independent episodes):")
            vspan = (dates[vm[0]], dates[vm[-1]])
            out.append("    " + fig("Volatility-matched: " + reached[0].lower() + reached[1:], r2, n2, H, vspan, what, VM_UNIT, "scattered between"))
            out.append("    " + fig(f"Volatility-matched: finished {side.lower()} the level at session {H}",
                                    f2, n2, H, vspan, what, VM_UNIT, "scattered between"))
    out.append("")
    out.append(LABEL)
    return "\n".join(out), any_figure


def now_eastern():
    from zoneinfo import ZoneInfo
    return datetime.now(ZoneInfo("America/New_York"))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("ticker")
    ap.add_argument("--above", type=float, action="append", default=[], help="level; question: a close at or above it")
    ap.add_argument("--below", type=float, action="append", default=[], help="level; question: a close at or below it")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--sessions", type=int, help="window length in NYSE sessions")
    g.add_argument("--date", help="window end YYYY-MM-DD (the card's date); sessions counted with holidays")
    ap.add_argument("--since", help="first starting day YYYY-MM-DD (default: all history the source returns)")
    a = ap.parse_args(argv)
    try:
        check_symbol(a.ticker)
        levels = [(x, False) for x in a.above] + [(x, True) for x in a.below]
        if not levels or any(not math.isfinite(x) or x <= 0 for x, _ in levels):
            raise Refused("REFUSED: give at least one finite positive level with --above or --below; the script "
                          "never infers the direction of a question from where the level sits.")
        if a.sessions is not None and not 1 <= a.sessions <= MAX_SESSIONS:
            raise Refused(f"REFUSED --sessions {a.sessions}: allowed 1 to {MAX_SESSIONS}.")
        since = date.fromisoformat(a.since) if a.since else None
        now = now_eastern()
        dates, closes = pull(a.ticker)
        if not closes:
            print(f"NO DATA: Yahoo via yfinance returned no daily history for '{a.ticker}' (one request, "
                  f"period max). The null means an unknown symbol or an empty answer; it is not a zero rate. "
                  f"No rate computed.")
            return 2
        nulls = [d for d, c in zip(dates, closes) if c is None or math.isnan(c)]
        dates, closes, notes = clean(dates, closes, now, since)
        if not closes:
            print(f"NO DATA: every bar for '{a.ticker}' was null or unfinished. No rate computed.")
            return 2
        if a.date:
            target = date.fromisoformat(a.date)
            H, skipped, end = sessions_to(dates[-1], target)
            note = (f", ending at the close of {end} (--date {a.date}; holidays skipped: "
                    f"{', '.join(skipped) if skipped else 'none'})")
            if end != target:
                note += (f". NOTE: --date {a.date} is not an NYSE session (weekend or holiday); the "
                         f"window's last close, 'session {H}', is {end}, not {a.date}")
        else:
            H, note = a.sessions, ""
        text, any_fig = report(a.ticker.upper(), dates, closes, H, levels, since, note, notes, now, nulls)
        print(text)
        return 0 if any_fig else 1
    except Refused as e:
        print(str(e)); return 2
    except SourceRefused as e:
        print(str(e)); return 3


if __name__ == "__main__":
    sys.exit(main())
