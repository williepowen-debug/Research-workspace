"""Collier calibration: Canadian-seller vs all qualified sales in a date window, by year (seasonality check). Usage: python3 -I collier_window.py SALES_DIR PARCELS MMDD_FROM MMDD_TO"""
import csv, glob, re, sys, collections
PCRE = re.compile(r'\b(ON|QC|BC|AB|MB|SK|NS|NB|NL|PE|YT|NT|NU|PQ)\b[ ,]*[A-Z]\d[A-Z] ?\d[A-Z]\d\b|CANADA')
par = {r['ParcelId']:r['UseCode'].strip() for r in csv.DictReader(open(sys.argv[2],encoding='utf-8-sig')) if r['UseCode'].strip() in ('1','2','4','5','8')}
ev = collections.defaultdict(dict)
for f in glob.glob(sys.argv[1]+'/*.csv'):
    for r in csv.DictReader(open(f,encoding='utf-8-sig')):
        p=r['ParcelId']
        if p not in par: continue
        e=ev[p].setdefault((r['SaleDate'],r['SaleBook'],r['SalePage']),{'d':r['SaleDate'],'q':r['Qualified']=='Y' and float(r['SaleAmount'] or 0)>=10000,'can':False})
        if r['GranteeAddressType']=='F' and PCRE.search(r['GranteeForeignMailCode'].upper()+' '+' '.join(r['GranteeLine%d'%i] for i in range(1,6)).upper()): e['can']=True
a,b=sys.argv[3],sys.argv[4]; c=collections.Counter()
for p,d in ev.items():
    es=sorted(d.values(),key=lambda e:e['d'])
    for y in range(2019,2027):
        start=f'{y}{a}'; pri=[e for e in es if e['d']<start]
        if not pri: continue
        o='CAN' if pri[-1]['can'] else 'X'; c[(y,o,'st')]+=1; c[(y,'ALL','st')]+=1
        for i,e in enumerate(es):
            if start<=e['d']<=f'{y}{b}' and e['q'] and i>0:
                s='CAN' if es[i-1]['can'] else 'X'; c[(y,s,'s')]+=1; c[(y,'ALL','s')]+=1
for y in range(2019,2027):
    cr=c[(y,'CAN','s')]/c[(y,'CAN','st')]; ar=c[(y,'ALL','s')]/c[(y,'ALL','st')]
    print(y, c[(y,'CAN','s')], c[(y,'CAN','st')], round(100*cr,2), round(100*ar,2), 'ratio', round(cr/ar,2))
