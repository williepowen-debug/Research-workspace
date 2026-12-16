import re, sys, json, os, collections
# usage: lag2.py <txtdir> <out.json>
res = []
for fn in sorted(os.listdir(sys.argv[1])):
    if not fn.endswith('.txt'): continue
    issue = fn[1:7]
    t = re.sub(r'\s+', ' ', open(os.path.join(sys.argv[1], fn), errors='replace').read())
    parts = re.split(r'NONJUDICIAL (?:PROCEEDING )?(?:TO )?FORE-? ?CLOSE ', t)
    for p in parts[1:]:
        p = p[:5000]
        fno = re.search(r'FILE NO\.?:? ?([\d]{2}-[\d]{5,6})', p)
        head = p[:400]
        disney = ('PALM FINANCIAL' in head.upper()) or bool(re.search(r"Interest at (?:The )?(?:Villas at )?Disney|Interest at Copper Creek|Interest at Bay Lake Tower|Interest at Boulder Ridge|Interest at The Villas", p[:3000]))
        if not disney: continue
        kind = 'MORTGAGE' if p.startswith('MORT') else ('DUES_LIEN' if p.startswith('CLAIM') else 'OTHER')
        stage = 'DEFAULT_NOTICE' if re.search(r'NOTICE OF DEFAULT AND INTENT|NOTICE OF FORECLOSURE PROCEEDING', p[:900], re.I) else ('SALE_NOTICE' if re.search(r"NOTICE OF SALE", p[:900], re.I) else 'UNKNOWN')
        r = re.search(r"Timeshare Ownership Interest at (.{3,80}?) (?:described as|will be offered|as described)", p)
        resort = r.group(1).strip() if r else ''
        mrec = re.search(r"Mortgage encumbering the Timeshare Ownership Interest (?:as )?recorded (?:on )?(\w+ \d{1,2}, ?\d{4})", p)
        sale = re.search(r"on (\w+ \d{1,2}, \d{4}) at \d", p)
        amt = re.search(r"(?:principal due in the amount of|in the amount of) \$([\d,]+\.\d\d)", p)
        res.append(dict(issue=issue, file_no=fno.group(1) if fno else '', kind=kind, stage=stage, resort=resort[:60],
                        mortgage_recorded=mrec.group(1) if mrec else '', sale_date=sale.group(1) if (sale and stage=='SALE_NOTICE') else '',
                        amount=amt.group(1) if amt else '', lienholder_palm=('PALM FINANCIAL' in head.upper())))
json.dump(res, open(sys.argv[2], 'w'), indent=0)
print(len(res))
c = collections.Counter((r['stage'], r['kind']) for r in res); print(c)
print(collections.Counter(r['resort'] for r in res).most_common(25))
print('no file', sum(1 for r in res if not r['file_no']), 'palm', sum(r['lienholder_palm'] for r in res))
