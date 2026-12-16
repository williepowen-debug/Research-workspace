"""N1: download Disney 10-K primary documents from SEC EDGAR Archives (public filing pages, not the API),
with the contact string SEC requires (read from the local setting; never printed), one request every 2 seconds,
and extract text around the parks key-metrics table and revenue drivers. Raw HTML goes to ./dl/."""
import sys, time, re, urllib.request, html, pathlib
sys.path.insert(0, "/home/willi/Research-workspace/scripts")
import sec_contact
ua = sec_contact.sec_ua("research {}")
docs = {"fy2025": "https://www.sec.gov/Archives/edgar/data/1744489/000174448925000155/dis-20250927.htm",
        "fy2024": "https://www.sec.gov/Archives/edgar/data/1744489/000174448924000276/dis-20240928.htm",
        "fy2023": "https://www.sec.gov/Archives/edgar/data/1744489/000174448923000216/dis-20230930.htm",
        "fy2022": "https://www.sec.gov/Archives/edgar/data/1744489/000174448922000213/dis-20221001.htm"}
for k, u in docs.items():
    p = pathlib.Path(f"dl/{k}_10k.htm")
    if not p.exists():
        req = urllib.request.Request(u, headers={"User-Agent": ua, "Accept-Encoding": "identity"})
        with urllib.request.urlopen(req, timeout=120) as r:
            p.write_bytes(r.read()); print(k, r.status, p.stat().st_size)
        time.sleep(2)
    raw = p.read_text(errors="ignore")
    txt = re.sub(r"<[^>]+>", " ", raw); txt = html.unescape(txt); txt = re.sub(r"[ \t\xa0]+", " ", txt)
    pathlib.Path(f"raw_n1_{k}_10k.txt").write_text(txt)
    print(k, "text chars", len(txt))
