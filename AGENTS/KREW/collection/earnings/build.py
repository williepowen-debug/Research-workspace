#!/usr/bin/env python3
"""SET 5B build: Q4 2026 earnings calendar for KRE's top 30 holdings and six large banks.

Rules: RULES.md (committed before any table). Reads only saved files in source/ (fetch.py
saves them). Run from the repository root:
    .venv/bin/python -I AGENTS/KREW/collection/earnings/build.py > AGENTS/KREW/collection/earnings/OUTPUT.txt
Writes per_name.csv, by_day.csv, by_day_q4_2025.csv.
"""
import csv
import datetime as dt
import html
import json
import pathlib
import re
import sys
from zoneinfo import ZoneInfo

import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / "source"
ROOT = HERE.parents[3]
HOLDINGS = ROOT / "AGENTS/KREW/collection/rebalance/2026-12-18/source/holdings-daily-us-en-kre.xlsx"
HOLDINGS_SHA = "0fbeb494ea9f2078945121b259c31ccb4b93614f1b8ab802e4a1bc927fa0a0e1"
ET = ZoneInfo("America/New_York")
LARGE = ["JPM", "BAC", "WFC", "C", "USB", "PNC"]
LARGE_NAMES = {"JPM": "JPMORGAN CHASE & CO", "BAC": "BANK OF AMERICA CORP", "WFC": "WELLS FARGO & CO",
               "C": "CITIGROUP INC", "USB": "US BANCORP", "PNC": "PNC FINANCIAL SERVICES GROUP"}
# NYSE full-day closures in the windows used (RULES.md § Session rule)
HOLIDAYS = {"2026-01-01", "2026-01-19", "2026-02-16", "2027-01-01", "2027-01-18", "2027-02-15"}
WIN = (dt.datetime(2026, 1, 1, tzinfo=ET), dt.datetime(2026, 3, 15, 23, 59, tzinfo=ET))

# Filings with item 2.02 that are NOT the results release. Clarification of the RULES.md
# selection made after the data was seen: WesBanco filed its date announcement under item 2.02.
NOT_RELEASE = {
    "0001193125-26-002643": "WSBC 2026-01-05 item 2.02 8-K is the announcement of the release date "
                            "(exhibit 99.1 saved: 'Results ... expected to be released after the market close "
                            "on Tuesday, January 27, 2026'), not the release",
}

# CONFIRMED Q4 2026 dates: each checked against the text of the saved company page.
# (ticker, release date, ET time or None, saved file, regex that must match the page text, url, basis)
CONFIRMED = [
    ("JPM", "2027-01-14", "06:45", "ir_JPM_2026-calls.htm",
     r"Fourth-quarter 2026 – Thursday, January 14, 2027 at 8:30 a\.m\. \(Eastern\).{0,80}released at approximately 6:45 a\.m\. \(Eastern\)",
     "https://www.jpmorganchase.com/ir/news/2025/jpmc-announces-conference-calls-to-review-first-quarter-second-quarter-third-quarter-and-fourth-quarter-2026-earnings",
     "JPMorganChase release of 2025-05-21: results at about 6:45 a.m. ET, call 8:30 a.m. ET; its 2027 update release (ir_JPM_2027-update.htm) changes only 2027 dates"),
    ("C", "2027-01-14", "08:00", "ir_C_2025-2026-calls.htm",
     r"approximately 8 a\.m\. \(ET\).{0,400}4Q26 – Thursday, January 14, 2027",
     "https://www.citigroup.com/global/news/press-release/2025/citi-third-fourth-quarter-2025-and-2026-earnings-calls",
     "Citigroup release of 2025-09-12: results by press release at about 8 a.m. ET"),
    ("USB", "2027-01-15", "BMO", "ir_USB_4Q26-date-update.pdf",
     r"Friday, Jan\. 15, 2027 before the market opens",
     "https://s203.q4cdn.com/711684571/files/doc_news/U-S--Bancorp-Updates-Date-and-Time-of-Fourth-Quarter-Earnings-Conference-Call-2026.pdf",
     "U.S. Bancorp release of 2026-11-24 (PDF on its investor-relations file host): results before the NYSE opens; replaces the earlier 2027-01-19 schedule"),
    ("TFC", "2027-01-20", None, "ir_TFC_2026-calls.htm",
     r"Fourth quarter 2026 – Wednesday, January 20, 2027 , at 8 a\.m\. ET",
     "https://ir.truist.com/2025-05-01-Truist-provides-schedule-for-2026-earnings-conference-calls",
     "Truist release of 2025-05-01 gives the call date and time (8 a.m. ET), not the release time; the session uses last year's release time per RULES.md; ir_TFC_2027-calls.htm lists only 2027 dates"),
]


def page_text(fname):
    p = SRC / fname
    if p.suffix == ".pdf":
        from pdfminer.high_level import extract_text
        t = extract_text(str(p))
    else:
        h = p.read_text(errors="replace")
        h = re.sub(r"(?s)<(script|style)[^>]*>.*?</\1>", " ", h)
        t = html.unescape(re.sub(r"<[^>]+>", " ", h))
    return re.sub(r"\s+", " ", t).replace(" ", " ")


def is_session(d):
    return d.weekday() < 5 and d.isoformat() not in HOLIDAYS


def session_of(t):
    """t: aware ET datetime of the release -> session date (RULES.md § Session rule)."""
    d = t.date()
    if t.hour >= 16:
        d += dt.timedelta(days=1)
    while not is_session(d):
        d += dt.timedelta(days=1)
    return d


def nth_weekday(d):
    return (d.day - 1) // 7 + 1


def week_of_month(d):
    """Calendar week of the month, Monday-start, week 1 = the week holding the 1st."""
    first = d.replace(day=1)
    return (d.day + first.weekday() - 1) // 7 + 1


def map_to_2027(t):
    """RULES.md Amendment 1 (primary): same weekday in the same calendar week of the same month,
    one year on, same clock time."""
    w, wd = week_of_month(t.date()), t.weekday()
    first = dt.date(t.year + 1, t.month, 1)
    d = first - dt.timedelta(days=first.weekday()) + dt.timedelta(weeks=w - 1, days=wd)
    note = ""
    if d.month != t.month:
        d = t.date() + dt.timedelta(days=364)
        note = "target day outside the month: same weekday 364 days later used"
    return dt.datetime(d.year, d.month, d.day, t.hour, t.minute, tzinfo=ET), w, note


def map_to_2027_rule1(t):
    """Rule 1 as committed (kept for comparison): same month, same weekday, same ordinal."""
    n, wd, month = nth_weekday(t.date()), t.weekday(), t.month
    year = t.year + 1
    first = dt.date(year, month, 1)
    days = [first + dt.timedelta(days=i) for i in range(31)
            if (first + dt.timedelta(days=i)).month == month and (first + dt.timedelta(days=i)).weekday() == wd]
    note = ""
    if n > len(days):
        note = f"no {n}th such weekday in {year}-{month:02d}: last one used"
        n = len(days)
    d = days[n - 1]
    return dt.datetime(d.year, d.month, d.day, t.hour, t.minute, tzinfo=ET), n, note


def top30():
    d = pd.read_excel(HOLDINGS, header=4)
    d = d[d["Ticker"].notna() & (d["Ticker"].astype(str).str.strip() != "-") & d["Weight"].notna()]
    d = d.sort_values("Weight", ascending=False, kind="stable").head(30)
    return [(str(r.Ticker).strip().upper(), str(r.Name).strip(), float(r.Weight)) for r in d.itertuples()]


def utc_check():
    """acceptanceDateTime read as UTC must equal the EDGAR index page's Eastern 'Accepted' time."""
    sub = json.loads((SRC / "sec_sub_WSBC_CIK0000203596.json").read_text())["filings"]["recent"]
    ok_all = True
    for p in sorted(SRC.glob("sec_index_WSBC_*.htm")):
        acc = p.stem.replace("sec_index_WSBC_", "")
        shown = re.search(r'Accepted</div>\s*<div class="info">([^<]+)<', p.read_text(errors="replace")).group(1).strip()
        i = sub["accessionNumber"].index(acc)
        conv = dt.datetime.fromisoformat(sub["acceptanceDateTime"][i].replace("Z", "+00:00")).astimezone(ET)
        ok = shown == conv.strftime("%Y-%m-%d %H:%M:%S")
        ok_all &= ok
        print(f"UTC check {acc}: JSON {sub['acceptanceDateTime'][i]} -> ET {conv:%Y-%m-%d %H:%M:%S}; "
              f"index page 'Accepted' {shown}: {'MATCH' if ok else 'MISMATCH'}")
    if not ok_all:
        raise SystemExit("acceptanceDateTime time-zone assumption failed: stop")


def q4_2025_from_edgar(ticker, cik_map):
    cik = cik_map.get(ticker)
    files = sorted(SRC.glob(f"sec_sub_{ticker}_*.json"))
    hits, skipped = [], []
    for p in files:
        d = json.loads(p.read_text())
        b = d["filings"]["recent"] if "filings" in d else d
        for i in range(len(b["accessionNumber"])):
            if b["form"][i] not in ("8-K", "8-K/A") or "2.02" not in (b["items"][i] or "").split(","):
                continue
            t = dt.datetime.fromisoformat(b["acceptanceDateTime"][i].replace("Z", "+00:00")).astimezone(ET)
            if not (WIN[0] <= t <= WIN[1]):
                continue
            if b["accessionNumber"][i] in NOT_RELEASE:
                skipped.append(b["accessionNumber"][i])
                continue
            hits.append((t, b["accessionNumber"][i], b["form"][i], b["items"][i], p.name))
    hits.sort()
    return cik, hits, skipped


def ozk_from_ir():
    t = page_text("ir_OZK_4Q25-release.htm")
    m = re.search(r"Bank OZK Announces Fourth Quarter and Full Year 2025 Earnings (\d{1,2})/(\d{1,2})/(\d{4}) at (\d{1,2}):(\d\d) (AM|PM) EST", t)
    if not m:
        raise SystemExit("OZK release page: date/time line not found")
    mo, dd, yy, hh, mi, ap = m.groups()
    h = int(hh) % 12 + (12 if ap == "PM" else 0)
    return dt.datetime(int(yy), int(mo), int(dd), h, int(mi), tzinfo=ET)


def main():
    import hashlib
    assert hashlib.sha256(HOLDINGS.read_bytes()).hexdigest() == HOLDINGS_SHA, "holdings file changed"
    utc_check()
    tick = json.loads((SRC / "sec_company_tickers.json").read_text())
    cik_map = {}
    for v in tick.values():
        cik_map.setdefault(v["ticker"].upper(), str(v["cik_str"]).zfill(10))
    names = [(t, n, w, "KRE") for t, n, w in top30()] + [(t, LARGE_NAMES[t], None, "LARGE") for t in LARGE]
    conf = {}
    for tk, date, tm, fname, rx, url, basis in CONFIRMED:
        if not re.search(rx, page_text(fname)):
            raise SystemExit(f"CONFIRMED {tk}: text not found in {fname}")
        conf[tk] = (date, tm, fname, url, basis)
    manifest = {r["path"]: r for r in csv.DictReader((HERE / "MANIFEST.tsv").open(), delimiter="\t")}

    rows = []
    for tk, name, w, group in names:
        notes = []
        cik, hits, skipped = q4_2025_from_edgar(tk, cik_map)
        for a in skipped:
            notes.append(NOT_RELEASE[a])
        if hits:
            t25, acc, form, items, srcf = hits[0]
            src25 = f"EDGAR {form} {acc} items {items} ({srcf})"
            if len(hits) > 1:
                notes.append("other item 2.02 filings in window: " + ", ".join(h[1] for h in hits[1:]))
        elif tk == "OZK":
            t25, acc = ozk_from_ir(), ""
            src25 = "Bank OZK release page ir_OZK_4Q25-release.htm ('1/20/2026 at 4:05 PM EST'); Bank OZK files its reports with its bank regulator, not on EDGAR (its EDGAR CIK has no item 2.02 8-K in the window)"
        else:
            t25, acc, src25 = None, "", "no Q4 2025 release found"
        s25 = session_of(t25) if t25 else None

        if tk in conf:
            date, tm, fname, url, basis = conf[tk]
            d = dt.date.fromisoformat(date)
            if tm == "BMO":
                rel = dt.datetime(d.year, d.month, d.day, 8, 0, tzinfo=ET)
                time_txt = "before the open"
            elif tm:
                hh, mm = map(int, tm.split(":"))
                rel = dt.datetime(d.year, d.month, d.day, hh, mm, tzinfo=ET)
                time_txt = f"about {tm} ET"
            else:
                rel = dt.datetime(d.year, d.month, d.day, t25.hour, t25.minute, tzinfo=ET)
                time_txt = f"time not given; last year's {t25:%H:%M} ET used"
            status = "CONFIRMED"
            src26 = f"{url} (read {manifest['source/' + fname]['read_time']}); {basis}"
        elif t25:
            rel, n, note = map_to_2027(t25)
            if note:
                notes.append(note)
            time_txt = f"{rel:%H:%M} ET (last year's time)"
            status = "ESTIMATED"
            src26 = (f"pattern, not an announcement: Q4 2025 release {t25:%a %Y-%m-%d %H:%M} ET, calendar week {n} of "
                     f"{t25:%B}; same weekday in week {n} of {rel:%B %Y}")
        else:
            rel, time_txt, status, src26 = None, "", "UNDATED", "no announcement and no Q4 2025 date"
        s26 = session_of(rel) if rel else None
        if status == "ESTIMATED":
            r1, _, note1 = map_to_2027_rule1(t25)
            s26_r1 = session_of(r1)
            if note1:
                notes.append("rule 1: " + note1)
        else:
            s26_r1 = s26
        rows.append({
            "group": group, "ticker": tk, "name": name,
            "weight_pct_2026-12-02": f"{w:.6f}" if w is not None else "",
            "cik": cik or "",
            "q4_2025_accession": acc,
            "q4_2025_release_et": f"{t25:%Y-%m-%d %H:%M}" if t25 else "",
            "q4_2025_weekday": f"{t25:%a}" if t25 else "",
            "q4_2025_session": s25.isoformat() if s25 else "",
            "q4_2025_source": src25,
            "q4_2026_release_date": f"{rel:%Y-%m-%d}" if rel else "",
            "q4_2026_release_weekday": f"{rel:%a}" if rel else "",
            "q4_2026_release_time": time_txt,
            "q4_2026_session": s26.isoformat() if s26 else "",
            "status": status,
            "q4_2026_session_rule1": s26_r1.isoformat() if s26_r1 else "",
            "q4_2026_source": src26,
            "notes": "; ".join(notes),
        })

    cols = list(rows[0].keys())
    with (HERE / "per_name.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

    def by_day(key, out):
        days = {}
        for r in rows:
            s = r[key]
            if not s:
                continue
            e = days.setdefault(s, {"kre": [], "w": 0.0, "large": []})
            if r["group"] == "KRE":
                e["kre"].append(r["ticker"])
                e["w"] += float(r["weight_pct_2026-12-02"])
            else:
                e["large"].append(r["ticker"])
        out_rows = []
        for s in sorted(days):
            e = days[s]
            out_rows.append({"session": s, "weekday": dt.date.fromisoformat(s).strftime("%a"),
                             "kre_names_reporting": len(e["kre"]), "kre_weight_sum_pct": f"{e['w']:.3f}",
                             "kre_tickers": " ".join(e["kre"]), "large_banks_same_session": " ".join(e["large"])})
        if key.startswith("q4_2026_session"):
            st = {r["ticker"]: r["status"] for r in rows}
            for o in out_rows:
                ks = o["kre_tickers"].split()
                o["kre_confirmed"] = sum(st[k] == "CONFIRMED" for k in ks)
                o["kre_estimated"] = sum(st[k] == "ESTIMATED" for k in ks)
        with (HERE / out).open("w", newline="") as f:
            w = csv.DictWriter(f, list(out_rows[0].keys()), lineterminator="\n")
            w.writeheader()
            w.writerows(out_rows)
        return out_rows

    d26 = by_day("q4_2026_session", "by_day.csv")
    d25 = by_day("q4_2025_session", "by_day_q4_2025.csv")
    d26r1 = by_day("q4_2026_session_rule1", "by_day_rule1.csv")

    kre = [r for r in rows if r["group"] == "KRE"]
    print(f"\nHoldings: {HOLDINGS.relative_to(ROOT)} (As of 02-Dec-2026), top 30 weight sum "
          f"{sum(float(r['weight_pct_2026-12-02']) for r in kre):.3f}%")
    for g in ("KRE", "LARGE"):
        sub = [r for r in rows if r["group"] == g]
        c = {s: sum(r["status"] == s for r in sub) for s in ("CONFIRMED", "ESTIMATED", "UNDATED")}
        print(f"{g}: {len(sub)} names; " + ", ".join(f"{k} {v}" for k, v in c.items()))
    print("\nPer name:")
    for r in rows:
        print(f"  {r['group']:5} {r['ticker']:5} w={r['weight_pct_2026-12-02'] or '-':>9}  Q4 2025 {r['q4_2025_release_et']} "
              f"{r['q4_2025_weekday']} -> session {r['q4_2025_session']} | Q4 2026 {r['q4_2026_release_date']} "
              f"{r['q4_2026_release_weekday']} {r['q4_2026_release_time']} -> session {r['q4_2026_session']} {r['status']}"
              + (f" (rule 1: {r['q4_2026_session_rule1']})" if r["q4_2026_session_rule1"] != r["q4_2026_session"] else "")
              + (f" | {r['notes']}" if r["notes"] else ""))
    for label, dd in (("Q4 2026 sessions, primary rule (Amendment 1) (by_day.csv)", d26),
                      ("Q4 2026 sessions, rule 1 as first committed (by_day_rule1.csv)", d26r1),
                      ("Q4 2025 actual sessions (by_day_q4_2025.csv)", d25)):
        print(f"\n{label}:")
        for o in dd:
            print(f"  {o['session']} {o['weekday']}  n={o['kre_names_reporting']:2}  w={o['kre_weight_sum_pct']:>6}%  "
                  f"{o['kre_tickers']}" + (f"  | large: {o['large_banks_same_session']}" if o["large_banks_same_session"] else ""))
        top = sorted(dd, key=lambda o: (-float(o["kre_weight_sum_pct"]), -o["kre_names_reporting"], o["session"]))[:3]
        print("  Three heaviest: " + "; ".join(f"{o['session']} ({o['weekday']}, {o['kre_names_reporting']} names, "
                                             f"{o['kre_weight_sum_pct']}%)" for o in top))


if __name__ == "__main__":
    main()
