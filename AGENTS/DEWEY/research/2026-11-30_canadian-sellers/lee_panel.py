"""Lee County roll-to-roll panel. Rolls: leepa.org/TaxRoll/nalzip/{Y} Tax Roll NAL12D8.zip ; sales: leepa.org/TaxRoll/sdftxt/SDF{Y}Final.TXT
Usage: python3 -I lee_panel.py DIR OUT.json   (DIR holds NAL{Y}.zip and SDF{Y}.TXT)"""
import csv, io, zipfile, re, sys, json, collections, statistics, glob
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
for zp in sorted(glob.glob(D+'/NAL*.zip')):
    y = int(re.search(r'NAL(\d{4})', zp).group(1)); z = zipfile.ZipFile(zp)
    nm = [n for n in z.namelist() if 'NAL12D8' in n and n.endswith('.txt') and not n.startswith('Field')][0]
    m = {}
    first = z.open(nm).readline()
    delim = '\t' if b'\t' in first else ','
    for r in csv.DictReader(io.TextIOWrapper(z.open(nm), encoding='latin-1', newline=''), delimiter=delim):
        uc = r['DORland'].strip().zfill(3)
        if uc not in GRP: continue
        hm = float(r['HomesteadJust'] or 0) > 0
        m[r['Strap'].strip()] = (toks(r['Name']), origin(r['State']), GRP[uc], float(r['JustValue'] or 0), hm)
    rolls[y] = m; print('roll', y, len(m), sum(1 for v in m.values() if v[1]=='CAN'), file=sys.stderr)
sales = collections.defaultdict(dict)
for f in sorted(glob.glob(D+'/SDF*.TXT')):
    for row in csv.reader(open(f, encoding='latin-1')):
        if len(row) < 14 or row[0] != 'S': continue
        strap = row[2].strip()
        try: yr = int(row[8]); mo = int(row[9].strip() or 0); p = float(row[7] or 0)
        except: continue
        sid = row[13].strip() or (row[12].strip()+strap+row[8]+row[9])
        sales[strap][sid] = (yr, mo, row[4].strip(), p, row[5].strip())
Y = sorted(rolls)
# 1) snapshot timing: share of qualified improved sales (by month) whose parcel changed owner name between roll y-1 and y
timing = {}
for y in Y[1:]:
    a, b = rolls[y-1], rolls[y]; c = collections.Counter()
    for s, ss in sales.items():
        if s not in a or s not in b: continue
        ch = not (a[s][0] & b[s][0])
        for (yr, mo, q, p, vi) in ss.values():
            if q in ('01','02') and p >= 10000 and yr in (y-1, y) and 1 <= mo <= 12:
                k = f'{yr}-{mo:02d}'; c[(k,'n')] += 1; c[(k,'ch')] += ch
    timing[y] = {k: round(c[(k,'ch')]/c[(k,'n')],3) for (k,t) in c if t=='n'}
json.dump({'timing': timing}, open(OUT+'.timing.json','w'), indent=0)
print(json.dumps({y: dict(sorted(v.items())) for y, v in timing.items()}, indent=0)[:6000])
import pickle; pickle.dump((rolls, dict(sales)), open(OUT+'.pkl','wb'))
