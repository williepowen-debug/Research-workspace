#!/usr/bin/env python3
"""WQ-735 12/07 list: each proposed REPLACEMENT once under the honest name.
Same call shape as PROME/reports/2026-11-23_honest-name-test/probe.py: curl, client string
research-bot/1.0, redirects followed, 30 s limit, one request, no retry, no second identity.
No key, no account, no site on the refusing list, never CME or Quartr.
Usage: probe_replacements.py <batch-name> ; appends rows to probe_replacements.tsv beside this file."""
import subprocess, pathlib, re, sys
UA = "research-bot/1.0"
BATCHES = {
 "b1": [  # replacement for, desk, url
  ("www.investing.com MOVE", "VIOLET", "https://query1.finance.yahoo.com/v8/finance/chart/%5EMOVE?range=5d&interval=1d"),
  ("ukmto.org notices", "FALCON,HAWK", "https://msi.nga.mil/api/publications/asam?output=json&sort=date"),
  ("NOAA CO-OPS tides", "AEOLUS", "https://api.water.noaa.gov/nwps/v1/gauges/FTPC1/stageflow"),
  ("rigcount.bakerhughes.com", "BRENT", "https://www.eia.gov/dnav/ng/ng_enr_drill_s1_m.htm"),
  ("iq.usembassy.gov alerts", "FALCON", "https://travel.state.gov/_res/rss/TAsTWs.xml"),
 ],
 "b2": [
  ("www.cftc.gov flat file (challenge to SAM 11/30)", "SAM,BRENT,LIQUID,MIDAS,VIOLET", "https://publicreporting.cftc.gov/resource/6dca-aqww.json?cftc_contract_market_code=097741&$limit=1&$order=report_date_as_yyyy_mm_dd%20DESC"),
  ("pmi.spglobal.com (ISHM R1 successor, WQ-825)", "ISHM", "https://www.ismworld.org/supply-management-news-and-reports/reports/ism-report-on-business/"),
 ],
}
MARK = re.compile(rb"access denied|captcha|cf-chl|just a moment|are you a robot|request blocked|unusual traffic|pardon our interruption", re.I)
tsv = pathlib.Path(__file__).with_name("probe_replacements.tsv")
rows = [] if tsv.exists() else ["replacement_for\tdesks\turl\tverdict\thttp_code\tbytes\tcontent_type\tmarker\tfirst_bytes\tstamp_et"]
tmp = "/tmp/claude-1000/s/800584145949/scratchpad/refusal/_body"
for what, desks, url in BATCHES[sys.argv[1]]:
    stamp = subprocess.run(["date", "+%Y-%m-%d %H:%M:%S %Z"], capture_output=True, text=True).stdout.strip()
    cmd = ["curl", "-s", "-L", "-A", UA, "--max-time", "30", "-o", tmp, "-w", "%{http_code}\t%{content_type}", url]
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=45).stdout.strip()
    except Exception:
        out = "000\t"
    code, _, ctype = out.partition("\t")
    try: body = pathlib.Path(tmp).read_bytes()
    except Exception: body = b""
    m = MARK.search(body[:200000])
    mk = m.group(0).decode() if m else ""
    if code in ("401", "402", "403", "429") or (mk and len(body) < 5000): v = "REFUSED"
    elif code == "200" and len(body) > 200: v = "WORKS"
    else: v = "UNCLEAR"
    head = re.sub(rb"\s+", b" ", body[:110]).decode("utf-8", "replace").replace("\t", " ")
    rows.append("\t".join([what, desks, url, v, code or "000", str(len(body)), ctype, mk, head, stamp]))
    pathlib.Path(tmp).unlink(missing_ok=True)
with tsv.open("a") as f:
    f.write("\n".join(rows) + "\n")
print("\n".join(rows))
