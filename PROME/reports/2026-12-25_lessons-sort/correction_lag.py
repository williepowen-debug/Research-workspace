#!/usr/bin/env python3
"""correction_lag.py: how soon a news-card correction follows the card it corrects.

Reads AGENTS/WALTER/registry/CORRECTIONS.tsv (read-only) and, for each row whose
correction_id falls in the month given, prints the number of days between the day
the correction was registered (column 2) and the day inside the corrected card's
number.

Where the corrected card's number comes from, in this order:
  1. the first card number in the first 60 characters of the row's text column
     (column 8), written either YYYYMMDD-NNN or -MMDD-NNN (the year is taken as
     2026 for the short form);
  2. failing that, the card path (column 5), CORRECTION-of-...-YYYYMMDD-NNN or
     CORRECTION-to-...-YYYYMMDD-NNN.

Limits, stated so the count is not read for more than it is:
  - column 2 is the day the correction was REGISTERED, which can be later than
    the day the error was noticed;
  - a card's number carries the day the card was issued;
  - a row that corrects two cards is counted once, on the first card it names;
  - the count says how soon a correction followed, not who made it or how.

Usage, from the repository root:
  python3 PROME/reports/2026-12-25_lessons-sort/correction_lag.py 202612
"""
import collections
import datetime
import re
import sys

REGISTER = "AGENTS/WALTER/registry/CORRECTIONS.tsv"


def corrected_card_day(path, text):
    head = text[:60]
    long_form = re.search(r"(?<!\d)(\d{8})-\d{3}(?!\d)", head)
    short_form = re.search(r"(?<!\d)-(\d{4})-\d{3}(?!\d)", head)
    if long_form and (not short_form or long_form.start() <= short_form.start()):
        return long_form.group(1), "text, long form"
    if short_form:
        return "2026" + short_form.group(1), "text, short form"
    in_path = re.search(r"CORRECTION-(?:of|to)[A-Za-z-]*?-(\d{8})-\d{3}", path)
    if in_path:
        return in_path.group(1), "card path"
    return None, "none"


def main():
    month = sys.argv[1] if len(sys.argv) > 1 else "202612"
    prefix = "COR-" + month
    rows = [
        line.rstrip("\n").split("\t")
        for line in open(REGISTER, encoding="utf-8")
        if line.startswith(prefix)
    ]
    lags = []
    sources = collections.Counter()
    undated = []
    for row in rows:
        path = row[4] if len(row) > 4 else ""
        text = row[7] if len(row) > 7 else ""
        day, source = corrected_card_day(path, text)
        sources[source] += 1
        if day is None:
            undated.append(row[0])
            continue
        registered = datetime.date.fromisoformat(row[1])
        issued = datetime.datetime.strptime(day, "%Y%m%d").date()
        lags.append(((registered - issued).days, row[0], day))
    by_lag = collections.Counter(lag for lag, _, _ in lags)
    print(f"month {month} · rows {len(rows)} · dated {len(lags)} · undated {len(undated)}")
    print("where the card day came from:", dict(sources))
    print("days -> rows:", sorted(by_lag.items()))
    same_or_next = sum(n for lag, n in by_lag.items() if 0 <= lag <= 1)
    two_to_six = sum(n for lag, n in by_lag.items() if 2 <= lag <= 6)
    longer = sum(n for lag, n in by_lag.items() if lag > 6)
    negative = sum(n for lag, n in by_lag.items() if lag < 0)
    print(f"same day or next: {same_or_next} · two to six days: {two_to_six} · longer: {longer} · negative: {negative}")
    for lag, cid, day in sorted(lags):
        if lag > 6:
            print(f"  long: {lag} days · {cid} · card dated {day}")
    for cid in undated:
        print(f"  undated: {cid}")


if __name__ == "__main__":
    main()
