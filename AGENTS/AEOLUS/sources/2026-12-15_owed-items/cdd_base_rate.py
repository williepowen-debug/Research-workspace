import datetime as D,statistics as S,urllib.request,os
N={'1':'NewEng','2':'MidAtl','3':'ENC','4':'WNC','5':'SAtl','6':'ESC','7':'WSC','8':'Mtn','9':'Pac','CONUS':'CONUS'}
X={}
for y in range(1981,2027):
    L=[l.strip().split('|') for l in open(f'cdd/{y}.txt') if '|' in l]
    if not L: print('no data',y); continue
    h=[c for c in L[0][1:] if c]
    for r in L[1:]:
        for d,v in zip(h,r[1:]):
            if v.strip() and float(v)>=0: X[(r[0].strip(),d)]=float(v)
def tot(k,y,a,b):
    d=D.date(y,*a);e=D.date(y,*b);t=0;n=0
    while d<=e:
        v=X.get((k,d.strftime('%Y%m%d')));
        if v is not None:t+=v;n+=1
        d+=D.timedelta(1)
    return t if n>=((e-D.date(y,*a)).days+1)*.97 else None
oni={}
for l in urllib.request.urlopen('https://www.cpc.ncep.noaa.gov/data/indices/oni.ascii.txt',timeout=60).read().decode().splitlines()[1:]:
    p=l.split(); oni[(p[0],int(p[1]))]=float(p[3])
for k in ('CONUS','2','3','5','7'):
    T={y:tot(k,y,(6,1),(8,31)) for y in range(1981,2027)}
    nm=S.mean(T[y] for y in range(1991,2021)); A={y:100*(t/nm-1) for y,t in T.items() if t}
    v=sorted(A.values()); q=lambda p:v[int(p*(len(v)-1))]
    print(N[k],'JJA normal',round(nm),'n',len(v),'min/med/max %.1f %.1f %.1f'%(v[0],q(.5),v[-1]),'| >=10:',sum(x>=10 for x in v),'>=20:',sum(x>=20 for x in v),'>=30:',sum(x>=30 for x in v),'| last15 mean %.1f'%S.mean(A[y] for y in range(2012,2027) if y in A),'2026 %.1f'%A.get(2026,float('nan')))
    # 30d windows ending Jun30-Sep15 vs same-window normal
    R={}
    for y in range(1981,2027):
        b=None
        e=D.date(y,6,30)
        while e<=D.date(y,9,15):
            s=e-D.timedelta(29); w=[X.get((k,(s+D.timedelta(i)).strftime('%Y%m%d'))) for i in range(30)]
            if None not in w: R[(y,e.month,e.day)]=sum(w)
            e+=D.timedelta(1)
    W={}
    for (y,m,d),t in R.items(): W.setdefault((m,d),{})[y]=t
    nrm={md:S.mean(v[y] for y in range(1991,2021) if y in v) for md,v in W.items()}
    mx={}
    for (y,m,d),t in R.items(): mx[y]=max(mx.get(y,-99),100*(t/nrm[(m,d)]-1))
    print('   30d best window: years >=10/15/20/25/30%:',[sum(x>=c for x in mx.values()) for c in (10,15,20,25,30)],'of',len(mx),'| since 2010:',[sum(x>=c for y,x in mx.items() if y>=2010) for c in (10,15,20,25,30)],'of',sum(y>=2010 for y in mx))
    g={'postElNino(prev DJF>=1.5)':[],'postElNino(>=0.5)':[],'postLaNina(<=-0.5)':[],'neutral':[]}
    for y in A:
        o=oni.get(('DJF',y));
        if o is None: continue
        if o>=1.5:g['postElNino(prev DJF>=1.5)'].append((y,round(A[y],1)))
        if o>=.5:g['postElNino(>=0.5)'].append(A[y])
        elif o<=-.5:g['postLaNina(<=-0.5)'].append(A[y])
        else:g['neutral'].append(A[y])
    print('   strong:',g['postElNino(prev DJF>=1.5)'],'medians EN %.1f LN %.1f N %.1f'%tuple(S.median(g[x]) for x in ('postElNino(>=0.5)','postLaNina(<=-0.5)','neutral')))
print('=== CONUS by window range')
k='CONUS'
for lo,hi in (((6,30),(9,15)),((7,15),(8,31))):
    R={}
    for y in range(1981,2027):
        e=D.date(y,*lo)
        while e<=D.date(y,*hi):
            s=e-D.timedelta(29); w=[X.get((k,(s+D.timedelta(i)).strftime('%Y%m%d'))) for i in range(30)]
            if None not in w:R[(y,e.month,e.day)]=sum(w)
            e+=D.timedelta(1)
    W={}
    for (y,m,d),t in R.items():W.setdefault((m,d),{})[y]=t
    mx={}
    for (y,m,d),t in R.items():
        v=100*(t/S.mean(W[(m,d)][z] for z in range(1991,2021))-1)
        if v>mx.get(y,(-99,))[0]: mx[y]=(v,f'{m}/{d}')
    for c in (10,15,20): print(lo,hi,c,sorted(y for y in mx if mx[y][0]>=c))
    print('2026',mx[2026],'2025',mx[2025])
