import csv,datetime as dt,bisect,sys
D='./fred/'
def load(s):
    out=[]
    for r in list(csv.reader(open(D+s+'.csv')))[1:]:
        if r[1] in ('','.'): continue
        out.append((r[0],float(r[1])))
    return out
tgt=load('DFEDTAR')+[x for x in load('DFEDTARU') if x[0]>='2008-12-16']
changes=[]
prev=None
for d,v in tgt:
    if prev is not None and v!=prev: changes.append((d,prev,v))
    prev=v
pay=load('PAYEMS'); pd=[p[0] for p in pay]
nas=load('NASDAQCOM'); nd=[x[0] for x in nas]
spx_hist=None
dgs2=load('DGS2'); d2=[x[0] for x in dgs2]
t10=load('T10Y2Y'); dt10=[x[0] for x in t10]
baa=load('BAA10Y'); db=[x[0] for x in baa]
def asof(series,dates,d):
    i=bisect.bisect_right(dates,d)-1
    return series[i] if i>=0 else None
def fwd(series,dates,d,days):
    t=(dt.date.fromisoformat(d)+dt.timedelta(days=days)).isoformat()
    return asof(series,dates,t)
# payroll info known at hike: last month whose release (approx first Friday of next month) precedes hike -> approx: month M released ~ 5th of M+1
def pay_info(d):
    dd=dt.date.fromisoformat(d)
    # latest month M with M+1 month day 7 <= d
    y,m=dd.year,dd.month
    # candidate: month before last
    cand=[]
    for k in range(1,4):
        mm=m-k; yy=y
        while mm<=0: mm+=12; yy-=1
        rel=dt.date(yy+(1 if mm==12 else 0),1 if mm==12 else mm+1,7)
        if rel<=dd: cand.append(f"{yy:04d}-{mm:02d}-01")
    M=cand[0]
    i=pd.index(M)
    ch=[pay[i-j][1]-pay[i-j-1][1] for j in range(3)]
    return M[:7],ch
def nasdd(d):
    i=bisect.bisect_right(nd,d)-1
    mx=max(x[1] for x in nas[:i+1])
    return nas[i][1]/mx-1
hikes=[c for c in changes if c[2]>c[1]]
cuts=[c for c in changes if c[2]<c[1]]
print("HIKES with any of last-3 payroll changes negative (current vintage) or Nasdaq dd<=-20%:")
for d,a,b in hikes:
    M,ch=pay_info(d); dd=nasdd(d)
    if min(ch)<0 or dd<=-0.20 or ch[0]<50:
        # next cut
        nc=next((c for c in cuts if c[0]>d),None)
        g2=asof(dgs2,d2,d); g2f=fwd(dgs2,d2,d,91)
        s=asof(t10,dt10,d); sf=fwd(t10,dt10,d,91)
        bb=asof(baa,db,d); bbf=fwd(baa,db,d,91)
        print(d,f"{a}->{b}","pay",M,[round(x) for x in ch],"nasdq_dd %.0f%%"%(dd*100),
              "nextcut",nc[0] if nc else None,
              "2y",g2 and g2[1],"->3m",g2f and g2f[1],"2s10s",s and s[1],"->",sf and sf[1],"BAA10Y",bb and bb[1],"->",bbf and bbf[1])
print()
print("LAST HIKE -> FIRST CUT intervals:")
for i,(d,a,b) in enumerate(changes):
    if b>a:
        nxt=changes[i+1] if i+1<len(changes) else None
        if nxt and nxt[2]<nxt[1]:
            days=(dt.date.fromisoformat(nxt[0])-dt.date.fromisoformat(d)).days
            print("last hike",d,b,"first cut",nxt[0],"days",days,"months %.1f"%(days/30.44))
