import json,urllib.request
P=[(24.2,49.2),(24.9,49.2),(25.2,49.28),(25.6,49.35),(26.0,49.4)]
W=("2026-12-17T08","2026-12-17T09","2026-12-17T10","2026-12-18T09","2026-12-18T10","2026-12-18T21","2026-12-18T22","2026-12-18T23","2026-12-19T21","2026-12-19T22","2026-12-19T23")
for la,lo in P:
    u=f"https://api.open-meteo.com/v1/forecast?latitude={la}&longitude={lo}&hourly=cloud_cover,cloud_cover_low,cloud_cover_mid,cloud_cover_high&past_days=1&forecast_days=3&timezone=GMT"
    d=json.load(urllib.request.urlopen(u,timeout=30))["hourly"]
    for i,t in enumerate(d["time"]):
        if t[:13] in W: print(f"{la}N {t} total {d['cloud_cover'][i]} low {d['cloud_cover_low'][i]} mid {d['cloud_cover_mid'][i]} high {d['cloud_cover_high'][i]}")
