"""2026-12-21: one request to the SPDR GLD issuer historical archive (PRIMARY), client
research-bot/1.0, to read the fund's own 12/18 closing price for the 11/27 -> 12/18 test.
Saves raw bytes; never re-run (record)."""
import datetime, hashlib, json, pathlib, urllib.request
here = pathlib.Path(__file__).resolve().parent
u = "https://api.spdrgoldshares.com/api/v1/historical-archive?exchange=NYSE&lang=en&product=gld"
t0 = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-bot/1.0"}), timeout=60)
raw = r.read()
(here / "GLD_issuer_archive.xlsx").write_bytes(raw)
print(json.dumps({"url": u, "http_status": r.status, "content_type": r.headers.get("Content-Type"),
                  "retrieved": t0, "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()}, indent=1))
