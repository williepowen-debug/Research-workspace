"""Fetch every exhibit named on the ledger plus the script's frozen control exhibits, raw, once each.
usage: fetch_exhibits.py <empty output folder>   (network: SEC only, the panel script's own fetch() and pacing)
Writes <folder>/<accession>__<file name> and <folder>/INDEX.tsv. Writes nothing in the repository."""
import csv, hashlib, importlib.util, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; OTTO = HERE.parents[1]
s = importlib.util.spec_from_file_location("p", OTTO / "scripts/panel_10d.py"); p = importlib.util.module_from_spec(s); s.loader.exec_module(p)
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
jobs = [(r["source_url"], r["deal"], r["issuer"], r["collection_period"], "ledger")
        for r in csv.DictReader(p.LEDGER.open(), delimiter="\t", quoting=csv.QUOTE_NONE)]
seen = {j[0] for j in jobs}
for url, deal, iss in [(c["url"], c["deal"], c["issuer"]) for c in p.CNL_CONTROLS] + [(c[2], c[0], c[1]) for c in p.SEASONING_CONTROL]:
    if url not in seen:
        seen.add(url); jobs.append((url, deal, iss, "", "control"))
idx, err = [], 0
for url, deal, iss, cp, use in jobs:
    name = url.split("/")[-2] + "__" + url.split("/")[-1]; f = out / name
    try:
        if not f.exists(): f.write_bytes(p.fetch(url).encode("utf-8"))
        idx.append((name, deal, iss, cp, use, hashlib.sha256(f.read_bytes()).hexdigest(), url))
    except Exception as e:
        err += 1; print("ERR", deal, cp, type(e).__name__)
(out / "INDEX.tsv").write_text("\n".join("\t".join(x) for x in [("file", "deal", "issuer", "collection_period", "use", "sha256", "url")] + idx) + "\n")
print(f"{len(jobs)} exhibits named, {len(idx)} on disk, {err} errors")
