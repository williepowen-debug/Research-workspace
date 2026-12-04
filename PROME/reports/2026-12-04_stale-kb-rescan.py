"""Re-scan for DOCKET line 1170 item 2 (Will 2026-11-16, "yes lets do this"). Run from the repo root:
  python3 PROME/reports/2026-12-04_stale-kb-rescan.py
Definition, as in the 11/16 packets: files AGENTS/<DESK>/**/KB*.tsv outside archive directories; a row counts when its
Stale_By cell holds a date before the cutoff and its status cell starts ACTIVE or LIVE or is blank. Comment lines (#) are
skipped before the header is read (the 11/16 scan did not skip them). One author, not independently read.
CORRECTED 2026-12-04 (BRENT's catch): a file whose first line carries a FROZEN banner, or whose name says ARCHIVE, is a
ledger its owner has stopped maintaining on purpose (root CLAUDE.md, Data Hygiene, ledger staleness state (a)); its rows
are not stale work owed. The first version dropped '#' lines before reading and so never saw the banner."""
import glob, os, re, sys, collections, datetime
CUT_OLD = datetime.date(2026, 11, 16); CUT_NOW = datetime.date(2026, 12, 4)
def col(hdr, *names):
    low = [h.strip().lower() for h in hdr]
    for n in names:
        if n in low: return low.index(n)
    return None
tot = collections.Counter(); per = {}; skipped = []
for path in sorted(glob.glob('AGENTS/*/**/KB*.tsv', recursive=True)):
    parts = path.split('/')
    if any(p.lower() in ('archive', '_archive', 'archives', 'sources', 'before', 'sub_agents', 'sub-agents') for p in parts) or parts[1].startswith('_'):
        continue
    raw = open(path, encoding='utf-8', errors='replace').read().split('\n')
    if re.match(r'\s*#?\s*FROZEN\b', raw[0] if raw else '') or 'ARCHIVE' in parts[-1].upper():
        skipped.append((path, 'FROZEN banner or ARCHIVE name: not maintained by its owner on purpose')); continue
    lines = [l for l in raw if l.strip() and not l.lstrip().startswith('#')]
    if not lines: continue
    hdr = lines[0].split('\t')
    isb = col(hdr, 'stale_by', 'stale by', 'staleby'); ist = col(hdr, 'status', 'state')
    if isb is None:
        skipped.append((path, 'no Stale_By column')); continue
    d = per.setdefault(parts[1], collections.Counter())
    for l in lines[1:]:
        c = l.split('\t')
        sb = c[isb].strip() if isb < len(c) else ''
        st = c[ist].strip().upper() if ist is not None and ist < len(c) else ''
        m = re.match(r'(\d{4})-(\d{2})-(\d{2})', sb)
        d['rows'] += 1
        if not m: continue
        try: dt = datetime.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        except ValueError: continue
        active = (st == '' or st.startswith('ACTIVE') or st.startswith('LIVE'))
        if active and dt < CUT_OLD: d['old'] += 1
        if active and dt < CUT_NOW: d['now'] += 1
print('desk\trows\tactive and stale before 2026-11-16\tactive and stale before 2026-12-04')
for k in sorted(per):
    v = per[k]; print(f"{k}\t{v['rows']}\t{v['old']}\t{v['now']}")
    for f in ('rows', 'old', 'now'): tot[f] += v[f]
print(f"FLEET\t{tot['rows']}\t{tot['old']}\t{tot['now']}\t({len(per)} desks with a Stale_By column)")
for p, why in skipped: print('skipped:', p, why)
