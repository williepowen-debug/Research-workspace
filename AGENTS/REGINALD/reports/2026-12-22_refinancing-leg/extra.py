import sys;sys.path.insert(0,'/home/willi/Research-workspace/AGENTS/REGINALD/reports/2026-12-22_refinancing-leg')
from refi_bulk import *
Q2=["06302025","09302025","12312025","03312026","06302026","09302026"]
D={q:load("ffiec/"+q) for q in Q2};N,C=D["09302026"]
reg=[k for k,r in C.items() if 10e6<=g(r,"2170")<=250e6];m=[k for k in reg if all(k in D[q][1] and g(D[q][1][k],"2170")>0 for q in Q2)]
big=[k for k,r in C.items() if g(r,"2170")>250e6];sm=[k for k,r in C.items() if 1e6<=g(r,"2170")<10e6]
TD="HK07 HK08 HK09 HK10 HK12 HK13 HK14 HK15".split()
print("QUARTERLY COSTS regional matched",len(m))
for a,b in zip(Q2,Q2[1:]):
    pr=None if b=="03312026" else a
    f=lambda *i:sum(ytd(D[b][1][k],D[pr][1][k] if pr else None,*i) for k in m)
    av=lambda *i:sum((g(D[a][1][k],*i)+g(D[b][1][k],*i))/2 for k in m)
    print(b,f"deposit {f('4508','0093','HK03','HK04','4172')*4/av('2200'):.3%} time {f('HK03','HK04')*4/av(*TD):.3%} totint/assets {f('4073')*4/av('2170'):.3%} NII/assets {(f('4107')-f('4073'))*4/av('2170'):.3%} NCO CRE $M {sum(ytd(D[b][1][k],D[pr][1][k] if pr else None,'C891','C893','3588','C897') for k in m)/1e3:.0f}")
for lab,S in(("regional 10-250B",reg),(">250B",big),("1-10B",sm)):
    for q in("09302025","12312025","06302026","09302026"):
        K=[k for k in S if k in D[q][1]];R=[D[q][1][k] for k in K]
        cr=sum(map(CRE,R));print(lab,q,len(K),f"CRE {cr/1e6:.0f}B troubled {sum(map(TR,R))/cr:.2%} mod {sum(map(MOD,R))/cr:.2%} NA {sum(map(NA,R))/cr:.2%}; matures<=1y/loans {sum(g(r,'A247') for r in R)/sum(g(r,'2122') for r in R):.1%}; 3m-3y ${sum(g(r,'A571','A572') for r in R)/1e6:.0f}B; FHLB {sum(g(r,'F055','F056','F057','F058') for r in R)/1e6:.0f}B")
# breadth
def br(f,a,b,S=None):
    S=S or [k for k in m if CRE(C[k])>=1e6]
    x=[(f(D[b][1][k])/CRE(D[b][1][k])-f(D[a][1][k])/CRE(D[a][1][k])) for k in S if CRE(D[a][1][k])>0];x.sort()
    return len(x),sum(v>0.0005 for v in x),sum(v<-0.0005 for v in x),x[len(x)//2]
for a in("09302025","12312025","06302026"):
    print("breadth TROUBLED",a,"->9/30/26",br(TR,a,"09302026"),"MOD",br(MOD,a,"09302026"),"NA",br(NA,a,"09302026"))
print("largest YoY rises, CRE>=1B");x=sorted(((TR(C[k])/CRE(C[k])-TR(D['09302025'][1][k])/CRE(D['09302025'][1][k])),k) for k in m if CRE(C[k])>=1e6 and CRE(D['09302025'][1][k])>0)
for v,k in x[::-1][:15]: r=C[k];p=D['09302025'][1][k];j=D['06302026'][1][k];print(N[k][0],f"{v:+.2%} now {TR(r)/CRE(r):.2%} $M NA {NA(p)/1e3:.0f}>{NA(j)/1e3:.0f}>{NA(r)/1e3:.0f} mod {MOD(p)/1e3:.0f}>{MOD(j)/1e3:.0f}>{MOD(r)/1e3:.0f} CRE {CRE(p)/1e6:.1f}>{CRE(r)/1e6:.1f} assets {g(p,'2170')/1e6:.0f}>{g(r,'2170')/1e6:.0f}")
print("falls",[(N[k][0][:20],f"{v:+.2%}") for v,k in x[:12]])
exF=[k for k in m if k!="694904"]
for q in Q2: R=[D[q][1][k] for k in exF];print("ex-Flagstar",q,f"{sum(map(TR,R))/sum(map(CRE,R)):.3%} {sum(map(TR,R))/1e6:.2f}B")
for k,l in(("2652092","EagleBank"),("3524466","PFBC?"),("694904","FLG"),("494261","BANC"),("229801","VLY"),("1929247","SSB")):
    for q in Q2:
        r=D[q][1].get(k)
        if r: print(l,q,N.get(k,('?',))[0],f"assets {g(r,'2170')/1e6:.1f} CRE {CRE(r)/1e6:.2f} troubled {TR(r)/CRE(r):.2%} NA {NA(r)/1e3:.0f} 90 {P90(r)/1e3:.0f} mod {MOD(r)/1e3:.0f} 30-89 {P30(r)/1e3:.0f} | C&I mod {g(r,'K256')/1e3:.0f}")
print([ (k,v[0]) for k,v in N.items() if "PREFERRED" in v[0] or "AXOS" in v[0]])
# >=1B banks same basis top
S=sorted((k for k in sm if CRE(C[k])>=1e6),key=lambda k:-TR(C[k])/CRE(C[k]))
print("banks $1-10B with CRE>=1B:",len(S));[print(N[k][0],f"{g(C[k],'2170')/1e6:.1f}B CRE {CRE(C[k])/1e6:.2f} troubled {TR(C[k])/CRE(C[k]):.2%} NA {NA(C[k])/1e3:.0f} mod {MOD(C[k])/1e3:.0f} 90 {P90(C[k])/1e3:.0f} CRE/RBC {CRE(C[k])/C[k].get('RCOA3792',9e9):.0%}") for k in S[:12]]
