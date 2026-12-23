"""Rate split on listed junk-rated companies. Spec: COMPANY_TEST_SPEC.md. Input fin.json from company_xbrl.py."""
import json,sys,collections,datetime as dt
C=json.load(open("/tmp/claude-1000/s/489905437038/scratchpad/fin.json" if not __import__("os").path.exists("company_fin.json") else "company_fin.json")); NEW={"BB":6.96,"B":8.82,"CCC":11.0}; STR={"BB":6.96,"B":8.82,"CCC":18.2}
drop=collections.Counter(); R=[]
for d in C:
    if "err" in d: drop["no data"]+=1; continue
    sic=int(d["sic"] or 0)
    if 6000<=sic<6500 or sic in(6770,6199): drop["lender/insurer/broker"]+=1; d["why"]="fin"; continue
    fr=lambda k:d.get(k) and d[k][1]>="2026-06-01"
    d["fb"]=[]
    if not fr("int") and fr("ip"): d["int"]=d["ip"]; d["fb"].append("interest paid used")
    if not fr("op") and fr("pti") and fr("int"): d["op"]=[d["pti"][0]+abs(d["int"][0]),d["pti"][1],"pretax+interest"]; d["fb"].append("pretax plus interest used")
    if not fr("int") : drop["no current interest"]+=1; d["why"]="int"; continue
    if not d.get("debt") or d["debt"][1]<"2025-12-01": drop["no current debt"]+=1; d["why"]="debt"; continue
    if not d.get("mt") or not d["mt"]["InYearTwo"]: drop["no maturity table"]+=1; d["why"]="mt"; continue
    if not(fr("op") and fr("da")) : drop["no operating income or depreciation"]+=1; d["why"]="op"; continue
    I=abs(d["int"][0]); debt=d["debt"][0]; due=0
    for n,k in enumerate(("InNextTwelveMonths","InYearTwo","InYearThree","InYearFour","InYearFive"),1):
        x=d["mt"][k]
        if x and x[1]>="2025-06-01":
            e=dt.date.fromisoformat(x[1]); y=e.year+n
            if 2027<=y<=2029: due+=x[0]
    old=100*I/debt if debt else 99
    if not 2.5<=old<=16: drop["old rate implausible, check by hand"]+=1; d["why"]=f"rate {old:.1f}"; continue
    if due<=0: drop["maturity table reads zero though a bond is due"]+=1; d["why"]="mt0"; continue
    due=min(due,debt); cx=d["cx"][0] if d.get("cx") else 0
    e=d["op"][0]+d["da"][0]-cx; c2=(d["cfo"][0]+(d["ip"][0] if d.get("ip") else I)-cx) if d.get("cfo") else None
    add=lambda N:due*max(0,N[d["tier"]]-old)/100
    R.append(dict(n=d["name"][:30],t=d["tick"],tier=d["tier"],reit=sic==6798,cik=d["cik"],debt=debt/1e6,due=due/1e6,old=old,I=I/1e6,e=e/1e6,c2=c2/1e6 if c2 is not None else None,a=add(NEW)/1e6,s=add(STR)/1e6,o=e/I,nw=e/(I+add(NEW)),st=e/(I+add(STR)),o2=c2/I if c2 is not None else None,n2=c2/(I+add(NEW)) if c2 is not None else None,cash=(d["cash"][0]/1e6 if d.get("cash") else None),end=d["int"][1],fbk=d["fb"],opend=d["op"][1],minpx=min(b[2] for b in d["bonds"]),fb=min(b[0] for b in d["bonds"])))
json.dump(R,open("company_split.json","w"),indent=0)
print("mapped companies",len(C),"tested",len(R),"dropped",dict(drop))
G=lambda r,k1="o",k2="nw":"weak" if r[k1]<1 else "rate" if r[k2]<1 else "pass"
print(f"{'tier':5}{'n':>4} fail now | rate alone | pass   (median cover old -> new)   added cost $B")
import statistics as st
for t in("CCC","B","BB","ALL"):
    q=[r for r in R if t in(r["tier"],"ALL")]; c=collections.Counter(G(r) for r in q); s=collections.Counter(G(r,"o","st") for r in q)
    print(f"{t:5}{len(q):4} {c['weak']:4} {c['rate']:8} {c['pass']:8}   {st.median(r['o'] for r in q):.2f} -> {st.median(r['nw'] for r in q):.2f}  stress rate-alone {s['rate']}  add {sum(r['a'] for r in q)/1e3:.2f} debt fail-now {sum(r['debt'] for r in q if G(r)=='weak')/1e3:.0f} rate {sum(r['debt'] for r in q if G(r)=='rate')/1e3:.0f} all {sum(r['debt'] for r in q)/1e3:.0f}")
def show(q):
    print("tick tier name | debt due27-29 old% | cover old->new (stress) | cash-check old->new | cash, low px")
    for r in q: print(f"{r['t']:6}{r['tier']:4}{r['n']:30} {r['debt']:7.0f} {r['due']:6.0f} {r['old']:5.1f} | {r['o']:5.2f} {r['nw']:5.2f} ({r['st']:.2f}) | {r['o2'] if r['o2'] is None else round(r['o2'],2)} {r['n2'] if r['n2'] is None else round(r['n2'],2)} | {r['cash'] and round(r['cash'])} {r['minpx']} {'REIT' if r['reit'] else ''} {";".join(r["fbk"])}")
F=lambda r:None if r["o2"] is None else (G(r),"weak" if r["o2"]<1 else "rate" if r["n2"]<1 else "pass")
print("\nBOTH MEASURES (first, second):",{t:dict(collections.Counter(F(r) for r in R if t in(r["tier"],"ALL"))) for t in("CCC","B","BB","ALL")})
for t in("CCC","B","BB","ALL"):
    q=[r for r in R if t in(r["tier"],"ALL") and r["o2"] is not None]; print(t,"second measure alone: weak",sum(r["o2"]<1 for r in q),"rate",sum(r["o2"]>=1>r["n2"] for r in q),"of",len(q),"median %.2f -> %.2f"%(st.median(r["o2"] for r in q),st.median(r["n2"] for r in q)))
print("\n## RATE ALONE ON THE SECOND MEASURE ONLY"); 
SH=[r for r in R if r["o2"] is not None and r["o2"]>=1>r["n2"] and G(r)!="rate"]
print("\n## RATE ALONE"); show(sorted((r for r in R if G(r)=="rate"),key=lambda r:r["nw"]))
print("\n## RATE ALONE ONLY AT 18.2% STRESS"); show(sorted((r for r in R if G(r)=="pass" and r["st"]<1),key=lambda r:r["st"]))
print("\n## NARROW PASS at new rate (1.0 to 1.3)"); show(sorted((r for r in R if G(r)=="pass" and r["st"]>=1 and r["nw"]<1.3),key=lambda r:r["nw"]))
print("\n## SECOND MEASURE RATE-ONLY"); show(SH)
print("\n## FAIL NOW ON BOTH"); show(sorted((r for r in R if G(r)=="weak" and r["o2"] is not None and r["o2"]<1),key=lambda r:-r["due"]))
print("\n## dropped CCC/B:",[(d.get("tick"),d["tier"],d.get("why","err")) for d in C if ("why" in d or "err" in d) and d["tier"]!="BB" and d.get("why")!="fin"])
