import json, sys, urllib.request
sys.path.insert(0, "scripts")
import sec_contact as sc
UA = sc.sec_ua()
ciks = {"CCL":"0000815097","CUK":"0001125259","RCL":"0000884887","NCLH":"0001513761"}
out = {}
for t,c in ciks.items():
    req = urllib.request.Request(f"https://data.sec.gov/submissions/CIK{c}.json", headers={"User-Agent":UA})
    d = json.load(urllib.request.urlopen(req, timeout=30))
    r = d["filings"]["recent"]
    rows = [(r["filingDate"][i], r["form"][i], r["accessionNumber"][i], r.get("items",[""]*len(r["form"]))[i], r["primaryDocument"][i]) for i in range(len(r["form"])) if r["filingDate"][i] >= "2026-11-20"]
    out[t] = rows
    print(t, d.get("name"))
    for row in rows: print("  ", row)
json.dump(out, open("AGENTS/CRUISE/research/2026-11-29_catchup/edgar_list.json","w"), indent=1)
