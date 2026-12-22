"""Rating-bucket fund holdings from SEC NPORT-P: maturities, coupon, price, by rating. A SAMPLE, not the market.
Fund = BondBloxx CCC / B / BB rated USD HY ETFs. yield column = simple YTM solved from price, coupon, maturity (no accrued, no calls)."""
import sys,re,json,collections,datetime as dt
from concurrent.futures import ThreadPoolExecutor
import xml.etree.ElementTree as ET
sys.path.insert(0,"/tmp/claude-1000/s/489905437038/scratchpad"); from sec import g
F={"CCC 26-10":"000100371526004616","B 26-10":"000100371526004612","BB 26-10":"000100371526004626","CCC 26-07":"000100371526003711","CCC 26-04":"000100371526002490"}
def load(a):
    x=ET.fromstring(g(f"https://www.sec.gov/Archives/edgar/data/1879238/{a}/primary_doc.xml")); n={"n":x.tag.split("}")[0][1:]}
    asof=dt.date.fromisoformat(x.find(".//n:repPdDate",n).text); R=[]
    for s in x.iterfind(".//n:invstOrSec",n):
        t=lambda k:(s.find(f".//n:{k}",n).text if s.find(f".//n:{k}",n) is not None else None)
        if t("maturityDt") is None or t("units")!="PA": continue
        b,v=float(t("balance")),float(t("valUSD"))
        if b<=0: continue
        R.append(dict(name=t("name"),cusip=t("cusip"),title=t("title"),par=b,val=v,px=100*v/b,mat=dt.date.fromisoformat(t("maturityDt")),cpn=float(t("annualizedRt")or 0),dflt=t("isDefault"),pik=t("isPaidKind"),arr=t("areIntrstPmntsInArrs")))
    return asof,R
def ytm(p,c,T):
    lo,hi=-.5,3.
    for _ in range(80):
        y=(lo+hi)/2; k=max(1,round(T*2)); d=T/k
        pv=sum(c*d/(1+y/2)**(2*d*(i+1)) for i in range(k))+100/(1+y/2)**(2*T)
        lo,hi=(y,hi) if pv>p else (lo,y)
    return 100*y
w=lambda R,k:sum(r["par"]*r[k] for r in R)/sum(r["par"] for r in R)
with ThreadPoolExecutor(3) as p: D=dict(zip(F,p.map(load,F.values())))
for k,(asof,R) in D.items():
    tot=sum(r["par"] for r in R); print(f"\n## {k} as of {asof}: {len(R)} bonds, {len({r['name'] for r in R})} issuers, par ${tot/1e6:.1f}M, coupon {w(R,'cpn'):.2f}, price {w(R,'px'):.1f}; default-flag {sum(r['dflt']=='Y' for r in R)}, PIK {sum(r['pik']=='Y' for r in R)} ({100*sum(r['par'] for r in R if r['pik']=='Y')/tot:.1f}% par), below 80: {100*sum(r['par'] for r in R if r['px']<80)/tot:.1f}% par, below 70: {100*sum(r['par'] for r in R if r['px']<70)/tot:.1f}%")
    for y in range(2026,2032):
        q=[r for r in R if r["mat"].year==y]
        if q:
            for r in q: r["y"]=ytm(r["px"],r["cpn"],max((r["mat"]-asof).days/365.25,.08))
            ys=sorted((r["y"],r["par"]) for r in q); c=0; h=sum(r["par"] for r in q)/2
            for a,b in ys:
                c+=b
                if c>=h: med=a;break
            print(f"{y}: {100*sum(r['par'] for r in q)/tot:5.1f}% par n={len(q):3d} coupon {w(q,'cpn'):.2f} price {w(q,'px'):.1f} par-median YTM {med:.1f} ; <80: {100*sum(r['par'] for r in q if r['px']<80)/sum(r['par'] for r in q):.0f}%")
asof,R=D["CCC 26-10"]
print("\n## CCC fund, matures through 12/2028, by price"); 
for r in sorted((r for r in R if r["mat"].year<=2028),key=lambda r:r["px"]): print(f"{r['px']:6.1f} {r['cpn']:6.3f} {r['mat']} pik={r['pik']} dflt={r['dflt']} {100*r['par']/sum(q['par'] for q in R):.2f}% {r['cusip']} {r['name']}")
old=D["CCC 26-04"][1]; now={r["cusip"]:r for r in R}; bb={r["cusip"] for r in D["B 26-10"][1]}
print("\n## CCC fund 4/30 holdings maturing through 2028: where at 10/31")
q=[r for r in old if r["mat"].year<=2028]; c=collections.Counter()
for r in q:
    s="still held" if r["cusip"] in now else "in B fund" if r["cusip"] in bb else "gone"; c[s]+=1; r["s"]=s
print(len(q),c); print([(r["name"],str(r["mat"]),round(r["px"],1)) for r in q if r["s"]!="still held"])
json.dump([{**r,"mat":str(r["mat"])} for r in R],open("ccc_fund_2026-10-31.json","w"),indent=0)
