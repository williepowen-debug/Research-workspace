import sys, json, urllib.parse, time, re
from efts import get
q = '"Connect Holding II"'
extra = '&forms=NPORT-P&dateRange=custom&startdt=2026-10-20&enddt=2026-12-15'
accs = {}
frm = 0
while True:
    d = json.loads(get("https://efts.sec.gov/LATEST/search-index?q=" + urllib.parse.quote(q) + extra + f"&from={frm}"))
    hits = d["hits"]["hits"]
    if not hits: break
    for h in hits:
        s = h["_source"]; acc, fn = h["_id"].split(":")
        if fn != "primary_doc.xml": continue
        accs[acc] = (s["ciks"][0], s.get("display_names",[""])[0], s.get("file_date"))
    frm += len(hits)
    if frm >= d["hits"]["total"]["value"]: break
    time.sleep(0.2)
mode = sys.argv[1] if len(sys.argv) > 1 else "one"
byfiler = {}
for acc, v in accs.items():
    byfiler.setdefault(v[1], []).append((acc, v))
todo = [lst[0] for lst in byfiler.values()] if mode == "one" else [x for lst in byfiler.values() for x in lst]
print("accessions", len(accs), "filers", len(byfiler), "fetching", len(todo), flush=True)
out = open(sys.argv[2], "w")
for acc, (cik, name, fd) in sorted(todo, key=lambda x: x[1][1]):
    try:
        x = get(f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{acc.replace('-','')}/primary_doc.xml").decode("utf-8","replace")
    except Exception as e:
        print("ERR", acc, e, flush=True); continue
    ser = re.search(r"<seriesName>(.*?)</seriesName>", x); per = re.search(r"<repPdDate>(.*?)</repPdDate>", x)
    na = re.search(r"<netAssets>(.*?)</netAssets>", x)
    for blk in re.findall(r"<invstOrSec>(.*?)</invstOrSec>", x, re.S):
        if not re.search(r"(?i)connect holding|brightspeed", blk): continue
        g = lambda t: (re.search(rf"<{t}>(.*?)</{t}>", blk, re.S) or [None,""])[1] if re.search(rf"<{t}>(.*?)</{t}>", blk, re.S) else ""
        row = [fd, acc, name[:60], ser.group(1) if ser else "", per.group(1) if per else "", na.group(1) if na else "", g("title"), g("balance"), g("valUSD"), g("pctVal"), g("assetCat"), g("isDefault"), g("fairValLevel")]
        out.write("\t".join(row) + "\n"); out.flush()
    time.sleep(0.15)
print("done", flush=True)
