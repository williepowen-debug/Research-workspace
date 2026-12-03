#!/usr/bin/env python3
"""SET 3B event dates: fetch primary sources into source/ (with MANIFEST.tsv), then
parse ONLY the saved files into EVENT_DATES.tsv.

Run from the repository root:
    .venv/bin/python -I AGENTS/KREW/collection/events/build_dates.py           # fetch missing + parse
    .venv/bin/python -I AGENTS/KREW/collection/events/build_dates.py --parse   # parse saved files only

Rule: AGENTS/KREW/collection/QUESTIONS.md § SET 3 / 3B (commit 11512196fe).
Sources: FRED release calendar (release 50 Employment Situation, release 10 CPI),
federalreserve.gov FOMC calendar + historical pages (statement days), SEC EDGAR
submissions JSON (8-K item 2.02, acceptanceDateTime).

The FRED key is read from FORGE/tools/market-data/.env inside this script; it is
never printed, never written, and stripped from every URL in MANIFEST.tsv.
The SEC User-Agent comes only from scripts/sec_contact.py (sec_ua).
A refusal (403, 429, CAPTCHA/bot page) STOPS that site; it is logged to
source/BLOCKED.tsv and never retried with another identity.
"""
import csv
import collections
import datetime as dt
import hashlib
import json
import pathlib
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from zoneinfo import ZoneInfo

ROOT = pathlib.Path(__file__).resolve().parents[4]
HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / "source"
MANIFEST = SRC / "MANIFEST.tsv"
BLOCKED = SRC / "BLOCKED.tsv"
ENV = ROOT / "FORGE" / "tools" / "market-data" / ".env"
HOLDINGS = ROOT / "AGENTS/KREW/collection/2026-12-02_holdings/holdings_2026-12-01.csv"
PRICES = ROOT / "AGENTS/KREW/collection/studies/2026-12-02_SET2C/source/yahoo_KRE.csv"
OUT = HERE / "EVENT_DATES.tsv"

PLAIN_UA = "KREW-research-script/1.0 (python-urllib)"
ET = ZoneInfo("America/New_York")
WIN_START, WIN_END = "2015-01-02", "2026-12-02"
UPCOMING_END = "2027-02-28"
FRED_IDS = {"PAYROLLS": 50, "CPI": 10}
JPM_CIK = "0000019617"
SEC_SLEEP = 0.3  # sequential, well under 5 requests per second
blocked_sites = set()
if BLOCKED.exists():  # a site refused once stays stopped: never retried by a later run
    blocked_sites |= {l.split("\t")[1] for l in BLOCKED.read_text().splitlines()[1:] if l.count("\t") >= 3}


def now_stamp():
    return subprocess.run(["date", "-Iseconds"], capture_output=True, text=True).stdout.strip()


def fred_key():
    for line in ENV.read_text(encoding="utf-8").splitlines():
        k, sep, v = line.strip().removeprefix("export ").partition("=")
        if sep and k.strip() == "FRED_API_KEY":
            return v.strip().strip("'\"")
    raise SystemExit("FRED_API_KEY not found in the local .env")


def manifest_rows():
    if not MANIFEST.exists():
        return {}
    with MANIFEST.open() as f:
        return {r["file"]: r for r in csv.DictReader(f, delimiter="\t")}


def write_manifest(rows):
    with MANIFEST.open("w", newline="") as f:
        w = csv.DictWriter(f, ["file", "url", "read_time", "sha256", "bytes"], delimiter="\t",
                           lineterminator="\n")
        w.writeheader()
        for k in sorted(rows):
            w.writerow(rows[k])


def log_blocked(site, url, detail):
    blocked_sites.add(site)
    new = not BLOCKED.exists()
    with BLOCKED.open("a") as f:
        if new:
            f.write("time\tsite\turl\tresponse\n")
        f.write(f"{now_stamp()}\t{site}\t{url}\t{detail}\n")
    print(f"BLOCKED {site}: {detail} at {url} — site stopped for this run", file=sys.stderr)


BOT_MARKERS = ("captcha", "are you a robot", "request rate threshold", "unusual traffic",
               "access denied", "bot detection", "undeclared automated tool")


def fetch(site, url, fname, ua, public_url=None, refresh=False):
    """Download url to source/fname unless already saved. public_url = url with no key."""
    rows = manifest_rows()
    path = SRC / fname
    if path.exists() and fname in rows and not refresh:
        return path
    if site in blocked_sites:
        return None
    req = urllib.request.Request(url, headers={"User-Agent": ua, "Accept-Encoding": "identity"})
    shown = public_url or url
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            body = r.read()
    except urllib.error.HTTPError as e:
        if e.code in (401, 403, 429):
            log_blocked(site, shown, f"HTTP {e.code} {e.reason}")
        else:
            print(f"HTTP {e.code} for {shown}; not saved", file=sys.stderr)
        return None
    except urllib.error.URLError as e:
        print(f"network error for {shown}: {e.reason}; not saved", file=sys.stderr)
        return None
    head = body[:4000].decode("utf-8", "replace").lower()
    if any(m in head for m in BOT_MARKERS) and not fname.endswith(".json"):
        log_blocked(site, shown, "bot/challenge page in body")
        return None
    path.write_bytes(body)
    rows[fname] = {"file": fname, "url": shown, "read_time": now_stamp(),
                   "sha256": hashlib.sha256(body).hexdigest(), "bytes": str(len(body))}
    write_manifest(rows)
    return path


# ---------------------------------------------------------------- fetch phase
def fetch_all():
    SRC.mkdir(exist_ok=True)
    key = fred_key()
    base = "https://api.stlouisfed.org/fred"
    for cls, rid in FRED_IDS.items():
        q = f"release_id={rid}&file_type=json"
        fetch("FRED", f"{base}/release?{q}&api_key={key}", f"fred_release_{rid}.json", PLAIN_UA,
              public_url=f"{base}/release?{q}")
        q = (f"release_id={rid}&realtime_start=2015-01-01&realtime_end={UPCOMING_END}"
             "&include_release_dates_with_no_data=true&sort_order=asc&limit=10000&file_type=json")
        fetch("FRED", f"{base}/release/dates?{q}&api_key={key}", f"fred_release_dates_{rid}.json",
              PLAIN_UA, public_url=f"{base}/release/dates?{q}")
    del key

    # BLS's own release schedules (primary page for the upcoming payrolls and CPI dates)
    for name in ("empsit", "cpi"):
        fetch("BLS", f"https://www.bls.gov/schedule/news_release/{name}.htm", f"bls_schedule_{name}.htm", PLAIN_UA)
        time.sleep(1)

    # JPMorgan's own investor-relations earnings page (for a announced January 2027 date)
    fetch("JPM_IR", "https://www.jpmorganchase.com/ir/quarterly-earnings", "jpm_ir_quarterly_earnings.htm", PLAIN_UA)

    fed = "https://www.federalreserve.gov/monetarypolicy"
    fetch("FED", f"{fed}/fomccalendars.htm", "fed_fomccalendars.htm", PLAIN_UA)
    fetch("FED", f"{fed}/fomc_historical_year.htm", "fed_fomc_historical_year.htm", PLAIN_UA)
    for y in range(2015, 2021):  # 2021 on: the calendar page carries them (fomchistorical2021+ 404 on 2026-12-02)
        fetch("FED", f"{fed}/fomchistorical{y}.htm", f"fed_fomchistorical{y}.htm", PLAIN_UA)
        time.sleep(0.5)

    sys.path.insert(0, str(ROOT / "scripts"))
    import sec_contact  # noqa: E402
    ua = sec_contact.sec_ua("KREW research {}")
    if "\n" in ua:
        log_blocked("SEC", "-", "SEC_CONTACT missing: SEC not called")
        return
    fetch("SEC", "https://www.sec.gov/files/company_tickers.json", "sec_company_tickers.json", ua)
    time.sleep(SEC_SLEEP)
    ciks = {"JPM": JPM_CIK}
    tick = json.loads((SRC / "sec_company_tickers.json").read_text())
    tmap = {v["ticker"].upper(): str(v["cik_str"]).zfill(10) for v in tick.values()}
    for t in top20_tickers():
        if t in tmap:
            ciks[t] = tmap[t]
        else:
            print(f"ticker {t} not in SEC company_tickers.json", file=sys.stderr)
    fetch("SEC", "https://www.sec.gov/Archives/edgar/data/19617/000162828026065582/"
          "0001628280-26-065582-index.htm", "sec_index_JPM_0001628280-26-065582.htm", ua)
    time.sleep(SEC_SLEEP)
    for t, cik in ciks.items():
        p = fetch("SEC", f"https://data.sec.gov/submissions/CIK{cik}.json", f"sec_sub_{t}_CIK{cik}.json", ua)
        time.sleep(SEC_SLEEP)
        if not p:
            continue
        d = json.loads(p.read_text())
        for fi in d.get("filings", {}).get("files", []):
            if fi.get("filingTo", "9999") < "2014-10-01":
                continue
            fetch("SEC", f"https://data.sec.gov/submissions/{fi['name']}", f"sec_sub_{t}_{fi['name']}", ua)
            time.sleep(SEC_SLEEP)


def top20_tickers():
    with HOLDINGS.open() as f:
        rows = [r for r in csv.DictReader(f) if r["Ticker"] not in ("-", "")]
    rows.sort(key=lambda r: -float(r["Weight"]))
    return [r["Ticker"].strip().upper() for r in rows[:20]]


# ---------------------------------------------------------------- parse phase
def trading_days():
    with PRICES.open() as f:
        return [r["Date"] for r in csv.DictReader(f)]


def next_session_on_or_after(d, days):
    for x in days:
        if x >= d:
            return x
    return None


def parse_fred(rows_out):
    for cls, rid in FRED_IDS.items():
        rel = json.loads((SRC / f"fred_release_{rid}.json").read_text())["releases"][0]
        name = rel["name"]
        print(f"FRED release {rid}: {name}")
        expect = {50: "Employment Situation", 10: "Consumer Price Index"}[rid]
        if expect.lower() not in name.lower():
            raise SystemExit(f"release {rid} is '{name}', not {expect}: stop")
        dates = sorted({r["date"] for r in json.loads(
            (SRC / f"fred_release_dates_{rid}.json").read_text())["release_dates"]})
        months = collections.Counter(d[:7] for d in dates)
        seen = set()
        bls = SRC / f"bls_schedule_{'empsit' if rid == 50 else 'cpi'}.htm"
        bls_txt = bls.read_text(errors="replace") if bls.exists() else ""
        for d in dates:
            if d < WIN_START or d > UPCOMING_END:
                continue
            note = f"FRED release {rid} '{name}'; 08:30 ET release -> that session"
            if months[d[:7]] > 1:
                note += (f"; MULTI-DATE MONTH: FRED lists {months[d[:7]]} dates in {d[:7]} and does not say which "
                         "is the month's headline release (one is likely a revision or seasonal-factor date); "
                         "all kept, the rule names FRED's calendar")
            seen.add(d[:7])
            conf = "CONFIRMED"
            if d > WIN_END:
                when = dt.date.fromisoformat(d)
                bls_form = f"{when:%b}. {when.day}, {when.year}"
                if bls_txt and (bls_form in bls_txt or f"{when:%B} {when.day}, {when.year}" in bls_txt):
                    note += f"; future date also on BLS's own schedule page {bls.name}"
                else:
                    conf = "EXPECTED"
                    note += ("; future date on FRED's release calendar only (BLS schedule page "
                             + ("not saved: BLS refused this client, HTTP 403, see source/BLOCKED.tsv" if not bls_txt
                               else "does not show it in the form searched") + ")")
            rows_out.append([cls, d, d, f"FRED release/dates release_id={rid}", conf, note])
        prev = None
        for d in dates:
            if prev and WIN_START <= d <= WIN_END and (dt.date.fromisoformat(d) - dt.date.fromisoformat(prev)).days > 45:
                print(f"FRED release {rid}: gap of {(dt.date.fromisoformat(d) - dt.date.fromisoformat(prev)).days} "
                      f"days between {prev} and {d}")
            prev = d


MONTHS = {m: i for i, m in enumerate(["january", "february", "march", "april", "may", "june", "july",
                                      "august", "september", "october", "november", "december"], 1)}
MONTHS.update({k[:3]: v for k, v in list(MONTHS.items())})
LINK = re.compile(r'<a href="[^"]*/newsevents/pressreleases/monetary(\d{8})a\.htm">([^<]*)</a>')
HIST_HEAD = re.compile(r'<h5 class="panel-heading[^"]*">([^<]*)</h5>')
CAL_MEET = re.compile(r'fomc-meeting__month[^>]*><strong>([^<]+)</strong>.*?fomc-meeting__date[^>]*>([^<]+)<', re.S)
CAL_YEAR = re.compile(r'(\d{4}) FOMC Meetings</a>')
fomc_excluded = []


def _last(regex, text, pos):
    m = None
    for m_ in regex.finditer(text, 0, pos):
        m = m_
    return m


def parse_fed(rows_out):
    """Statement days: links to monetaryYYYYMMDDa.htm whose anchor text is 'Statement' (historical
    pages) or 'HTML' under a 'Statement:' label (calendar page). Other monetary...a.htm links
    (a notation-vote 'Press Release', a 'Statement on Longer-Run Goals') are listed as excluded."""
    stmt = {}
    for p in sorted(SRC.glob("fed_*.htm")):
        html = p.read_text(encoding="utf-8", errors="replace")
        cal = p.name == "fed_fomccalendars.htm"
        for m in LINK.finditer(html):
            d = dt.datetime.strptime(m.group(1), "%Y%m%d").date().isoformat()
            text = m.group(2).strip()
            if cal:
                mm, yy = _last(CAL_MEET, html, m.start()), _last(CAL_YEAR, html, m.start())
                head = f"{mm.group(1)} {mm.group(2).strip()} {yy.group(1)}" if mm and yy else "?"
                is_stmt = text == "HTML" and "Statement:" in html[max(0, m.start() - 300):m.start()]
            else:
                hh = _last(HIST_HEAD, html, m.start())
                head = hh.group(1).strip() if hh else "?"
                is_stmt = text == "Statement"
            if not is_stmt:
                fomc_excluded.append((d, text, head, p.name))
                continue
            stmt.setdefault(d, (head, p.name))
    # scheduled future meetings from the calendar page (decision day = last day listed)
    cal = (SRC / "fed_fomccalendars.htm").read_text(encoding="utf-8", errors="replace")
    future = {}
    for mm in CAL_MEET.finditer(cal):
        yy = _last(CAL_YEAR, cal, mm.start())
        month_txt, date_txt = mm.group(1).strip(), mm.group(2).strip()
        last_month = month_txt.split("/")[-1].strip().lower()
        days_ = re.findall(r"\d+", date_txt)
        if not yy or last_month not in MONTHS or not days_ or "(" in date_txt:
            continue
        year = int(yy.group(1))
        mo = MONTHS[last_month]
        d = dt.date(year, mo, int(days_[-1])).isoformat()
        if d > WIN_END:
            future[d] = f"{month_txt} {date_txt} {year}"
    for d, (head, fname) in sorted(stmt.items()):
        if d < WIN_START or d > WIN_END:
            continue
        kind = "UNSCHEDULED" if ("unscheduled" in head or "notation" in head
                                 or "conference" in head) else "scheduled"
        rows_out.append(["FOMC", d, d, f"federalreserve.gov {fname}", "CONFIRMED",
                         f"{kind}; meeting '{head}'; statement monetary{d.replace('-', '')}a.htm; "
                         "decision day = statement day"])
    for d, head in sorted(future.items()):
        if d > UPCOMING_END:
            continue
        rows_out.append(["FOMC", d, d, "federalreserve.gov fed_fomccalendars.htm", "CONFIRMED",
                         f"scheduled meeting '{head}' listed on the FOMC calendar (future); decision day "
                         "= last meeting day; 14:00 ET statement -> that session"])
    for x in fomc_excluded:
        if WIN_START <= x[0] <= WIN_END:
            print(f"FOMC link EXCLUDED (not a policy statement link): {x[0]} '{x[1]}' under '{x[2]}' ({x[3]})")


def sec_filings(ticker):
    """All 8-K / 8-K/A filings with item 2.02 for a ticker from saved submissions files."""
    out = []
    for p in sorted(SRC.glob(f"sec_sub_{ticker}_*.json")):
        d = json.loads(p.read_text())
        block = d["filings"]["recent"] if "filings" in d else d
        n = len(block["accessionNumber"])
        for i in range(n):
            form = block["form"][i]
            items = block.get("items", [""] * n)[i] or ""
            if form not in ("8-K", "8-K/A") or "2.02" not in items.split(","):
                continue
            out.append({"acc": block["accessionNumber"][i], "form": form, "items": items,
                        "filingDate": block["filingDate"][i],
                        "accept": block["acceptanceDateTime"][i], "file": p.name})
    uniq = {r["acc"]: r for r in out}
    return sorted(uniq.values(), key=lambda r: r["accept"])


def accept_session(accept, days):
    """acceptanceDateTime is UTC (verified against the EDGAR filing index page, see
    verify_accept_tz) -> Eastern wall time -> session (before 16:00 ET that session,
    at or after 16:00 the next; a non-trading day rolls to the next session)."""
    t = dt.datetime.fromisoformat(accept.replace("Z", "+00:00")).astimezone(ET)
    d = t.date().isoformat()
    if t.hour >= 16:
        d = (t.date() + dt.timedelta(days=1)).isoformat()
    return next_session_on_or_after(d, days), t


def verify_accept_tz():
    p = SRC / "sec_index_JPM_0001628280-26-065582.htm"
    if not p.exists():
        raise SystemExit("EDGAR index page for the time-zone check is missing: run the fetch")
    html = p.read_text(errors="replace")
    m = re.search(r'Accepted</div>\s*<div class="info">([^<]+)<', html)
    shown = m.group(1).strip() if m else "?"
    d = json.loads((SRC / "sec_sub_JPM_CIK0000019617.json").read_text())["filings"]["recent"]
    i = d["accessionNumber"].index("0001628280-26-065582")
    conv = dt.datetime.fromisoformat(d["acceptanceDateTime"][i].replace("Z", "+00:00")).astimezone(ET)
    ok = shown == conv.strftime("%Y-%m-%d %H:%M:%S")
    print(f"TZ check: JSON {d['acceptanceDateTime'][i]} -> ET {conv:%Y-%m-%d %H:%M:%S}; "
          f"EDGAR index page 'Accepted' {shown}: {'MATCH' if ok else 'MISMATCH'}")
    if not ok:
        raise SystemExit("acceptanceDateTime time-zone assumption failed: stop")


def parse_sec(rows_out, days):
    if not (SRC / "sec_company_tickers.json").exists():
        print("SEC sources missing: JPM_EARN and REGIONAL_PEAK not built", file=sys.stderr)
        return {}
    verify_accept_tz()
    # JPM
    for r in sec_filings("JPM"):
        sess, t = accept_session(r["accept"], days)
        if r["filingDate"] < "2014-12-01":
            continue
        rows_out.append(["JPM_EARN", t.date().isoformat(), sess or "", f"SEC EDGAR {r['acc']} ({r['file']})",
                         "CONFIRMED", f"{r['form']} items {r['items']}; accepted {t:%Y-%m-%d %H:%M} ET"])
    # regional top 20: per calendar quarter of the session, the session most names map to
    coverage = {}
    per_q = collections.defaultdict(lambda: collections.defaultdict(set))
    for t_ in top20_tickers():
        fl = [r for r in sec_filings(t_) if r["filingDate"] >= "2014-12-01"]
        coverage[t_] = (len(fl), fl[0]["filingDate"] if fl else "", fl[-1]["filingDate"] if fl else "")
        for r in fl:
            sess, t = accept_session(r["accept"], days)
            if not sess:
                continue
            q = f"{sess[:4]}Q{(int(sess[5:7]) - 1) // 3 + 1}"
            per_q[q][sess].add(t_)
    for q in sorted(per_q):
        cnt = per_q[q]
        best = max(len(v) for v in cnt.values())
        tied = sorted(s for s, v in cnt.items() if len(v) == best)
        sess = tied[0]
        note = (f"{best} of top-20 names' 8-K 2.02 map to this session ({','.join(sorted(cnt[sess]))});"
                f" names filing in quarter: {len(set().union(*cnt.values()))}")
        if len(tied) > 1:
            note += f"; TIE with {','.join(tied[1:])}: earliest session taken"
        if sess < WIN_START or sess > WIN_END:
            continue
        rows_out.append(["REGIONAL_PEAK", sess, sess, f"SEC EDGAR 8-K item 2.02; calendar quarter of session {q}", "CONFIRMED", note])
    # upcoming January 2027: announced only if a primary page shows it; else EXPECTED from history
    jan_jpm = sorted(r[2] for r in rows_out if r[0] == "JPM_EARN" and r[2][5:7] == "01")
    jan_reg = sorted(r[2] for r in rows_out if r[0] == "REGIONAL_PEAK" and r[2][5:7] == "01")
    ir = SRC / "jpm_ir_quarterly_earnings.htm"
    ir_txt = re.sub(r"<[^>]+>", " ", ir.read_text(errors="replace")) if ir.exists() else ""
    jpm_ann = re.search(r"(January \d{1,2}, 2027)", ir_txt)
    if jpm_ann:
        rows_out.append(["JPM_EARN", jpm_ann.group(1), "", "jpmorganchase.com/ir/quarterly-earnings",
                         "CONFIRMED", "date text found on JPMorgan's own IR page"])
    elif jan_jpm:
        rows_out.append(["JPM_EARN", f"2027-01-{min(d[8:] for d in jan_jpm)}..2027-01-{max(d[8:] for d in jan_jpm)}",
                         "", "pattern of JPM January 8-K 2.02 sessions 2015-2026", "EXPECTED",
                         f"not announced on a saved primary page (JPM IR page saved {'but has no 2027 date in its HTML (page is script-rendered)' if ir_txt else 'not available'}); "
                         f"January sessions {', '.join(jan_jpm)}"])
    if jan_reg:
        rows_out.append(["REGIONAL_PEAK", f"2027-01-{min(d[8:] for d in jan_reg)}..2027-01-{max(d[8:] for d in jan_reg)}",
                         "", "pattern of January REGIONAL_PEAK sessions 2015-2026", "EXPECTED",
                         f"no top-20 bank date checked at a primary page; January peak sessions {', '.join(jan_reg)}"])
    return coverage


def parse_all():
    days = trading_days()
    rows = []
    parse_fred(rows)
    parse_fed(rows)
    coverage = parse_sec(rows, days)
    with OUT.open("w", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["class", "event_date", "session_date", "source", "confirmed", "notes"])
        for r in sorted(rows, key=lambda r: (r[0], r[1])):
            w.writerow(r)
    cov = HERE / "SEC_COVERAGE.tsv"
    with cov.open("w", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["ticker", "n_8k_item_2.02_since_2014-12", "first_filing", "last_filing"])
        for t, v in coverage.items():
            w.writerow([t, *v])
    c = collections.Counter(r[0] for r in rows)
    print("EVENT_DATES rows by class:", dict(sorted(c.items())))


if __name__ == "__main__":
    if "--parse" not in sys.argv:
        fetch_all()
    parse_all()
