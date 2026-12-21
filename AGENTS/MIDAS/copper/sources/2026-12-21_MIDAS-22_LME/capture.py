"""MIDAS-22 grade capture, 2026-12-21. One request to the Westmetall LME copper stock table
(the series the letter names), client research-bot/1.0 (desk practice). Saves raw HTML,
sha256 and retrieval stamp; parses with metals_watch's own table parser. Record: never re-run."""
import datetime, hashlib, json, pathlib, sys, urllib.request
here = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(here.parents[2]))
import metals_watch as mw
t0 = datetime.datetime.now().astimezone()
req = urllib.request.Request(mw.WESTMETALL_CU_URL, headers={"User-Agent": "research-bot/1.0"})
with urllib.request.urlopen(req, timeout=30) as r:
    status = r.status; raw = r.read()
t1 = datetime.datetime.now().astimezone()
(here / "westmetall_LME_Cu_stock.html").write_bytes(raw)
rows = mw._parse_westmetall_table(raw.decode("utf-8", "replace"))
rows.sort()
tail = [(d.strftime("%Y-%m-%d"), v) for d, v in rows[-8:]]
target = [v for d, v in rows if d.strftime("%Y-%m-%d") == "2026-12-18"]
out = {"url": mw.WESTMETALL_CU_URL, "http_status": status, "client": "research-bot/1.0",
       "retrieved_start": t0.isoformat(timespec="seconds"), "retrieved_end": t1.isoformat(timespec="seconds"),
       "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest(), "rows_parsed": len(rows),
       "last_rows": tail, "row_2026-12-18": target}
(here / "capture_receipt.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
