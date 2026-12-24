#!/usr/bin/env python3
"""inbox_census.py — count a desk's UNCONSUMED inbox items the way the desk counts them (WQ-178, 2026-09-04).

Usage: python3 PROME/tools/inbox_census.py LABOR [SAM ...]     (repo-root or PROME/ cwd both fine)

Counts FILES only (never directory entries; dotfiles and README* scaffolds skipped), at the top level of AGENTS/<DESK>/inbox/ and separately per lane
subdirectory (e.g. WALTER/), excluding any `processed/` directory at either level. PROME's own surface is
PROME/inbox/ at the repo root (never AGENTS/PROME/). rc 0 always; the numbers are the output.
Origin: 9/4 doorbells quoted every desk one high because `ls | grep -v processed | wc -l` counted the WALTER/ lane
directory as an item (BOND 3→2, VIOLET 7→6, LABOR 2→1+2-lane, SAM 1→0).
"""
import os, sys, subprocess

def item(dp, f):
    # Scaffold files are not packets (2026-11-09: WALTER and CORAL were each quoted a
    # .gitkeep/README/.gitignore as an unread item): dotfiles and README* are skipped.
    return os.path.isfile(os.path.join(dp, f)) and not f.startswith(".") and not f.upper().startswith("README")

def root():
    return subprocess.run(["git","rev-parse","--show-toplevel"],capture_output=True,text=True).stdout.strip()

def census(desk):
    base = os.path.join(root(), "PROME", "inbox") if desk.upper()=="PROME" else os.path.join(root(), "AGENTS", desk.upper(), "inbox")
    if not os.path.isdir(base):
        return desk, None, {}
    top = sorted(f for f in os.listdir(base) if item(base, f))
    lanes = {}
    for d in sorted(os.listdir(base)):
        dp = os.path.join(base,d)
        if os.path.isdir(dp) and d != "processed":
            lanes[d] = sorted(f for f in os.listdir(dp) if item(dp, f))
    return desk, top, lanes

# ── Owner-unconsumed boot line (S1; DOCKET L730, WQ-401, kept as ONE line by WQ-577) ─────────────────────────
# Design: AGENTS/NEXUS/research/2026-10-08_S1_owner-unconsumed-line_DESIGN.md §2 (definitions) and §5 (cases).
# Acceptance: PROME/tools/tests/ACCEPTANCE_owner_unconsumed_boot_line_2026-11-16.md. Read-only: inbox files,
# WALTER's delivery log, the roster text and a liveness callable. No ledger, no state file.
import datetime as _dt
import re as _re
from pathlib import Path as _Path

MIN_DAYS = 7
ACTION_FORMS = ("**ACTION", "ACTION:", "## ACTION", "## Requested action")


STANDING_DOCS = {"PROTOCOL.md", "RECEIPT.md"}  # a desk's own inbox protocol and processing receipt, never a packet


def _scaffold(name):
    return (name.startswith(".") or name.upper().startswith("README") or name in STANDING_DOCS
            or ("MANIFEST" in name.upper() and name.lower().endswith(".md")))


def item_date(name):
    """The clock in the FILE NAME (never mtime): a YYYY-MM-DD prefix, SIG-W-YYYYMMDD, or a Direct Messaging id
    MSG-<SENDER>-YYYYMMDD-NNN. None if absent or not a real day."""
    m = (_re.match(r"(\d{4})-(\d{2})-(\d{2})", name) or _re.match(r"SIG-W-(\d{4})(\d{2})(\d{2})", name)
         or _re.match(r"MSG-[A-Z0-9]+-(\d{4})(\d{2})(\d{2})-", name))
    if not m:
        return None
    try:
        return _dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    except ValueError:
        return None


def due_date(text):
    """An explicit header field `due: YYYY-MM-DD` in the first 15 lines; never any other date, never a non-date."""
    for line in text.splitlines()[:15]:
        m = _re.match(r"due:\s*(\d{4})-(\d{2})-(\d{2})\s*$", line.strip())
        if m:
            try:
                return _dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
            except ValueError:
                return None
    return None


_NO_ASK = _re.compile(r"(none\b|n/a\b|not required\b|no action\b|no reply\b|nothing (owed|required|needed|to do)\b|nothing[.;]?$)", _re.I)


def _asks(line):
    """A line in an ACTION form that asks for something. `ACTION: none owed` and its kin name no work."""
    if not line.startswith(ACTION_FORMS):
        return False
    _, colon, rest = line.partition(":")
    return not (colon and _NO_ASK.match(rest.strip(" *")))


# `ACTION <DESK>: <ask>`, the producers' ordinary line (2026-12-23; tests/ACCEPTANCE_action_forms_2026-12-23.md).
# The label is everything up to the first colon that is not inside a clock time (16:00).
_LABELLED = _re.compile(r"ACTION\s((?:[^:]|(?<=\d):(?=\d))*):(.*)")
# The same line with the word ASK or ASKS, plain, bold or a heading, its label possibly empty (`**ASK:**`, `ASK 1:`).
_ASK_LABELLED = _re.compile(r"(?:\*\*|## )?ASKS?(?![A-Za-z0-9_])((?:[^:]|(?<=\d):(?=\d))*):(.*)")
_JOINERS = {"AND", "OR", "FOR"}


def known_desks(repo=None):
    """PROME, and each directory under AGENTS/ that has an inbox/. Unreadable tree: PROME alone, so doubt counts."""
    base = (_Path(repo) if repo else _Path(__file__).resolve().parents[2]) / "AGENTS"
    try:
        return {"PROME"} | {d.name for d in base.iterdir() if (d / "inbox").is_dir()}
    except OSError:
        return {"PROME"}


def _addressees(label):
    """The names a label OPENS with: words in capitals, no digits, up to the first other word. A desk mentioned
    later is a remark, not an addressee: `ACTION (at your next session; none opened unless PROME says so):`."""
    names = set()
    for w in _re.findall(r"[A-Za-z0-9_]+", label):
        if w.upper() in _JOINERS:
            continue
        if len(w) < 2 or not w.isupper() or any(c.isdigit() for c in w):
            break
        names.add(w)
    return names


def _past_brackets(s):
    """(text outside () and [], index of the first colon outside them that is not in a clock time, or -1).
    An unclosed bracket runs to the end of `s`."""
    out, depth = [], 0
    for i, c in enumerate(s):
        if c in "([":
            depth += 1
        elif c in ")]" and depth:
            depth -= 1
            out.append(" ")
        elif not depth:
            if c == ":" and not (s[i - 1:i].isdigit() and s[i + 1:i + 2].isdigit()):
                return "".join(out), i
            out.append(c)
    return "".join(out), -1


def _label_asks(label, rest, desk):
    if _NO_ASK.match(rest.strip(" *")):
        return False
    if desk.upper() in _re.findall(r"[A-Z0-9_]+", label.upper()):
        return True
    names, known = _addressees(label), known_desks()
    if not names or not names <= known:
        return True
    return any(w.upper() not in known | _JOINERS for w in _re.findall(r"[A-Za-z0-9_]+", _past_brackets(label)[0]))


def _readings(line, form):
    """[(label, rest)]: the label ending at the first colon, then, when that colon stands inside a bracketed remark
    (`ACTION SAM (note: urgent), HAWK: ...`), the label ending at the first colon outside brackets."""
    m = form.match(line)
    if not m:
        return []
    tail = line[m.start(1):]
    end = _past_brackets(tail)[1]
    return [m.groups()] + ([(tail[:end], tail[end + 1:])] if end > len(m.group(1)) else [])


def _asks_first(line, desk):
    """A line `ACTION <label>: <rest>` that asks something of `desk`. It is another desk's only when the label opens
    with names, every one is a known desk, every other word stands in brackets, and `desk` is nowhere in the label.
    Any doubt counts. Either reading of the label counts: neither may lose an ask the other sees."""
    return any(_label_asks(label, rest, desk) for label, rest in _readings(line, _LABELLED))


def _asks_later(later, desk):
    """An `ACTION <NAMES>: <rest>` further along a line: only for a desk its label names. Doubt never counts here."""
    r = _readings(later, _LABELLED)
    if not r or _NO_ASK.match(r[-1][1].strip(" *")):
        return False
    label = r[-1][0]
    # The desk's name in capitals only: "the bond trade" in a later label does not name BOND (third read, row 1).
    return desk.upper() in _re.findall(r"[A-Za-z0-9_]+", label) and bool(_addressees(label) & known_desks())


def _asks_desk(line, desk):
    """The label a line starts with, and each later `ACTION <NAMES>:` on a line that itself starts with an ACTION form
    (`ACTION BOND: none required; ... ACTION TERRY: tradeability read`), one test per label. A later label must open
    with a known desk; on any other line it is prose."""
    if _asks_first(line, desk):
        return True
    if not (line.startswith(ACTION_FORMS) or _LABELLED.match(line)):
        return False
    return any(m.start() > len("## ") and _asks_later(line[m.start():], desk)
               for m in _re.finditer(r"(?<![A-Za-z0-9_])ACTION\s", line))


def _asks_ask(line, desk):
    """A line in an ASK form that asks something of `desk`: whose it is follows the plain ACTION label's rule, for the
    bold and heading forms too, but its label ends only at a colon outside brackets (an unclosed bracket: the first
    colon). tests/ACCEPTANCE_pmail_followups_2026-12-24.md, R5 and F3."""
    r = _readings(line, _ASK_LABELLED)
    return bool(r) and _label_asks(*r[-1], desk)


def action_typed(text, desk, lane, name=""):
    """A Direct Messaging file states its role in its name (`MSG-…__ACTION__…`, `__INFO__`), and the name wins.
    Top-level packet: a line starting with one of ACTION_FORMS in the first 4,000 bytes that asks for something, or
    a line `ACTION <DESK>: <ask>` or `ASK <DESK>: <ask>` there that names this desk or leaves it in doubt whose it is.
    Lane file (fallback when the delivery log lacks it): `Role: ACTION`, or front matter `action:` naming the desk."""
    role = _re.match(r"MSG-[A-Z0-9]+-\d{8}-\d+__([A-Z]+)__", name)
    if role:
        return role.group(1) == "ACTION"
    head = text[:4000]
    if not lane:
        return any(_asks(line) or _asks_desk(line, desk) or _asks_ask(line, desk) for line in head.splitlines())
    for line in head.splitlines()[:15]:
        if _re.match(r"Role:\s*ACTION\b", line):
            return True
        if line.startswith("action:") and _re.search(r"(?<![A-Za-z0-9_])" + _re.escape(desk) + r"(?![A-Za-z0-9_])", line):
            return True
    return False


def load_delivery(repo, undated=None):
    """{handoff_path: (ET date routed, ROLE)} from WALTER's delivery log; later rows win. Raises if unreadable.
    A row whose stamp cannot be read is left out, unless the caller passes a list as `undated`: then it is kept as
    (None, ROLE) and its path is added to that list."""
    from zoneinfo import ZoneInfo
    et, out = ZoneInfo("America/New_York"), {}
    with open(_Path(repo) / "AGENTS/WALTER/routed/delivery_log.tsv", encoding="utf-8", errors="replace") as fh:
        cols = fh.readline().rstrip("\n").split("\t")
        i_ts, i_role, i_path = cols.index("timestamp_routed"), cols.index("role"), cols.index("handoff_path")
        for line in fh:
            c = line.rstrip("\n").split("\t")
            if len(c) <= max(i_ts, i_role, i_path):
                continue
            try:
                stamp = _dt.datetime.fromisoformat(c[i_ts].replace("Z", "+00:00"))
            except ValueError:
                stamp = None
            if stamp is None or stamp.tzinfo is None:
                if undated is not None:
                    undated.append(c[i_path])
                    out[c[i_path]] = (None, c[i_role].strip().upper())
                continue
            out[c[i_path]] = (stamp.astimezone(et).date(), c[i_role].strip().upper())
    return out


def perimeter(roster_text):
    """{DESK: tag} for ROSTER's ACTIVE and TIER-2 tables (tag ''), DORMANT table and SPECIAL entries (tagged).
    Anything else under AGENTS/ is outside the perimeter (retired, archive source, tool class, unlisted)."""
    out, section = {}, None
    for line in roster_text.splitlines():
        if line.startswith("## "):
            head = line[3:].strip()
            section = ("ACTIVE" if head.startswith("ACTIVE") else "TIER-2" if head.startswith("TIER-2") else
                       "DORMANT" if head.startswith("DORMANT") else "SPECIAL" if head.startswith("SPECIAL") else None)
            continue
        if section in ("ACTIVE", "TIER-2", "DORMANT"):
            m = _re.match(r"\|\s*\**([A-Z][A-Z0-9_-]{1,12})\**\s*\|", line)
            if m and m.group(1) not in ("AGENT",):
                out.setdefault(m.group(1), "DORMANT" if section == "DORMANT" else "")
        elif section == "SPECIAL":
            m = _re.match(r"\*\*([A-Z][A-Z0-9_-]{1,12})\*\* — ", line)
            if m:
                out.setdefault(m.group(1), "SPECIAL")
    return out


def desk_backlog(repo, desk, today, delivery):
    """Facts for one desk's inbox: items (unconsumed, not scaffolding, not excluded), aged (>= MIN_DAYS), oldest
    (days, name) among dated items, action (aged ACTION-typed), skipped, excluded, undated."""
    base = _Path(repo) / "AGENTS" / desk / "inbox"
    r = dict(items=0, aged=0, oldest=None, action=0, skipped=0, excluded=0, undated=0)
    if not base.is_dir():
        return None
    entries = [("", f) for f in sorted(base.iterdir()) if f.is_file()]
    for d in sorted(base.iterdir()):
        if d.is_dir() and d.name != "processed":
            entries += [(d.name, f) for f in sorted(d.iterdir()) if f.is_file()]
    for lane, f in entries:
        if _scaffold(f.name):
            r["skipped"] += 1
            continue
        try:
            text = f.read_bytes()[:8000].decode("utf-8", errors="replace")
        except OSError:
            text = ""
        due = due_date(text)
        if due is not None and due >= today:
            r["excluded"] += 1
            continue
        r["items"] += 1
        logged = delivery.get(f"AGENTS/{desk}/inbox/{lane}/{f.name}") if lane else None
        date = logged[0] if logged else item_date(f.name)
        if date is None:
            r["undated"] += 1
            continue
        age = (today - date).days
        if age < MIN_DAYS:
            continue
        r["aged"] += 1
        if r["oldest"] is None or age > r["oldest"][0]:
            r["oldest"] = (age, (lane + "/" if lane else "") + f.name)
        if (logged[1] == "ACTION") if logged else action_typed(text, desk, lane, f.name):
            r["action"] += 1
    return r


def owner_unconsumed(repo, today, last_self_commit, roster_text, delivery=None):
    """Desks DARK >= MIN_DAYS (no self-commit) that hold inbox items aged >= MIN_DAYS (`hits`), and ACTIVE or TIER-2
    desks dark that long whose unread mail is all newer (`recent`; DOCKET line 1824, Will's catch-up word of
    2026-11-27 names no mail age). A backlog fact; the list itself launches nothing.
    `last_self_commit(desk)` -> (iso date, sha) | None | ("!ERR", message)  [spawn_list.Liveness].
    A git error or an unfound self-commit is UNKNOWN for that desk: never dark, never clean."""
    repo = _Path(repo)
    log_read = True
    if delivery is None:
        try:
            delivery = load_delivery(repo)
        except (OSError, ValueError):
            delivery, log_read = {}, False
    roster = perimeter(roster_text)
    if not roster:
        raise ValueError("no ACTIVE, TIER-2, DORMANT or SPECIAL desk parsed from the roster")
    out = dict(hits=[], recent=[], unknown=[], undated=[], outside=[], searched=0, items=0, skipped=0, excluded=0, log_read=log_read,
               as_of=today.isoformat())
    for d in sorted((repo / "AGENTS").iterdir()):
        desk = d.name
        if not d.is_dir() or not _re.fullmatch(r"[A-Z][A-Z0-9_-]*", desk):
            continue
        b = desk_backlog(repo, desk, today, delivery)
        if b is None:
            continue
        if desk not in roster:
            if b["aged"]:
                out["outside"].append((desk, b["aged"]))
            continue
        out["searched"] += 1
        out["items"] += b["items"]; out["skipped"] += b["skipped"]; out["excluded"] += b["excluded"]
        if not b["aged"] and not b["undated"] and (not b["items"] or roster[desk] != ""):
            continue  # nothing unread, or only recent mail at a special or dormant seat (never a catch-up launch)
        live = last_self_commit(desk)
        if not live or live[0] == "!ERR":
            out["unknown"].append(desk)
            continue
        try:
            dark = (today - _dt.date.fromisoformat(live[0])).days
        except ValueError:
            out["unknown"].append(desk)
            continue
        if dark < MIN_DAYS:
            continue
        if b["undated"]:  # no clock in the name: the age is unknown, so say so instead of staying silent
            out["undated"].append((desk, b["undated"]))
        if not b["aged"]:
            fresh = b["items"] - b["undated"]
            if fresh and roster[desk] == "":
                out["recent"].append(dict(desk=desk, items=fresh, dark=dark, last=live))
            continue
        tag = roster[desk]
        out["hits"].append(dict(desk=desk, tag=tag, items=b["items"], aged=b["aged"], oldest=b["oldest"], dark=dark,
                                last=live, action=0 if tag == "DORMANT" else b["action"]))
    out["hits"].sort(key=lambda h: (-(h["action"] > 0), -h["oldest"][0], h["desk"]))
    return out


def launchable_hits(r):
    """Hits at desks PROME could act on: ACTIVE and TIER-2 only (roster tag '')."""
    return [h for h in r["hits"] if h["tag"] == ""]


def render_owner_unconsumed(r, shown=8):
    """ONE line. ACTION-bearing desks first; at most `shown` desks named, the rest counted."""
    parts = []
    # WQ-729 item 2 (Will 2026-11-23): SPECIAL and DORMANT desks are never PROME's to launch, so they are
    # counted in the tail and not named; the line names only desks PROME could act on.
    named = launchable_hits(r)
    quiet = len(r["hits"]) - len(named)
    for h in named[:shown]:
        act = f" · {h['action']} ACTION ≥{MIN_DAYS}d (WQ-206 class, CANDIDATE only)" if h["action"] else ""
        parts.append(f"{h['desk']} {h['items']} item(s) · oldest {h['oldest'][0]}d · dark {h['dark']}d{act}")
    if len(named) > shown:
        parts.append(f"+{len(named) - shown} more desk(s)")
    recent = r.get("recent", [])
    if recent:  # DOCKET line 1824: dark a week or more, every unread item newer than that
        parts.append(f"mail under {MIN_DAYS}d only: " + ", ".join(
            f"{h['desk']} {h['items']} item(s) · dark {h['dark']}d" for h in recent[:shown])
            + (f", +{len(recent) - shown} more desk(s)" if len(recent) > shown else ""))
    tail = (f"searched {r['searched']} desks · {r['items']} items · {r['skipped']} scaffold file(s) skipped · "
            f"{r['excluded']} excluded by a due: date")
    if quiet:
        tail += f" · {quiet} special or dormant desk(s) with aged items not named (python3 PROME/tools/inbox_census.py <DESK>)"
    if r["undated"]:
        tail += " · undated item(s), age UNKNOWN, at dark desks: " + ", ".join(f"{d} {n}" for d, n in r["undated"])
    if r["unknown"]:
        tail += " · liveness UNKNOWN (git error or no self-commit found): " + ", ".join(r["unknown"])
    if r["outside"]:
        tail += " · outside the roster perimeter, aged items: " + ", ".join(f"{d} {n}" for d, n in r["outside"])
    if not r["log_read"]:
        tail += " · WALTER's delivery log unread, file-name dates used"
    return ("; ".join(parts) if parts else "none") + " — " + tail


def main(argv):
    if not argv:
        print(__doc__); return 0
    for desk in argv:
        d, top, lanes = census(desk)
        if top is None:
            print(f"{d.upper():<10} inbox: NOT FOUND"); continue
        lane_s = " · ".join(f"{k}/ {len(v)}" for k,v in lanes.items()) or "no lanes"
        print(f"{d.upper():<10} top-level {len(top):>3} · {lane_s}   (files only; processed/ excluded)")
        for f in top: print(f"           - {f}")
        for k,v in lanes.items():
            for f in v: print(f"           - {k}/{f}")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
