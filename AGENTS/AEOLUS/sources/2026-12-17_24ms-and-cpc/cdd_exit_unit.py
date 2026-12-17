import datetime as D,statistics as S
X={}
for y in range(1981,2027):
    L=[l.strip().split('|') for l in open(f'cdd/{y}.txt') if '|' in l]; h=[c for c in L[0][1:] if c]
    for r in L[1:]:
        if r[0].strip()!='CONUS': continue
        for d,v in zip(h,r[1:]):
            if v.strip() and float(v)>=0: X[d]=float(v)
R={}
for y in range(1981,2027):
    e=D.date(y,7,15)
    while e<=D.date(y,8,31):
        w=[X.get((e-D.timedelta(i)).strftime('%Y%m%d')) for i in range(30)]
        if None not in w: R[(y,e.month,e.day)]=sum(w)
        e+=D.timedelta(1)
nm={}
for md in {(k[1],k[2]) for k in R}: nm[md]=S.mean(R[(y,)+md] for y in range(1991,2021))
A={}
for (y,m,d),t in R.items(): A.setdefault(y,{})[D.date(y,m,d)]=100*(t/nm[(m,d)]-1)
for c in (10,15,20):
    q=[y for y in A if max(A[y].values())>=c]; print(c,len(q),'of',len(A),q if c>10 else '')
print('2026 max',max(A[2026].items(),key=lambda x:x[1]))
for y in A:
    s=sorted(A[y].items()); ent=next((i for i,(d,v) in enumerate(s) if v>=15),None)
    if ent is None: continue
    run=cum=0;ec=ecu=None
    for d,v in s[ent+1:]:
        if v<10: run+=1;cum+=1
        else: run=0
        if run==4 and not ec: ec=d
        if cum==4 and not ecu: ecu=d
    print(y,'first orange',s[ent][0],f'{s[ent][1]:.2f}','exit consecutive',ec,'exit cumulative',ecu)
