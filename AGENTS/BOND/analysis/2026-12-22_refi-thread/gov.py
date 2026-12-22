"""Treasury refinancing: marketable notes/bonds maturing by quarter, coupon vs 12/22 par curve; average rates; bills."""
import json,urllib.request,urllib.parse,collections,datetime as dt
B="https://api.fiscaldata.treasury.gov/services/api/fiscal_service/"
def get(e,**p):
    u=B+e+"?"+urllib.parse.urlencode({k.replace("_sz","[size]"):v for k,v in p.items()},safe=":,[]-")
    return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=50))
E="v1/debt/mspd/mspd_table_3_market"
last=get(E,sort="-record_date",page_sz=1)["data"][0]["record_date"]
j=get(E,filter=f"record_date:eq:{last}",page_sz=5000); d=j["data"]
print("MSPD",last,len(d),"of",j["meta"]["total-count"],"fields",list(d[0]))
f=lambda x: float(x) if x not in(None,"null","") else 0.0
tot=collections.Counter(); q=collections.defaultdict(lambda:[0.0,0.0]); y=collections.defaultdict(lambda:[0,0]); low=collections.Counter()
seen=0
for r in d:
    m=r["maturity_date"]
    if m in(None,"null","") or r["security_class2_desc"] in("null",None) : continue
    c=r["security_class1_desc"]
    if "Total" in c or "Federal Financing" in c: continue
    amt=(f(r["issued_amt"])+f(r["redeemed_amt"])+f(r["inflation_adj_amt"]))/1000
    tot[c]+=amt
    if c in("Notes","Bonds"):
        k=f"{m[:4]}Q{(int(m[5:7])-1)//3+1}"; cp=f(r["interest_rate_pct"])
        q[k][0]+=amt; q[k][1]+=amt*cp; y[m[:4]][0]+=amt; y[m[:4]][1]+=amt*cp
        if cp<=2: low[m[:4]]+=amt
print({k:round(v,1) for k,v in tot.items()},"sum $B",round(sum(tot.values()),1))
for k in sorted(q)[:14]: print(k,f"${q[k][0]:.0f}B wtd coupon {q[k][1]/q[k][0]:.2f}%")
for k in("2026","2027","2028","2029","2030"): print(k,f"${y[k][0]:.0f}B coupon {y[k][1]/y[k][0]:.2f}% ; coupon<=2%: ${low[k]:.0f}B ; extra cost at 4.86%: ${y[k][0]*(4.86-y[k][1]/y[k][0])/100:.1f}B/yr")
R="v2/accounting/od/avg_interest_rates"
a=get(R,sort="-record_date",page_sz=400)["data"]; ds=sorted({r["record_date"] for r in a})
for D in(ds[-1],ds[0]):
    print(D,{r["security_desc"]:r["avg_interest_rate_amt"] for r in a if r["record_date"]==D and r["security_desc"] in("Treasury Bills","Treasury Notes","Treasury Bonds","Total Marketable")})
for D in("2021-12-31","2024-11-30","2025-11-30"):
    print(D,[(r["security_desc"],r["avg_interest_rate_amt"]) for r in get(R,filter=f"record_date:eq:{D}",page_sz=50)["data"] if r["security_desc"]=="Total Marketable"])
