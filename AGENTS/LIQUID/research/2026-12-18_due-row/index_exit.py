"""LIQUID 2026-12-18: size the 12/31 exit of CSC Holdings (and Brightspeed, Embarq) from the ICE HY index.
Membership and weights: SPHY holdings as of 12/17 (State Street; fund tracks ICE BofA US High Yield Index, the FRED BAMLH0A0HYM2 index).
Bond spread = yield to maturity on the holdings price (market value / par, treated as clean) less a Treasury of 4.75% (flat; +/-25bp is immaterial here).
NOT ICE OAS. Exit effect on the index = -w (s - S) / (1 - w)."""
import openpyxl, datetime as dt, json, numpy as np, sys
D='AGENTS/LIQUID/research/2026-12-18_due-row/'
R=[r for r in openpyxl.load_workbook(D+'sphy_holdings.xlsx',read_only=True).active.iter_rows(values_only=True)][6:]
R=[r for r in R if isinstance(r[3],(int,float)) and isinstance(r[4],(int,float)) and r[7]=='USD' and 'MONEY MARKET' not in r[0]]
tot=sum(r[3] for r in R); T0=dt.date(2026,12,17); TSY=4.75
def ytm(p,c,mat):
    n=(mat-T0).days/365.25; k=int(np.ceil(n*2)); t=[n-i/2 for i in range(k)][::-1]; acc=c/2*(1-t[0]*2)
    f=lambda y: sum(c/2/(1+y/2)**(2*x) for x in t)+100/(1+y/2)**(2*n)-p-acc
    lo,hi=0.0,5.0
    for _ in range(80):
        m=(lo+hi)/2; lo,hi=(m,hi) if f(m)>0 else (lo,m)
    return lo*100
def rows(key):
    o=[]
    for r in R:
        if key(r):
            m=dt.datetime.strptime(r[8],'%m/%d/%Y').date(); p=r[6]/r[5]*100; y=ytm(p,r[4],m)
            o.append((r[0],r[1],r[3]/tot*100,p,y,(y-TSY)*100))
    return o
S=371.0; C=1354.0
csc=rows(lambda r:r[0].startswith('CSC HOLD'))
for x in csc: print('%-48s %s w %.4f%% px %.2f ytm %.1f spread %.0f'%x)
w=sum(x[2] for x in csc)/100; s=sum(x[2]*x[5] for x in csc)/w/100
print('CSC weight in HY %.3f%%  weighted spread %.0f bp'%(w*100,s), '| contribution %.1f bp'%(w*s))
def ex(w,s,S): return -w*(s-S)/(1-w)
print('HY exit effect as modelled: %.1f bp'%ex(w,s,S))
for cap in (1500,2500,3500): print('  if ICE carries these bonds at %d bp: %.1f'%(cap,ex(w,cap,S)))
# tier shares: HY = wBB*BB + wB*B + wC*CCC on December's fixed basket (12/01 to 12/17 cells)
F=json.load(open(D+'fred_pull.json')); g={k:dict((a,b) for a,b,_ in F[k]) for k in('HY','BB','B','CCC')}
ds=sorted(g['HY']); A=np.array([[g['B'][d]-g['BB'][d],g['CCC'][d]-g['BB'][d]] for d in ds]); y=np.array([g['HY'][d]-g['BB'][d] for d in ds])
b,res,_,_=np.linalg.lstsq(A,y,rcond=None); print('fitted shares B %.3f CCC %.3f, max resid %.2f bp'%(b[0],b[1],abs(y-A@b).max()))
xs={r[1] for r in json.load(open('AGENTS/LIQUID/research/2026-12-16_due-row/xccc_rows_2026-12-15.json'))}
print('SPHY share also in XCCC (Bloomberg CCC, partial): %.2f%%'%(sum(r[3] for r in R if str(r[1])[2:11] in xs)/tot*100))
for wc in (0.07,0.09,0.11,0.13):
    f=w/wc; print('CCC share of HY %.0f%%: CSC is %.1f%% of CCC, CCC exit effect %.0f bp (at 2,500: %.0f)'%(wc*100,f*100,ex(f,s,C),ex(f,2500,C)))
