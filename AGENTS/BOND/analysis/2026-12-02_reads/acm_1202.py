"""ACM Daily 10Y: level, expected-rate (risk-neutral) component and term premium, last 8 obs. Read-only."""
import datetime as dt, tempfile, urllib.request, xlrd
URL = "https://www.newyorkfed.org/medialibrary/media/research/data_indicators/ACMTermPremium.xls"
req = urllib.request.Request(URL, headers={"User-Agent": "research-bot/1.0"})
with urllib.request.urlopen(req, timeout=60) as r, tempfile.NamedTemporaryFile(suffix=".xls") as t:
    t.write(r.read()); t.flush()
    sh = xlrd.open_workbook(t.name).sheet_by_name("ACM Daily")
    hdr = sh.row_values(0); ci = {x: i for i, x in enumerate(hdr)}
    cols = [c for c in ("ACMY10", "ACMTP10", "ACMRNY10", "ACMY02", "ACMTP02", "ACMRNY02", "ACMY05", "ACMTP05", "ACMRNY05") if c in ci]
    print("date", *cols, sep="\t")
    prev = None
    for i in range(sh.nrows - 8, sh.nrows):
        v = sh.row_values(i); row = [float(v[ci[c]]) for c in cols]
        print(v[0], *[f"{x:.4f}" for x in row], sep="\t")
        if prev: print("  d(bp)", *[f"{(a-b)*100:+.1f}" for a, b in zip(row, prev)], sep="\t")
        prev = row
