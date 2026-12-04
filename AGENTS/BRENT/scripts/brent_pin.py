#!/usr/bin/env python3
"""Pinned ICE Brent contract resolver: ONE schedule for thresholds.py and instrument_check.py.

Implements workbook/REGISTRY.tsv header "BRENT GRADED-CONTRACT RULE" ①–②: Brent level lines grade
on the nearest unexpired named month; the expiring month governs through the session before its last
trading day, and the next month governs FROM its last trading day. Last trading day is re-derived
from the vendor expireDate every run (never a carried date): for BZ the vendor stamps 00:00Z after
the last trade, so last trade = the weekday before the expireDate's UTC date.

Fails closed: resolve() returns (None, reason) when no contract can be named. Callers must then
leave Brent rows UNGRADED; there is no fallback to the continuous BZ=F ticker (L23).
D:L1359, 2026-12-04; acceptance conditions research/2026-12-04_bz-pin-rekey/ACCEPTANCE.md.
supersedes: none (new helper; the advisory BZ=F reading it replaces is retired in REGISTRY header ③).
"""
import datetime as dt

PIN_TOKEN = "BZ.PIN"          # REGISTRY symbol; probe form "yf:BZ.PIN"
MONTH_CODES = "FGHJKMNQUVXZ"
ROLL_WINDOW_WEEKDAYS = 2       # header ④: 2 sessions either side of a switch


def symbol_for(year, month):
    return f"BZ{MONTH_CODES[month - 1]}{year % 100:02d}.NYM"


def candidates(today, n=6):
    # Start TWO months ahead: an ICE Brent month M last trades on the last business day of month
    # M-2, so months M <= current+1 have always expired (the vendor often answers 404 for them).
    # Month current+2 is the earliest that can still be live (it expires at the end of this month).
    y, m = today.year, today.month + 2
    if m > 12:
        y, m = y + 1, m - 12
    out = []
    for _ in range(n):
        out.append((y, m, symbol_for(y, m)))
        m += 1
        if m == 13:
            y, m = y + 1, 1
    return out


def prev_weekday(d):
    d -= dt.timedelta(days=1)
    while d.weekday() >= 5:
        d -= dt.timedelta(days=1)
    return d


def weekdays_between(a, b):
    """Signed count of weekdays from a to b (0 when equal)."""
    if a == b:
        return 0
    step = 1 if b > a else -1
    n, d = 0, a
    while d != b:
        d += dt.timedelta(days=step)
        if d.weekday() < 5:
            n += step
    return n


def vendor_expiry(symbol):
    """UTC date of the vendor expireDate, or None. Network: yfinance .info."""
    try:
        import logging
        import yfinance as yf
        logging.getLogger("yfinance").setLevel(logging.CRITICAL)   # expected 404s on expired months
        e = yf.Ticker(symbol).info.get("expireDate")
        return dt.datetime.fromtimestamp(float(e), dt.timezone.utc).date() if e else None
    except Exception:
        return None


def today_et():
    try:
        from zoneinfo import ZoneInfo
        return dt.datetime.now(ZoneInfo("America/New_York")).date()
    except Exception:
        return (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=5)).date()


def resolve(today=None, expiry_fn=vendor_expiry):
    """Return (info, None) or (None, reason).

    info = {"symbol", "last_trade", "next_symbol", "next_last_trade", "roll_window", "basis"}.
    roll_window is a text line when today is within ROLL_WINDOW_WEEKDAYS weekdays of the pinned
    contract's last trading day (switch ahead) or of the previous contract's (switch just passed).
    """
    today = today or today_et()
    cands = candidates(today, n=4)
    pin_i = None
    for k, (y, m, sym) in enumerate(cands):
        exp = expiry_fn(sym)
        if exp is None:
            # FAIL CLOSED: an unknown month before the pin would let a vendor glitch silently
            # promote the NEXT month (the wrong contract). Never skip an unknown.
            return None, f"{sym} has no vendor expireDate: pin UNRESOLVED (no skip, no BZ=F fallback)"
        lt = prev_weekday(exp)
        cands[k] = (y, m, sym, lt)
        if lt > today:
            pin_i = k
            break
    if pin_i is None:
        return None, "no Brent contract with a vendor expireDate after today: pin UNRESOLVED (no BZ=F fallback)"
    y, m, sym, lt = cands[pin_i]
    ny, nm = (y + 1, 1) if m == 12 else (y, m + 1)
    nsym = symbol_for(ny, nm)
    nexp = expiry_fn(nsym)
    nxt = (nsym, prev_weekday(nexp) if nexp else None)
    # Previous contract's last trade, for the post-switch window: vendor first, else the exchange's
    # structural date (last weekday of month m-3), labelled approximate.
    py_, pm = (y - 1, 12) if m == 1 else (y, m - 1)
    psym = symbol_for(py_, pm)
    pexp = expiry_fn(psym)
    if pexp:
        plt, approx = prev_weekday(pexp), ""
    else:
        ey, em = (py_ + (pm - 2 - 1) // 12, (pm - 2 - 1) % 12 + 1)   # month pm-2
        first_next = dt.date(ey + (em // 12), em % 12 + 1, 1)
        plt, approx = prev_weekday(first_next), " (approximate: exchange rule, vendor gave no date)"
    roll = None
    ahead = weekdays_between(today, lt)
    since = weekdays_between(plt, today)
    if ahead <= ROLL_WINDOW_WEEKDAYS:
        roll = (f"ROLL WINDOW: {sym} last trades {lt} ({ahead} weekday(s) ahead); {nsym} governs from {lt}. "
                "A crossing on only one of the two months is ROLL-INDUCED (REGISTRY header ④).")
    elif 0 <= since <= ROLL_WINDOW_WEEKDAYS:
        roll = (f"ROLL WINDOW: pin switched {psym} -> {sym} on {plt}{approx} ({since} weekday(s) ago). "
                "A crossing on only one of the two months is ROLL-INDUCED (REGISTRY header ④).")
    return {"symbol": sym, "last_trade": lt, "next_symbol": nxt[0], "next_last_trade": nxt[1],
            "roll_window": roll,
            "basis": "pin = earliest month whose last trade (weekday before vendor expireDate) is after today ET"}, None


if __name__ == "__main__":
    info, why = resolve()
    print(info if info else f"UNRESOLVED: {why}")
