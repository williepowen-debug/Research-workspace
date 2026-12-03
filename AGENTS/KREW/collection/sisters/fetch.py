"""5D: fetch issuer fund pages, holdings files and NAV histories once each (RULES.md § Access rule).
Plain curl, default client string, one request per URL, no retry. A refusal stops that whole site.
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/sisters/fetch.py"""
import subprocess, time, re, os, datetime, csv
from urllib.parse import urlparse

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "source")
LOG = os.path.join(HERE, "fetch_log.tsv")

SS = "https://www.ssga.com"
JOBS = [  # (site, fund, kind, url, filename)
    ("ssga", "KRE", "page", SS + "/us/en/intermediary/etfs/spdr-sp-regional-banking-etf-kre", "kre_page.html"),
    ("ssga", "KBE", "page", SS + "/us/en/intermediary/etfs/spdr-sp-bank-etf-kbe", "kbe_page.html"),
    ("ssga", "KBE", "holdings", SS + "/library-content/products/fund-data/etfs/us/holdings-daily-us-en-kbe.xlsx", "kbe_holdings.xlsx"),
    ("ssga", "KBE", "navhist", SS + "/library-content/products/fund-data/etfs/us/navhist-us-en-kbe.xlsx", "kbe_navhist.xlsx"),
    ("ishares", "IAT", "page", "https://www.ishares.com/us/products/239521/ishares-us-regional-banks-etf", "iat_page.html"),
    ("ishares", "IAT", "holdings", "https://www.ishares.com/us/products/239521/ishares-us-regional-banks-etf/1467271812596.ajax?fileType=csv&fileName=IAT_holdings&dataType=fund", "iat_holdings.csv"),
    ("invesco", "KBWB", "page", "https://www.invesco.com/us/financial-products/etfs/product-detail?audienceType=Investor&ticker=KBWB", "kbwb_page.html"),
    ("invesco", "KBWB", "holdings", "https://www.invesco.com/us/financial-products/etfs/holdings/main/holdings/0?audienceType=Investor&action=download&ticker=KBWB", "kbwb_holdings.csv"),
    ("invesco", "KBWR", "page", "https://www.invesco.com/us/financial-products/etfs/product-detail?audienceType=Investor&ticker=KBWR", "kbwr_page.html"),
    ("invesco", "KBWR", "holdings", "https://www.invesco.com/us/financial-products/etfs/holdings/main/holdings/0?audienceType=Investor&action=download&ticker=KBWR", "kbwr_holdings.csv"),
    ("ftportfolios", "QABA", "page", "https://www.ftportfolios.com/Retail/Etf/EtfSummary.aspx?Ticker=QABA", "qaba_page.html"),
    ("ftportfolios", "QABA", "holdings", "https://www.ftportfolios.com/Retail/Etf/EtfHoldings.aspx?Ticker=QABA", "qaba_holdings.html"),
    ("direxion", "DPST", "page", "https://www.direxion.com/product/daily-regional-banks-bull-3x-shares", "dpst_page.html"),
    ("direxion", "DPST", "holdings", "https://www.direxion.com/holdings/DPST.csv", "dpst_holdings.csv"),
    # added after the first pass: the holdings-download link the IAT page itself publishes (the first IAT URL served the HTML page)
    ("ishares", "IAT", "holdings-published-link", "https://www.ishares.com/us/products/239521/ishares-u-s-regional-banks-etf/latest-holdings.csv", "iat_latest-holdings.csv"),
]
BOT = re.compile(rb"captcha|access denied|are you a robot|pardon our interruption|cf-chl|challenge-platform|incapsula|request unsuccessful|bot detection|_Incapsula_", re.I)

def main():
    stopped, rows, done = {}, [], set()
    if os.path.exists(LOG):  # every URL is requested once only, across runs; a refusal stops its site across runs
        with open(LOG) as f:
            for r in csv.DictReader(f, delimiter="\t"):
                rows.append([r[k] for k in ["read_at", "site", "fund", "kind", "url", "http", "content_type", "bytes", "verdict"]])
                done.add(r["url"])
                if r["verdict"].startswith("REFUSED"):
                    stopped[r["site"]] = r["verdict"]
    for site, fund, kind, url, fn in JOBS:
        if url in done:
            continue
        stamp = subprocess.run(["date", "+%Y-%m-%d %H:%M:%S %Z"], capture_output=True, text=True).stdout.strip()
        if site in stopped:
            rows.append([stamp, site, fund, kind, url, "", "", "", "NOT TRIED (site refused earlier: %s)" % stopped[site]]); continue
        out = os.path.join(SRC, fn)
        r = subprocess.run(["curl", "-sS", "-L", "--max-time", "60", "-o", out, "-w", "%{http_code}\t%{content_type}", url],
                           capture_output=True, text=True)
        code, _, ctype = r.stdout.partition("\t")
        body = open(out, "rb").read() if os.path.exists(out) else b""
        verdict = "OK"
        if r.returncode != 0:
            verdict = "ERROR curl rc %d: %s" % (r.returncode, r.stderr.strip()[:120])
        elif code in ("401", "403", "429", "503"):
            verdict = "REFUSED http %s" % code
        elif code != "200":
            verdict = "ABSENT http %s" % code
        elif kind == "page" and BOT.search(body[:200000]) and len(body) < 40000:
            verdict = "REFUSED bot-check page"
        if verdict.startswith("REFUSED"):
            stopped[site] = verdict
        rows.append([stamp, site, fund, kind, url, code, ctype, len(body), verdict])
        print(stamp, fund, kind, code, ctype, len(body), verdict, flush=True)
        time.sleep(1.0)
    with open(LOG, "w", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["read_at", "site", "fund", "kind", "url", "http", "content_type", "bytes", "verdict"])
        w.writerows(rows)

if __name__ == "__main__":
    main()
