"""N2: DIS short interest history from FINRA's public consolidated short interest dataset (no account)."""
import json, sys, urllib.request, csv
URL = "https://api.finra.org/data/group/otcMarket/name/consolidatedShortInterest"
body = {"compareFilters": [{"compareType": "equal", "fieldName": "symbolCode", "fieldValue": "DIS"}],
        "dateRangeFilters": [{"fieldName": "settlementDate", "startDate": "2025-11-01", "endDate": "2026-12-31"}],
        "limit": 200}
req = urllib.request.Request(URL, data=json.dumps(body).encode(), method="POST",
      headers={"Content-Type": "application/json", "Accept": "application/json",
               "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"})
with urllib.request.urlopen(req, timeout=60) as r:
    status = r.status
    rows = json.loads(r.read().decode())
print("HTTP", status, "rows", len(rows))
rows.sort(key=lambda x: x["settlementDate"])
keys = ["settlementDate", "currentShortPositionQuantity", "previousShortPositionQuantity", "changePercent", "averageDailyVolumeQuantity", "daysToCoverQuantity", "marketClassCode"]
with open("raw_n2_finra_short_interest.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(keys)
    for x in rows:
        w.writerow([x.get(k) for k in keys])
        print([x.get(k) for k in keys])
