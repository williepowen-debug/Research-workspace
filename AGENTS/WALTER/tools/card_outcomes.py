#!/usr/bin/env python3
"""card_outcomes.py YYYY-MM: did WALTER's cards matter? (Will, 2026-12-24; run once a month)

Prints how many cards any desk recorded, then a fixed random sample of 40 "acted" notes for
WALTER to read and sort by hand into: SETTLED (a forecast, score or trade), POSSIBLE, CORRECTED
(a record), NEW WORK, FILED. "acted" is not used as the measure: in December 2026 most such
notes only said the card was filed. The same month always gives the same sample while the logs
are unchanged. It reads desks' notes, not their forecast ledgers, so it can miss an effect.
"""
import csv, glob, random, re, sys
csv.field_size_limit(10**9)


def records(month, files):
    out, unread = [], []
    for f in sorted(files):
        rows = [r for r in csv.reader(open(f, encoding="utf-8", errors="replace"), delimiter="\t", quoting=csv.QUOTE_NONE)
                if r and not r[0].startswith("#")]
        head = [h.strip().lower() for h in rows[0]] if rows else []
        if "signal_id" not in head or "disposition" not in head:
            unread.append(f); continue
        i, d = head.index("signal_id"), head.index("disposition")
        for r in rows[1:]:
            if len(r) > max(i, d):
                for s in sorted(set(re.findall(rf"SIG-W-{month}\d\d-\d{{3}}", r[i]))):
                    out.append((f.split("/")[1], s, r[d].strip().lower(), r[-1]))
    return out, unread


def main():
    if len(sys.argv) != 2 or not re.fullmatch(r"\d{4}-\d\d", sys.argv[1]):
        print(__doc__); return 1
    month = sys.argv[1].replace("-", "")
    rec, unread = records(month, glob.glob("AGENTS/*/board_log.tsv") + glob.glob("AGENTS/*/workbook/board_log.tsv"))
    cards = {m[0] for m in (re.search(r"SIG-W-\d{8}-\d{3}", f) for f in glob.glob(f"BOARD/SIG-W-{month}*.md")) if m}
    acted = [r for r in rec if r[2] in ("acted", "actioned", "graded")]
    print(f"{sys.argv[1]}: {len(cards)} cards, {len(cards & {r[1] for r in rec})} with a desk record; "
          f"{len(rec)} records, {len(acted)} marked acted. Logs not readable: {unread or 'none'}")
    for n, r in enumerate(random.Random(int(month)).sample(acted, min(40, len(acted))), 1):
        print(f"{n}. {r[0]} {r[1]}: {r[3][:600]}")
    return 2 if unread else 0


if __name__ == "__main__":
    sys.exit(main())
