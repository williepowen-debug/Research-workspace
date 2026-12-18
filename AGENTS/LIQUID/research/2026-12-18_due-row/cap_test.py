"""Does the published spread of a CCC index fund match an uncapped or a capped yield-to-maturity build? (tests index_exit.py's main assumption)"""
import json,re,datetime as dt,numpy as np,openpyxl
D='AGENTS/LIQUID/research/2026-12-18_due-row/'; TSY=4.75
def ytm(p,c,mat,T0):
    n=(mat-T0).days/365.25
    if n<=0.02: return None
    k=int(np.ceil(n*2)); t=np.array([n-i/2 for i in range(k)][::-1]); acc=c/2*(1-t[0]*2)
    f=lambda y: (c/2/(1+y/2)**(2*t)).sum()+100/(1+y/2)**(2*n)-p-acc
    lo,hi=0.0,50.0
    for _ in range(90):
        m=(lo+hi)/2; lo,hi=(m,hi) if f(m)>0 else (lo,m)
    return lo*100
x=json.load(open('AGENTS/LIQUID/research/2026-12-16_due-row/xccc_rows_2026-12-15.json')); T=dt.date(2026,12,15); B=[]
for n,c,p,mv,w in x:
    m=re.search(r'([\d.]+)%\s+(\d\d)/(\d\d)/(\d\d)',n)
    if not m: continue
    y=ytm(p,float(m[1]),dt.date(2000+int(m[4]),int(m[2]),int(m[3])),T)
    if y: B.append((n,c,p,w,(y-TSY)*100))
W=sum(b[3] for b in B); print('XCCC bonds parsed',len(B),'weight',round(W,4))
for cap in (1e9,10000,5000,3000,2000): print('cap',cap,'-> fund spread %.0f  (issuer publishes 1,174 for 12/15)'%(sum(b[3]*min(b[4],cap) for b in B)/W))
med=sorted(B,key=lambda b:-b[4])[:14]
for b in med: print('  %-34s px %.1f w %.4f spread %.0f'%(b[0],b[2],b[3],b[4]))
# SPHY lines that are also in XCCC, 12/17 prices, against FRED CCC 1,354
xs={b[1] for b in B}
R=[r for r in openpyxl.load_workbook(D+'sphy_holdings.xlsx',read_only=True).active.iter_rows(values_only=True)][6:]
Q=[]
for r in R:
    if isinstance(r[3],(int,float)) and isinstance(r[4],(int,float)) and (str(r[1])[2:11] in xs or str(r[0]).startswith('CSC HOLD')):
        y=ytm(r[6]/r[5]*100,r[4],dt.datetime.strptime(r[8],'%m/%d/%Y').date(),dt.date(2026,12,17)); Q.append((r[0],r[3],(y-TSY)*100))
for lab,q in (('with CSC',Q),('without CSC',[a for a in Q if not a[0].startswith('CSC')])):
    w=sum(a[1] for a in q); print('SPHY CCC proxy 12/17',lab,len(q),'w %.2f%%'%w,{('none' if c>1e8 else c):round(sum(a[1]*min(a[2],c) for a in q)/w) for c in (1e9,5000,3000,2000)},'FRED CCC 1,354')
