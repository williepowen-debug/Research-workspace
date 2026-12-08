#!/usr/bin/env python3
"""
CORAL Boot Sequence — Florida situational card

Modest v1 boot card. This is a situational card, not the full CORAL boot:
read CLAUDE.md and required continuity files before normal execution. Principle:
live pulls for CORAL-owned/Florida-local facts; cross-agent files only for
owned-domain context. This does not rewrite STATUS.md by itself.

Usage:
  python3 AGENTS/CORAL/scripts/boot.py
  python3 AGENTS/CORAL/scripts/boot.py --quick      # skip market price pull
  python3 AGENTS/CORAL/scripts/boot.py --verbose    # include longer snippets
"""

from __future__ import annotations

import re
import subprocess
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
CORAL_DIR = SCRIPTS_DIR.parent
WORKSPACE = CORAL_DIR.parent.parent
FETCH = WORKSPACE / "FORGE" / "tools" / "market-data" / "fetch.py"

PRICE_TICKERS = ["KRE", "WAL", "OZK", "SSB", "SBCF", "BKU", "VLY", "USCB"]
CROSS_AGENT_BRIEFS = [
    ("MARCO", [WORKSPACE / "AGENTS" / "MARCO" / "NEXUS_BRIEF.md", WORKSPACE / "AGENTS" / "MARCO" / "STATUS.md"], ["Status", "VIEW", "CROSS-DOMAIN"]),
    ("REGINALD", [WORKSPACE / "AGENTS" / "REGINALD" / "NEXUS_BRIEF.md", WORKSPACE / "AGENTS" / "REGINALD" / "STATUS.md"], ["Status", "VIEW", "CROSS-DOMAIN"]),
    ("CARL", [WORKSPACE / "AGENTS" / "CARL" / "NEXUS_BRIEF.md", WORKSPACE / "AGENTS" / "CARL" / "STATUS.md"], ["Status", "VIEW", "CROSS-DOMAIN"]),
    ("NEXUS", [WORKSPACE / "AGENTS" / "NEXUS" / "STATUS.md"], ["Regime", "CORAL", "Florida"]),
]

STALE_LIMITS = {
    "STATUS.md": 48,
    "SCRATCH.md": 72,
    "NEXUS_BRIEF.md": 72,
    "thesis/THESIS.md": 720,
    "thesis/CHANGELOG.md": 720,
    "CALENDAR.md": 168,
    "COVERAGE.md": 168,
    "FL_BANK_WATCHLIST.md": 168,
}


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(WORKSPACE))
    except ValueError:
        return str(path)


_VINTAGE_RE = re.compile(
    r"Last real data refresh:\s*(\d{4})-(\d{2})-(\d{2})", re.IGNORECASE
)


def _vintage_epoch(path: Path) -> float | None:
    """Content-derived vintage: the two-clock header root Data Hygiene (b) wants."""
    try:
        head = path.read_text(errors="replace")[:4000]
    except Exception:
        return None
    m = _VINTAGE_RE.search(head)
    if not m:
        return None
    try:
        return datetime(int(m[1]), int(m[2]), int(m[3])).timestamp()
    except ValueError:
        return None


def _git_commit_epoch(path: Path) -> float | None:
    try:
        out = subprocess.run(
            ["git", "log", "-1", "--format=%ct", "--", str(path)],
            cwd=str(WORKSPACE), capture_output=True, text=True, timeout=10,
        )
        if out.returncode == 0 and out.stdout.strip():
            return float(out.stdout.strip())
    except Exception:
        pass
    return None


def file_age(path: Path) -> tuple[float | None, str]:
    """Age with a NON-mtime-primary basis.

    ⛔ mtime is CORRUPTED BY GIT SYNC — a pull restamps every file on the
    receiving box, so an mtime-keyed staleness check reads every ledger as
    FRESH right after a pull and fails FALSE-NEGATIVE (DAEDALUS wiring-sweep
    flag ⑯, 2026-08-28; `finding_mtime_is_corrupted_by_git_sync`).
    Chain, per root CLAUDE.md §Data Hygiene (b): content-derived vintage →
    git-commit time → mtime LAST RESORT (uncommitted files only). The basis is
    printed so a reader can see which clock answered.
    """
    if not path.exists():
        return None, "MISSING"
    epoch, basis = _vintage_epoch(path), "vintage"
    if epoch is None:
        epoch, basis = _git_commit_epoch(path), "git"
    if epoch is None:
        epoch, basis = path.stat().st_mtime, "mtime!"
    age_h = (time.time() - epoch) / 3600
    if age_h < 1:
        return age_h, f"{age_h*60:.0f}m[{basis}]"
    if age_h < 48:
        return age_h, f"{age_h:.1f}h[{basis}]"
    return age_h, f"{age_h/24:.1f}d[{basis}]"


def read_text(path: Path, max_chars: int = 20000) -> str:
    try:
        return path.read_text(errors="replace")[:max_chars]
    except Exception as exc:
        return f"[READ ERROR: {exc}]"


def first_match(text: str, patterns: list[str]) -> str | None:
    for pat in patterns:
        m = re.search(pat, text, flags=re.IGNORECASE | re.MULTILINE)
        if m:
            return m.group(1).strip()
    return None


def pending_walter() -> list[Path]:
    inbox = CORAL_DIR / "inbox" / "WALTER"
    if not inbox.exists():
        return []
    return sorted(p for p in inbox.glob("*.md") if p.is_file())


def legacy_inbox_count() -> int:
    inbox = CORAL_DIR / "inbox"
    if not inbox.exists():
        return 0
    return sum(1 for p in inbox.glob("*.md") if p.is_file())


def run_prices() -> tuple[bool, str, float]:
    start = time.time()
    if not FETCH.exists():
        return False, f"fetch.py not found at {rel(FETCH)}", 0.0
    # fetch.py needs yfinance, which lives in the repo venv — not the system python
    # that typically runs boot.py (7/21 fix: price pull failed with ModuleNotFoundError).
    venv_python = WORKSPACE / ".venv" / "bin" / "python3"
    interpreter = str(venv_python) if venv_python.exists() else sys.executable
    cmd = [interpreter, str(FETCH), "price"] + PRICE_TICKERS
    try:
        res = subprocess.run(cmd, cwd=str(WORKSPACE), capture_output=True, text=True, timeout=30)
        out = res.stdout.strip()
        if res.stderr.strip():
            out += "\nSTDERR: " + res.stderr.strip()[:500]
        return res.returncode == 0, out or "[no output]", time.time() - start
    except Exception as exc:
        return False, f"ERROR: {exc}", time.time() - start


def extract_bullets_under(text: str, heading: str, limit: int = 4) -> list[str]:
    # Find a heading line containing heading, then return nearby bullet/table-ish signal lines.
    lines = text.splitlines()
    start = None
    h = heading.lower()
    for i, line in enumerate(lines):
        if h in line.lower() and (line.lstrip().startswith("#") or line.lstrip().startswith("**")):
            start = i + 1
            break
    if start is None:
        return []
    out = []
    for line in lines[start:start + 80]:
        s = line.strip()
        if not s:
            continue
        if s.startswith("#") and out:
            break
        if s.startswith("-") or s.startswith("|") or s.startswith("**Status") or s.startswith("**Signal"):
            out.append(s)
        if len(out) >= limit:
            break
    return out


def cross_agent_summary(verbose: bool) -> list[str]:
    rows = []
    for name, paths, focus in CROSS_AGENT_BRIEFS:
        path = next((p for p in paths if p.exists()), None)
        if path is None:
            rows.append(f"❌ {name}: missing " + " or ".join(rel(p) for p in paths))
            continue
        age_h, age_s = file_age(path)
        text = read_text(path, 40000 if verbose else 16000)
        status = first_match(text, [r"\*\*Status:\*\*\s*([^\n]+)", r"\*\*Signal Status:\*\*\s*([^\n]+)"])
        if status:
            rows.append(f"• {name} ({age_s}): {status}")
        else:
            rows.append(f"• {name} ({age_s}): {rel(path)}")
        if verbose:
            for heading in focus[:2]:
                for bullet in extract_bullets_under(text, heading, 3):
                    rows.append(f"    {bullet[:180]}")
    return rows


_MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}
# Month names only, capitalised, as whole words: "market", "decision", "may slip" are not dates (audit 2026-12-08).
_MON = (r"(Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|June?|July?|Aug(?:ust)?|"
        r"Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)\b")
_DAY_RE = re.compile(r"\b" + _MON + r"\.?\s+(\d{1,2})(?:,\s*(\d{4}))?\b")
_MONTH_RE = re.compile(r"\b((?i:early|mid|late))?-?\s*" + _MON + r"\.?(?:\s+(\d{4}))?\b")
_OPEN_MARK = re.compile(r"\b(owed|watch|OPEN|pending|unresolved|NOT READ|NOT RETRIEVED)\b|⏳")


def _row_due(cell: str, today: datetime) -> datetime | None:
    """Latest date named in a calendar date cell (end of a window), struck-through text ignored.

    Human dates only: 'Wed Dec 9, 2026', 'Sat Nov 28 – ~Fri Dec 11, 2026', '~late Jan 2027'.
    A missing year takes the row's last stated year, else the current year. None = undated."""
    text = re.sub(r"~~.*?~~", " ", cell)
    years = re.findall(r"\b(20\d\d)\b", text)
    default_year = int(years[-1]) if years else today.year
    found: list[datetime] = []
    for m in _DAY_RE.finditer(text):
        try:
            found.append(datetime(int(m.group(3) or default_year), _MONTHS[m.group(1).lower()[:3]], int(m.group(2))))
        except ValueError:
            pass
    if not found:
        for m in _MONTH_RE.finditer(text):
            mon = _MONTHS[m.group(2).lower()[:3]]
            yr = int(m.group(3) or default_year)
            nxt = datetime(yr + (mon == 12), mon % 12 + 1, 1)
            last = (nxt - timedelta(days=1)).day
            day = {"early": 10, "mid": 15}.get((m.group(1) or "").lower(), last)
            found.append(datetime(yr, mon, day))
    if not found and "~~" in cell and cell != text:
        return _row_due(cell.replace("~~", ""), today)  # only struck dates: date the row by them (a past row, not undated)
    return max(found) if found else None


def next_calendar(days: int = 90, today: datetime | None = None) -> list[str]:
    """EVERY calendar row, classified — not a preview (CATO PC-02, 2026-12-08).

    OVERDUE/PAST-UNMARKED (window ended, no ✅) · DUE ≤7d · NEXT ≤`days` · LATER · UNDATED/RECURRING.
    A ✅ row stays listed as PARTIAL when it still names open work (owed/watch/OPEN/pending/⏳);
    otherwise it is counted as resolved. Nothing is dropped silently: every class prints a count."""
    path = CORAL_DIR / "CALENDAR.md"
    if not path.exists():
        return ["❌ CALENDAR.md missing"]
    today = (today or datetime.now()).replace(hour=0, minute=0, second=0, microsecond=0)
    groups: dict[str, list[tuple[datetime | None, str]]] = {
        k: [] for k in ("OVERDUE / PAST-UNMARKED", "DUE ≤7d", f"NEXT ≤{days}d", "LATER", "UNDATED / RECURRING")}
    resolved = 0
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s.startswith("|") or set(s) <= set("|-: "):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if not cells or cells[0].lower() in ("date", "when"):
            continue
        first = cells[0]
        done = first.lstrip("*~ ").startswith("✅") or "DONE" in first
        partial = done and bool(_OPEN_MARK.search(s))
        if done and not partial:
            resolved += 1
            continue
        due = _row_due(first, today)
        what = cells[1] if len(cells) > 1 else ""
        label = re.sub(r"\*\*|~~", "", f"{first} | {what}")
        label = ("[PARTIAL ✅] " if partial else "") + label
        if due is None:
            groups["UNDATED / RECURRING"].append((None, label))
            continue
        delta = (due - today).days
        key = ("OVERDUE / PAST-UNMARKED" if delta < 0 else "DUE ≤7d" if delta <= 7
               else f"NEXT ≤{days}d" if delta <= days else "LATER")
        groups[key].append((due, label))
    out = []
    total = sum(len(v) for v in groups.values())
    out.append(f"{total} unresolved rows ({resolved} fully ✅ rows counted, not listed). Every row below; dates parsed from human text (latest date in the cell) — verify a surprising one by eye.")
    for key, rows in groups.items():
        rows.sort(key=lambda r: (r[0] is None, r[0] or today))
        out.append(f"-- {key}: {len(rows)}")
        for due, label in rows:
            d = due.strftime("%Y-%m-%d") if due else "    —     "
            out.append(f"   {d}  {label[:150]}")
    return out


def open_predictions(today: datetime | None = None) -> list[str]:
    """OPEN rows of workbook/PREDICTIONS.tsv with resolution dates (CATO PC-03, 2026-12-08).
    Reads the existing ledger only; grading stays manual, at the named source, on the original terms."""
    path = CORAL_DIR / "workbook" / "PREDICTIONS.tsv"
    if not path.exists():
        return ["❌ workbook/PREDICTIONS.tsv missing"]
    today = (today or datetime.now()).replace(hour=0, minute=0, second=0, microsecond=0)
    lines = path.read_text(encoding="utf-8").splitlines()
    head = lines[0].split("\t")
    out = []
    for ln in lines[1:]:
        r = dict(zip(head, ln.split("\t")))
        if r.get("Status", "").strip().upper() != "OPEN":
            continue
        m = re.search(r"(\d{4}-\d{2}-\d{2})", r.get("Timeframe", ""))
        if m:
            due = datetime.strptime(m.group(1), "%Y-%m-%d")
            dd = (due - today).days
            flag = "⛔ OVERDUE" if dd < 0 else "⚠️ DUE ≤7d" if dd <= 7 else "  open"
            when = f"{m.group(1)} ({dd:+d}d)"
        else:
            flag, when = "⚠️ NO DATE", "—"
        out.append(f"{flag}  {r.get('ID','?')}  {when}  {r.get('Confidence','')}  {r.get('Prediction','')[:110]}")
    return out or ["No OPEN predictions"]


def coverage_full_refresh(today: datetime | None = None) -> str:
    """COVERAGE.md's stated last FULL refresh — distinct from git edit age (CATO PC-04, 2026-12-08)."""
    text = read_text(CORAL_DIR / "COVERAGE.md", 3000)
    m = re.search(r"Last (?:full(?:y)? )?refresh(?:ed)?:?\s*\**\s*(\d{4}-\d{2}-\d{2})", text, re.IGNORECASE)
    if not m:
        return "⚠️ COVERAGE.md full-refresh date not found in header — treat every pillar cell as of its own stated vintage"
    age = ((today or datetime.now()) - datetime.strptime(m.group(1), "%Y-%m-%d")).days
    icon = "⚠️" if age > 30 else "✅"
    return (f"{icon} COVERAGE.md last FULL pillar refresh {m.group(1)} ({age}d ago). A recent edit above refreshes "
            "the document, not the other pillars' data — read each cell's own vintage.")


def print_header(now: datetime) -> None:
    print("\n" + "#" * 72)
    print(f"#{'CORAL BOOT SEQUENCE':^70}#")
    print(f"#  {now.strftime('%A, %B %d, %Y  %H:%M'):^66}#")
    print("#" * 72)


def main() -> int:
    quick = "--quick" in sys.argv
    verbose = "--verbose" in sys.argv
    now = datetime.now()
    start = time.time()

    print_header(now)

    print("\n== DOCUMENT EDIT AGE (last edit, [vintage]/[git]) — NOT a data-freshness claim ==")
    for name, limit_h in STALE_LIMITS.items():
        path = CORAL_DIR / name
        age_h, age_s = file_age(path)
        if age_h is None:
            icon = "❌"
        elif age_h > limit_h:
            icon = "⚠️"
        else:
            icon = "✅"
        print(f"{icon} {name:<22} age={age_s:<7} limit={limit_h}h")
    print(coverage_full_refresh(now))

    status = read_text(CORAL_DIR / "STATUS.md", 6000)
    sig = first_match(status, [r"\*\*Signal Status:\*\*\s*([^\n]+)"])
    updated = first_match(status, [r"\*\*Last Updated:\*\*\s*([^\n]+)"])
    if updated or sig:
        print("\n== CORAL STATUS SNAPSHOT ==")
        if updated:
            print(f"Last Updated: {updated}")
        if sig:
            print(f"Signal Status: {sig}")

    print("\n== WALTER / MAIL ==")
    pending = pending_walter()
    print(f"Pending WALTER handoffs: {len(pending)}")
    for p in pending[:10]:
        first = first_match(read_text(p, 2500), [r"\*\*Signal:\*\*\s*([^\n]+)", r"^#\s*(.+)$"])
        print(f"  • {p.name}" + (f" — {first}" if first else ""))
    print(f"Legacy inbox .md files: {legacy_inbox_count()}")

    if quick:
        print("\n== MARKET PRICES ==\n⏩ skipped (--quick)")
    else:
        print("\n== MARKET PRICES — FL BANK / REGIONAL CONTEXT ==")
        ok, out, elapsed = run_prices()
        print(out)
        print(f"Price pull: {'OK' if ok else 'FAIL'} ({elapsed:.1f}s)")

    print("\n== CROSS-AGENT CONTEXT — READ, DON'T RE-OWN ==")
    for row in cross_agent_summary(verbose):
        print(row)

    print("\n== OPEN PREDICTIONS (workbook/PREDICTIONS.tsv) ==")
    for row in open_predictions(now):
        print(row)

    print("\n== CALENDAR — ALL UNRESOLVED ROWS BY URGENCY ==")
    for row in next_calendar(90, now):
        print(row)

    print("\n== BOOT NOTES ==")
    print("• Live-source pulls here are limited to CORAL/local bank market context.")
    print("• MARCO/REGINALD/CARL/NEXUS are read as context owners; reconcile before copying shared metrics.")
    print("• Script is read-only and does not replace full CLAUDE.md boot reads.")
    print("• Update STATUS/SCRATCH/NEXUS_BRIEF during closeout, not boot.")
    print(f"\nTotal boot time: {time.time() - start:.1f}s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
