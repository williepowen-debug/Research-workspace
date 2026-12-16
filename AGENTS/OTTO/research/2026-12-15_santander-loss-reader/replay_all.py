"""Fetch every ledger exhibit once (cached), parse with the given panel_10d, compare with ledger cells. Writes nothing in repo."""
import sys, csv, hashlib, importlib.util
from pathlib import Path
src, cache = Path(sys.argv[1]), Path(sys.argv[2])
s = importlib.util.spec_from_file_location("p", src); p = importlib.util.module_from_spec(s); s.loader.exec_module(p)
led = Path("/home/willi/Research-workspace/AGENTS/OTTO/workbook/PANEL_10D.tsv")
rows = list(csv.DictReader(led.open(), delimiter="\t", quoting=csv.QUOTE_NONE))
F = ["dq_60plus_pct","cnl_pct","anl_pct","recovery_pct","ext_rate_pct"]
diff = err = 0; cells = 0
for r in rows:
    f = cache / (hashlib.sha1(r["source_url"].encode()).hexdigest() + ".html")
    try:
        if not f.exists(): f.write_text(p.fetch(r["source_url"]))
        t = p.flatten(f.read_text())
        v, m = p.parse(t, r["issuer"]); o = p.derive(v, r["issuer"])
    except Exception as e:
        err += 1; print("ERR", r["deal"], r["filing_date"], type(e).__name__, e); continue
    for k in F:
        cells += 1
        a = "" if o.get(k) is None else str(o[k])
        if a != r[k]: diff += 1; print("DIFF", r["deal"], r["collection_period"], k, "ledger", repr(r[k]), "now", repr(a), m)
    if m and not r["parse_misses"]: print("NEWMISS", r["deal"], r["collection_period"], m)
print(f"{len(rows)} rows, {cells} cells, {diff} differ, {err} errors")
