import json, urllib.request, urllib.parse, sys, datetime
UA={"User-Agent":"research-bot/1.0"}
B="https://www.fema.gov/api/open"
def get(path, params):
    url=f"{B}{path}?"+urllib.parse.urlencode(params)
    with urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=60) as r: return json.load(r)
out={}
d=get("/v2/DisasterDeclarationsSummaries",{"$filter":"state eq 'FL' and declarationDate ge '2026-10-01T00:00:00.000Z'","$top":1000,"$select":"disasterNumber,declarationType,designatedArea,ihProgramDeclared,iaProgramDeclared,paProgramDeclared,hmProgramDeclared,declarationDate,lastRefresh"})
k=list(d.keys()); rows=[v for kk,v in d.items() if isinstance(v,list)][0]
from collections import defaultdict
agg=defaultdict(lambda:[0,0,0,set()])
for r in rows:
    a=agg[r["disasterNumber"]]; a[0]+=1; a[1]+=int(r["ihProgramDeclared"]); a[2]+=int(r["hmProgramDeclared"]); a[3].add(r["lastRefresh"][:16])
    if r["disasterNumber"] in (4956,4957) and r["ihProgramDeclared"]: print("IH",r["disasterNumber"],r["designatedArea"])
for k2,v in sorted(agg.items()): print("DECL",k2,"rows",v[0],"IH",v[1],"HM",v[2],"refresh",sorted(v[3]))
for dn in (4956,4957):
    tot=0;n=0;skip=0;insp=0;fd=0;fi=0
    while True:
        p=get("/v2/IndividualsAndHouseholdsProgramValidRegistrations",{"$filter":f"disasterNumber eq {dn}","$top":10000,"$skip":skip,"$select":"ihpAmount,ihpReferral,ihpEligible,inspnIssued,inspnReturned,floodDamage,floodInsurance,damagedCity,county"})
        rr=[v for kk,v in p.items() if isinstance(v,list)][0]
        for r in rr:
            n+=1; tot+=(r.get("ihpAmount") or 0); insp+=int(bool(r.get("inspnReturned"))); fd+=int(bool(r.get("floodDamage"))); fi+=int(bool(r.get("floodInsurance")))
        if len(rr)<10000: break
        skip+=10000
    print("IHP",dn,"regs",n,"ihp$",round(tot,2),"inspReturned",insp,"floodDamage",fd,"floodIns",fi)
for dn in (4956,4957):
    p=get("/v1/PublicAssistanceFundedProjectsDetails",{"$filter":f"disasterNumber eq {dn}","$top":100})
    rr=[v for kk,v in p.items() if isinstance(v,list)][0]
    print("PA",dn,len(rr),sum((r.get("federalShareObligated") or 0) for r in rr))
p=get("/v2/FimaNfipClaims",{"$filter":"state eq 'FL' and dateOfLoss ge '2026-11-01'","$top":1,"$inlinecount":"allpages","$orderby":"asOfDate desc","$select":"asOfDate,dateOfLoss"})
print("NFIPv2", p.get("metadata",{}).get("count"), [v for kk,v in p.items() if isinstance(v,list)][0][:1])
