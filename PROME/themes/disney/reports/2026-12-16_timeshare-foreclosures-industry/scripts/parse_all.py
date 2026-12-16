"""N15 parser: every timeshare foreclosure notice in La Gaceta (Orange County legal ads), by developer, stage and kind.
usage: python3 -I parse_all.py <txtdir> <out_rows.json>
Writes one record per notice-unit found in each issue (NOT deduplicated; aggregate.py deduplicates).
Records hold no names: issue, part, developer, stage, kind, key (a hash of identifiers, never the identifiers themselves).
Part A = single-contract trustee notices split on 'NONJUDICIAL ... FORECLOSE' (the Disney report's split, unchanged).
Part B = bundled trustee notices (one header + an Exhibit A list of OBLIGOR rows); unit = one OBLIGOR row (one contract).
Part C = court (judicial) notices naming a timeshare plaintiff; unit = one notice (case number + counts + stage).
"""
import re, sys, os, json, hashlib, collections
def firm(x):
    return 'MANLEY_DEAS_KOCHALSKI' if re.search(r'Manley Deas|MANLEY DEAS', x) else ('MANLEY_LAW_FIRM' if re.search(r'Manley Law Firm|MANLEY LAW FIRM', x) else 'OTHER_OR_NOT_FOUND')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from devs import developer
FURN = re.compile(r'\(Continued on next page\)|(?:LEGAL ADVERTISEMENT ?){2,}|(?:ORANGE COUNTY ?){2,}|LA GACETA/Friday, \w+ \d{1,2}, \d{4}/Page \d+|Page \d+/LA GACETA/Friday, \w+ \d{1,2}, \d{4}|(?:legal advertisement ?){2,}', re.I)
def h(s): return hashlib.sha1(s.encode()).hexdigest()[:16]
def digits_key(s): return h(''.join(re.findall(r'\d', s)))
res = []
for fn in sorted(os.listdir(sys.argv[1])):
    if not (fn.startswith('l') and fn.endswith('.txt')): continue
    issue = fn[1:7]
    t = re.sub(r'\s+', ' ', open(os.path.join(sys.argv[1], fn), errors='replace').read())
    # ---- Part A: the Disney report's split, generalised to every lienholder
    parts = re.split(r'NONJUDICIAL (?:PROCEEDING )?(?:TO )?FORE-? ?CLOSE ', t)
    for p in parts[1:]:
        p = p[:5000]
        fno = re.search(r'FILE NO\.?:? ?([\d]{2}-[\d]{5,6})', p)
        head = p[:400]
        disney = ('PALM FINANCIAL' in head.upper()) or bool(re.search(r"Interest at (?:The )?(?:Villas at )?Disney|Interest at Copper Creek|Interest at Bay Lake Tower|Interest at Boulder Ridge|Interest at The Villas", p[:3000]))
        kind = 'MORTGAGE' if p.startswith('MORT') else ('DUES_LIEN' if p.startswith('CLAIM') else 'OTHER')
        stage = 'DEFAULT_NOTICE' if re.search(r'NOTICE OF DEFAULT AND INTENT|NOTICE OF FORECLOSURE PROCEEDING', p[:900], re.I) else ('SALE_NOTICE' if re.search(r"NOTICE OF SALE", p[:900], re.I) else 'UNKNOWN')
        r = re.search(r"Timeshare Ownership Interest at (.{3,80}?) (?:described as|will be offered|as described)", p)
        resort = r.group(1).strip() if r else ''
        # Disney: exactly the report's filter (lagagg 'ok'); others: developer from lienholder zone, then resort
        if disney and (any(k in resort for k in ['Disney', 'Copper Creek', 'Bay Lake', 'Villas at']) or resort == ''):
            dev = 'DISNEY'
            if not fno:  # the Disney report dropped notices with no parsable file number; keep that rule, but log them
                res.append(dict(issue=issue, part='A', dev='DISNEY_NO_FILE_NO_DROPPED', stage=stage, kind=kind, key=h('A|' + digits_key(p[:1200])), has_file=False, obligor_rows=0))
                continue
        else:
            lz = re.search(r'FILE NO\.?:? ?[\d-]+ (.{0,150}?),? Lienholder', head)
            dev = developer((lz.group(1) if lz else '') + ' ' + resort + ' ' + p[:1500])
            if dev == 'DISNEY': dev = 'DISNEY_OUTSIDE_REPORT_FILTER'
        res.append(dict(issue=issue, part='A', dev=dev, stage=stage, kind=kind, firm=firm(p),
                        key=h('A|' + (fno.group(1) if fno else 'NOFILE' + digits_key(p[:1200]))), has_file=bool(fno),
                        obligor_rows=len(re.findall(r'OBLIGOR\(?S?\)?:', p))))
    # ---- Parts B and C work on the ad separators (em-dash rules)
    for s in re.split(r'—{6,}', t):
        s0 = FURN.sub(' ', s); s0 = re.sub(r'\s+', ' ', s0).strip()
        st = s0[:300]
        if 'NONJUDICIAL' in st: continue  # Part A
        mB = re.search(r'^(?:\S+ ){0,6}?(TRUSTEE.?S NOTICE OF (?:FORECLOSURE PROCEEDING|SALE)|NOTICE OF DEFAULT AND INTENT TO FORECLOSE|NOTICE OF TRUSTEE.?S SALE)', st)
        if mB:
            hd = mB.group(1)
            stage = 'SALE_NOTICE' if 'SALE' in hd else 'DEFAULT_NOTICE'
            body = s0[:4000]
            g = re.search(r'default giving rise to (?:these proceedings|the sale|this proceeding) is (.{0,260})', body)
            gz = g.group(1) if g else body[:1500]
            kind = 'DUES_LIEN' if re.search(r'assessments|Claim of Lien|claim of lien', gz) else ('MORTGAGE' if re.search(r'Mortgage|mortgage|payments', gz) else 'OTHER')
            dev = developer(body[:2500])
            if dev == 'DISNEY': dev = 'DISNEY_BUNDLED_NOT_IN_REPORT'
            rows = re.split(r'OBLIGOR\(?S?\)?:', s0)
            fm = firm(s0)
            if len(rows) > 1:
                for row in rows[1:]:
                    row = row[:600]
                    res.append(dict(issue=issue, part='B', dev=dev, stage=stage, kind=kind, firm=fm, key=h('B|' + dev + '|' + digits_key(row)), has_file=True, obligor_rows=1, ndollar=row.count('$'), rowlen=len(row), has_id=bool(re.search(r'VOI|WEEK|Week|CONTRACT|Contract|INTEREST|Interest|UNIT|Unit', row))))
            else:
                res.append(dict(issue=issue, part='B0', dev=dev, stage=stage, kind=kind, firm=fm, key=h('B0|' + dev + '|' + digits_key(s0[:3000])), has_file=False, obligor_rows=0))
            continue
        if re.match(r'^I?N THE (?:CIRCUIT|COUNTY) COURT', s0):
            pz = re.search(r'FLORIDA\.? (.{0,220}?)(?:Plaintiff|PLAINTIFF)', s0[:600])
            pzt = pz.group(1) if pz else s0[60:400]
            dev = developer(pzt)
            if dev == 'UNMATCHED':
                if re.search(r'[Tt]imeshare|Vacation Ownership|VOI', s0[:6000]): dev = 'UNMATCHED_TIMESHARE'
                else: continue
            stage = 'J_SALE' if re.search(r'NOTICE OF (?:FORECLOSURE )?SALE', s0[:4000], re.I) else ('J_ACTION' if re.search(r'NOTICE OF ACTION', s0[:4000], re.I) else 'J_OTHER')
            kind = 'DUES_LIEN' if re.search(r'Association|ASSOCIATION', pzt) else 'MORTGAGE'
            case = re.search(r'(?:Case|CASE) ?(?:No|NO|Number|NUMBER)\.?:? ?(\d{4}-?\s?C[AC]-?\s?\d{4,6})', s0[:1500])
            counts = re.search(r'AS TO COUNT\(?S?\)?\s*([IVXLC ,AND&]+)', s0[:3000])
            res.append(dict(issue=issue, part='C', dev=dev, stage=stage, kind=kind, firm=firm(s0[:8000]),
                            key=h('C|' + (re.sub(r'\D', '', case.group(1)) if case else digits_key(s0[:800])) + '|' + (counts.group(1).strip() if counts else '') + '|' + stage),
                            has_file=bool(case), obligor_rows=0))
json.dump(res, open(sys.argv[2], 'w'))
c = collections.Counter((r['part'], r['dev'], r['stage'], r['kind']) for r in res)
for k, v in sorted(c.items()): print(k, v)
print('records', len(res))
