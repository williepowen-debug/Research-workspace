import json, urllib.request, datetime as dt, calendar
rows=[]
for (a,b) in [("2021-07-28","2022-12-31"),("2023-01-01","2024-06-30"),("2024-07-01","2025-06-30"),("2025-07-01","2026-11-30")]:
    u=f"https://markets.newyorkfed.org/api/rp/results/search.json?startDate={a}&endDate={b}"
    d=json.load(urllib.request.urlopen(u,timeout=60))
    for o in d.get("repo",{}).get("operations",[]):
        if o.get("operationType")!="Repo": continue
        det={x["securityType"]:x.get("amtAccepted") or 0 for x in o.get("details",[])}
        rows.append((o["operationDate"],o.get("releaseTime"),o.get("totalAmtAccepted") or 0,det.get("Treasury",0),det.get("Agency",0),det.get("Mortgage-Backed",0)))
rows=sorted(set(rows))
print("ops",len(rows),"from",rows[0][0],"to",rows[-1][0])
def me(d):
    d=dt.date.fromisoformat(d); last=calendar.monthrange(d.year,d.month)[1]
    # last business day of month or first business day after
    e=dt.date(d.year,d.month,last)
    while e.weekday()>=5: e-=dt.timedelta(1)
    return d==e
big=[r for r in rows if r[2]>=5e9]
print("ops with >= $5B accepted:",len(big))
for r in big:
    sh=r[5]/r[2]
    print(f"{r[0]} {r[1]} total {r[2]/1e9:6.2f}B  Tsy {r[3]/1e9:6.2f} Agy {r[4]/1e9:5.2f} MBS {r[5]/1e9:6.2f}  MBS% {sh*100:5.1f}  {'MONTH-END' if me(r[0]) else ''}")
mbs=[r for r in rows if r[5]>=1e9]
print("\nops with MBS >= $1B:",len(mbs))
for r in mbs: print(f"{r[0]} {r[1]} total {r[2]/1e9:6.2f}B MBS {r[5]/1e9:6.2f} ({r[5]/r[2]*100:5.1f}%) {'MONTH-END' if me(r[0]) else ''}")
