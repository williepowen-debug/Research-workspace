#!/usr/bin/env python3
"""5A: fetch KRE N-PORT-P primary_doc.xml (series S000012325) for the 9 quarter-ends 2024-09-30..2026-09-30, sequentially, declared SEC contact."""
import sys, time, pathlib, hashlib, urllib.request, re
HERE = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / ".git").exists()); sys.path.insert(0, str(ROOT / "scripts"))
from sec_contact import sec_ua
ACC = ["0001752724-24-264617", "0001752724-25-044066", "0001752724-25-125198", "0001752724-25-211104", "0001410368-25-031926",
       "0001410368-26-020060", "0001410368-26-055533", "0001410368-26-089196", "0001410368-26-123675"]
out = HERE / "source" / "nport"
for a in ACC:
    u = f"https://www.sec.gov/Archives/edgar/data/1064642/{a.replace('-', '')}/primary_doc.xml"
    b = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": sec_ua()}), timeout=60).read()
    sid = re.search(rb"<seriesId>([^<]+)", b).group(1).decode(); pd_ = re.search(rb"<repPdDate>([^<]+)", b).group(1).decode()
    if sid != "S000012325": sys.exit(f"STOP: {a} is series {sid}, not KRE")
    f = out / f"nport_{pd_}.xml"; f.write_bytes(b)
    print(f"{a}\t{pd_}\t{len(b)}\t{hashlib.sha256(b).hexdigest()}\t{u}")
    time.sleep(0.5)
