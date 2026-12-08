#!/usr/bin/env python3
"""EDGAR full-text search of bank 8-K filings (exhibits included) for AI-construction
route phrases, 2026-10-01 to 2026-12-08 (D:L1537). Contact via scripts/sec_contact.py;
the address is never printed. Keeps hits whose filer SIC is a bank or bank holding
company (6021, 6022, 6035, 6036, 6712) and writes one row per (phrase, document).

    python3 AGENTS/REGINALD/scripts/ai_route_8k_search.py OUT.tsv
"""
import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
from sec_contact import sec_ua  # noqa: E402

UA = sec_ua("REGINALD research {}")
PHRASES = ['"data center"', '"data centers"', '"digital infrastructure"', '"fund finance"',
           '"subscription line"', '"capital call"', '"sponsor finance"']
BANK_SIC = {"6021", "6022", "6035", "6036", "6712"}


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "identity"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def main(out):
    rows = ["phrase\tfiled\tentity\tcik\tsic\tform\tfile_type\tadsh\tdoc"]
    for ph in PHRASES:
        start = 0
        while True:
            q = urllib.parse.urlencode({"q": ph, "forms": "8-K", "dateRange": "custom",
                                        "startdt": "2026-10-01", "enddt": "2026-12-08", "from": start})
            d = json.loads(get("https://efts.sec.gov/LATEST/search-index?" + q))
            hits = d["hits"]["hits"]
            for h in hits:
                s = h["_source"]
                sics = set(s.get("sics") or [])
                if not sics & BANK_SIC:
                    continue
                adsh, doc = h["_id"].split(":", 1)
                rows.append("\t".join([ph, s.get("file_date", ""), (s.get("display_names") or [""])[0],
                                       (s.get("ciks") or [""])[0], "+".join(sorted(sics)), s.get("form", ""),
                                       s.get("file_type", ""), adsh, doc]))
            total = d["hits"]["total"]["value"]
            start += len(hits)
            time.sleep(0.3)
            if not hits or start >= total or start >= 1000:
                print(ph, "total", total, file=sys.stderr)
                break
    Path(out).write_text("\n".join(rows) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1])
