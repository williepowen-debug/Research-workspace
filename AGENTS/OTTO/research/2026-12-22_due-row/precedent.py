"""The one odd filing: Carvana trust report for November 2024 dated 2025-02-21. What is it? Also every BLAST/Carvana December-filed report by year, and the payment date."""
import sys, json, urllib.request, time, re, html
sys.path.insert(0, 'scripts')
from sec_contact import sec_ua
UA = {"User-Agent": sec_ua("Research OTTO {}")}
def get(u):
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60) as r: return r.read()
def text(b): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", b.decode("utf-8", "replace"))))
cik = 1843657
f = json.loads(get(f"https://data.sec.gov/submissions/CIK{cik:010d}.json"))["filings"]["recent"]
for i in range(len(f["form"])):
    if "10-D" in f["form"][i] and (f["filingDate"][i][5:7] == "12" or f["filingDate"][i] == "2025-02-21" or f["reportDate"][i] == "2024-11-30"):
        print(f["form"][i], f["filingDate"][i], f["reportDate"][i], f["accessionNumber"][i], f["primaryDocument"][i])
        if f["filingDate"][i] == "2025-02-21":
            t = text(get(f"https://www.sec.gov/Archives/edgar/data/{cik}/{f['accessionNumber'][i].replace('-','')}/{f['primaryDocument'][i]}"))
            k = re.search(r"explanatory|amend|purpose", t, re.I); print("   ", t[max(0, (k.start() if k else 0)-100):][:1500])
i = next(i for i in range(len(f["form"])) if f["form"][i] == "10-D")
base = f"https://www.sec.gov/Archives/edgar/data/{cik}/{f['accessionNumber'][i].replace('-','')}/"
names = [x["name"] for x in json.loads(get(base + "index.json"))["directory"]["item"]]
ex = next(n for n in names if "servicerrepo" in n and n.endswith("htm"))
t = text(get(base + ex)); print("NOV exhibit", ex)
for m in list(re.finditer(r"(distribution|payment) date", t, re.I))[:4]: print("   ...", t[max(0, m.start()-60): m.end()+80])
for c in (1993328, 2006743):
    g = json.loads(get(f"https://data.sec.gov/submissions/CIK{c:010d}.json"))["filings"]["recent"]
    print(c, "December filings", [(g["form"][j], g["filingDate"][j]) for j in range(len(g["form"])) if g["filingDate"][j][5:7] == "12"])
