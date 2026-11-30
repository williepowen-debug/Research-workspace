import csv, glob, re, collections, sys
PCRE = re.compile(r'\b(ON|QC|BC|AB|MB|SK|NS|NB|NL|PE|YT|NT|NU|PQ)\b[ ,]*[A-Z]\d[A-Z] ?\d[A-Z]\d\b|CANADA')
USE = {'1':'sf','4':'condo','5':'coop','2':'mobile','8':'mf','3':'mf','6':'other','7':'other'}
par = {r['ParcelId']:USE[r['UseCode'].strip()] for r in csv.DictReader(open(sys.argv[2],encoding='utf-8-sig')) if r['UseCode'].strip() in USE}
ev = {}
for f in glob.glob(sys.argv[1]+'/*.csv'):
    for r in csv.DictReader(open(f,encoding='utf-8-sig')):
        if r['ParcelId'] not in par: continue
        k=(r['ParcelId'],r['SaleDate'],r['SaleBook'],r['SalePage'])
        e=ev.setdefault(k,{'d':r['SaleDate'],'q':r['Qualified']=='Y' and float(r['SaleAmount'] or 0)>=10000,'can':False,'g':par[r['ParcelId']]})
        if r['GranteeAddressType']=='F' and PCRE.search(r['GranteeForeignMailCode'].upper()+' '+' '.join(r['GranteeLine%d'%i] for i in range(1,6)).upper()): e['can']=True
c=collections.Counter()
for e in ev.values():
    y=e['d'][:4]; m=int(e['d'][4:6])
    if e['q'] and e['can']:
        c[(y,'*')]+=1; c[(y,e['g'])]+=1
        if m<=9: c[(y,'*','JanSep')]+=1; c[(y,e['g'],'JanSep')]+=1
for y in range(2016,2027): print(y, c[(str(y),'*')], 'condo',c[(str(y),'condo')],'sf',c[(str(y),'sf')],'JanSep',c[(str(y),'*','JanSep')],c[(str(y),'condo','JanSep')])
