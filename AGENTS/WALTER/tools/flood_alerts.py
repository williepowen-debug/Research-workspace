#!/usr/bin/env python3
"""NWS flood alerts and owner-registered gauge lines for Florida and California (charter step 7j).

Will 2026-11-23 17:12 ET (AEOLUS request); narrowed and extended by WQ-809 D, Will 2026-12-02 11:25 ET
(record research/2026-12-02_walter-1e/WQ809-RULING.md).

Prints each watched alert NEW since the last --mark, and every Update issued since then (tag UPDATE), with
EMERGENCY, RECORD or MULTIFAMILY prompts. Then reads NOAA NWPS for each live row of registry/FLOOD_LINES.tsv
(rows written by the owning desks) and prints its latest observation, its highest forecast point and whether
either reaches the line; a line whose state changed since the last mark is tagged NEW.
Read-only until --mark (which records what is live now as seen). Any failed fetch prints UNKNOWN and exits 2;
nothing is marked. Catches only what is live when a session runs it. Every flag is a word or number match:
a prompt to read the alert or gauge, not a grade.
"""
import argparse, csv, datetime, json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SEEN = ROOT / "AGENTS/WALTER/registry/flood_alerts_seen.json"
LINES = ROOT / "AGENTS/WALTER/registry/FLOOD_LINES.tsv"
EVENTS = {"Flash Flood Warning", "Flash Flood Watch", "Coastal Flood Warning", "Flood Watch", "Flood Warning"}
MULTI = re.compile(r"\b(apartment|condo(minium)?s?|multi-?family|townhome)", re.I)


def text(p):
    return " ".join(str(p.get(k) or "") for k in ("headline", "description", "instruction"))


def emergency(p):
    """Flash flood emergency: text, or the damage-threat tag CATASTROPHIC, on a Flash Flood Warning."""
    tag = " ".join((p.get("parameters") or {}).get("flashFloodDamageThreat") or []).upper()
    return p.get("event") == "Flash Flood Warning" and ("CATASTROPHIC" in tag or "flash flood emergency" in text(p).lower())


def record(p):
    return "record" in text(p).lower()


def multifamily(p):
    return bool(MULTI.search(text(p)))


def rows(features, state, seen):
    """(tag, flags, props, state) for each watched alert; tag NEW, UPDATE or '' (already seen)."""
    out = []
    for f in features:
        p = f["properties"]
        if p.get("event") not in EVENTS:
            continue
        refs = {r.get("identifier") for r in p.get("references") or []}
        flags = [n for n, fn in (("EMERGENCY", emergency), ("RECORD", record), ("MULTIFAMILY", multifamily)) if fn(p)]
        if p["id"] in seen:
            tag = "NEW" if any(x not in seen[p["id"]] for x in flags) else ""
        else:
            # an Update can raise a forecast with no flag word at all (WQ-809 D gap): print every unseen ID
            tag = "UPDATE" if any(r in seen for r in refs) else "NEW"
        out.append((tag, flags, p, state))
    return out


def get(url):
    r = subprocess.run(["curl", "-sS", "--max-time", "40", url], capture_output=True, text=True)
    if r.returncode:
        raise OSError(r.stderr.strip() or f"curl rc {r.returncode}")
    return json.loads(r.stdout)


def load_lines(today):
    """Live rows of FLOOD_LINES.tsv (comment lines start with #); expired rows are skipped and counted."""
    if not LINES.exists():
        return [], 0
    body = [l for l in LINES.read_text().splitlines() if l.strip() and not l.startswith("#")]
    live, expired = [], 0
    for r in csv.DictReader(body, delimiter="\t"):
        if (r.get("expires") or "") and r["expires"] < today:
            expired += 1
        else:
            live.append(r)
    return live, expired


def gauge(row):
    """(latest observed, its time, highest forecast point, its time) for one line row."""
    d = get(f"https://api.water.noaa.gov/nwps/v1/gauges/{row['gauge_lid']}/stageflow")
    obs = [x for x in (d.get("observed") or {}).get("data") or [] if x.get("primary", -999) > -900]
    if not obs:  # unknown gauge ID or no observation: fail closed, never "not reached"
        raise OSError(f"gauge {row['gauge_lid']}: no observation ({d.get('message') or 'empty'})")
    fc = [x for x in (d.get("forecast") or {}).get("data") or [] if x.get("primary", -999) > -900]
    o = obs[-1] if obs else None
    m = max(fc, key=lambda x: x["primary"]) if fc else None
    return (o and o["primary"], o and o["validTime"][:16], m and m["primary"], m and m["validTime"][:16])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mark", action="store_true", help="record the alerts and line states live now as seen")
    a = ap.parse_args()
    today = datetime.date.today().isoformat()
    try:
        seen = json.loads(SEEN.read_text()) if SEEN.exists() else {}
        found = [x for s in ("FL", "CA") for x in rows(get(f"https://api.weather.gov/alerts/active?area={s}")["features"], s, seen)]
        lines, expired = load_lines(today)
        reads = [(r, gauge(r)) for r in lines]
    except (OSError, ValueError, KeyError) as e:
        print(f"UNKNOWN: alert or gauge read failed ({e}); not a clean result")
        return 2
    new = [x for x in found if x[0]]
    print(f"{len(found)} watched alert(s) live, {len(new)} new or updated since the last mark")
    for tag, flags, p, s in new:
        print(s, "|", tag, "|", p["event"], "|", (p.get("areaDesc") or "")[:90], "|", (p.get("sent") or "")[:16], "|",
              p.get("messageType"), "|", p.get("ends"), "|", " ".join(flags))
    line_state = {}
    print(f"{len(lines)} registered line(s) live" + (f", {expired} expired and skipped" if expired else "")
          + ("" if LINES.exists() else " (registry/FLOOD_LINES.tsv missing)"))
    for r, (ov, ot, fv, ft) in reads:
        lv = float(r["line"])
        st = ["OBSERVED"] if ov is not None and ov >= lv else []
        st += ["FORECAST"] if fv is not None and fv >= lv else []
        key = f"line|{r['gauge_lid']}|{r['line']}|{r['owner']}"
        line_state[key] = st
        tag = "NEW" if st and any(x not in seen.get(key, []) for x in st) else ""
        print("LINE |", tag, "|", r["gauge_lid"], r.get("gauge_name", ""), "|", r["owner"], r.get("basis", ""), "|",
              f"line {lv} {r.get('unit', 'ft')}", "| obs", ov, ot, "| forecast max", fv, ft, "|",
              " ".join(st) or "not reached")
    if a.mark:
        keep = {x[2]["id"]: x[1] for x in found}
        keep.update(line_state)
        SEEN.write_text(json.dumps(keep, indent=1, sort_keys=True) + "\n")
        print(f"marked {len(keep)} as seen")
    return 0


if __name__ == "__main__":
    sys.exit(main())
