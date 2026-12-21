"""MIDAS-22 grade, 2026-12-21: parse the SAVED Westmetall page (no network).
capture.py fetched and saved the raw page at 09:27 ET, then crashed in its own summary line
(the shared parser returns 3-tuples); this file reads the saved bytes, never re-fetches."""
import hashlib, json, pathlib, sys
here = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(here.parents[2]))
import metals_watch as mw
raw = (here / "westmetall_LME_Cu_stock.html").read_bytes()
rows = sorted(mw._parse_westmetall_table(raw.decode("utf-8", "replace")))
out = {"url": mw.WESTMETALL_CU_URL, "client": "research-bot/1.0", "bytes": len(raw),
       "sha256": hashlib.sha256(raw).hexdigest(), "rows_parsed": len(rows),
       "last_rows": [(lab, v) for d, lab, v in rows[-8:]],
       "row_18_December_2026": [v for d, lab, v in rows if lab == "18. December 2026"]}
(here / "capture_receipt.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
