"""Canadian vs other absentee owners: roll-to-roll sale rates by owner mailing-address group (pre-registered in PREREG.md).
Method held from research/2026-11-30_canadian-sellers/lee_turnover.py and charlotte_load.py (mid-September owner snapshot;
period y = sales Oct y-1 .. Sep y; exit = no shared owner-name token between rolls + qualified sale 01/02 >= $10,000).
Inputs: Lee  leepa.org/TaxRoll/nalzip/{Y} Tax Roll NAL12D8.zip (2019-2026) + TaxRoll/sdftxt/SDF{Y}Final.TXT
        Charlotte ccappraiser.com/downloads/nalweb{Y}.zip (2023-2026) + downloads/sales.zip
Usage: python3 -I oos_panel.py lee|charl DATADIR OUT.json   (DATADIR holds the files as NAL{Y}.zip/SDF{Y}.TXT or nalweb{Y}.zip/sales.zip)
Only two rolls are held in memory at a time."""
import csv, io, zipfile, re, sys, json, collections, glob, bisect
CTY, D, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
STATES = set('AL AK AZ AR CA CO CT DE FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY DC'.split())
TERR = set('PR VI GU AS MP AE AP AA'.split())
MWNE = set('IL IN IA KS MI MN MO NE ND OH SD WI CT ME MA NH NJ NY PA RI VT'.split())  # census Midwest + Northeast
GRP = {'001':'sf','002':'mobile','004':'condo','005':'coop','003':'other','006':'other','007':'other','008':'other'}
STOP = {'LLC','INC','TR','TRUST','TRUSTEE','THE','AND','LIVING','REV','REVOCABLE','ESTATE','FAMILY','LIFE','EST','JR','SR','ET','AL','H','W','L','UXOR','JT','TENANTS','TENANCY','WIFE','HUSBAND','DECL','OF','FOR','AS','TRS','CO','CORP','LP','LTD','LE','RLT'}
ENT = re.compile(r'\b(LLC|L L C|INC|CORP|CORPORATION|COMPANY|CO|LTD|LP|LLP|PLLC|PA|HOLDINGS|PROPERTIES|PROPERTY|INVESTMENTS|INVESTMENT|ASSOCIATION|ASSN|BANK|PARTNERS|PARTNERSHIP|ENTERPRISES|GROUP|FUND|ULC|REALTY|VENTURES|CAPITAL|MANAGEMENT|MGMT|HOMES|CHURCH)\b')
POB = re.compile(r'\bP\.?\s*O\.?\s*BOX\b|\bPOB\b|\bPO BX\b|^BOX \d')
def toks(n): return frozenset(t for t in re.findall(r'[A-Z]{2,}', n.upper()) if t not in STOP)
if CTY == 'lee':
    F = dict(id='Strap', use='DORland', jv='JustValue', hm='HomesteadJust', zip='SiteZip', dis='DisasterCode')
    def roll_files():
        for zp in sorted(glob.glob(D+'/NAL*.zip')):
            y = int(re.search(r'NAL(\d{4})', zp).group(1)); z = zipfile.ZipFile(zp)
            nm = [n for n in z.namelist() if 'NAL12D8' in n and n.endswith('.txt') and not n.startswith('Field')][0]
            yield y, z, nm, ('\t' if b'\t' in z.open(nm).readline() else ',')
else:
    F = dict(id='parcelid', use='DORLandUse', jv='JustValue', hm='HomesteadJustValue', zip='LocationZipCode', dis='Disastercode')
    def roll_files():
        for zp in sorted(glob.glob(D+'/nalweb*.zip')):
            y = int(re.search(r'(\d{4})', zp.split('/')[-1]).group(1)); z = zipfile.ZipFile(zp)
            yield y, z, z.namelist()[0], ','
FILES = {y: (z, nm, dl) for y, z, nm, dl in roll_files()}
def group(st, hm):
    st = st.strip().upper()
    if st == 'CANADA': return 'CAN'
    if st == '': return 'UNK'
    if st == 'FL': return 'FLHM' if hm else 'FLNH'
    if st in STATES: return 'USOOS'
    if st in TERR: return 'USTER'
    return 'FOR'
def load(y):
    z, nm, dl = FILES[y]; m = {}; dis = collections.Counter()
    for r in csv.DictReader(io.TextIOWrapper(z.open(nm), encoding='latin-1', newline=''), delimiter=dl):
        uc = r[F['use']].strip().zfill(3)
        if uc not in GRP: continue
        hm = float(r[F['hm']] or 0) > 0; st = r['State'].strip().upper(); name = r['Name'].upper()
        d = r.get(F['dis'], '').strip(); dis[d] += 1
        m[r[F['id']].strip()] = (toks(name), group(st, hm), st, GRP[uc], float(r[F['jv']] or 0), hm, bool(ENT.search(name)),
                                 bool(POB.search((r['Address1']+' '+r['Address2']).upper().strip())), r[F['zip']].strip()[:5], d)
    print('roll', y, len(m), file=sys.stderr); return m, dis
# sales
sales = collections.defaultdict(list)
if CTY == 'lee':
    for f in sorted(glob.glob(D+'/SDF*.TXT')):
        seen = set()
        for row in csv.reader(open(f, encoding='latin-1')):
            if len(row) < 14 or row[0] != 'S': continue
            strap = row[2].strip()
            try: yr = int(row[8]); mo = int(row[9].strip() or 0); p = float(row[7] or 0)
            except: continue
            sid = (strap, row[13].strip() or (row[12].strip()+row[8]+row[9]))
            if sid in seen: continue
            seen.add(sid); sales[strap].append((yr, mo, row[4].strip(), p, sid))
    # de-duplicate across files by sale id (11/30 used a dict keyed on sale id)
    for s in sales:
        u = {}
        for v in sales[s]: u[v[4]] = v
        sales[s] = list(u.values())
else:
    z = zipfile.ZipFile(D+'/sales.zip'); u = collections.defaultdict(dict)
    for r in csv.DictReader(io.TextIOWrapper(z.open(z.namelist()[0]), encoding='latin-1', newline=''), delimiter='|'):
        try: mo, dd, yr = r['saledate'].strip().split('/'); yr = int(yr); mo = int(mo); p = float(r['saleprice'] or 0)
        except: continue
        sid = (r['book'].strip(), r['page'].strip(), r['InstrumentNumber'].strip(), r['saledate'])
        u[r['account'].strip()][sid] = (yr, mo, r['Code'].strip(), p, sid)
    for s, d in u.items(): sales[s] = list(d.values())
Y = sorted(FILES)
dmg = {}; dis_counts = {}
if 2025 in FILES:
    m25, dc = load(2025); dis_counts = dict(dc.most_common(20)); dmg = {s: (v[9] not in ('', '0', '00')) for s, v in m25.items()}; del m25
out = {'county': CTY, 'disaster_code_counts_2025_roll': dis_counts, 'periods': {}}
prev = None
for y in Y[1:]:
    a = prev if prev is not None else load(y-1)[0]
    b = load(y)[0]
    jvs = sorted(v[4] for v in a.values())
    t1, t2 = jvs[len(jvs)//3], jvs[2*len(jvs)//3]
    def tier(jv): return 'T1' if jv < t1 else ('T2' if jv < t2 else 'T3')
    st = collections.Counter(); ex = collections.Counter(); pob = collections.Counter(); strata = collections.Counter()
    for s, (tk, grp, state, g, jv, hm, ent, pb, zp, d) in a.items():
        keys = [grp, 'ALL'] + (['NONHM'] if not hm else [])
        if grp == 'USOOS':
            keys += ['ST:'+state, 'USOOS_MWNE' if state in MWNE else 'USOOS_SW']
            if hm: keys.append('USOOS_HM')
        if s in dmg: keys += [grp+('#DMG' if dmg[s] else '#NODMG')]
        keys += [k+'~P' for k in keys if not ent and '#' not in k]
        sold = False
        if s in b and not (tk & b[s][0]):
            sold = any(v[2] in ('01','02') and v[3] >= 10000 and ((v[0] == y-1 and v[1] >= 10) or (v[0] == y and 1 <= v[1] <= 9)) for v in sales.get(s, ()))
        for k in keys:
            for gg in (g, '*'):
                st[(k, gg)] += 1
                if sold: ex[(k, gg)] += 1
        if pb: pob[grp] += 1
        if grp in ('CAN', 'USOOS'):
            for sk in ((zp, g, tier(jv)), (zp, g), (g,)):
                strata[(grp, '|'.join(sk), 'n')] += 1
                if sold: strata[(grp, '|'.join(sk), 'x')] += 1
    # stratified expectation: CAN parcels at the USOOS rate of their own stratum (fallback to coarser stratum if no USOOS parcels)
    exp = {'full': 0.0, 'fallback_zip_use': 0, 'fallback_use': 0}
    for (grp, sk, t), n in strata.items():
        if grp != 'CAN' or t != 'n' or sk.count('|') != 2: continue
        zp, g, tr = sk.split('|')
        for lvl, key in ((0, sk), (1, f'{zp}|{g}'), (2, g)):
            un = strata.get(('USOOS', key, 'n'), 0)
            if un > 0:
                exp['full'] += n * strata.get(('USOOS', key, 'x'), 0) / un
                if lvl == 1: exp['fallback_zip_use'] += n
                if lvl == 2: exp['fallback_use'] += n
                break
    exp['full'] = round(exp['full'], 1)
    out['periods'][y] = {'window': f'{y-1}-10..{y}-09', 'stock': {f'{k}|{g}': v for (k, g), v in st.items()},
                         'exits_qualified': {f'{k}|{g}': v for (k, g), v in ex.items()}, 'po_box_stock': dict(pob),
                         'can_expected_at_usoos_stratum_rates': exp, 'jv_tercile_cuts': [t1, t2]}
    print(y, 'done', file=sys.stderr)
    prev = b
json.dump(out, open(OUT, 'w'), indent=0)
