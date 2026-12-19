#!/usr/bin/env python3
"""ORACLE prediction-market fetcher — Polymarket Gamma API (public, no auth).

Usage:
  python3 polymarket.py search "<query>" [-n N]   # discover markets + slugs
  python3 polymarket.py market <slug>             # one market, full detail
  python3 polymarket.py event  <slug>             # grouped event (multi-outcome)
  python3 polymarket.py pull [--log] [--json]     # fetch everything in watchlist.tsv

Design notes:
  - outcomePrices[Yes] IS the market-implied probability (0-1).
  - oneDayPriceChange / oneWeekPriceChange give deltas without local history.
  - THIN-LIQUIDITY GUARDRAIL (memory: finding_thin_liquidity_prediction_market_discipline):
    a single print on a low-volume contract is NOT a "hold". Markets below the
    liquidity/volume floor are flagged `thin=True` so downstream never marks on one print.
  - `pull --log` appends a timestamped row per market to workbook/ODDS_LOG.tsv (the
    machine-readable time series). KB.tsv stays the 13-col knowledge base for claims.
"""
import sys, os, json, argparse, datetime, re, time
import requests

GAMMA = "https://gamma-api.polymarket.com"
DATA_API = "https://data-api.polymarket.com"
HISTORY_WINDOW_DAYS = 14   # the API refuses a span over 15 days
HISTORY_DAYS = 98          # 7 windows; covers the 90-day delta
HERE = os.path.dirname(os.path.abspath(__file__))
ORACLE_DIR = os.path.dirname(HERE)                      # AGENTS/ORACLE
WATCHLIST = os.path.join(ORACLE_DIR, "watchlist.tsv")
ODDS_LOG = os.path.join(ORACLE_DIR, "workbook", "ODDS_LOG.tsv")
HISTORY = os.path.join(ORACLE_DIR, "workbook", "HISTORY.tsv")  # full daily series (CLOB backfill)

THIN_LIQUIDITY = 5000.0   # USD order-book depth — below this a single $5-50K bet moves 5-10pp
THIN_VOLUME = 5000.0      # USD lifetime volume floor


def _get(path, params=None, tries=3):
    last = None
    for _ in range(tries):
        try:
            r = requests.get(GAMMA + path, params=params, timeout=25)
            r.raise_for_status()
            return r.json()
        except Exception as e:  # noqa: BLE001
            last = e
    raise last


GAMMA_PAGE = 100  # Gamma /markets silently caps `limit` at 100 (verified 2026-09-24): a larger limit returns 100 rows, no error.


def _get_paged(path, params, total):
    """Fetch up to `total` rows via offset paging. Gamma truncates any single request to
    GAMMA_PAGE rows WITHOUT an error, so a bare `limit=250` returned the top 100 and looked
    complete — coverage's effective liquidity floor was ~$959K, and it could never see a
    $2.8M event whose legs carry $95–141K each (US-Iran ceasefire, found 2026-09-24)."""
    out = []
    for off in range(0, total, GAMMA_PAGE):
        page = _get(path, dict(params, limit=min(GAMMA_PAGE, total - off), offset=off))
        if not page:
            break
        out.extend(page)
        if len(page) < min(GAMMA_PAGE, total - off):
            break
    return out


def _f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def parse_market(m):
    """Normalize a Gamma market object into ORACLE's fields."""
    outs, prices = m.get("outcomes"), m.get("outcomePrices")
    try:
        outs = json.loads(outs) if isinstance(outs, str) else (outs or [])
    except json.JSONDecodeError:
        outs = []
    try:
        prs = [float(p) for p in (json.loads(prices) if isinstance(prices, str) else (prices or []))]
    except (json.JSONDecodeError, TypeError, ValueError):
        prs = []
    yes = None
    if outs and prs:
        for o, p in zip(outs, prs):
            if str(o).strip().lower() == "yes":
                yes = p
                break
        if yes is None:
            yes = prs[0]
    liq = _f(m.get("liquidityNum"))
    if liq is None:
        liq = _f(m.get("liquidity"))
    vol = _f(m.get("volumeNum"))
    if vol is None:
        vol = _f(m.get("volume"))
    thin = (liq is not None and liq < THIN_LIQUIDITY) or (vol is not None and vol < THIN_VOLUME)
    toks = m.get("clobTokenIds")
    try:
        toks = json.loads(toks) if isinstance(toks, str) else (toks or [])
    except json.JSONDecodeError:
        toks = []
    end = (m.get("endDate") or "")[:10]
    days_left = None
    if end:
        try:
            days_left = (datetime.date.fromisoformat(end) - datetime.date.today()).days
        except ValueError:
            days_left = None
    # Trust the authoritative `closed` flag — NOT a past endDate. Some live markets
    # (e.g. distribution-event rungs) carry stale endDate metadata in the past while
    # closed=False/active=True and still trading; inferring resolved from days_left<0
    # false-flags those (caught 2026-06-22: China-GDP, unemployment-ladder rungs).
    resolved = bool(m.get("closed"))
    stale_end = (not resolved) and (days_left is not None and days_left < 0)  # past date but still open
    expiring = (not resolved) and days_left is not None and 0 <= days_left <= 7
    return {
        "question": m.get("question"),
        "slug": m.get("slug"),
        "yes": yes,
        "outcomes": list(zip(outs, prs)) if outs and prs else [],
        "volume": vol,
        "liquidity": liq,
        "d1": _f(m.get("oneDayPriceChange")),
        "d7": _f(m.get("oneWeekPriceChange")),
        "end": end,
        "days_left": days_left,
        "active": m.get("active"),
        "closed": m.get("closed"),
        "thin": thin,
        "resolved": resolved,
        "expiring": expiring,
        "stale_end": stale_end,
        "yes_token": toks[0] if toks else None,   # clobTokenIds[0] == YES outcome
    }


def market_by_slug(slug):
    d = _get("/markets", {"slug": slug})
    return parse_market(d[0]) if d else None


def closed_outcome(slug):
    """What a pin that left the active feed actually became (KB-ORC-101; MAINTENANCE 2026-09-17).
    Gamma drops resolved markets from the default query, so "not found" alone cannot tell a
    resolution from a bad slug. Returns 'RESOLVED YES|NO ... closed <time>' or None."""
    d = _get("/markets", {"slug": slug, "closed": "true"})
    if not d:
        return None
    m = d[0]
    try:
        prices = [float(x) for x in json.loads(m.get("outcomePrices") or "[]")]
        names = json.loads(m.get("outcomes") or "[]")
    except (TypeError, ValueError):
        return None
    if len(prices) != len(names) or not prices or max(prices) < 0.99:
        return f"CLOSED, no clean outcome (prices {prices})"
    return f"RESOLVED {names[prices.index(max(prices))].upper()}, closed {str(m.get('closedTime'))[:16]}Z"


def event_by_slug(slug):
    d = _get("/events", {"slug": slug})
    if not d:
        return None
    e = d[0]
    return {
        "title": e.get("title"),
        "slug": e.get("slug"),
        "volume": _f(e.get("volume")),
        "markets": [parse_market(mm) for mm in e.get("markets", [])],
    }


def search(q, n=6):
    d = _get("/public-search", {"q": q, "limit_per_type": n, "events_status": "active"})
    return d.get("events", []) if isinstance(d, dict) else []


# ---------- formatting ----------
def _pct(x):
    return "  —  " if x is None else f"{x*100:5.1f}%"


def _delta(x):
    if x is None:
        return "   —  "
    return f"{x*100:+5.1f}"


def _money(x):
    if x is None:
        return "—"
    for u, d in ((1e9, "B"), (1e6, "M"), (1e3, "K")):
        if abs(x) >= u:
            return f"${x/u:.1f}{d}"
    return f"${x:.0f}"


def fmt_row(label, m, tier=""):
    flag = " ⚠thin" if m.get("thin") else ""
    if m.get("resolved"):
        flag += " ⛔RESOLVED"
    elif m.get("expiring"):
        flag += f" ⏳{m['days_left']}d"
    elif m.get("stale_end"):
        flag += " ⏮stale-date"   # endDate in the past but still open — ignore the date
    return (f"{label[:34]:34} {tier:5} {_pct(m['yes'])}  Δ1d {_delta(m['d1'])}  Δ7d {_delta(m['d7'])}  "
            f"vol {_money(m['volume']):>7}  liq {_money(m['liquidity']):>7}  ends {m['end']}{flag}")


# ---------- commands ----------
def cmd_search(args):
    for e in search(args.query, args.n):
        mk = e.get("markets", [])
        print(f"\n▸ {e.get('title')}  [{_money(_f(e.get('volume')))}]  slug={e.get('slug')}")
        for m in mk[:6]:
            pm = parse_market(m)
            print(f"    {_pct(pm['yes'])}  {(pm['question'] or '')[:60]:60}  slug={pm['slug']}")


def cmd_market(args):
    m = market_by_slug(args.slug)
    if not m:
        print("not found"); return
    print(json.dumps(m, indent=2) if args.json else fmt_row(m["question"] or m["slug"], m))


def cmd_event(args):
    e = event_by_slug(args.slug)
    if not e:
        print("not found"); return
    print(f"▸ {e['title']}  [{_money(e['volume'])}]")
    for m in sorted(e["markets"], key=lambda x: (x["yes"] or 0), reverse=True):
        q = (m["question"] or m["slug"])[:60]
        print(f"   {_pct(m['yes'])}  Δ7d {_delta(m['d7'])}  {q:60} vol {_money(m['volume']):>7} liq {_money(m['liquidity']):>7}  slug={m['slug']}")


def _history_window(token, start, end, tries=4):
    """One prices-history window. A 4xx other than 429 raises at once (410 = retired, 400 = bad span)."""
    for i in range(tries):
        r = requests.get(DATA_API + "/v2/prices-history",
                         params={"tokenId": token, "start": start, "end": end, "fidelity": 60}, timeout=25)
        if (r.status_code == 429 or r.status_code >= 500) and i < tries - 1:
            time.sleep(2 * (i + 1))
            continue
        r.raise_for_status()
        return r.json()["data"]


def clob_history(token, now=None, fetch=_history_window, pause=0.15):
    """Daily YES-price series, oldest-first: [(UTC date, price), ...] over HISTORY_DAYS. The price is the day's
    FIRST (00:00Z), the convention of every older HISTORY.tsv row (9 of 9 checked 2026-12-19); only the final
    date carries the latest price, so the last row is "now" and the next run replaces it.

    The old CLOB host's interval=max call is retired (410 since 2026-12-11); its replacement refuses a
    span over 15 days, so this walks 14-day windows. An empty window is allowed (market not listed yet,
    or no trades); an empty series, or any HTTP error, raises instead of returning a short answer."""
    if not token:
        return []
    now = int(now or time.time())
    span = HISTORY_WINDOW_DAYS * 86400
    first, latest = {}, (0, None)               # first: UTC date -> (timestamp, price)
    start = now - HISTORY_DAYS * 86400
    while start < now:
        end = min(start + span, now)
        for p in fetch(token, start, end):
            ts, price = int(p["timestamp"]), float(p["price"])
            day = datetime.datetime.fromtimestamp(ts, datetime.timezone.utc).strftime("%Y-%m-%d")
            if day not in first or ts < first[day][0]:
                first[day] = (ts, price)
            latest = max(latest, (ts, price))
        start = end
        time.sleep(pause)
    if not first:
        raise ValueError(f"prices-history returned no points in {HISTORY_DAYS} days")
    days = sorted(first)
    return [(d, first[d][1]) for d in days[:-1]] + [(days[-1], latest[1])]


def merge_history(old, new, replace_slugs):
    """Rows are (slug, label, date, prob-as-text). New rows win on (slug, date); older dates are KEPT, because a
    fetch now covers only HISTORY_DAYS. Slugs in replace_slugs (event pins, whose leg can change) are replaced
    whole, so two legs are never spliced into one series."""
    fresh = {r[0] for r in new}
    rows = {(r[0], r[2]): r for r in old if not (r[0] in replace_slugs and r[0] in fresh)}
    rows.update({(r[0], r[2]): r for r in new})
    order = {}
    for r in list(old) + list(new):
        order.setdefault(r[0], len(order))
    return sorted(rows.values(), key=lambda r: (order[r[0]], r[2]))


def _spark(series, width=24):
    """ASCII sparkline of a (date,prob) series, sampled to `width` columns, scaled 0-100%."""
    blocks = "▁▂▃▄▅▆▇█"
    vals = [p for _, p in series]
    if not vals:
        return ""
    if len(vals) > width:
        step = len(vals) / width
        vals = [vals[min(len(vals) - 1, int(i * step))] for i in range(width)]
    return "".join(blocks[min(7, max(0, int(round(v * 7))))] for v in vals)  # 0-1 -> 0-7


def _val_days_ago(series, n):
    """Prob at the point nearest `n` days before the last point; None if series too short."""
    if not series:
        return None
    last_day = datetime.date.fromisoformat(series[-1][0])
    target = last_day - datetime.timedelta(days=n)
    best = None
    for day, p in series:
        d = datetime.date.fromisoformat(day)
        if d <= target:
            best = p
    return best


def _traj_stats(series):
    if not series:
        return None
    now = series[-1][1]
    lo = min(p for _, p in series); hi = max(p for _, p in series)
    return {
        "now": now, "created": series[0][1], "created_day": series[0][0],
        "d7": _val_days_ago(series, 7), "d30": _val_days_ago(series, 30), "d90": _val_days_ago(series, 90),
        "lo": lo, "hi": hi, "n": len(series),
        # spiky = wide range AND current sits near the low end (round-tripped)
        "spiky": (hi - lo) > 0.40 and (now - lo) < 0.15,
    }


def cmd_history(args):
    """Backfill + render full daily trajectory for every watchlist market (data-api prices-history)."""
    wl = _read_watchlist()
    if not wl:
        print(f"watchlist empty/missing: {WATCHLIST}"); return
    rows, allseries, failed = [], [], 0
    for w in wl:
        try:
            if w["type"] == "event":
                e = event_by_slug(w["slug"]); mkts = e["markets"] if e else []
                m = sorted(mkts, key=lambda x: (x["yes"] or 0), reverse=True)[:1]
                m = m[0] if m else None
            else:
                m = market_by_slug(w["slug"])
            if not m or not m.get("yes_token"):
                failed += 1; print(f"  ! {w['label']}: no token"); continue
            series = clob_history(m["yes_token"])
            s = _traj_stats(series)
            rows.append((w["label"], w["tier"], s, series))
            for day, p in series:
                allseries.append((w["slug"], w["label"], day, str(p)))
        except Exception as e:  # noqa: BLE001
            failed += 1
            print(f"  ! {w['label']}: {e}")

    def pp(x):
        return "  — " if x is None else f"{x*100:4.0f}"
    print(f"\nORACLE trajectory — daily history, last {HISTORY_DAYS} days  (now | Δ30d | Δ90d | since first day shown | range | spark)\n" + "-" * 110)
    for label, tier, s, series in sorted(rows, key=lambda r: r[1]):
        d30 = None if s["d30"] is None else (s["now"] - s["d30"]) * 100
        d90 = None if s["d90"] is None else (s["now"] - s["d90"]) * 100
        dcr = (s["now"] - s["created"]) * 100
        flag = " ⚡spiky/round-trip" if s["spiky"] else ""
        print(f"{label[:30]:30} {tier:3} {pp(s['now'])}% "
              f"Δ30d {'  — ' if d30 is None else f'{d30:+4.0f}'} "
              f"Δ90d {'  — ' if d90 is None else f'{d90:+4.0f}'} "
              f"since {dcr:+4.0f}({s['created_day'][2:]})  "
              f"[{pp(s['lo'])}-{pp(s['hi'])}] {_spark(series)}{flag}")
    if args.write:
        old = []
        if os.path.exists(HISTORY):
            with open(HISTORY) as fh:
                old = [tuple(l.rstrip("\n").split("\t")) for l in fh if l.strip()][1:]
        merged = merge_history(old, allseries, {w["slug"] for w in wl if w["type"] == "event"})
        with open(HISTORY, "w") as fh:
            fh.write("slug\tlabel\tdate\tyes_prob\n")
            fh.writelines("\t".join(r) + "\n" for r in merged)
        print(f"\nmerged {len(allseries)} fetched daily rows ({len(rows)} markets) into {len(old)} → {len(merged)} rows → {HISTORY}")
    if failed:
        print(f"⚠ {failed} of {len(wl)} pins have NO history in this run (lines marked ! above)")
        sys.exit(1)


def _read_watchlist():
    rows = []
    if not os.path.exists(WATCHLIST):
        return rows
    with open(WATCHLIST) as fh:
        for line in fh:
            line = line.rstrip("\n")
            if not line or line.startswith("#"):
                continue
            parts = line.split("\t")
            if len(parts) < 3:
                continue
            rows.append({"label": parts[0], "type": parts[1], "slug": parts[2],
                         "tier": parts[3] if len(parts) > 3 else "",
                         "route": parts[4] if len(parts) > 4 else ""})
    return rows


_ONDATE_RE = re.compile(
    r"\bon\s+(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\s+\d{1,2}\b", re.I)


def _is_daily_ondate(mkts):
    """True for a genuine daily 'on <Month> <day>?' event series (Iran-shipping,
    Gulf-state), where each leg is an INDEPENDENT single-day question. Distinguishes
    them from by-date CUMULATIVE ladders ('...by July 31?') and distribution/component
    events (CPI/unemployment rungs), which must keep the modal-leg behavior."""
    return sum(1 for m in mkts
               if m.get("question") and _ONDATE_RE.search(m["question"])) >= 3


def _select_event_leg(mkts):
    """Pick the representative leg for an event-type watchlist entry.

    - Daily on-date series -> the CURRENT (today, else nearest-upcoming, else
      nearest-past) UNRESOLVED leg. Fixes the display quirk where an old settled
      100%-YES leg was chosen by max-probability, hiding the live daily tempo
      (surfaced 2026-07-24: Iran-vs-Gulf-State read ⛔RESOLVED while today's leg
      was live at ~47%). Returns suffix ' (current)'.
    - Everything else (by-date cumulative, distribution/component, undated) ->
      the modal (max-probability) leg, ' (top)'. Unchanged behavior.

    Returns (market_or_None, label_suffix)."""
    if not mkts:
        return None, ""
    if _is_daily_ondate(mkts):
        live = [m for m in mkts
                if not m.get("resolved") and m.get("days_left") is not None]
        if live:
            pick = min(live, key=lambda m: (0 if m["days_left"] >= 0 else 1,
                                            abs(m["days_left"])))
            pick["_daily"] = True  # suppress the always-expiring maintenance flag
            return pick, " (current)"
        # all legs resolved -> fall through so the RESOLVED maintenance flag fires
    # BY-THRESHOLD / BY-DATE LADDERS: prefer the modal leg among UNRESOLVED legs.
    # Same fix, same shape, as the daily-on-date branch above — and for the same
    # reason. A ladder whose underlying has moved UP through its low rungs leaves
    # those rungs pinned at 100% forever, so max-probability-over-ALL-legs selects
    # a DEAD rung and the event reads ⛔RESOLVED while its live rungs are trading.
    # Measured 2026-09-17: FIVE watchlist rows hit this at once (0-ships closure,
    # Iran-shipping, 10Y-before-2027, 30Y-Sept-upside, Venezuela-crude) — three of
    # them on their FIRST EVER pull. Annotating each row with a DO-NOT-REPLACE
    # banner was the prior remedy and it demonstrably does not scale: the banner
    # has to be written BEFORE a session mistakes the flag for a dead market, and
    # the $503.0K 10Y ladder would have been a retire-on-sight candidate without it.
    # Falls through to all-legs when EVERY leg is resolved, so a genuinely dead
    # event still raises the RESOLVED maintenance flag. (KB-ORC-086 is the same
    # root cause on the Kalshi side: a display layer not reading the resolution field.)
    live_legs = [m for m in mkts if not m.get("resolved")]
    if live_legs:
        return max(live_legs, key=lambda x: (x["yes"] or 0)), " (top)"
    return max(mkts, key=lambda x: (x["yes"] or 0)), " (top)"


def _recent_logged_slugs(minutes):
    """Slugs whose most-recent ODDS_LOG entry is within `minutes` of now — used by
    the pull double-log guard (#2, 2026-07-24). Returns a set; empty on any parse
    trouble (fail-open: never block logging on a bad row)."""
    if not os.path.exists(ODDS_LOG):
        return set()
    now = datetime.datetime.utcnow()
    recent = set()
    try:
        with open(ODDS_LOG) as fh:
            next(fh, None)  # header
            for line in fh:
                parts = line.rstrip("\n").split("\t")
                if len(parts) < 2:
                    continue
                try:
                    t = datetime.datetime.strptime(parts[0], "%Y-%m-%dT%H:%MZ")
                except ValueError:
                    continue
                if (now - t).total_seconds() <= minutes * 60:
                    recent.add(parts[1])
    except OSError:
        return set()
    return recent


def cmd_pull(args):
    wl = _read_watchlist()
    if not wl:
        print(f"watchlist empty/missing: {WATCHLIST}"); return
    ts = datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%MZ")
    logrows, out, notfound = [], [], []
    for w in wl:
        try:
            if w["type"] == "event":
                e = event_by_slug(w["slug"])
                mkts = e["markets"] if e else []
                m, suf = _select_event_leg(mkts)
                if m:
                    out.append((w["label"] + suf, m, w["tier"]))
                    logrows.append((ts, w["slug"], w["label"], w["tier"], m))
                else:
                    notfound.append((w["label"], w["slug"]))  # delisted/empty event
            else:
                m = market_by_slug(w["slug"])
                if m:
                    out.append((w["label"], m, w["tier"]))
                    logrows.append((ts, w["slug"], w["label"], w["tier"], m))
                else:
                    notfound.append((w["label"], w["slug"]))  # slug returned nothing
        except Exception as e:  # noqa: BLE001
            print(f"  ! {w['label']}: {e}")
            notfound.append((w["label"], w["slug"] + f"  [error: {e}]"))
    if args.json:
        print(json.dumps([{"label": l, **m} for l, m, _ in out], indent=2));
    else:
        print(f"\nORACLE pull @ {ts}\n" + "-" * 118)
        for l, m, t in sorted(out, key=lambda r: r[2]):
            print(fmt_row(l, m, t))
        exp = [(l, m) for l, m, _ in out
               if (m.get("resolved") or m.get("expiring")) and not m.get("_daily")]
        if exp:
            print("\n⚠ watchlist maintenance — re-search replacements (see MAINTENANCE.md):")
            for l, m in exp:
                state = "RESOLVED — replace now" if m.get("resolved") else f"resolves in {m['days_left']}d"
                print(f"   - {l}: {state} (end {m['end']})")
        # #1 (2026-07-24): loudly surface PINNED-BUT-NOT-FOUND slugs. A delisted pin
        # used to be SILENTLY skipped (identical to a healthy pin) — root cause of the
        # 7/22 8-pin silent-rot lapse. Now it shouts. Also de-risks the WTI month-roll.
        if notfound:
            found_closed, missing = [], []
            for l, slug in notfound:
                try:
                    state = closed_outcome(slug.split("  [")[0])
                except Exception:
                    state = None
                (found_closed if state else missing).append((l, slug, state))
            if found_closed:
                print("\n✅ PIN RESOLVED (left the active feed; a resolution can BE the signal; read it, then retire):")
                for l, slug, state in found_closed:
                    print(f"   - {l}: {state}  [{slug}]")
            if missing:
                print("\n⛔ PINNED BUT NOT FOUND — re-pin or retire (silent-rot guard):")
                for l, slug, _ in missing:
                    print(f"   - {l}  [{slug}]")
    if args.log:
        # #2 (2026-07-24): double-log guard. Re-running `pull --log` within the same
        # session (e.g. after a fix) used to append a duplicate snapshot. Skip slugs
        # logged <RELOG_MIN min ago unless --force. Keeps the time series clean.
        RELOG_MIN = 10
        recent = _recent_logged_slugs(RELOG_MIN) if not getattr(args, "force", False) else set()
        keep = [r for r in logrows if r[1] not in recent]
        skipped = len(logrows) - len(keep)
        new = not os.path.exists(ODDS_LOG)
        os.makedirs(os.path.dirname(ODDS_LOG), exist_ok=True)
        with open(ODDS_LOG, "a") as fh:
            if new:
                fh.write("ts\tslug\tlabel\ttier\tyes_prob\tvolume\tliquidity\td1\td7\tend\tthin\n")
            for ts_, slug, label, tier, m in keep:
                fh.write("\t".join(str(x) for x in [
                    ts_, slug, label, tier, m["yes"], m["volume"], m["liquidity"],
                    m["d1"], m["d7"], m["end"], m["thin"]]) + "\n")
        msg = f"\nlogged {len(keep)} rows → {ODDS_LOG}"
        if skipped:
            msg += f"  ({skipped} skipped — logged <{RELOG_MIN}min ago; --force to append anyway)"
        print(msg)


# --- `movers` discovery: macro/finance/geopolitics filter; skip sports/elections noise ---
MOVERS_INCLUDE = (
    "fed", "interest rate", "rate cut", "rate hike", "inflation", "cpi", "pce", "recession", "gdp",
    "unemploy", "jobless", "payroll", "bank", "bailout", "default", "debt ceiling", "treasury", "yield",
    "credit", "powell", "tariff", "trade deal", "trade war", "trump", "economy", "stock", "s&p", "sp 500",
    "nasdaq", "dow", "vix", "gold", "silver", "oil", "wti", "brent", "opec", "bitcoin", "btc", "ethereum",
    "eth", "crypto", "microstrategy", "mstr", "china", "taiwan", "russia", "ukraine", "iran", "israel",
    "north korea", "venezuela", "nuclear", "ceasefire", "war", "strike", "hormuz", "invade", "shutdown",
    "supreme court", "greenland", "gaza", "hezbollah", "houthi", "nato", "sanction", "fannie", "freddie",
    "moody", "downgrade", "emergency", "quantitative", "mortgage", "housing", "layoff", "hurricane",
    "dollar", "yuan", "yen", "copper", "opec", "saudi", "fed funds",
)
MOVERS_EXCLUDE = (
    "world cup", "fifa", "win the", "super bowl", " nba", " nfl", " mlb", " nhl", "premier league",
    "champions league", "ballon", "mvp", "grand prix", " f1 ", "tennis", "golf", "ufc", "boxing",
    "olympic", "oscar", "grammy", "album", "movie", "box office", "rotten tomato", "nobel",
    "time person", " vs ", " vs.", "epstein", "nomination", "prime minister", "president of",
    "presidential election", "speaker of", "mayor", "governor", "senate seat", "parliament",
    "coach", "manager", "up or down", "up/down",  # daily coin-flip direction bets = noise
    # daily/sports/misc noise that leaked through --all (matched against question + slug):
    "temperature", "rainfall", "win by", "o/u", "total games", "games total", "the fight",
    " rounds", "earthquake", "trailer", "npb", "cs2-", "atp-", "wta-", "-lol-", "dota",
)


def cmd_movers(args):
    """Discover the biggest-moving markets we are NOT already tracking. Queries Gamma
    ordered directly by price-change (catches news-reactive movers regardless of lifetime
    volume), filters to our domain, excludes sports/elections, and flags near-resolve
    (likely-mechanical) convergence so it doesn't read as signal."""
    known = {w["slug"] for w in _read_watchlist()}
    rows, seen = {}, set()
    for field in ("oneDayPriceChange", "oneWeekPriceChange"):
        for asc in ("false", "true"):
            try:
                d = _get_paged("/markets", {"closed": "false", "active": "true",
                                             "order": field, "ascending": asc}, args.scan)
            except Exception:  # noqa: BLE001
                continue
            for m in (d or []):
                slug = m.get("slug") or ""
                if not slug or slug in seen:
                    continue
                if slug in known and not args.tracked:
                    continue
                q = (m.get("question") or "").lower()
                # check EXCLUDE against question + slug (sports/esports markets often have a
                # generic question like "O/U 1.5 Rounds" — the league is only in the slug)
                hay = q + " " + slug.lower().replace("-", " ")
                if any(x.replace("-", " ") in hay for x in MOVERS_EXCLUDE):
                    continue
                if not args.all and not any(x in q for x in MOVERS_INCLUDE):
                    continue
                pm = parse_market(m)
                if pm["yes"] is None:
                    continue
                if (pm["liquidity"] or 0) < args.min_liq and (pm["volume"] or 0) < args.min_vol:
                    continue
                mv = max(abs(pm["d1"] or 0), abs(pm["d7"] or 0))
                if mv < args.min / 100.0:
                    continue
                seen.add(slug)
                rows[slug] = (mv, pm)
    ranked = sorted(rows.values(), key=lambda r: -r[0])
    scope = "ALL non-sports" if args.all else "domain (macro/finance/geopolitics)"
    print(f"Polymarket movers — {scope}; ≥{args.min:g}pp 1d|7d; liq≥${args.min_liq/1000:.0f}K or vol≥${args.min_vol/1000:.0f}K"
          + ("; incl. tracked" if args.tracked else "; excl. tracked") + f"  [{len(ranked)} hits]\n")
    print(f"{'YES':>6} {'Δ1d':>6} {'Δ7d':>6} {'vol':>7} {'liq':>7}  question  [slug]")
    print("-" * 124)
    for mv, pm in ranked[:args.top]:
        flag = ""
        if pm.get("resolved"):
            flag = " ⛔res"
        elif pm.get("days_left") is not None and 0 <= pm["days_left"] <= 3:
            flag = f" ⚙{pm['days_left']}d"   # near-resolve → likely mechanical convergence, not signal
        print(f"{_pct(pm['yes'])} {_delta(pm['d1'])} {_delta(pm['d7'])} "
              f"{_money(pm['volume']):>7} {_money(pm['liquidity']):>7}  "
              f"{(pm['question'] or '')[:60]}{flag}  [{(pm['slug'] or '')[:40]}]")
    if not ranked:
        print("(no movers cleared the filters — try --min 3, --all, or --tracked)")
    elif not args.all:
        print("\n⚙ = resolves ≤3d (likely mechanical convergence, eyeball not signal). "
              "--all drops the domain filter · --tracked includes watchlist markets.")


# --- `coverage` sweep: the INVERSE of `movers`. movers ranks by price-CHANGE (blind to
#     slow-repricing deep markets); coverage ranks the full active universe by DEPTH
#     (liquidity/volume, movement-agnostic) and subtracts what we already track, to surface
#     large real-money markets on themes we don't cover yet. Built 2026-07-22 after a $2.3M
#     CLARITY-Act market drifted for weeks uncaught (see MAINTENANCE). Review-only: it
#     NOMINATES themes for a human to confirm + route + pin — it never auto-pins (novelty
#     markets are deep, so auto-pinning would bloat the watchlist). ---
COVERAGE_EXCLUDE = (
    "jesus", "christ", "second coming", "rapture", "the bible", "antichrist",
    "alien", "ufo", "extraterrestrial", "bigfoot", "loch ness", "nessie", "ghost",
    "champions photo", "wc champions", "person of the year", "time person",
    "gta", "grand theft", "taylor swift", "kanye", "pregnant", "divorce", "engaged",
)


def cmd_coverage(args):
    """Coverage sweep: surface the DEEPEST active markets we do NOT already track, ranked by
    liquidity (movement-agnostic), so slow-repricing deep markets on un-tracked themes don't
    stay invisible the way the CLARITY Act did. Excludes sports/novelty; review-only —
    NOMINATE for a human to confirm relevance + pin, never auto-pin."""
    known = {w["slug"] for w in _read_watchlist()}
    seen, rows = set(), {}
    for field in ("liquidityNum", "volumeNum"):
        try:
            d = _get_paged("/markets", {"closed": "false", "active": "true",
                                         "order": field, "ascending": "false"}, args.scan)
        except Exception:  # noqa: BLE001
            continue
        for m in (d or []):
            slug = m.get("slug") or ""
            if not slug or slug in seen:
                continue
            if slug in known and not args.tracked:
                continue
            q = (m.get("question") or "").lower()
            hay = q + " " + slug.lower().replace("-", " ")
            if any(x.replace("-", " ") in hay for x in MOVERS_EXCLUDE + COVERAGE_EXCLUDE):
                continue
            # coverage deliberately does NOT apply MOVERS_INCLUDE by default — the whole point
            # is to find themes OUTSIDE our known keyword set. --domain restricts to known ones.
            if args.domain and not any(x in q for x in MOVERS_INCLUDE):
                continue
            pm = parse_market(m)
            if pm["yes"] is None or pm["resolved"]:
                continue
            if (pm["liquidity"] or 0) < args.min_liq:
                continue
            seen.add(slug)
            rows[slug] = pm
    ranked = sorted(rows.values(), key=lambda p: -(p["liquidity"] or 0))
    scope = "domain keywords only" if args.domain else "ALL themes (ex-sports/novelty)"
    print(f"Polymarket COVERAGE sweep — un-tracked active markets, {scope}; liq≥${args.min_liq/1000:.0f}K"
          + ("; incl. tracked" if args.tracked else "") + f"  [{len(ranked)} hits]\n")
    print(f"{'liq':>8} {'vol':>9} {'YES':>6} {'Δ7d':>6}  {'ends':>10}  question  [slug]")
    print("-" * 128)
    for pm in ranked[:args.top]:
        flag = ""
        if pm.get("days_left") is not None and 0 <= pm["days_left"] <= 3:
            flag = f" ⚙{pm['days_left']}d"   # near-resolve → mechanical, not a real coverage gap
        print(f"{_money(pm['liquidity']):>8} {_money(pm['volume']):>9} {_pct(pm['yes'])} {_delta(pm['d7'])}  "
              f"{(pm['end'] or '—'):>10}  {(pm['question'] or '')[:52]}{flag}  [{(pm['slug'] or '')[:36]}]")
    if not ranked:
        print("(nothing un-tracked cleared the liquidity floor — try --min-liq 10000)")
    else:
        print("\nReview-only: NOMINATE new themes → confirm relevance w/ the owning agent → pin. "
              "Never auto-pin (novelty markets are deep). --domain restricts to known keywords · --tracked includes pinned.")


def main():
    ap = argparse.ArgumentParser(description="ORACLE Polymarket fetcher")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search"); s.add_argument("query"); s.add_argument("-n", type=int, default=6); s.set_defaults(fn=cmd_search)
    s = sub.add_parser("market"); s.add_argument("slug"); s.add_argument("--json", action="store_true"); s.set_defaults(fn=cmd_market)
    s = sub.add_parser("event"); s.add_argument("slug"); s.set_defaults(fn=cmd_event)
    s = sub.add_parser("pull"); s.add_argument("--log", action="store_true"); s.add_argument("--json", action="store_true"); s.add_argument("--force", action="store_true", help="append to ODDS_LOG even if the slug was logged <10min ago (bypass double-log guard)"); s.set_defaults(fn=cmd_pull)
    s = sub.add_parser("history"); s.add_argument("--write", action="store_true"); s.set_defaults(fn=cmd_history)
    s = sub.add_parser("movers")
    s.add_argument("--min", type=float, default=5.0, help="min 1d|7d move in pp (default 5)")
    s.add_argument("--top", type=int, default=30, help="rows to show (default 30)")
    s.add_argument("--scan", type=int, default=250, help="markets per ordering, paged 100 at a time (default 250; was silently 100 before 2026-09-24)")
    s.add_argument("--min-liq", type=float, default=5000.0, dest="min_liq")
    s.add_argument("--min-vol", type=float, default=30000.0, dest="min_vol")
    s.add_argument("--all", action="store_true", help="drop the domain filter (still skips sports/elections)")
    s.add_argument("--tracked", action="store_true", help="include markets already in watchlist")
    s.set_defaults(fn=cmd_movers)
    s = sub.add_parser("coverage", help="INVERSE of movers: deepest UN-tracked markets by liquidity (find new themes)")
    s.add_argument("--min-liq", type=float, default=25000.0, dest="min_liq", help="liquidity floor (default $25K)")
    s.add_argument("--top", type=int, default=30, help="rows to show (default 30)")
    s.add_argument("--scan", type=int, default=1000, help="markets per ordering, paged 100 at a time (default 1000; 250-400 missed the $2.8M US-Iran ceasefire event 2026-09-24)")
    s.add_argument("--domain", action="store_true", help="restrict to known domain keywords (default: ALL themes)")
    s.add_argument("--tracked", action="store_true", help="include markets already in watchlist")
    s.set_defaults(fn=cmd_coverage)
    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
