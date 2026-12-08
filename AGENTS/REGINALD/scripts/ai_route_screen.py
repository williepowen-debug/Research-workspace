#!/usr/bin/env python3
"""AI-construction ROUTE screen (D:L1537, Will 2026-12-08 16:31 ET): which regional
banks COULD be reached by AI data-center construction through (a) loans to
nondepository financial institutions (private funds, credit intermediaries) and
(b) non-residential construction lending, at 9/30/2026 against 12/31/2025.

⚠️ A Call Report shows CATEGORIES, never borrowers. Nothing here shows that a
named AI loan sits on any book. It ranks capacity to be reached, nothing more.

COHORT: FDIC-insured bank-level filers with total assets $10B to $250B at
9/30/2026 (FDIC BankFind API, field ASSET), excluding foreign branches (BKCLASS
OI/NC) and the specialty charters listed in EXCLUDE (cards, brokerage sweep,
trust, captive, industrial). Same RSSD read at both quarters; a merger in
between shows as a jump and is flagged, not adjusted.

SOURCE: FFIEC CDR RetrieveFacsimile (SDF), via mi3_cohort_screen.facsimile.
BASIS: each MDRM read RCFD (consolidated) first, RCON (domestic) as fallback;
the prefix used is recorded per bank. Tier 1 = RCFA8274 (RC-R Part I item 26).
Fields: 2122 total loans; J454 NDFI loans (RC-C 9.a); PV05-PV09 RC-C Memo 10
a-e (mortgage, business credit, private equity funds, consumer, other);
PV11 unused NDFI commitments (RC-L 1.e.3) and PV12-PV16 its a-e split;
F159 other (non 1-4 family) construction and land development (RC-C 1.a.2);
F165 unused CRE, other construction and land development commitments (RC-L 1.c.1.b).

    python3 AGENTS/REGINALD/scripts/ai_route_screen.py OUT.tsv
"""
import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import mi3_cohort_screen as m  # noqa: E402

EXCLUDE = {  # CERT: reason (specialty charter, not a regional lender)
    57450: "Schwab sweep", 33497: "Schwab sweep", 59108: "Schwab trust",
    27471: "AmEx card", 57803: "Ally auto/digital", 913: "Northern Trust custody",
    57890: "HSBC USA (foreign-owned wholesale)", 57565: "UBS wealth",
    27314: "Synchrony card", 32188: "USAA", 26881: "SoFi", 33893: "Raymond James wealth",
    57203: "Barclays card", 623: "Deutsche trust", 33947: "TD card/sweep",
    7946: "BNY Mellon NA wealth", 58177: "Sallie Mae student", 58303: "Ameriprise",
    57408: "Optum health", 57542: "Toyota captive", 57311: "Stifel wealth",
    57358: "Stifel wealth", 35141: "BMW captive", 57570: "Comenity card",
    25178: "BofA CA (large-bank sub)", 26876: "Safra private bank", 34697: "WEX fleet card",
    32551: "Happen Bank (card)", 57833: "Beal (distressed-asset lender)",
}
QUARTERS = ("12/31/2025", "9/30/2026")
CODES = ["2122", "J454", "PV05", "PV06", "PV07", "PV08", "PV09", "PV11", "PV12", "PV13",
         "PV14", "PV15", "PV16", "F158", "F159", "F165"]


def cohort():
    q = urllib.parse.urlencode({
        "filters": "REPDTE:20260930 AND ASSET:[10000000 TO 250000000]",
        "fields": "CERT,NAME,RSSDID,ASSET,BKCLASS,STNAME", "limit": 1000,
        "sort_by": "ASSET", "sort_order": "DESC"})
    req = urllib.request.Request("https://api.fdic.gov/banks/financials?" + q,
                                 headers={"User-Agent": "Mozilla/5.0"})
    rows = [r["data"] for r in json.load(urllib.request.urlopen(req, timeout=60))["data"]]
    return [r for r in rows if r["BKCLASS"] not in ("OI", "NC") and r["CERT"] not in EXCLUDE]


def val(d, code):
    for p in ("RCFD", "RCON"):
        if p + code in d:
            return d[p + code], p
    return None, ""


def main(out):
    u, t = m.creds()
    cols = ["CERT", "RSSD", "NAME", "STATE", "ASSET_9_30_K", "Quarter", "T1_K"] + CODES + ["basis"]
    lines = ["\t".join(cols)]
    for b in cohort():
        for q in QUARTERS:
            sdf = m.facsimile(u, t, b["RSSDID"], q)
            time.sleep(0.25)
            if sdf is None:
                lines.append("\t".join(map(str, [b["CERT"], b["RSSDID"], b["NAME"], b["STNAME"],
                                                 b["ASSET"], q, "MISSING"] + [""] * len(CODES) + [""])))
                continue
            d = m.parse(sdf)
            t1 = d.get("RCFA8274", d.get("RCOA8274"))
            vals, pref = [], set()
            for c in CODES:
                v, p = val(d, c)
                vals.append("" if v is None else v)
                if p:
                    pref.add(p)
            lines.append("\t".join(map(str, [b["CERT"], b["RSSDID"], b["NAME"], b["STNAME"], b["ASSET"], q,
                                             "" if t1 is None else t1] + vals + ["+".join(sorted(pref))])))
        print(b["NAME"], file=sys.stderr)
    Path(out).write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1])
