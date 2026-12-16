#!/usr/bin/env python3
"""Visit Orlando weekly hotel read (Disney weekly watch, signal c).

Reads Visit Orlando's corporate blog index ONCE, opens the newest post ONCE,
extracts its "Data & Trends" hotel sentences (week ending, occupancy, room night
demand YoY, ADR), and prints them. With --append it adds one row per new
week-ending to baselines/visit_orlando_weekly.tsv.

Request discipline (root CLAUDE.md Data Hygiene, WQ-847/897):
  - at most TWO requests per run to one site (index, then the newest post); each
    URL is requested once, never retried;
  - any non-200, or a CAPTCHA / challenge / block-page marker, STOPS the run with
    rc 3 and the message names the site as stopped for the session;
  - no proxy, no varied client name.

Exit codes: 0 read OK · 1 page read but no hotel sentence found (post may not
carry Data & Trends this week; report it, do not hunt) · 3 STOP (refusal or
challenge) · 2 usage/other error.

This is a READING tool: it sets no threshold, band, trigger or consequence.
Spec: AGENTS/MARCO/domain/sources/TOURISM/DISNEY_WEEKLY_WATCH_SPEC.md
"""
import argparse
import datetime as dt
import html
import os
import re
import sys
import urllib.error
import urllib.request

BASE = "https://www.visitorlando.org"
INDEX = BASE + "/about/corporate-blog/"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
CHALLENGE = re.compile(r"(?i)captcha|just a moment|cf-challenge|access denied|attention required|are you a robot")
HERE = os.path.dirname(os.path.abspath(__file__))
TSV = os.path.normpath(os.path.join(HERE, "..", "baselines", "visit_orlando_weekly.tsv"))
HEADER = ["week_ending", "occupancy_pct", "occupancy_yoy_pct", "demand_yoy_pct", "adr_usd",
          "adr_yoy_pct", "pacing_note", "post_url", "read_at_et"]


class Stop(Exception):
    pass


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            code = r.status
            body = r.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        raise Stop(f"{url} -> HTTP {e.code}; STOP for this session (no retry)")
    except Exception as e:  # network failure is not a refusal, but we still do not retry
        raise Stop(f"{url} -> {type(e).__name__}: {e}; no retry this run")
    if code != 200 or CHALLENGE.search(body[:20000]) and "corporate-blog" not in body[:20000]:
        raise Stop(f"{url} -> HTTP {code} or challenge marker; STOP for this session (no retry)")
    return body


def text_of(page):
    t = re.sub(r"(?is)<script.*?</script>|<style.*?</style>", " ", page)
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    return re.sub(r"\s+", " ", t)


def pct(s):
    """'down 3.4%' -> -3.4 ; 'up 7.2%' -> 7.2 ; 'remained flat' -> 0.0"""
    m = re.search(r"(?i)(up|down|increase[ds]?|decrease[ds]?|declined|rose|fell|grew|trailed[^0-9]*by|surpassed[^0-9]*by|exceeded[^0-9]*by|ahead[^0-9]*by|behind[^0-9]*by)\s*(?:by\s*)?([0-9]+(?:\.[0-9]+)?)\s*%", s)
    if not m:
        return "flat" if re.search(r"(?i)\bflat\b", s) else ""
    sign = -1 if re.match(r"(?i)down|decrease|declined|fell|trailed|behind", m.group(1)) else 1
    return f"{sign * float(m.group(2)):+.1f}"


def iso_week(label, today):
    """'Dec. 5' or 'Jan. 31, 2026' -> ISO date; year inferred as the latest date not after today."""
    lab = label.replace(".", "").strip()
    for fmt in ("%b %d, %Y", "%B %d, %Y", "%b %d", "%B %d"):
        try:
            d = dt.datetime.strptime(lab, fmt).date()
        except ValueError:
            continue
        if "%Y" not in fmt:
            d = d.replace(year=today.year)
            if d > today:
                d = d.replace(year=today.year - 1)
        return d.isoformat()
    return label


def window(t, start, n=220):
    """Sentence-ish window that does not stop at a decimal point."""
    seg = t[start:start + n]
    m = re.search(r"\.\s+[A-Z]", seg)
    return seg[:m.start() + 1] if m else seg


def parse(t, today):
    out = {}
    m = re.search(r"(?i)occupancy rate for the week ending ([A-Za-z]{3,9}\.? \d{1,2}(?:, \d{4})?),? (?:was|is) ([0-9.]+)%", t)
    if m:
        out["week_ending"] = iso_week(m.group(1), today)
        out["occupancy_pct"] = m.group(2)
        out["occupancy_yoy_pct"] = pct(window(t, m.end(), 80))
    m = re.search(r"(?i)room night demand", t)
    if m:
        out["demand_yoy_pct"] = pct(window(t, m.start()))
    m = re.search(r"(?i)average daily rate", t)
    if m:
        w = window(t, m.start())
        mm = re.search(r"\$([0-9,]+\.[0-9]{2})", w)
        if mm:
            out["adr_usd"] = mm.group(1).replace(",", "")
            out["adr_yoy_pct"] = pct(w[mm.end():]) or pct(w[:mm.start()])
    m = re.search(r"(?i)advance bookings|pacing", t)
    if m:
        out["pacing_note"] = window(t, m.start()).strip()
    return out


def main():
    ap = argparse.ArgumentParser(description="Visit Orlando weekly hotel read (two requests max, no retry)")
    ap.add_argument("--append", action="store_true", help="append a new week to baselines/visit_orlando_weekly.tsv")
    ap.add_argument("--post", help="read this post URL instead of the index's newest (one request)")
    a = ap.parse_args()
    now = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    try:
        if a.post:
            url = a.post
        else:
            idx = get(INDEX)
            m = re.search(r'href="(/about/corporate-blog/post/[^"]+)"', idx)
            if not m:
                print("INDEX read, no post link found; layout changed. rc 1")
                return 1
            url = BASE + m.group(1)
        t = text_of(get(url))
    except Stop as e:
        print("STOP:", e)
        return 3
    row = parse(t, dt.date.today())
    print(f"post: {url}")
    for k in HEADER[:7]:
        print(f"  {k}: {row.get(k, '')}")
    if "week_ending" not in row:
        print("No 'occupancy rate for the week ending' sentence in the newest post. rc 1")
        return 1
    if a.append:
        new = not os.path.exists(TSV)
        if not new:
            with open(TSV, encoding="utf-8") as f:
                if any(line.split("\t")[0] == row["week_ending"] for line in f):
                    print("week already in TSV; nothing appended")
                    return 0
        with open(TSV, "a", encoding="utf-8", newline="\n") as f:
            if new:
                f.write("\t".join(HEADER) + "\n")
            row.update(post_url=url, read_at_et=now)
            f.write("\t".join(str(row.get(k, "")) for k in HEADER) + "\n")
        print("appended ->", TSV)
    return 0


if __name__ == "__main__":
    sys.exit(main())
