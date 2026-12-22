"""Late-in-month Carvana trust filings, and the distribution date each trust family uses (from the November 10-D main document)."""
import sys, json, urllib.request, time, re, html
sys.path.insert(0, 'scripts')
from sec_contact import sec_ua
UA = {"User-Agent": sec_ua("Research OTTO {}")}
def get(u):
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60) as r: return r.read()
for name, cik in (("Carvana 2021-P2", 1843657), ("Carvana 2024-P3", None), ("BLAST 2024-1", 2006743)):
    if cik is None: continue
    f = json.loads(get(f"https://data.sec.gov/submissions/CIK{cik:010d}.json"))["filings"]["recent"]
    R = [i for i in range(len(f["form"])) if "10-D" in f["form"][i]]
    print(name, "newest", f["form"][0], f["filingDate"][0], "| filed after the 15th:", [(f["filingDate"][i], f["reportDate"][i]) for i in R if int(f["filingDate"][i][8:]) > 16])
    i = R[0]; acc = f["accessionNumber"][i].replace("-", "")
    t = get(f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc}/{f['primaryDocument'][i]}").decode("utf-8", "replace")
    t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)))
    for m in list(re.finditer(r"distribution|payment date", t, re.I))[:5]: print("    ...", t[max(0, m.start()-90): m.end()+130])
    time.sleep(.4)
