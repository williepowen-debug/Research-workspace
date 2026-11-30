"""Collier County: Canadian-addressed sellers from the appraiser's sales history (buyer mailing address on every deed).
Seller of a deed = buyer(s) on the parcel's previous deed. Stock at Jan 1 of year t = parcels whose latest deed before t had a Canadian buyer.
Usage: python3 -I collier_panel.py SALES_DIR PARCELS_CSV OUT.json"""
import csv, glob, json, re, sys, collections, statistics
PCRE = re.compile(r'\b(ON|QC|BC|AB|MB|SK|NS|NB|NL|PE|YT|NT|NU|PQ)\b[ ,]*[A-Z]\d[A-Z] ?\d[A-Z]\d\b|CANADA')
USE = {'1':'sf','4':'condo','5':'coop','2':'mobile','8':'mf<10','3':'mf10+','6':'other','7':'other'}
sd, pc, outp = sys.argv[1], sys.argv[2], sys.argv[3]
par = {}
for row in csv.DictReader(open(pc, encoding='utf-8-sig')):
    u = row['UseCode'].strip()
    if u in USE: par[row['ParcelId']] = {'g':USE[u], 'jv':float(row['TotalJustValue'] or 0), 'own_can': bool(PCRE.search((row['OwnerForeignMailCode']+' '+row['OwnerCountry']+' '+row['OwnerState']).upper())) and row['AddressType']=='F', 'own_f': row['AddressType']=='F', 'hm': float(row['HmstdExemptAmount'] or 0)>0}
ev = collections.defaultdict(dict)  # parcel -> key -> event
for f in glob.glob(sd+'/*.csv'):
    for row in csv.DictReader(open(f, encoding='utf-8-sig')):
        p = row['ParcelId']
        if p not in par: continue
        k = (row['SaleDate'], row['SaleBook'], row['SalePage'])
        e = ev[p].setdefault(k, {'d':row['SaleDate'], 'amt':float(row['SaleAmount'] or 0), 'q':row['Qualified']=='Y', 'vi':row['VacantImproved'], 'can':False, 'f':False})
        if row['GranteeAddressType']=='F':
            e['f'] = True
            if PCRE.search(row['GranteeForeignMailCode'].upper()+' '+' '.join(row['GranteeLine%d'%i] for i in range(1,6)).upper()): e['can'] = True
YEARS = range(2016, 2027)
stock = collections.Counter(); sales = collections.Counter(); qtr = collections.Counter(); ratio = collections.defaultdict(list); apprec = collections.defaultdict(list); buyer = collections.Counter()
calib = collections.Counter()
for p, d in ev.items():
    g = par[p]['g']; jv = par[p]['jv']
    es = sorted(d.values(), key=lambda e: (e['d'], e['amt']))
    for t in YEARS:
        prior = [e for e in es if e['d'] < f'{t}0101']
        if prior:
            o = 'CAN' if prior[-1]['can'] else ('FOR' if prior[-1]['f'] else 'US')
            for gg in (g, '*'): stock[(t, o, gg)] += 1; stock[(t, 'ALL', gg)] += 1
    # calibration: owner after last deed vs current owner file
    last = es[-1]
    calib[('lastdeed_can', last['can'], 'owner_can', par[p]['own_can'])] += 1
    for i, e in enumerate(es):
        y = int(e['d'][:4])
        if y < 2016 or i == 0: continue
        prev = es[i-1]
        s = 'CAN' if prev['can'] else ('FOR' if prev['f'] else 'US')
        b = 'CAN' if e['can'] else ('FOR' if e['f'] else 'US')
        qa = e['q'] and e['amt'] >= 10000
        for gg in (g, '*'):
            for sc in (s, 'ALL'):
                sales[(y, sc, gg, 'any')] += 1
                if qa:
                    sales[(y, sc, gg, 'q')] += 1
                    qtr[(e['d'][:4]+'Q'+str((int(e['d'][4:6])-1)//3+1), sc, gg)] += 1
                    if y >= 2025 and jv > 0: ratio[(y, sc, gg)].append(e['amt']/jv)
                    if prev['q'] and prev['amt'] >= 10000:
                        yrs = max((int(e['d'][:4])-int(prev['d'][:4])) + (int(e['d'][4:6])-int(prev['d'][4:6]))/12, 0.5)
                        apprec[(y, sc, gg)].append((e['amt']/prev['amt'])**(1/yrs)-1)
            if s == 'CAN':
                buyer[(y, gg, b, 'q' if qa else 'nq')] += 1
def med(v): return {'n':len(v), 'median':round(statistics.median(v),4), 'p25':round(statistics.quantiles(v,n=4)[0],4), 'p75':round(statistics.quantiles(v,n=4)[2],4)} if len(v)>=4 else {'n':len(v)}
json.dump({'stock':{'|'.join(map(str,k)):v for k,v in stock.items()}, 'sales':{'|'.join(map(str,k)):v for k,v in sales.items()},
  'qtr':{'|'.join(map(str,k)):v for k,v in qtr.items()}, 'ratio_to_jv2026':{'|'.join(map(str,k)):med(v) for k,v in ratio.items()},
  'annual_apprec_since_prior_qualified':{'|'.join(map(str,k)):med(v) for k,v in apprec.items()}, 'buyer_of_can_seller':{'|'.join(map(str,k)):v for k,v in buyer.items()},
  'calib':{'|'.join(map(str,k)):v for k,v in calib.items()}, 'n_parcels_res':len(par), 'n_parcels_with_deeds':len(ev)}, open(outp,'w'), indent=1)
