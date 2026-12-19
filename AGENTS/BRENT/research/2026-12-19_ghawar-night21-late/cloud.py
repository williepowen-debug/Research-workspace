"""Modeled cloud (Open-Meteo) at five Ghawar points, 21-23Z on DATE. Usage: python3 -I cloud.py <YYYY-MM-DD>"""
import json,sys,urllib.request
P=[(24.2,49.2),(24.9,49.2),(25.2,49.28),(25.6,49.35),(26.0,49.4)]; D=sys.argv[1]
for la,lo in P:
    u=f"https://api.open-meteo.com/v1/forecast?latitude={la}&longitude={lo}&hourly=cloud_cover,cloud_cover_low,cloud_cover_mid,cloud_cover_high&past_days=2&forecast_days=3&timezone=GMT"
    d=json.load(urllib.request.urlopen(u,timeout=30))["hourly"]
    for i,t in enumerate(d["time"]):
        if t[:10]==D and t[11:13] in ("21","22","23"): print(f"{la}N {t} total {d['cloud_cover'][i]} low {d['cloud_cover_low'][i]} mid {d['cloud_cover_mid'][i]} high {d['cloud_cover_high'][i]}")
