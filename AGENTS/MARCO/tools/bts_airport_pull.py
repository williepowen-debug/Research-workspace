#!/usr/bin/env python3
"""MARCO BTS T-100 airport puller — monthly enplanements by airport, optionally by carrier.

WHY THIS EXISTS
---------------
Two MARCO data gaps were carried for months and BOTH were path problems, not data
problems:

  * MCO was recorded "BLOCKED" from session 16 to session 22 (flymco/GOAA is
    JS-rendered with no downloadable PDF). It gated predictions MAR-22 and MAR-24.
  * FLL's documented route DIED on 2026-08-21 — broward.org was rebuilt as a
    Next.js SPA, the legacy document tree 404s, and search engines still index the
    dead URLs so a link-level check looks healthy until you fetch.

BTS T-100 closes both in one source, and MIA as a third for cross-check. It had
never been tried. ⚠️ `finding_unfetched_is_not_unavailable`: UNCHECKED is not
UNAVAILABLE — classify before writing "blocked".

WHAT THE NUMBERS ARE
--------------------
⚠️ These are **enplanements** (departing passengers on carriers reporting to BTS),
NOT the enplaned+deplaned "total passengers" airports publish. BTS runs roughly
HALF the airport-reported figure — MIA May 2026 is 2.21M here against ~4.6M in
Miami-Dade's own report. **Never compare a BTS level to an airport-reported level.**
YoY and multi-year stacks computed *within* this series are valid and are what
MARCO scores on.

Data runs ~3 months behind (May 2026 available on 2026-08-21).

THE CARRIER SPLIT IS THE POINT
------------------------------
Passing a carrier code turns this from a level feed into a *mechanism* instrument.
MARCO pre-registered that an airport going negative on carrier-failure capacity
deletion rather than visitor withdrawal must resolve TRUE-IN-LETTER / FALSE-IN-
SPIRIT. On 2026-08-21 that test ran for real: MCO's May flip to -1.81% looked like
the predicted demand collapse, but Spirit (NK) went 212,196 -> 3,150 at the
liquidation, removing 276,008 enplanements — **6.4x larger than MCO's entire YoY
decline**. Ex-Spirit MCO GREW +11.13%. Without the carrier split the prediction
would have been scored correct for the wrong reason.

USAGE
    python3 bts_airport_pull.py MCO FLL MIA          # all carriers -> the baseline (only this form)
    python3 bts_airport_pull.py --carrier NK MCO FLL --out <scratch>.tsv   # one carrier (mechanism test)
    python3 bts_airport_pull.py SFB DAB MCO --out <scratch>.tsv            # any other airport set
"""
import json
import re
import calendar
import sys
import time
from pathlib import Path

import requests

URL = "https://transtats.bts.gov/Data_Elements.aspx?Data=1"
UA = "research-bot/1.0"  # WQ-735 A honest client name (Will 2026-11-23)
OUT = Path(__file__).resolve().parents[1] / "baselines" / "bts_airport_pax.tsv"


def _hidden(html, name):
    """ASP.NET postback tokens. The page is a WebForm — a GET alone returns the
    default airport, so the VIEWSTATE/EVENTVALIDATION pair must be echoed back."""
    m = re.search(r'id="' + name + r'"[^>]*value="([^"]*)"', html)
    return m.group(1) if m else ""


def pull(airport, carrier="All", session=None):
    """Return {(year, month): (domestic, international, total)} of enplanements."""
    s = session or requests.Session()
    s.headers.update({"User-Agent": UA})
    html = s.get(URL, timeout=90).text
    payload = {
        "__VIEWSTATE": _hidden(html, "__VIEWSTATE"),
        "__VIEWSTATEGENERATOR": _hidden(html, "__VIEWSTATEGENERATOR"),
        "__EVENTVALIDATION": _hidden(html, "__EVENTVALIDATION"),
        "__EVENTTARGET": "", "__EVENTARGUMENT": "",
        "CarrierList": carrier, "AirportList": airport, "Submit": "Submit",
    }
    r = s.post(URL, data=payload, timeout=120)
    if r.status_code != 200:
        raise RuntimeError(f"{airport}/{carrier}: HTTP {r.status_code}")
    out = {}
    for row in re.findall(r"<tr[^>]*>(.*?)</tr>", r.text, re.S):
        cells = [re.sub(r"<[^>]+>", "", c).replace("&nbsp;", " ").strip().replace(",", "")
                 for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", row, re.S)]
        # A data row is YEAR, MONTH, DOMESTIC, INTERNATIONAL, TOTAL. Anchoring on
        # both a 4-digit year AND a 1-2 digit month keeps the TOTAL/summary rows
        # (which carry a blank or text month) out of the monthly series.
        if len(cells) >= 5 and re.fullmatch(r"(19|20)\d\d", cells[0]) \
                and re.fullmatch(r"\d{1,2}", cells[1]):
            # ⚠️ (2026-11-30, WQ-776 read) BTS prints a BLANK international cell for a month
            # with no international enplanements. Before this fix int("") raised and the
            # `continue` dropped the whole month, silently, exit 0: DAB lost 206 of 287
            # months (series appeared to END 2020-02) and SFB 59. MCO/FLL/MIA never carry
            # a blank, so their baselines were unaffected. Blank counts as 0 ONLY when the
            # sum identity holds (total == domestic); anything else unparseable now raises.
            # Same rule for a blank DOMESTIC cell (SFB 2004-11 is international-only).
            dom_s, intl_s, tot_s = cells[2], cells[3], cells[4]
            if intl_s == "" and dom_s.isdigit() and tot_s.isdigit() and dom_s == tot_s:
                intl_s = "0"
            if dom_s == "" and intl_s.isdigit() and tot_s.isdigit() and intl_s == tot_s:
                dom_s = "0"
            try:
                vals = (int(dom_s), int(intl_s), int(tot_s))
            except ValueError:
                raise RuntimeError(f"{airport}/{carrier}: unparseable row {cells[:5]} — "
                                   f"refusing rather than dropping the month silently")
            if vals[0] + vals[1] != vals[2]:
                raise RuntimeError(f"{airport}/{carrier}: sum identity fails on {cells[:5]}")
            out[(int(cells[0]), int(cells[1]))] = vals
    if not out:
        raise RuntimeError(f"{airport}/{carrier}: parsed 0 monthly rows — "
                           f"form layout may have changed; inspect before trusting a cached TSV")
    return out


def main():
    args = [a for a in sys.argv[1:]]
    if "-h" in args or "--help" in args:
        # Before 2026-09-24 '--help' fell through to the airport list and was POSTed as an IATA code.
        print(__doc__)
        return
    carrier = "All"
    if "--carrier" in args:
        i = args.index("--carrier")
        carrier = args[i + 1]
        del args[i:i + 2]

    # ⚠️ --out EXISTS BECAUSE THIS SCRIPT USED TO CLOBBER ITS OWN BASELINE (added 2026-09-19,
    # CATO review). OUT is a single fixed path, and the writer below rewrites the WHOLE file
    # from just the airports pulled in THIS run. So `bts_airport_pull.py MIA --carrier NK`
    # replaced the all-carrier baseline for ALL THREE airports with one carrier-filtered
    # airport — silently, exit 0, a well-formed file. The recipe shipped into MARCO's
    # CLAUDE.md said exactly that, so anyone following it destroyed the baseline.
    # A carrier-filtered pull is a SIDE QUERY and must never land on the baseline path.
    out = OUT
    if "--out" in args:
        i = args.index("--out")
        out = Path(args[i + 1])
        del args[i:i + 2]
    airports = args or ["MCO", "FLL", "MIA"]
    # 2026-12-03: the guard also covers an ALL-CARRIER pull of any other airport set
    # (e.g. the SFB/DAB read) — the writer rebuilds the whole file from this run's airports,
    # so `bts_airport_pull.py SFB DAB MCO` without --out replaced FLL and MIA too.
    if out == OUT and (carrier != "All" or sorted(airports) != ["FLL", "MCO", "MIA"]):
        raise SystemExit(
            "REFUSING to overwrite the baseline: it holds carrier=All data for exactly MCO/FLL/MIA,\n"
            f"  {OUT}, and this run (carrier={carrier}, airports={' '.join(airports)}) would replace it.\n"
            "  Pass --out <path> to write the side query somewhere else, e.g.\n"
            f"    bts_airport_pull.py MCO FLL --carrier NK --out /tmp/nk.tsv")
    s = requests.Session()
    pulled = {}
    for ap in airports:
        d = pull(ap, carrier, s)
        latest = max(d)
        print(f"  {ap}: {len(d)} monthly rows, latest {latest[0]}-{latest[1]:02d}")
        pulled[ap] = d
    # PAT-044: the two-clock header's data clock is the newest DATA MONTH, not the pull date
    # (fixed 2026-09-24 — it used to stamp today, so a re-pull of unchanged BTS data read as
    # fresh). Freshness = the STALEST airport's newest month, stamped as that month's last day.
    y, m = min(max(d) for d in pulled.values())
    vintage = f"{y}-{m:02d}-{calendar.monthrange(y, m)[1]:02d}"
    lines = [f"# MARCO BTS T-100 airport enplanements | carrier={carrier} | "
             f"pulled={time.strftime('%Y-%m-%d')}",
             "# ⚠️ ENPLANEMENTS (departing), NOT airport-reported enplaned+deplaned totals —",
             "#   BTS runs ~HALF the airport figure. Compare YoY/stacks WITHIN this series only.",
             f"# Last real data refresh: {vintage}   <- newest data month common to all airports "
             "(month-end); the pull date is on line 1",
             "airport\tyear\tmonth\tdomestic\tinternational\ttotal"]
    for ap, d in pulled.items():
        for (y, m) in sorted(d):
            dom, intl, tot = d[(y, m)]
            lines.append(f"{ap}\t{y}\t{m}\t{dom}\t{intl}\t{tot}")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n")
    print(f"Wrote {out} ({out.stat().st_size:,}B)")


if __name__ == "__main__":
    main()
