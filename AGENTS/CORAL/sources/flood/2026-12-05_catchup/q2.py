import json, urllib.request, urllib.parse
UA={"User-Agent":"research-bot/1.0"}
B="https://www.fema.gov/api/open"
def get(path, params):
    url=f"{B}{path}?"+urllib.parse.urlencode(params)
    try:
        with urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=60) as r: return json.load(r)
    except Exception as e: return {"ERR":str(e)}
for path in ("/v2/PublicAssistanceFundedProjectsDetails","/v1/PublicAssistanceFundedProjectsDetails"):
    for dn in (4955,4956,4957):
        p=get(path,{"$filter":f"disasterNumber eq {dn}","$top":100,"$select":"disasterNumber,projectAmount,federalShareObligated,lastObligationDate,lastRefresh"})
        if "ERR" in p: print(path,dn,p["ERR"]); continue
        rr=[v for k,v in p.items() if isinstance(v,list)][0]
        print(path,dn,len(rr),round(sum((r.get("federalShareObligated") or 0) for r in rr),2), max([r.get("lastObligationDate","") for r in rr] or [""]), max([r.get("lastRefresh","") for r in rr] or [""]))
for path in ("/v2/FimaNfipClaims","/v1/FimaNfipClaims"):
    p=get(path,{"$filter":"state eq 'FL' and dateOfLoss ge '2026-11-01'","$top":1000,"$select":"asOfDate,dateOfLoss,amountPaidOnBuildingClaim,amountPaidOnContentsClaim,countyCode"})
    if "ERR" in p: print(path,p["ERR"]); continue
    rr=[v for k,v in p.items() if isinstance(v,list)][0]
    print(path,"n",len(rr),"asOf max",max(r["asOfDate"] for r in rr) if rr else None,"loss max",max(r["dateOfLoss"] for r in rr) if rr else None, "bldg$",round(sum(r.get("amountPaidOnBuildingClaim") or 0 for r in rr),2))
