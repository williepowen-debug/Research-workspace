"""Rank the 2026-12-22 10Y-20Y offer in the nominal buyback history (FiscalData)."""
import json, urllib.request, time
B="https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/"
def get(p):
    r=urllib.request.Request(B+p+f"&page[size]=10000&_={int(time.time())}".replace("[","%5B").replace("]","%5D"),headers={"User-Agent":"Mozilla/5.0"})
    return json.load(urllib.request.urlopen(r,timeout=40))["data"]
ops=get("buybacks_operations?sort=operation_date")
print("fields",list(ops[-1])); print("latest",json.dumps(ops[-1]))
f=lambda x: float(x) if x not in (None,"null","") else None
off=[k for k in ops[0] if "offer" in k and "amt" in k or k=="total_par_amt_submitted"]
acc=[k for k in ops[0] if "accepted" in k and "amt" in k]
print(off,acc)
nom=[o for o in ops if o["security_type"].startswith("Nominal") and f(o[off[0]]) is not None]
print("nominal ops",len(nom),nom[0]["operation_date"],nom[-1]["operation_date"])
for o in sorted(nom,key=lambda o:-f(o[off[0]]))[:6]: print(o["operation_date"],o["maturity_bucket"],f(o[off[0]])/1e9)
print("10-20Y:")
for o in nom:
    if o["maturity_bucket"].startswith("10Y"): print(o["operation_date"],f(o[off[0]])/1e9,f(o[acc[0]])/1e9)
det=get("buybacks_security_details?filter=operation_date:gte:2026-09-01")
print("detail fields",list(det[0]))
for d in det:
    if d.get("cusip_nbr")=="912810TK4" and f(d.get("par_amt_accepted")): print("TK4",json.dumps(d))
    if d["operation_date"]=="2026-12-22" and f(d.get("par_amt_accepted")): print(json.dumps(d))
