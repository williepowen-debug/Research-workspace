"""MIDAS file sweep 2026-12-15 (Will's own window): one plain request each, client research-bot/1.0; a refusal is the stop."""
import json, urllib.request, datetime, hashlib, pathlib
here = pathlib.Path(__file__).parent
U = {"GLD_issuer_archive.xlsx": "https://api.spdrgoldshares.com/api/v1/historical-archive?exchange=NYSE&lang=en&product=gld",
     "safe_reserves_2026.html": "https://www.safe.gov.cn/safe/2026/0206/27116.html",
     "par_real_current_month.csv": "https://home.treasury.gov/resource-center/data-chart-center/interest-rates/current-month/par-real-yield-curve/csv/current-month.csv"}
log = []
for f, u in U.items():
    rec = {"file": f, "url": u, "client": "research-bot/1.0", "requested_utc": datetime.datetime.now(datetime.timezone.utc).isoformat()}
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-bot/1.0"}), timeout=60)
        b = r.read(); (here / f).write_bytes(b)
        rec.update(status=r.status, type=r.headers.get("Content-Type"), bytes=len(b), sha256=hashlib.sha256(b).hexdigest())
    except Exception as e:
        rec["error"] = repr(e)
    log.append(rec)
(here / "access.json").write_text(json.dumps(log, indent=2)); print(json.dumps(log, indent=2))
