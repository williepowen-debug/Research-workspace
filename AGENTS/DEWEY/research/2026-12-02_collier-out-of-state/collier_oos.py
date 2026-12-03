"""Collier: Canadian vs other absentee owners, sale rates by owner mailing-address group (pre-registered in PREREG_COLLIER.md).
Deed chain: owner at a date = grantee(s) on the parcel's latest deed before it (method of research/2026-11-30_canadian-sellers/collier_panel.py).
Revised 2026-12-03 before any rate was read, to match the pre-registration: county-wide value terciles over all residential parcels in stock;
strata use group condo/house/other; calibration restricted to parcels whose current owner shares a name token with the latest deed's buyer.
Third fallback level (use group only) is an addition the pre-registration does not name; its count is reported.
Period y = Oct 1 of y-1 .. Sep 30 of y (Lee/Charlotte windows). Exit = parcel in the starting stock with >=1 qualified deed (Y, >= $10,000) in the period.
Inputs (collierappraiser.com/Main_Data/DataDownloads.html, tokenised links redirecting to Google Drive):
  int_sales_csv.zip -> SALES_DIR/*.csv ; int_parcels_csv.zip -> int_parcels.csv ; int_values_rp_history_csv.zip -> VALS_DIR/int_values_rp_history_{2022..2026}.csv
Usage: python3 -I collier_oos.py SALES_DIR PARCELS_CSV VALS_DIR OUT.json"""
import csv, glob, json, re, sys, collections
sd, pc, vd, outp = sys.argv[1:5]
PCRE = re.compile(r'\b(ON|QC|BC|AB|MB|SK|NS|NB|NL|PE|YT|NT|NU|PQ)\b[ ,]*[A-Z]\d[A-Z] ?\d[A-Z]\d\b|CANADA')  # 11/30 pattern
STATES = set('AL AK AZ AR CA CO CT DE FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY DC'.split())
MWNE = set('IL IN IA KS MI MN MO NE ND OH SD WI CT ME MA NH NJ NY PA RI VT'.split())
USE = {'1':'sf','4':'condo','5':'coop','2':'mobile','3':'other','6':'other','7':'other','8':'other'}
SG = {'sf':'house','condo':'condo'}  # strata use group: condo / house / other (parent PREREG output 4)
ENT = re.compile(r'\b(LLC|L L C|INC|CORP|CORPORATION|COMPANY|CO|LTD|LP|LLP|PLLC|PA|HOLDINGS|PROPERTIES|PROPERTY|INVESTMENTS|INVESTMENT|ASSOCIATION|ASSN|BANK|PARTNERS|PARTNERSHIP|ENTERPRISES|GROUP|FUND|ULC|REALTY|VENTURES|CAPITAL|MANAGEMENT|MGMT|HOMES|CHURCH)\b')
STOP = set('THE AND TRUST TRUSTEE TRS LLC INC CORP LIVING REVOCABLE FAMILY ESTATE ETAL JTWROS COMPANY'.split())
RANK = {'CAN': 0, 'FOR': 1, 'USOOS': 2, 'FL': 3, 'UNK': 4}
def grp(atype, state, text):
    if atype == 'F': return 'CAN' if PCRE.search(text.upper()) else 'FOR'
    st = state.strip().upper()
    if st == 'FL': return 'FL'
    if st in STATES: return 'USOOS'
    return 'UNK'
par = {}
for r in csv.DictReader(open(pc, encoding='utf-8-sig')):
    u = r['UseCode'].strip()
    if u not in USE: continue
    cg = grp(r['AddressType'], r['OwnerState'], r['OwnerForeignMailCode']+' '+r['OwnerCountry']+' '+r['OwnerState'])
    par[r['ParcelId']] = dict(g=USE[u], jv=float(r['TotalJustValue'] or 0), zip=r['SiteZipCode'].strip()[:5], cur=cg, own=r['OwnerLine1'].upper())
hm = collections.defaultdict(dict); jvh = collections.defaultdict(dict)
for f in sorted(glob.glob(vd+'/int_values_rp_history_*.csv')):
    for r in csv.DictReader(open(f, encoding='utf-8-sig')):
        p = r['ParcelId']
        if p not in par: continue
        ty = int(r['Taxyear']); hm[p][ty] = float(r['HmstdExemptAmount'] or 0) > 0; jvh[p][ty] = float(r['TotalJustValue'] or 0)
ev = collections.defaultdict(dict); multi = collections.Counter()
for f in glob.glob(sd+'/*.csv'):
    for r in csv.DictReader(open(f, encoding='utf-8-sig')):
        p = r['ParcelId']
        if p not in par: continue
        k = (r['SaleDate'], r['SaleBook'], r['SalePage'])
        g = grp(r['GranteeAddressType'], r['GranteeState'], r['GranteeForeignMailCode']+' '+' '.join(r['GranteeLine%d' % i] for i in range(1, 6)))
        e = ev[p].get(k)
        if e is None:
            ev[p][k] = dict(d=r['SaleDate'], amt=float(r['SaleAmount'] or 0), q=r['Qualified'] == 'Y', grp=g, st=r['GranteeState'].strip().upper(),
                            ent=bool(ENT.search(r['GranteeLine1'].upper())), gl1=r['GranteeLine1'].upper(), n=1)
        else:
            e['n'] += 1; multi['rows>1'] += 1
            if g != e['grp']: multi['conflict'] += 1
            if RANK[g] < RANK[e['grp']]: e['grp'] = g; e['st'] = r['GranteeState'].strip().upper()  # 11/30: any Canadian row makes the deed Canadian
Y = range(2017, 2027)
st = collections.Counter(); ex = collections.Counter(); strata = collections.Counter()
cal_stock = collections.Counter(); cal_sales = collections.Counter(); calib = collections.Counter()
for p, d in ev.items():
    P = par[p]; g = P['g']
    es = sorted(d.values(), key=lambda e: (e['d'], e['amt']))
    for y in Y:
        start, end = f'{y-1}1001', f'{y}0930'
        prior = [e for e in es if e['d'] < start]
        if not prior: continue
        o = prior[-1]; G = o['grp']; ty = y - 1
        h = hm[p].get(ty) if ty >= 2022 else None
        keys = [G, 'ALL']
        if G == 'FL' and h is not None: keys.append('FLHM' if h else 'FLNH')
        if h is not None:
            keys.append('HMKNOWN')
            if not h: keys.append('NONHM')
        if G == 'USOOS': keys += ['ST:'+o['st'], 'USOOS_MWNE' if o['st'] in MWNE else 'USOOS_SW']
        keys += [k+'~P' for k in keys if not o['ent']]
        sold = any(e['q'] and e['amt'] >= 10000 and start <= e['d'] <= end for e in es)
        for k in keys:
            for gg in (g, '*'):
                st[(y, k, gg)] += 1
                if sold: ex[(y, k, gg)] += 1
        jv = jvh[p].get(ty, P['jv'])
        strata[(y, 'J', jv, G, P['zip'], SG.get(g, 'other'), sold)] += 1
    # 11/30 calendar-year reproduction (seller = previous deed's buyer; per-deed counting)
    for t in range(2016, 2027):
        prior = [e for e in es if e['d'] < f'{t}0101']
        if prior and prior[-1]['grp'] == 'CAN': cal_stock[t] += 1
    for i, e in enumerate(es):
        if i == 0: continue
        yy = int(e['d'][:4])
        if yy >= 2016 and es[i-1]['grp'] == 'CAN' and e['q'] and e['amt'] >= 10000: cal_sales[yy] += 1
    tok = lambda x: {w for w in re.findall(r'[A-Z]{3,}', x) if w not in STOP}
    if tok(es[-1]['gl1']) & tok(P['own']): calib[(es[-1]['grp'], P['cur'])] += 1
    else: calib[('owner_changed_or_unmatched', P['cur'])] += 1
# stratified expectation per period: ZIP x use x JV tercile (county-wide terciles over all residential parcels in stock), fallbacks as parent
exp = {}
for y in Y:
    rows = [(k[2], k[3], k[4], k[5], k[6], v) for k, v in strata.items() if k[0] == y and k[1] == 'J']
    jvs = sorted(jv for jv, G, zp, g, sold, n in rows for _ in range(n))  # county-wide: all groups in stock
    if not jvs: continue
    t1, t2 = jvs[len(jvs)//3], jvs[2*len(jvs)//3]
    tier = lambda jv: 'T1' if jv < t1 else ('T2' if jv < t2 else 'T3')
    cnt = collections.Counter()
    for jv, G, zp, g, sold, n in rows:
        if G not in ('CAN', 'USOOS'): continue
        for sk in ((zp, g, tier(jv)), (zp, g), (g,)):
            cnt[(G, sk, 'n')] += n
            if sold: cnt[(G, sk, 'x')] += n
    e = {'full': 0.0, 'fallback_zip_use': 0, 'fallback_use': 0}
    for (G, sk, t), n in cnt.items():
        if G != 'CAN' or t != 'n' or len(sk) != 3: continue
        for lvl, key in ((0, sk), (1, sk[:2]), (2, sk[1:2])):
            un = cnt.get(('USOOS', key, 'n'), 0)
            if un:
                e['full'] += n * cnt.get(('USOOS', key, 'x'), 0) / un
                if lvl == 1: e['fallback_zip_use'] += n
                if lvl == 2: e['fallback_use'] += n
                break
    e['full'] = round(e['full'], 1); exp[y] = e
out = {'periods': {y: {'stock': {f'{k}|{g}': v for (yy, k, g), v in st.items() if yy == y},
                       'exits': {f'{k}|{g}': v for (yy, k, g), v in ex.items() if yy == y},
                       'can_expected_at_usoos_stratum_rates': exp.get(y)} for y in Y},
       'calendar_repro_can': {t: {'stock_jan1': cal_stock[t], 'sales_q': cal_sales[t]} for t in range(2016, 2027)},
       'calib_lastdeed_vs_current_owner': {f'{a}->{b}': v for (a, b), v in calib.items()},
       'multi_row_deeds': dict(multi), 'n_res_parcels': len(par), 'n_with_deeds': len(ev),
       'hm_years': sorted({ty for p in hm for ty in hm[p]})}
json.dump(out, open(outp, 'w'), indent=0)
