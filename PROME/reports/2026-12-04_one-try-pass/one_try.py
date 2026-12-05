"""WQ-847 B one-try pass: exactly ONE GET per ELIGIBLE site (see ELIGIBILITY.md).

Python urllib only; timeout 30 s; headers exactly User-Agent + Accept (the
library adds its own Host, Accept-Encoding: identity and Connection: close);
proxies disabled; redirects NOT followed (a redirect would be a second GET);
no retry. The body is held in memory only: its first 200 characters, with
whitespace collapsed, go to tries.tsv; nothing else is saved or parsed.
"""
import re
import subprocess
import time
import urllib.error
import urllib.request
from pathlib import Path

OUT = Path(__file__).resolve().parent / "tries.tsv"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,*/*;q=0.8",
}
# (site label, url, expected content markers: ALL must appear for ANSWERED)
SITES = [
    ("investing.com MOVE (row 6, VIOLET)",
     "https://www.investing.com/indices/ice-bofaml-move-historical-data",
     ["__NEXT_DATA__", "historicalData", "MOVE"]),
]
CHALLENGE = re.compile(
    r"just a moment|cf-chl|challenge-platform|captcha|attention required|access denied|"
    r"you have been blocked|are you a robot|unusual traffic|pardon our interruption|"
    r"request blocked|enable javascript and cookies|automated access|scraping", re.I)


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None  # urllib then raises HTTPError carrying the 3xx


OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())


def now():
    return subprocess.run(["date", "+%Y-%m-%d %H:%M:%S %Z"], capture_output=True,
                          text=True, env={"TZ": "America/New_York"}).stdout.strip()


def collapse(b: bytes) -> str:
    return re.sub(r"\s+", " ", b.decode("utf-8", "replace")).strip()[:200].replace("\t", " ")


rows = ["time_et\turl\tstatus\tcontent_type\tbytes\tfirst_200_chars\treading\tnote"]
for i, (label, url, expect) in enumerate(SITES):
    if i:
        time.sleep(20)
    stamp = now()
    status, ctype, body, note = "", "", b"", ""
    try:
        r = OPENER.open(urllib.request.Request(url, headers=HEADERS, method="GET"), timeout=30)
        status, ctype, body = str(r.status), r.headers.get("Content-Type", ""), r.read()
    except urllib.error.HTTPError as e:
        status, ctype = str(e.code), e.headers.get("Content-Type", "") if e.headers else ""
        try:
            body = e.read()
        except Exception:
            body = b""
        if 300 <= e.code < 400:
            note = "redirect not followed; Location=" + (e.headers.get("Location", "") or "")
    except Exception as e:  # timeout, DNS, TLS
        status, note = "ERR", f"{type(e).__name__}: {e}"
    text = body.decode("utf-8", "replace")
    hits = sorted({m.group(0).lower() for m in CHALLENGE.finditer(text)})
    have = [m for m in expect if m in text]
    code = int(status) if status.isdigit() else None
    if code == 200 and len(have) == len(expect) and not hits:
        reading = "ANSWERED"
    elif code == 200 and len(have) == len(expect) and hits:
        reading = "REVIEW"  # expected content AND a marker word: judged by hand
    elif code in (200, 401, 403, 451) and hits:
        reading = "CHALLENGE"
    elif code in (401, 403, 451):
        reading = "REFUSED"
    else:
        reading = "OTHER"
    note = "; ".join(x for x in [note, f"label={label}", f"expected present={have}/{expect}",
                                 f"marker words={hits}"] if x)
    rows.append("\t".join([stamp, url, status, ctype, str(len(body)), collapse(body),
                           reading, note]))
    print(rows[-1])

OUT.write_text("\n".join(rows) + "\n", encoding="utf-8")
