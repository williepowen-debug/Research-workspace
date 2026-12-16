import sys, json, urllib.request, urllib.parse, time
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../scripts"))
from sec_contact import sec_ua
UA = sec_ua("BROCK-Research {}")
def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "identity"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()
if __name__ == "__main__":
    q = sys.argv[1]; extra = sys.argv[2] if len(sys.argv) > 2 else ""
    url = "https://efts.sec.gov/LATEST/search-index?q=" + urllib.parse.quote(q) + extra
    d = json.loads(get(url))
    hits = d["hits"]["hits"]
    print("total", d["hits"]["total"])
    for h in hits:
        s = h["_source"]
        print(s.get("file_date"), s.get("form"), s.get("display_names", [""])[0][:70], h["_id"])
