#!/usr/bin/env python3
"""stamp_ahead.py: count typed clock stamps that are AHEAD of the commit that added them.

Read-only. Reads `git log -p` for the paths given and, in every ADDED line, finds a full
stamp `2026-MM-DD HH:MM ET|EST|EDT` whose date is the commit's own date. A stamp taken
from the clock can never be later than its commit; one that is was typed from feel, or is
a planned time (a wake set for later that day). Stamps more than 60 minutes ahead are
reported separately as probable planned times.

Blind side: a stamp typed ahead of the clock but committed later than the stamp is not
seen, so the count is a floor.

Usage (repo root):
  python3 PROME/reports/2026-12-25_lessons-sort/stamp_ahead.py --cut 2026-11-20T12:00 \
      PROME/DOCKET.tsv PROME/WILL_QUEUE.md PROME/SCRATCH.md PROME/state/ORCH_LOG.tsv
"""
import argparse
import collections
import datetime as dt
import re
import subprocess

ap = argparse.ArgumentParser()
ap.add_argument("--since", default="2026-09-24")
ap.add_argument("--cut", default="2026-11-20T12:00", help="before/after boundary (commit time)")
ap.add_argument("--min", type=int, default=3, help="minutes ahead that count as a slip")
ap.add_argument("paths", nargs="+")
a = ap.parse_args()
cut = dt.datetime.strptime(a.cut, "%Y-%m-%dT%H:%M")
pat = re.compile(r"(2026-\d\d-\d\d) (\d\d):(\d\d) E[SD]?T")
p = subprocess.Popen(
    ["git", "log", "-p", "--no-color", "--since=" + a.since, "--format=@@C %H %cd",
     "--date=format:%Y-%m-%d %H:%M", "-U0", "--"] + a.paths,
    stdout=subprocess.PIPE, text=True, errors="replace")
commits = collections.Counter()
stamps = collections.Counter()
slip = collections.defaultdict(dict)      # window -> sha -> max minutes ahead (min..60)
planned = collections.defaultdict(set)    # window -> shas with a stamp more than 60 min ahead
ct = sha = w = None
for line in p.stdout:
    if line.startswith("@@C "):
        f = line.split()
        ct = dt.datetime.strptime(f[2] + " " + f[3], "%Y-%m-%d %H:%M")
        sha = f[1][:9]
        w = "after" if ct >= cut else "before"
        commits[w] += 1
        continue
    if not line.startswith("+") or line.startswith("+++"):
        continue
    for m in pat.finditer(line):
        if m.group(1) != ct.strftime("%Y-%m-%d"):
            continue
        st = dt.datetime.strptime(f"{m.group(1)} {m.group(2)}:{m.group(3)}", "%Y-%m-%d %H:%M")
        d = (st - ct).total_seconds() / 60
        stamps[w] += 1
        if d > 60:
            planned[w].add(sha)
        elif d >= a.min:
            slip[w][sha] = max(slip[w].get(sha, 0), d)
for w in ("before", "after"):
    mins = sorted((int(v) for v in slip[w].values()), reverse=True)
    print(f"{w} {a.cut}: commits {commits[w]} · same-day stamps {stamps[w]} · "
          f"slip commits ({a.min} to 60 min ahead) {len(slip[w])} {mins} · "
          f"commits with a stamp over 60 min ahead (probable planned times) {len(planned[w])}")
