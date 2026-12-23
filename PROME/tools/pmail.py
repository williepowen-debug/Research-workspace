#!/usr/bin/env python3
"""pmail.py — a search index and mailbox view over the fleet's inbox mail (Will 2026-12-23; DOCKET line 1855).

Mail = the files desks drop in each other's inboxes: AGENTS/<DESK>/inbox/** and PROME/inbox/**. This tool only
READS them. It sends nothing, moves nothing and marks nothing. "filed" means a `processed` directory is on the
path; "unfiled" means it is not. Neither word means read. Dates are the clock in the file name, never mtime.

  python3 PROME/tools/pmail.py box BRENT                 what sits unfiled in BRENT's inbox, newest first
  python3 PROME/tools/pmail.py box BRENT --all --since 2026-12-01
  python3 PROME/tools/pmail.py sent FALCON --since 2026-12-20
  python3 PROME/tools/pmail.py search basra tanker --since 2026-12-01
  python3 PROME/tools/pmail.py search "rig count" --to BRENT --subject-only
  python3 PROME/tools/pmail.py stats --since 2026-12-17
  python3 PROME/tools/pmail.py new BRENT                 mail for BRENT since its last own commit, ACTION first
  python3 PROME/tools/pmail.py between FALCON BRENT      both directions, oldest first

Copies of one WALTER card (or one packet sent to several inboxes) show as ONE row naming every recipient;
--copies shows every file. A row says ACTION when the file asks for action by the fleet's one test
(inbox_census.action_typed), INFO when a lane file says so, otherwise no role word. --action keeps ACTION rows.

Filters on every command: --from X --to Y --since D --until D --kind packet|signal|direct|other --unfiled
--limit N (default 40; 0 = all) --tsv. The count printed is of ALL matches, whatever --limit shows.
Acceptance: PROME/tools/tests/ACCEPTANCE_pmail_index_2026-12-23.md.
"""
import argparse
import datetime as dt
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import inbox_census as ic  # noqa: E402  (item_date and _scaffold: one definition in the fleet)

TEXT = {".md", ".txt", ".tsv", ".json", ".yaml", ".yml"}
CARD = re.compile(r"(SIG-W-\d{8}-\d+)")
ROLE_INFO = re.compile(r"^Role:\s*INFO\b", re.M)
FROM = re.compile(r"\d{4}-\d{2}-\d{2}[_-]from-([A-Za-z][A-Za-z0-9]*)")
MSG = re.compile(r"MSG-([A-Z0-9]+)-\d{8}-\d+")


def repo_root():
    return Path(subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True,
                               cwd=Path(__file__).resolve().parent).stdout.strip())


def sender_kind(name):
    """(sender, kind) from the FILE NAME only. A name that states no sender reads '?': never a guess."""
    if name.startswith("SIG-W-"):
        return "WALTER", "signal"
    m = MSG.match(name)
    if m:
        return m.group(1), "direct"
    m = FROM.match(name)
    if m:
        return m.group(1).upper(), "packet"
    return "?", "other"


def subject_of(text):
    first = ""
    for line in text.splitlines()[:40]:
        line = line.strip()
        if not line or line == "---":
            continue
        if line.startswith("# "):
            return line[2:].strip()
        first = first or line
    return first


def records(repo):
    """Every mail file once. Returns (records, skipped) where skipped counts scaffold, non-text and unreadable."""
    repo = Path(repo)
    boxes = [("PROME", repo / "PROME" / "inbox")]
    agents = repo / "AGENTS"
    if agents.is_dir():
        boxes += [(d.name, d / "inbox") for d in sorted(agents.iterdir()) if (d / "inbox").is_dir()]
    out, skipped = [], dict(scaffold=0, non_text=0, unreadable=0)
    for desk, base in boxes:
        if not base.is_dir():
            continue
        for f in sorted(base.rglob("*")):
            if not f.is_file():
                continue
            if ic._scaffold(f.name):
                skipped["scaffold"] += 1
                continue
            if f.suffix.lower() not in TEXT:
                skipped["non_text"] += 1
                continue
            rel = f.relative_to(base).parts[:-1]
            sender, kind = sender_kind(f.name)
            d = ic.item_date(f.name)
            try:
                head = f.read_bytes()[:6000].decode("utf-8", errors="replace")
                subject = subject_of(head)
            except OSError:
                skipped["unreadable"] += 1
                subject = "(unreadable)"
            lane = next((p for p in rel if p != "processed"), "")
            role = ""
            if subject != "(unreadable)":
                if ic.action_typed(head, desk, lane, f.name):
                    role = "ACTION"
                elif lane and ROLE_INFO.search(head[:1500]):
                    role = "INFO"
            out.append(dict(date=d, to=desk, sender=sender, kind=kind, role=role,
                            state="filed" if "processed" in rel else "unfiled", lane=lane,
                            subject=subject, path=str(f.relative_to(repo)), file=f))
    return out, skipped


def narrow(recs, a):
    def day(s):
        return dt.date.fromisoformat(s) if s else None
    since, until = day(a.since), day(a.until)
    for r in recs:
        if a.sender and r["sender"] != a.sender.upper():
            continue
        if a.to and r["to"] != a.to.upper():
            continue
        if a.kind and r["kind"] != a.kind:
            continue
        if a.unfiled and r["state"] != "unfiled":
            continue
        if a.action and r["role"] != "ACTION":
            continue
        if (since or until) and r["date"] is None:
            continue
        if since and r["date"] < since:
            continue
        if until and r["date"] > until:
            continue
        yield r


def matches(r, terms, subject_only):
    """(hit, snippet). Every term must appear, case ignored, in the name, subject or body."""
    low = [t.lower() for t in terms]
    head = (Path(r["path"]).name + "\n" + r["subject"]).lower()
    if all(t in head for t in low):
        return True, ""
    if subject_only:
        return False, ""
    try:
        body = r["file"].read_bytes().decode("utf-8", errors="replace")
    except OSError:
        return False, ""
    whole = head + "\n" + body.lower()
    if not all(t in whole for t in low):
        return False, ""
    miss = next((t for t in low if t not in head), low[0])
    for line in body.splitlines():
        if miss in line.lower():
            return True, line.strip()[:160]
    return True, ""


def newest_first(recs):
    return sorted(recs, key=lambda r: (r["date"] or dt.date.min, r["path"]), reverse=True)


def action_first(recs):
    return sorted(newest_first(recs), key=lambda r: r["role"] != "ACTION")


def group_key(r):
    name = Path(r["path"]).name
    m = CARD.match(name) if r["kind"] == "signal" else None
    return (r["sender"], m.group(1) if m else name)


def collapse(rows):
    """One entry per message: copies of one card, or one packet under one name in several inboxes, are merged.
    rows: records or (record, snippet). Order of first appearance is kept."""
    groups, order = {}, []
    for x in rows:
        r, snip = x if isinstance(x, tuple) else (x, "")
        k = group_key(r)
        if k not in groups:
            groups[k] = dict(first=r, snip=snip, copies=[])
            order.append(k)
        groups[k]["copies"].append(r)
        groups[k]["snip"] = groups[k]["snip"] or snip
    return [groups[k] for k in order]


def tag(r, role=None):
    role = r["role"] if role is None else role
    return f"[{r['kind']} · {r['state']}" + (f" · {role}" if role else "") + "]"


def line(r, arrow=None):
    return f"  {str(r['date'] or 'undated'):<10}  {arrow or (r['sender'] + ' → ' + r['to'])}  {tag(r)}  {r['subject'][:110]}"


def print_rows(rows, a, title, collapsed=False, note=""):
    files = len(rows)
    if a.tsv:
        print("date\tfrom\tto\tkind\tstate\trole\tsubject\tpath")
        for x in (rows if not a.limit else rows[:a.limit]):
            r = x[0] if isinstance(x, tuple) else x
            print("\t".join([str(r["date"] or "undated"), r["sender"], r["to"], r["kind"], r["state"], r["role"],
                             r["subject"].replace("\t", " "), r["path"]]))
        return
    if collapsed:
        groups = collapse(rows)
        shown = groups if not a.limit else groups[:a.limit]
        head = f"{len(groups)} message(s) in {files} file(s)"
    else:
        shown = rows if not a.limit else rows[:a.limit]
        head = f"{files} match(es)"
    total = len(groups) if collapsed else files
    print(f"PMAIL · {title} · {head}" + (f", {len(shown)} shown" if len(shown) < total else "") + note)
    for x in shown:
        if collapsed:
            r, snip, copies = x["first"], x["snip"], x["copies"]
            if len(copies) > 1:
                to = sorted({c["to"] for c in copies})
                acts = sorted({c["to"] for c in copies if c["role"] == "ACTION"})
                unfiled = sum(c["state"] == "unfiled" for c in copies)
                role = ("ACTION for " + ", ".join(acts)) if acts else ("INFO" if all(c["role"] == "INFO" for c in copies) else "")
                print(f"  {str(r['date'] or 'undated'):<10}  {r['sender']} → {', '.join(to)}  [{r['kind']} · {len(copies)} copies, {unfiled} unfiled"
                      + (f" · {role}" if role else "") + f"]  {r['subject'][:110]}")
            else:
                print(line(r, getattr(a, "arrow", None) and a.arrow(r)))
        else:
            r, snip = x if isinstance(x, tuple) else (x, "")
            print(line(r, getattr(a, "arrow", None) and a.arrow(r)))
        if snip:
            print(f"              … {snip}")
        print(f"              {r['path']}")


def last_own_commit(desk):
    """ISO date of the desk's last own commit, or None when it cannot be read (never a guess)."""
    try:
        import spawn_list as sl
        hit = sl.Liveness(None).last_self_commit(desk)
    except Exception:
        return None
    if not hit or hit[0] == "!ERR":
        return None
    try:
        return dt.date.fromisoformat(hit[0]).isoformat()
    except ValueError:
        return None


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", choices=["box", "sent", "search", "stats", "new", "between"])
    p.add_argument("args", nargs="*")
    p.add_argument("--from", dest="sender")
    p.add_argument("--to")
    p.add_argument("--since")
    p.add_argument("--until")
    p.add_argument("--kind", choices=["packet", "signal", "direct", "other"])
    p.add_argument("--unfiled", action="store_true")
    p.add_argument("--action", action="store_true", help="only rows that ask for action")
    p.add_argument("--all", action="store_true", help="box: include filed mail")
    p.add_argument("--copies", action="store_true", help="show every file, do not merge copies of one message")
    p.add_argument("--subject-only", action="store_true")
    p.add_argument("--limit", type=int, default=40)
    p.add_argument("--tsv", action="store_true")
    p.add_argument("--root", help="another tree (tests)")
    a = p.parse_args(argv)
    recs, skipped = records(a.root or repo_root())
    merge = not a.copies
    if a.command == "box":
        if len(a.args) != 1:
            p.error("box takes one desk name")
        a.to = a.args[0]
        a.unfiled = not a.all
        print_rows(action_first(narrow(recs, a)), a, f"{a.to.upper()}'s inbox, " + ("all" if a.all else "unfiled"))
    elif a.command == "new":
        if len(a.args) != 1:
            p.error("new takes one desk name")
        a.to = a.args[0]
        desk = a.to.upper()
        if not any(r["to"] == desk for r in recs):
            print(f"PMAIL · new for {desk} · no inbox by that name")
            return 0
        if a.since:
            basis = f"since {a.since} (given)"
        else:
            a.since = last_own_commit(desk)
            basis = (f"dated on or after {a.since}, the day of {desk}'s last own commit (day resolution: mail of that day is included)"
                     if a.since else "")
        if not a.since:
            a.unfiled = True
            print_rows(action_first(narrow(recs, a)), a, f"new for {desk}: last own commit UNKNOWN, so this is the whole unfiled inbox")
        else:
            print_rows(action_first(narrow(recs, a)), a, f"new for {desk}, {basis}")
    elif a.command == "sent":
        if len(a.args) != 1:
            p.error("sent takes one desk name")
        a.sender = a.args[0]
        print_rows(newest_first(narrow(recs, a)), a, f"sent by {a.sender.upper()}", collapsed=merge)
    elif a.command == "between":
        if len(a.args) != 2:
            p.error("between takes two desk names")
        x, y = (n.upper() for n in a.args)
        rows = [r for r in narrow(recs, a) if (r["sender"], r["to"]) in ((x, y), (y, x))]
        rows.sort(key=lambda r: (r["date"] or dt.date.min, r["path"]))
        a.arrow = lambda r: f"{r['sender']} → {r['to']}"
        print_rows(rows, a, f"between {x} and {y}, oldest first", collapsed=False)
    elif a.command == "search":
        if not a.args:
            p.error("search takes at least one term")
        hits = []
        for r in narrow(recs, a):
            ok, snip = matches(r, a.args, a.subject_only)
            if ok:
                hits.append((r, snip))
        hits.sort(key=lambda x: (x[0]["date"] or dt.date.min, x[0]["path"]), reverse=True)
        print_rows(hits, a, f"search {' + '.join(a.args)}", collapsed=merge)
    else:
        rows = list(narrow(recs, a))
        by = {}
        for r in rows:
            by.setdefault(("from", r["sender"]), [0, 0])[0] += 1
            b = by.setdefault(("to", r["to"]), [0, 0])
            b[0] += 1
            b[1] += r["state"] == "unfiled"
        print(f"PMAIL · stats · {len(collapse(rows))} message(s) in {len(rows)} file(s)" + (f" since {a.since}" if a.since else ""))
        print("  top senders (files): " + " · ".join(f"{k[1]} {v[0]}" for k, v in sorted(by.items(), key=lambda kv: -kv[1][0]) if k[0] == "from")[:400])
        print("  unfiled by desk: " + " · ".join(f"{k[1]} {v[1]}" for k, v in sorted(by.items(), key=lambda kv: -kv[1][1]) if k[0] == "to" and v[1])[:400])
        print(f"  asking for action: {sum(r['role'] == 'ACTION' for r in rows)} file(s), {sum(r['role'] == 'ACTION' and r['state'] == 'unfiled' for r in rows)} of them unfiled")
        print(f"  not indexed: {skipped['scaffold']} scaffold · {skipped['non_text']} non-text (images and the like) · {skipped['unreadable']} unreadable")
    return 0


if __name__ == "__main__":
    sys.exit(main())
