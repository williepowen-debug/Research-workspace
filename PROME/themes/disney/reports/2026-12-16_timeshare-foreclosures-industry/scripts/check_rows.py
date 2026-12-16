"""Second way to count bundled-notice rows: count the per-row 'PER DIEM' (or 'TOTAL') label inside bundled notices, vs OBLIGOR rows.
usage: python3 -I check_rows.py <txtdir> <issue-substring>..."""
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from devs import developer
for sub in sys.argv[2:]:
    for fn in sorted(os.listdir(sys.argv[1])):
        if sub not in fn: continue
        t = re.sub(r'\s+', ' ', open(os.path.join(sys.argv[1], fn), errors='replace').read())
        ob = pd = tt = 0
        for s in re.split(r'—{6,}', t):
            st = s.strip()[:300]
            if 'NONJUDICIAL' in st: continue
            if re.search(r'^(?:\S+ ){0,6}?(TRUSTEE.?S NOTICE OF (?:FORECLOSURE PROCEEDING|SALE)|NOTICE OF DEFAULT AND INTENT TO FORECLOSE|NOTICE OF TRUSTEE.?S SALE)', st):
                ob += len(re.findall(r'OBLIGOR\(?S?\)?:', s)); pd += len(re.findall(r'PER DIEM: ?\$', s, re.I)); tt += len(re.findall(r'TOTAL: ?\$', s, re.I))
        print(fn, 'OBLIGOR rows', ob, 'PER DIEM cells', pd, 'TOTAL cells', tt)
