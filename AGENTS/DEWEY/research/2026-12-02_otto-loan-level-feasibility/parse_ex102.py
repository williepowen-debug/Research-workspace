import sys, time, csv, xml.etree.ElementTree as ET
from collections import Counter
src, out = sys.argv[1], sys.argv[2]
NS = "{http://www.sec.gov/edgar/document/absee/autoloan/assetdata}"
t0 = time.time(); rows = []; fill = Counter(); seen = Counter()
for ev, el in ET.iterparse(src, events=("end",)):
    if el.tag == NS + "assets":
        r = {c.tag.replace(NS, ""): (c.text or "").strip() for c in el}
        rows.append(r)
        for k, v in r.items():
            seen[k] += 1
            if v != "": fill[k] += 1
        el.clear()
keys = list(dict.fromkeys(k for r in rows for k in r))
with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=keys, delimiter="\t"); w.writeheader(); w.writerows(rows)
print(f"loans={len(rows)} fields={len(keys)} parse_s={time.time()-t0:.1f}")
for k in keys: print(f"{k}\t{seen[k]}\t{fill[k]}")
