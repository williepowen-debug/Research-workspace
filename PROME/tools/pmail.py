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
            out.append(dict(date=d, to=desk, sender=sender, kind=kind,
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


def show(rows, a, title, skipped=None):
    rows = newest_first(rows)
    total = len(rows)
    shown = rows if not a.limit else rows[:a.limit]
    if a.tsv:
        print("date\tfrom\tto\tkind\tstate\tsubject\tpath")
        for r, _ in ((x if isinstance(x, tuple) else (x, "")) for x in shown):
            print("\t".join([str(r["date"] or "undated"), r["sender"], r["to"], r["kind"], r["state"],
                             r["subject"].replace("\t", " "), r["path"]]))
        return
    print(f"PMAIL · {title} · {total} match(es)" + (f", newest {len(shown)} shown" if len(shown) < total else ""))
    for x in shown:
        r, snip = x if isinstance(x, tuple) else (x, "")
        print(f"  {str(r['date'] or 'undated'):<10}  {r['sender']} → {r['to']}  [{r['kind']} · {r['state']}]  {r['subject'][:110]}")
        if snip:
            print(f"              … {snip}")
        print(f"              {r['path']}")
    if skipped and any(skipped.values()):
        print(f"  not indexed: {skipped['scaffold']} scaffold · {skipped['non_text']} non-text (images and the like) · "
              f"{skipped['unreadable']} unreadable")


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", choices=["box", "sent", "search", "stats"])
    p.add_argument("args", nargs="*")
    p.add_argument("--from", dest="sender")
    p.add_argument("--to")
    p.add_argument("--since")
    p.add_argument("--until")
    p.add_argument("--kind", choices=["packet", "signal", "direct", "other"])
    p.add_argument("--unfiled", action="store_true")
    p.add_argument("--all", action="store_true", help="box: include filed mail")
    p.add_argument("--subject-only", action="store_true")
    p.add_argument("--limit", type=int, default=40)
    p.add_argument("--tsv", action="store_true")
    p.add_argument("--root", help="another tree (tests)")
    a = p.parse_args(argv)
    recs, skipped = records(a.root or repo_root())
    if a.command == "box":
        if len(a.args) != 1:
            p.error("box takes one desk name")
        a.to = a.args[0]
        a.unfiled = not a.all
        show(list(narrow(recs, a)), a, f"{a.to.upper()}'s inbox, " + ("all" if a.all else "unfiled"))
    elif a.command == "sent":
        if len(a.args) != 1:
            p.error("sent takes one desk name")
        a.sender = a.args[0]
        show(list(narrow(recs, a)), a, f"sent by {a.sender.upper()}")
    elif a.command == "search":
        if not a.args:
            p.error("search takes at least one term")
        hits = []
        for r in narrow(recs, a):
            ok, snip = matches(r, a.args, a.subject_only)
            if ok:
                hits.append((r, snip))
        hits.sort(key=lambda x: (x[0]["date"] or dt.date.min, x[0]["path"]), reverse=True)
        total = len(hits)
        shown = hits if not a.limit else hits[:a.limit]
        if a.tsv:
            show([h[0] for h in hits], a, "")
            return 0
        print(f"PMAIL · search {' + '.join(a.args)} · {total} match(es)" + (f", newest {len(shown)} shown" if len(shown) < total else ""))
        for r, snip in shown:
            print(f"  {str(r['date'] or 'undated'):<10}  {r['sender']} → {r['to']}  [{r['kind']} · {r['state']}]  {r['subject'][:110]}")
            if snip:
                print(f"              … {snip}")
            print(f"              {r['path']}")
    else:
        rows = list(narrow(recs, a))
        by = {}
        for r in rows:
            by.setdefault(("from", r["sender"]), [0, 0])[0] += 1
            b = by.setdefault(("to", r["to"]), [0, 0])
            b[0] += 1
            b[1] += r["state"] == "unfiled"
        print(f"PMAIL · stats · {len(rows)} mail file(s) indexed" + (f" since {a.since}" if a.since else ""))
        print("  top senders:    " + " · ".join(f"{k[1]} {v[0]}" for k, v in sorted(by.items(), key=lambda kv: -kv[1][0]) if k[0] == "from")[:400])
        print("  unfiled by desk: " + " · ".join(f"{k[1]} {v[1]}" for k, v in sorted(by.items(), key=lambda kv: -kv[1][1]) if k[0] == "to" and v[1])[:400])
        print(f"  not indexed: {skipped['scaffold']} scaffold · {skipped['non_text']} non-text (images and the like) · {skipped['unreadable']} unreadable")
    return 0


if __name__ == "__main__":
    sys.exit(main())
