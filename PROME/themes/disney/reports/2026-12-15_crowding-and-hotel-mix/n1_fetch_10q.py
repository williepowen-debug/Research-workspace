"""N1: download Disney 10-Q primary documents (EDGAR Archives, public filing pages; SEC-required contact from the local setting,
never printed; one request every 2 seconds) and extract the parks and hotels key-metrics text for each quarter."""
import sys, time, re, urllib.request, html, pathlib
sys.path.insert(0, "/home/willi/Research-workspace/scripts")
import sec_contact
ua = sec_contact.sec_ua("research {}")
acc = {"fy26q3": "000174448926000057", "fy26q2": "000174448926000037", "fy26q1": "000174448926000019",
       "fy25q3": "000174448925000136", "fy25q2": "000174448925000098", "fy25q1": "000174448925000067",
       "fy24q3": "000174448924000232", "fy24q2": "000174448924000152", "fy24q1": "000174448924000081"}
def get(u):
    req = urllib.request.Request(u, headers={"User-Agent": ua, "Accept-Encoding": "identity"})
    with urllib.request.urlopen(req, timeout=120) as r:
        b = r.read(); time.sleep(2); return b
out = []
for k, a in acc.items():
    p = pathlib.Path(f"dl/{k}_10q.htm")
    if not p.exists():
        a_d = f"{a[:10]}-{a[10:12]}-{a[12:]}"
        idx = get(f"https://www.sec.gov/Archives/edgar/data/1744489/{a}/{a_d}-index.htm").decode(errors="ignore")
        m = re.search(r'href="(/Archives/edgar/data/1744489/%s/dis-\d{8}\.htm)"' % a, idx) or re.search(r'(/Archives/edgar/data/1744489/%s/dis-\d{8}\.htm)' % a, idx)
        doc = "https://www.sec.gov" + m.group(1); print(k, doc)
        p.write_bytes(get(doc))
    t = html.unescape(re.sub(r"<[^>]+>", " ", p.read_text(errors="ignore"))); t = re.sub(r"\s+", " ", t)
    j = t.find("Occupancy")
    seg = t[max(0, j - 900): j + 700] if j > 0 else "NOT FOUND"
    r = t.find("resorts and vacations revenue"); rs = t[r - 60: r + 500] if r > 0 else "NOT FOUND"
    out.append(f"#### {k}\nMETRICS: {seg}\nRESORTS: {rs}\n")
pathlib.Path("raw_n1_10q_hotel_metrics_extract.txt").write_text("\n".join(out)); print("\n".join(out))
