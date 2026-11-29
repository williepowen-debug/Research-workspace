import sys, re, html, urllib.request, json
sys.path.insert(0, "scripts")
import sec_contact as sc
UA = sc.sec_ua()
base = "https://www.sec.gov/Archives/edgar/data/815097/000081509726000117/"
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent":UA}), timeout=30).read().decode("utf-8","replace")
idx = json.loads(get(base+"index.json"))
for it in idx["directory"]["item"]: print(it["name"], it.get("size"))
t = get(base+"ccl-20261124.htm")
t = re.sub(r"<[^>]+>"," ",t); t = html.unescape(t); t = re.sub(r"\s+"," ",t)
open("AGENTS/CRUISE/research/2026-11-29_catchup/ccl_8k_20261127.txt","w").write(t)
print(len(t)); print(t[:6000])
