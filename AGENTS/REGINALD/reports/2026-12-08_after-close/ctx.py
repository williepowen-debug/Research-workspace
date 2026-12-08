# Pull each filing named in efts output and print every sentence window around the given phrases.
# Usage: ctx.py <cik> <accession> <file> <phrase> [<phrase>...]
import sys, re, html, urllib.request, time
sys.path.insert(0, "scripts")
from sec_contact import sec_ua
cik, acc, fn, *phr = sys.argv[1:]
u = f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{acc.replace('-','')}/{fn}"
t = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": sec_ua()}), timeout=60).read().decode("utf-8","ignore")
t = html.unescape(re.sub(r"<[^>]+>", " ", t)); t = re.sub(r"\s+", " ", t)
print("##", u, "chars", len(t))
for p in phr:
    ms = [m.start() for m in re.finditer(re.escape(p), t, re.I)]
    print(f"  '{p}': {len(ms)} hits")
    for s in ms[:6]:
        print("   ..." + t[max(0,s-260):s+260] + "...")
