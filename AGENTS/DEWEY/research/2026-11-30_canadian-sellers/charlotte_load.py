"""Charlotte: ccappraiser.com/downloads/nalweb{Y}.zip (2023-2026) + /downloads/sales.zip -> same pickle as lee_panel.py, plus snapshot timing.
Usage: python3 -I charlotte_load.py DIR OUT"""
import csv, io, zipfile, re, sys, json, collections, glob, pickle
D, OUT = sys.argv[1], sys.argv[2]
US = set('AL AK AZ AR CA CO CT DE FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY DC PR VI GU AS MP AE AP AA'.split())
GRP = {'001':'sf','002':'mobile','004':'condo','005':'coop','003':'other','006':'other','007':'other','008':'other'}
STOP = {'LLC','INC','TR','TRUST','TRUSTEE','THE','AND','LIVING','REV','REVOCABLE','ESTATE','FAMILY','LIFE','EST','JR','SR','ET','AL','H','W','L','UXOR','JT','TENANTS','TENANCY','WIFE','HUSBAND','DECL','OF','FOR','AS','TRS','CO','CORP','LP','LTD','LE','RLT'}
def toks(n): return set(t for t in re.findall(r'[A-Z]{2,}', n.upper()) if t not in STOP)
def origin(st):
    st = st.strip().upper()
    if st == 'CANADA': return 'CAN'
    if st in US or st == '': return 'US'
    return 'FOR'
rolls = {}
for zp in sorted(glob.glob(D+'/nalweb*.zip')):
    y = int(re.search(r'(\d{4})', zp.split('/')[-1]).group(1)); z = zipfile.ZipFile(zp); m = {}
    for r in csv.DictReader(io.TextIOWrapper(z.open(z.namelist()[0]), encoding='latin-1', newline='')):
        uc = r['DORLandUse'].strip().zfill(3)
        if uc not in GRP: continue
        m[r['parcelid'].strip()] = (toks(r['Name']), origin(r['State']), GRP[uc], float(r['JustValue'] or 0), float(r['HomesteadJustValue'] or 0) > 0)
    rolls[y] = m; print('roll', y, len(m), sum(1 for v in m.values() if v[1]=='CAN'), file=sys.stderr)
sales = collections.defaultdict(dict)
z = zipfile.ZipFile(D+'/sales.zip')
for r in csv.DictReader(io.TextIOWrapper(z.open(z.namelist()[0]), encoding='latin-1', newline=''), delimiter='|'):
    try: mo, dd, yr = r['saledate'].strip().split('/'); yr = int(yr); mo = int(mo); p = float(r['saleprice'] or 0)
    except: continue
    sid = (r['book'].strip(), r['page'].strip(), r['InstrumentNumber'].strip(), r['saledate'])
    sales[r['account'].strip()][sid] = (yr, mo, r['Code'].strip(), p, r['VacImp'].strip())
timing = {}
Y = sorted(rolls)
for y in Y[1:]:
    a, b = rolls[y-1], rolls[y]; c = collections.Counter()
    for s, ss in sales.items():
        if s not in a or s not in b: continue
        ch = not (a[s][0] & b[s][0])
        for (yr, mo, q, p, vi) in ss.values():
            if q in ('01','02') and p >= 10000 and yr in (y-1, y):
                k = f'{yr}-{mo:02d}'; c[(k,'n')] += 1; c[(k,'ch')] += ch
    timing[y] = {k: round(c[(k,'ch')]/c[(k,'n')],3) for (k,t) in c if t=='n'}
for y, v in timing.items(): print(y, ' '.join(f'{k[2:]}:{v[k]}' for k in sorted(v)))
json.dump({'timing': timing}, open(OUT+'.timing.json','w'), indent=0)
pickle.dump((rolls, dict(sales)), open(OUT+'.pkl','wb'))
