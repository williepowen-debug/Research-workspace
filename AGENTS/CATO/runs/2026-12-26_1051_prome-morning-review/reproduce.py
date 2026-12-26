"""Reproduce CATO's Dec 26 comparison from the three saved price files. No network."""
import csv
import io
import math
import statistics
import subprocess
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
REV = "61b0073bb2cfcd72973c9cd637e19f6667210ffc"
BASE = date(2026, 12, 24)
# NYSE holiday calendar through September 17, 2027. Short days still have a close.
HOLIDAYS = set(map(date.fromisoformat, (
    "2026-12-25", "2027-01-01", "2027-01-18", "2027-02-15", "2027-03-26",
    "2027-05-31", "2027-06-18", "2027-07-05", "2027-09-06",
)))


def sessions(expiry):
    days = (BASE + timedelta(days=i) for i in range(1, (expiry - BASE).days + 1))
    return sum(day.weekday() < 5 and day not in HOLIDAYS for day in days)


def saved(path, field):
    raw = subprocess.check_output(["git", "show", f"{REV}:{path}"], cwd=ROOT, text=True)
    rows = {}
    for row in csv.DictReader(io.StringIO(raw)):
        day = date.fromisoformat(row["Date"])
        if day < date(2016, 1, 1) or day > BASE or not row[field]:
            continue
        price = float(row[field])
        if day in rows or not math.isfinite(price) or price <= 0:
            raise ValueError((path, day, price))
        rows[day] = price
    return rows


def replay(label, prices, strike, floor, cost, horizon, detail=False):
    days = sorted(prices)
    p = [prices[day] for day in days]
    returns = [math.log(b / a) for a, b in zip(p, p[1:])]
    reference = statistics.stdev(returns[-21:])
    # Each historical percentage move is applied to the same December 24 underlying.
    pay = [100 * min(strike - floor, max(0, strike - p[-1] * p[i + horizon] / p[i]))
           for i in range(len(p) - horizon)]
    matched = [i for i in range(21, len(pay))
               if 0.75 <= statistics.stdev(returns[i - 21:i]) / reference <= 1.25]
    separate = []
    for i in matched:
        if not separate or i - separate[-1] >= horizon:
            separate.append(i)

    def describe(name, indices):
        payouts = [pay[i] for i in indices]
        avg = statistics.mean(payouts)
        print(f"{name:24s} n={len(payouts):4} mean={avg:7.2f} gross/cost={avg/cost:.3f}"
              f" above cost={sum(v > cost for v in payouts):4} zero={payouts.count(0):4}")

    print(f"\n{label} {strike}/{floor}, {horizon} sessions, reference cost {cost}")
    describe("All", range(len(pay)))
    describe("Matched", matched)
    describe("First nonoverlapping", separate)
    if detail:
        for year in range(days[0].year, BASE.year + 1):
            describe(f"Excluding starts in {year}", [i for i in matched if days[i].year != year])
        annual = [i for i in matched if days[i].year == 2022]
        print(f"2022 shares of matched starts {len(annual)/len(matched):.2%} and gross payout "
              f"{sum(pay[i] for i in annual)/sum(pay[i] for i in matched):.2%}")
        describe("No exposure to 2022", [i for i in matched if days[i + horizon].year < 2022
                                          or days[i].year > 2022])


if __name__ == "__main__":
    qqq = saved("AGENTS/QUBE/collection/prices/QQQ.csv", "Close")
    crwv = saved("AGENTS/QUBE/collection/relationships/2026-12-02/sources/members_close.csv", "CRWV")
    recent = saved("AGENTS/TERRY/research/2026-12-24_old-card-review/closes.csv", "CRWV")
    overlap = crwv.keys() & recent.keys()
    gap = max(abs(crwv[d] - recent[d]) for d in overlap)
    print(f"CoreWeave overlap {len(overlap)} dates, maximum absolute difference {gap:.8f}")
    last = max(crwv)
    crwv.update({d: p for d, p in recent.items() if d > last})
    if gap > 0.00051 or max(qqq) != BASE or crwv.keys() != {d for d in qqq if d >= min(crwv)}:
        raise ValueError("Check the two CoreWeave series and the QQQ calendar")
    jan, feb, sep = [sessions(date(2027, m, d)) for m, d in [(1, 15), (2, 19), (9, 17)]]
    print("Remaining closes (Jan 15, Feb 19, Sep 17)", jan, feb, sep)
    replay("QQQ", qqq, 650, 630, 168, jan, detail=True)
    for n in (38, feb):
        replay("QQQ", qqq, 630, 610, 208, n)
        replay("CRWV", crwv, 50, 40, 279, n)
