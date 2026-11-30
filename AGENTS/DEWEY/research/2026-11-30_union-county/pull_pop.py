"""Supplementary FDIC population pull (DEWEY 2026-11-30): fields the 11/27 screen files lack.
Usage: python3 -I pull_pop.py <REPDTE> <outdir>. Writes pop-<REPDTE>.json.gz + meta. research-bot/1.0."""
import sys, json, gzip, hashlib, urllib.request, urllib.parse, datetime, os
F = "CERT,NAME,REPDTE,STALP,BKCLASS,ASSET,NIMY,NAGTY,NAGTYPAR,NAGTYGNM,NALNLS,P3ASSET,P9ASSET,LNLSGR,RBC,INVSUORE,INVSUB"
rep, out = sys.argv[1], sys.argv[2]
q = {"filters": f"REPDTE:{rep}", "fields": F, "limit": "10000", "format": "json", "sort_by": "CERT", "sort_order": "ASC"}
url = "https://api.fdic.gov/banks/financials?" + urllib.parse.urlencode(q)
b = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "research-bot/1.0"}), timeout=120).read()
d = json.loads(b)
gzip.open(os.path.join(out, f"pop-{rep}.json.gz"), "wb").write(b)
json.dump({"url": url, "retrieved_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
           "rows": len(d["data"]), "total": d["meta"]["total"], "sha256_payload": hashlib.sha256(b).hexdigest()},
          open(os.path.join(out, f"pop-{rep}-meta.json"), "w"), indent=1)
print(rep, len(d["data"]), d["meta"]["total"])
