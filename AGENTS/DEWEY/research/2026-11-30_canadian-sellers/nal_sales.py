"""Canadian-addressed owners vs all owners: sales recorded in the 2026 final NAL sale fields (2025 and 2026 sales).
Usage: python3 -I nal_sales.py OUT.json ZIP [ZIP...]"""
import csv, io, json, re, sys, zipfile, collections, statistics
PROV = {'ON','QC','BC','AB','MB','SK','NS','NB','NL','PE','YT','NT','NU','ONTARIO','QUEBEC','BRITISH COLUMBIA','ALBERTA','MANITOBA','SASKATCHEWAN','NOVA SCOTIA','NEW BRUNSWICK','NEWFOUNDLAND','PRINCE EDWARD ISLAND'}
US = set('AL AK AZ AR CA CO CT DE FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY DC PR VI GU AS MP AE AP AA'.split())
PC = re.compile(r'\b[A-Z]\d[A-Z]\s?\d[A-Z]\d\b')
GRP = {'001':'sf','002':'mobile','004':'condo','005':'coop','003':'other','006':'other','007':'other','008':'other'}
def num(x):
    try: return float(x)
    except: return 0.0
def origin(row):
    st = row['OWN_STATE'].strip().upper()
    blob = ' '.join(row[k] for k in ('OWN_ADDR1','OWN_ADDR2','OWN_CITY','OWN_ZIPCD')).upper()
    if st in ('CANADA',) or st in PROV or (bool(PC.search(blob)) and st in ('','CANADA')): return 'CAN'
    if st in US or st == '' or st.startswith('FLORIDA'): return 'US' if st else 'BLANK'
    if len(st)==2 and st.isalpha(): return 'US?'+st
    return 'FOREIGN'
out = {}
for zp in sys.argv[2:]:
    z = zipfile.ZipFile(zp); name = [n for n in z.namelist() if n.lower().endswith('.csv')][0]
    r = csv.DictReader(io.TextIOWrapper(z.open(name), encoding='latin-1', newline=''))
    stock = collections.Counter(); sales = collections.Counter(); ratios = collections.defaultdict(list)
    maxym = ''; odd = collections.Counter(); can2026 = []
    multi = collections.Counter()
    for row in r:
        uc = row['DOR_UC'].strip().zfill(3)
        if uc not in GRP: continue
        o = origin(row)
        if o.startswith('US?'): odd[o]+=1; o='US'
        if o == 'BLANK': o = 'US'
        hm = num(row['JV_HMSTD']) > 0
        g = GRP[uc]; jv = num(row['JV'])
        cls = [o, 'ALL'] + ([] if hm else ['NONHM']) + (['NONHM_US'] if (not hm and o=='US') else [])
        for c in cls:
            stock[(c,g)] += 1; stock[(c,'*')] += 1
        yrs = []
        for k in ('1','2'):
            y = row['SALE_YR'+k].strip(); m = row['SALE_MO'+k].strip().zfill(2); p = num(row['SALE_PRC'+k]); q = row['QUAL_CD'+k].strip().zfill(2)
            if not y or y == '0000': continue
            ym = y+'-'+m; maxym = max(maxym, ym) if y in ('2025','2026') else maxym
            qual = q in ('01','02')
            yrs.append(y)
            for c in cls:
                sales[(c,g,ym,'any')] += 1; sales[(c,'*',ym,'any')] += 1
                if qual:
                    sales[(c,g,ym,'q')] += 1; sales[(c,'*',ym,'q')] += 1
                    if jv > 0 and p > 0 and y=='2025': ratios[(c,g)].append(p/jv); ratios[(c,'*')].append(p/jv)
            if o=='CAN' and y=='2026':
                can2026.append({'ym':ym,'p':p,'q':q,'jv':jv,'g':g,'y2':row['SALE_YR2'] if k=='1' else row['SALE_YR1'],'own_city':row['OWN_CITY'].strip(),'pid':row['PARCEL_ID']})
        for c in cls:
            if '2025' in yrs: multi[(c,g,'parcels_sold_2025')] += 1; multi[(c,'*','parcels_sold_2025')] += 1
            if '2026' in yrs: multi[(c,g,'parcels_sold_2026')] += 1; multi[(c,'*','parcels_sold_2026')] += 1
    med = {f'{a}|{b}': {'n':len(v),'median':round(statistics.median(v),3),'p25':round(statistics.quantiles(v,n=4)[0],3) if len(v)>3 else None,'p75':round(statistics.quantiles(v,n=4)[2],3) if len(v)>3 else None} for (a,b),v in ratios.items() if v}
    out[name] = {'zip': zp.split('/')[-1], 'max_sale_ym_2025_26': maxym,
        'stock': {f'{a}|{b}':v for (a,b),v in stock.items()},
        'sales': {f'{a}|{b}|{c}|{d}':v for (a,b,c,d),v in sales.items()},
        'parcels_sold': {f'{a}|{b}|{c}':v for (a,b,c),v in multi.items()},
        'price_to_jv_qualified_2025': med, 'odd_states': dict(odd.most_common(20)), 'can_2026_sales_sample': can2026[:4000]}
    print(name, maxym, stock[('CAN','*')], multi[('CAN','*','parcels_sold_2025')], multi[('CAN','*','parcels_sold_2026')], file=sys.stderr)
json.dump(out, open(sys.argv[1],'w'), indent=1)
