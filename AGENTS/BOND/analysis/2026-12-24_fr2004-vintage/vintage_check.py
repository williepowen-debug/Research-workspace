#!/usr/bin/env python3
"""FR2004 long end (three buckets) at 3dp: first-published values against the live file.

Run from AGENTS/BOND/: python3 analysis/2026-12-24_fr2004-vintage/vintage_check.py
Prints any as-of week whose live value differs from BOND's first-published record, then the
latest weeks. It grades nothing. VX-BND-04 reads FIRST-PUBLISHED values (BQ-0002, 2026-12-24).
"""
import datetime, sys
sys.path.insert(0, "monitors")
import fr2004_fetch as f

# First-published three-bucket sums, $B: KB-BND-326, 383 (1dp), 427, 476, 509, 523, 545, 574;
# 11/11 to 12/09 from KB-BND-598, 604, 642, 675 (1dp) at the 3dp of the 12/17 saved file.
FIRST = {"2026-09-16": 144.373, "2026-09-23": 140.545, "2026-09-30": 133.062,
         "2026-10-07": 135.084, "2026-10-14": 151.396, "2026-10-21": 150.816,
         "2026-10-28": 146.946, "2026-11-04": 150.760, "2026-11-11": 150.433,
         "2026-11-18": 139.936, "2026-11-25": 153.785, "2026-12-02": 148.910,
         "2026-12-09": 155.158, "2026-12-16": 160.531}  # 12-16 read 12-24 16:19 ET, release day
sb = f.current_seriesbreak(datetime.date.today())
s = [f.fetch(k, sb) for k, _ in f.BUCKETS]
live = {d: round(sum(x[d] for x in s), 3) for d in set.intersection(*(set(x) for x in s))}
print("read", datetime.datetime.now().astimezone().isoformat(timespec="seconds"), "break", sb)
prev = pl = None
for d in sorted(set(FIRST) | {x for x in live if x > max(FIRST)}):
    a, b = FIRST.get(d, live.get(d)), live.get(d)
    da = f"{a - prev:+.3f}" if prev is not None else "--"
    db = f"{b - pl:+.3f}" if pl is not None and b is not None else "--"
    tag = "NEW (first published = live, if read on release day)" if d not in FIRST else ("REVISED" if a != b else "")
    print(f"{d}  first {a:8.3f} {da:>8}   live {b if b is not None else 'MISSING':>8} {db:>8}  {tag}")
    prev, pl = a, b
