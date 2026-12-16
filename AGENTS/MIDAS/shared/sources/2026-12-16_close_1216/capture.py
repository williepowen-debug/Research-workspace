"""MIDAS 12/16: one plain request each, client research-bot/1.0; a refusal is the stop (root CLAUDE.md, Blocked sites).
Run before the close for the 12/15 issuer row; run again at the after-close session to refresh."""
import json, urllib.request, datetime, hashlib, pathlib
here = pathlib.Path(__file__).parent
U = {"GLD_issuer_archive.xlsx": "https://api.spdrgoldshares.com/api/v1/historical-archive?exchange=NYSE&lang=en&product=gld",
     "par_real_current_month.csv": "https://home.treasury.gov/resource-center/data-chart-center/interest-rates/current-month/par-real-yield-curve/csv/current-month.csv"}
log = []
for f, u in U.items():
    rec = {"file": f, "url": u, "client": "research-bot/1.0", "requested_utc": datetime.datetime.now(datetime.timezone.utc).isoformat()}
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-bot/1.0"}), timeout=60)
        b = r.read(); (here / f).write_bytes(b)
        rec.update(status=r.status, bytes=len(b), sha256=hashlib.sha256(b).hexdigest())
    except Exception as e:
        rec["error"] = repr(e)
    log.append(rec)
p = here / "access.json"; old = json.loads(p.read_text()) if p.exists() else []
p.write_text(json.dumps(old + log, indent=2)); print(json.dumps(log, indent=2))
