"""Re-read all 168 ledger exhibits from the saved archive and compare every ledger cell. No network; writes nothing.
usage: python3 replay_offline.py [path to a panel_10d.py; default the live script]"""
import csv, hashlib, importlib.util, io, sys, tarfile
from pathlib import Path
HERE = Path(__file__).resolve().parent; OTTO = HERE.parents[1]
src = Path(sys.argv[1]) if len(sys.argv) > 1 else OTTO / "scripts/panel_10d.py"
s = importlib.util.spec_from_file_location("p", src); p = importlib.util.module_from_spec(s); s.loader.exec_module(p)
read = p.read_exhibit if hasattr(p, "read_exhibit") else lambda t, i: (lambda v: (p.derive(v[0], i), v[1]))(p.parse(t, i))
tar = tarfile.open(HERE / "exhibits_168.tar.xz")
idx = {r["url"]: r for r in csv.DictReader(io.StringIO(tar.extractfile("ex/INDEX.tsv").read().decode()), delimiter="\t")}
led = OTTO / "workbook/PANEL_10D.tsv"; rows = list(csv.DictReader(led.open(), delimiter="\t", quoting=csv.QUOTE_NONE))
cells = other = diff = absent = badhash = 0
for r in rows:
    x = idx.get(r["source_url"])
    if not x: absent += 1; print("NOT IN ARCHIVE", r["deal"], r["collection_period"]); continue
    raw = tar.extractfile("ex/" + x["file"]).read(); badhash += hashlib.sha256(raw).hexdigest() != x["sha256"]
    t = p.flatten(raw.decode("utf-8")); d, miss = read(t, r["issuer"])
    got = {k: "" if v is None else str(v) for k, v in d.items()}
    got |= {"collection_period": p.collection_period(t)[0], "months_seasoned": str(p.months_seasoned(t, r["issuer"])[0]), "parse_misses": ";".join(miss)}
    for k, v in got.items():
        cells += k.endswith("_pct"); other += not k.endswith("_pct")
        if v != r[k]: diff += 1; print("DIFF", r["deal"], r["collection_period"], k, "ledger", repr(r[k]), "now", repr(v))
print(f"{len(rows)} rows, {cells} metric cells and {other} period/age/miss cells compared, {diff} differ, {absent} exhibits absent, {badhash} hash mismatches; ledger sha1 {hashlib.sha1(led.read_bytes()).hexdigest()}")
