#!/usr/bin/env python3
"""WALTER card dispatcher: one maintained script for step 11 (BOARD card, create-only handoffs, route_log and
delivery_log rows). Replaces the per-session scratchpad dispatchers (LAST_COMPLETION FOLLOW-UP 5; Will
2026-11-16 19:21 ET: consolidate, cover the demonstrated failures, preserve routing rules).

Usage (from the repository root):
    python3 AGENTS/WALTER/tools/dispatch_card.py CARDS.json [--out DISPATCHED.json] [--check]
CARDS.json is a list of card objects (keys below). Write the JSON with a QUOTED heredoc or the Write tool.
--check validates every card and writes nothing. Then run gen_board_index.py --write BOARD/INDEX.md --cutover.

Card keys: id, slug, title, body, source, origin, action, info, precedence, signal_type, confidence,
confidence_language, cluster, domain, entities, dispatch_note, route_origin, route_summary;
confidence_language STARTS with one word, confirmed / reports / assessed / unconfirmed, then ': ' and any caveat
(SIGNAL_FORMAT_SPEC v0.30, WQ-757 A; a writing rule, not checked here);
optional safety_net, event_window, extra_fm {key: value}; and the correction fields corrects (list of
SIG-W ids), kill_strings (list) and corrects_direction (string), written to the front matter after signal_type.
A card with signal_type "correction" must carry corrects and kill_strings (FORMAT_SPEC v0.22; gen_board_index.py
fails closed without kill_strings; until 2026-12-09 this tool dropped all three and they were inserted by hand).

Refusals (nothing is written for ANY card in the batch if one card is refused):
  * empty body, or a body with no line other than headings (11/13: handoffs shipped header-only)
  * text that looks shell-damaged: a figure that lost its leading digits after `$` (".8B", " .5 billion")
    or an expanded shell path ("/bin/bash") (11/09: an unquoted heredoc turned "$8B" into "B")
  * a recipient PROME/ROSTER.md says does not run, read from the roster at every run, not from a hand list
    (PROME prome-8d 2026-12-04 10:37 ET, DOCKET line 1333; seven copies went to YEYOU, BARON and CATO): every
    name in § DORMANT's table and in § RETIRED; the § ARCHIVE SOURCES, § TOOL-CLASS and § OFF-FLEET names; and
    a § SPECIAL entry whose text says it has no signal-routing eligibility (CATO, WQ-255, Will 2026-09-26).
    A name in a live table (ACTIVE or TIER-2) is never refused. No roster, or no § DORMANT or § RETIRED
    heading in it, refuses every card: the check fails closed. A revival is Will's word written into ROSTER.
  * TERRY on the INFO line (TERRY is BOARD-only; Rule 10)
  * a correction card without corrects (SIG-W ids, not its own) or without kill_strings (a non-empty list; use
    ["NONE — <why>"] when there is no literal), or a correction field also given in extra_fm
  * a card whose title or slug says CORRECTION, CORRECTS or CORRECTED (capitals) with another signal_type (Will
    2026-12-24; 20261223-021 and -027 went out as "event", so the index never marked the cards they corrected)
  * a correction to a small-items card (WQ-970, Will 2026-12-23) without corrects_rows ({SIG id: [row labels] or
    "all"}), outside_text ({SIG id: "carries it" | "does not carry it"} for each card whose rows are named:
    does its title, filename or text outside the table make the wrong claim in any words? every slice held those),
    reported_by (list, [] if no desk) and register ({summary, direction}), or with a hand-written info
    line; or with a kill string found in that shared text, or in a row not named, unless declared "carries it" or
    "all" (DAEDALUS F1, 2026-12-23). The tool fills info: holders of the row, ACTION recipients, whole-card holders, the reporter, and the
    pull-complete desks as before; every recipient when the holders cannot be told. It writes the register row.
  * a recipient with no AGENTS/<NAME>/ directory, a duplicate recipient, or an existing card/handoff path
  * a cluster that is not a name in design/CLUSTER_TAXONOMY.md's numbered table, read under --root at every
    run with gen_board_index.py's own parse (Will 2026-12-20 19:39 ET, ruling packet
    inbox/processed/2026-12-20_from-PROME_RULING-housekeeping-corrections.md item 2: five cards had been filed
    under PRIVATE_CREDIT, CLIMATE_PHYSICAL and GEOPOL_ENERGY, none a cluster). An unreadable taxonomy, or one
    whose table yields no name, refuses every card: the check fails closed. A later INDEX move goes through
    registry/CLUSTER_RECATEGORIZATIONS.tsv, never through this tool.
  * a BOARD filename over 240 bytes (2026-11-18: a 300-byte slug raised ENAMETOOLONG at the first write;
    a long slug on a later card in a batch would have left earlier cards written)
  * a weekday written beside a date that is not that date's weekday, in title, body, route_summary, source
    or dispatch_note (PROME packet 2026-11-17 20:42 ET on Will's word, WQ-713; test case SIG-W-20261117-014
    "Thu Nov 13", a Friday). The test is the fleet's scripts/claim_check.py weekday check; a bare M/D takes
    the card id's year. The checker guesses years and can be wrong: override with the card key
    "weekday_override": "<stated reason, 10+ characters>", which is printed and written to the front matter.
  * a figure sourced only to a search summary without the label (WILL_QUEUE 889 A, Will 2026-12-10 18:49 ET,
    "889-A yes"; packet inbox/processed/2026-12-10_from-PROME_RULING-wq889-A.md): a title or body line that
    cites a search summary and carries a digit, and does not say the page was not read. Marks: a bracket grade
    [S] (also (S), {S}, [ S ], [S1], full-width; case-sensitive, so a plural "(s)" is not one) always counts;
    the words "snippet", "search summary/summarised", "search result" count unless the line carries a [P].
    Labels that pass: "reported, page not read" (canonical), "page/article/statement/text not read or not
    opened", "not read", "unread", "summary/snippet/title only", "S only" (case-sensitive, not a possessive).
    Digits in SIG-W ids, clock stamps, BM- ids, row numbers and a table's leading 1-2 digit row-number cell
    are ignored; dates count. No override: open the page and mark it [P], or add the label. Not caught (by
    design, reader cautions declined 2026-12-10): figures written in words; a figure and its [S] on different
    lines; a label on the line that belongs to another claim on it. Fixed 2026-12-10 after PROME's reader:
    ordinary words ("reported", "killed", "unverified") no longer pass a line. Measured after the fix on the 280 BOARD cards
    of 11/26 to 12/10: 52 cards (67 lines) would have been refused (33 and 39 before the fix).
    Second read (PROME, bounded to cb39cdc452, 2026-12-10 19:02 ET): no blocking issue. Taken 2026-12-10 22:32 ET
    (Will 'lets do the improvements'): 'web search'/'WebSearch' is a word mark (item 7); hyphen, any space, 'yet',
    "wasn't", '[S] only' and 'S-only' are the label (items 10-11); a dot before 'S only' ('U.S only') no longer
    passes. Cost on the 280 cards: 54 cards (70 lines), up from 52 (67). Residue LEFT: rare false passes (ordinary
    'not read'/'unread'/'summary only'/'title only' wording; 'Model S only', 'Class S-only', 'Data [S] only covers';
    a word mark beside an ordinary '(P)'; a 1-2 digit first cell that is the figure; odd bracket forms) and false
    refusals (S variants beside P variants; 'no article body ... read'; a figure beside a web search that found
    nothing). Full table: inbox/processed/2026-12-10_from-PROME_wq889-second-read-no-blocking.md.
After writing, every handoff's body is re-read and must equal the BOARD card's body, and the exact paths to commit
are printed (new files for git add; modified logs; BOARD/INDEX.md after gen_board_index).
Doorbell prompt (WQ-757 A item 5, Will 2026-11-27 16:02 ET; the only check that ruling added): after --check
or a write, every ACTION recipient with no registry/DOORBELL_LOG.tsv row for that card is listed with a row
template. It prompts and never refuses; WALTER writes the row unless step 9b shows the desk live
(BOARD_CONSUMPTION_SPEC §3.5.7). DOORBELL_LOG had no rows dated 11/7 to 11/22 (filter review 11/26).

Routing rules preserved (CLAUDE.md Rule 10, BOARD_CONSUMPTION_SPEC v0.37):
  * CARL, RED: handoff and delivery row only on ACTION; INFO by BOARD
  * TERRY: BOARD-only, no handoff or row
  * PROME: INFO by BOARD; on ACTION (a registered owner row routes to PROME, e.g. HENRY's put-wall row)
    a create-only packet in PROME/inbox/ plus a delivery row noting board_scan rc 1 is expected
"""
import argparse
import datetime
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PULL_INFO_ONLY = {"CARL", "RED"}
BOARD_ONLY = {"TERRY"}
ROSTER_REL = "PROME/ROSTER.md"
TAXONOMY_REL = "AGENTS/WALTER/design/CLUSTER_TAXONOMY.md"


def taxonomy_clusters(root):
    """The canonical cluster names, parsed by gen_board_index.taxonomy_clusters (one interpretation, shared
    with the index and the re-categorization ledger) from the taxonomy under root. Raises ValueError when the
    file is unreadable or its numbered table yields no name, so the caller refuses (fail closed)."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("gen_board_index", Path(__file__).resolve().parent / "gen_board_index.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    path = root / TAXONOMY_REL
    if not path.is_file():
        raise ValueError(f"{TAXONOMY_REL} not found")
    names = mod.taxonomy_clusters(str(path))
    if not names:
        raise ValueError(f"{TAXONOMY_REL} is unreadable or its numbered table yields no cluster name")
    return names


def roster_never_route(root):
    """{NAME: reason} for every recipient PROME/ROSTER.md says does not run. Raises ValueError when the roster
    is missing or lacks a § DORMANT or § RETIRED heading, so the caller refuses (fail closed)."""
    path = root / ROSTER_REL
    if not path.is_file():
        raise ValueError(f"{ROSTER_REL} not found")
    text = path.read_text(encoding="utf-8")
    secs = {}
    for m in re.finditer(r"^## ([^\n]*)\n(.*?)(?=^## |\Z)", text, re.M | re.S):
        secs.setdefault(m.group(1).split()[0].strip("—-").upper(), m.group(2))
    for need in ("DORMANT", "RETIRED"):
        if need not in secs:
            raise ValueError(f"{ROSTER_REL} has no '## {need}' heading")
    live = set()
    for key in ("ACTIVE", "TIER-2"):
        live |= set(re.findall(r"^\| ([A-Z][A-Z0-9_-]+) \|", secs.get(key, ""), re.M))
    out = {}
    for n in re.findall(r"^\| ([A-Z][A-Z0-9_-]+) \|", secs["DORMANT"], re.M):
        out[n] = f"{ROSTER_REL} § DORMANT"
    for n in re.findall(r"\*\*([A-Z][A-Z0-9_-]+)\*\*", secs["RETIRED"]):
        out[n] = f"{ROSTER_REL} § RETIRED"
    arch = secs.get("ARCHIVE", "").split("*(")[0]
    for n in re.findall(r"\b([A-Z][A-Z0-9_-]+) \(", arch):
        out[n] = f"{ROSTER_REL} § ARCHIVE SOURCES (do not launch)"
    for key, label in (("TOOL-CLASS", "TOOL-CLASS (not an agent)"), ("OFF-FLEET", "OFF-FLEET (never route)")):
        for n in re.findall(r"^- \*\*([A-Z][A-Z0-9_-]+)\*\*", secs.get(key, ""), re.M):
            out[n] = f"{ROSTER_REL} § {label}"
    for m in re.finditer(r"^\*\*([A-Z][A-Z0-9_-]+)\*\*(.*?)(?=^\*\*[A-Z]|\Z)", secs.get("SPECIAL", ""), re.M | re.S):
        if "signal-routing eligibility" in m.group(2):
            out[m.group(1)] = f"{ROSTER_REL} § SPECIAL: no signal-routing eligibility"
    return {n: why for n, why in out.items() if n not in live}


REQUIRED = ["id", "slug", "title", "body", "source", "origin", "action", "info", "precedence", "signal_type",
            "confidence", "confidence_language", "cluster", "domain", "entities", "dispatch_note",
            "route_origin", "route_summary"]
DAMAGE = [
    (re.compile(r"(?<![\w$.,])\.\d+\s*(?:B|M|K|T|bn|mn|billion|million|trillion)\b"),
     "a figure that starts with '.' (a shell may have eaten '$<digit>')"),
    (re.compile(r"/bin/(?:ba)?sh\b"), "an expanded shell path ('$0' becomes /bin/bash)"),
]
NOTE = "walter Claude Code; create-only; no recipient state edits. Delivered != consumed."
WEEKDAY_FIELDS = ("title", "body", "route_summary", "source", "dispatch_note")
CORRECTION_FIELDS = ("corrects", "corrects_direction", "kill_strings", "corrects_rows", "outside_text",
                     "reported_by", "correction_delivery")
REGISTER = Path("AGENTS") / "WALTER" / "registry" / "CORRECTIONS.tsv"
REGISTER_COLS = ["correction_id", "date", "corrector", "targets", "pointer", "date_cap", "status", "summary", "direction"]


def correction_problems(card):
    """Errors for the correction front-matter fields (FORMAT_SPEC v0.20 and v0.22)."""
    out, sid = [], card.get("id", "")
    for k in CORRECTION_FIELDS:
        if k in card.get("extra_fm", {}):
            out.append(f"{k} given both as a card key and in extra_fm; use the card key")
    cor, ks = card.get("corrects"), card.get("kill_strings")
    if cor is not None and (not isinstance(cor, list) or not all(isinstance(x, str) for x in cor)):
        out.append("corrects must be a list of SIG-W ids")
    elif cor is not None:
        bad = [x for x in cor if not re.fullmatch(r"SIG-W-\d{8}-\d{3}", x) or x == sid]
        if bad:
            out.append(f"corrects has an entry that is not another card's SIG-W id: {bad}")
    if ks is not None and (not isinstance(ks, list) or not ks or not all(isinstance(x, str) and x.strip() for x in ks)):
        out.append('kill_strings must be a non-empty list of non-empty strings (["NONE — <why>"] if no literal)')
    if "corrects_direction" in card and not str(card["corrects_direction"]).strip():
        out.append("corrects_direction is empty; omit it or state HOLDS/WEAKENS/FLIPS")
    if card.get("signal_type") == "correction":
        if not cor:
            out.append("a correction card needs corrects: [the SIG-W id(s) it corrects]")
        if not ks:
            out.append("a correction card needs kill_strings (FORMAT_SPEC v0.22; gen_board_index refuses without it)")
    elif re.search(r"\bCORRECT(?:ION|S|ED)\b", f"{card.get('title', '')} {card.get('slug', '')}".replace("-", " ")):
        out.append(f'the title or slug says CORRECTION but signal_type is "{card.get("signal_type")}"; use "correction"')
    return out


def _claim_check():
    import importlib.util
    spec = importlib.util.spec_from_file_location("claim_check", ROOT / "scripts" / "claim_check.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def weekday_problems(card):
    """Weekday-beside-date mismatches across the card's text fields, via the fleet checker."""
    cc, year = _claim_check(), int(card["id"][6:10])
    out = []
    for field in WEEKDAY_FIELDS:
        for n, line in enumerate(str(card.get(field, "")).splitlines(), 1):
            out += [f"{field} line {n}: {f[3]}" for f in cc.weekday_flags(field, n, line, year)]
    return out


# Bracket marks are the P/S grade itself (CHECKLIST Phase 1.5 field 2): case-sensitive, so a plural "(s)" is not
# one; variants {S}, [ S ], [S1] and full-width brackets count. Word marks name a search summary in prose.
SEARCH_BRACKET = re.compile(r"[\[\{(（［]\s*S\d*\s*[\]\})）］]")
SEARCH_WORDS = re.compile(r"\bsnippets?\b|\bsearch[- ](?:summar(?:y|ies|i[sz]ed)|results?)\b"
                          r"|\bweb[\s-]?search(?:es|ed|ing)?\b", re.I)  # "web search", "WebSearch" (2nd read item 7)
# Fix 2026-12-10 (PROME's reader on d5a1c523e0): only page-state phrases pass. Ordinary words ("reported",
# "killed", "unverified") and a bare "s only" (the possessive in "Moody's only") no longer switch the check off.
# 2nd read items 10-11: hyphens, any whitespace, "yet", "wasn't", "[S] only" and "S-only" are the same label.
SEARCH_LABEL = re.compile(
    r"\b(?:pages?|articles?|statements?|text)(?:[\s-]+(?:was|were|is|has|have|had|been))*"
    r"(?:[\s-]+(?:not|never)|n[’']t)[\s-]+(?:yet[\s-]+)?(?:been[\s-]+)?(?:read|opened)\b"
    r"|\bnot[\s-]+(?:yet[\s-]+)?read\b|\bunread\b"
    r"|\b(?:snippets?|summary|summaries|titles?)[\s-]+only\b", re.I)
# "**S** only", "S only", "[S] only", "S-only", "(S-only)"; case-sensitive; not after a letter, apostrophe or dot
SEARCH_LABEL_S_ONLY = re.compile(r"(?<![\w'’.])[\[\{(]?\**S\**[\]\})]?[\s-]+only\b")
SEARCH_IGNORE = re.compile(
    r"SIG-W-\d{8}-\d{3}|[\[\{(（［]\s*[SP]\d*\s*[\]\})）］]|\b\d{4}-\d\d-\d\dT[\d:]+Z"
    r"|\b\d{1,2}:\d[\dx](?::\d\d)?\s*(?:Z|ET|UTC|EST)?"
    r"|\bBM-\d{8}-\d+|\brows? \d+(?:[-–, ]+\d+)*|\bRule \d+|^\s*\|\s*\d{1,2}\s*\|", re.I)


def _search_marked(line):
    """A bracket [S] always marks the line. A word mark ("search summary", "snippet") marks it unless the line
    also carries a [P] grade: prose about a search beside a read page is not a search-sourced figure."""
    if SEARCH_BRACKET.search(line):
        return True
    return bool(SEARCH_WORDS.search(line)) and "[P]" not in line and "(P)" not in line


def search_summary_problems(card):
    """Title/body lines with a figure sourced to a search summary and no page-not-read label (WQ-889 A)."""
    out = []
    for field in ("title", "body"):
        for n, line in enumerate(str(card.get(field, "")).splitlines(), 1):
            labelled = SEARCH_LABEL.search(line) or SEARCH_LABEL_S_ONLY.search(line)
            if (_search_marked(line) and not labelled
                    and re.search(r"\d", SEARCH_IGNORE.sub("", line))):
                out.append(f"{field} line {n}: a figure sourced to a search summary without 'reported, page not"
                           f" read' (open the page and mark it [P], or add the label): {line.strip()[:160]!r}")
    return out


DOORBELL = Path("AGENTS") / "WALTER" / "registry" / "DOORBELL_LOG.tsv"


def doorbell_prompt(cards, root):
    """Lines naming each ACTION recipient that has no DOORBELL_LOG row for its card. Prompts, never refuses."""
    path = root / DOORBELL
    if not path.exists():
        return [f"DOORBELL PROMPT: {DOORBELL} not found; doorbell rows for this batch are UNKNOWN"]
    have = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        f = line.split("\t")
        if len(f) > 2 and not line.startswith("#"):
            have.add((f[2].strip(), f[1].strip()))
    missing = [(c["id"], r) for c in cards for r in c["action"] if (c["id"], r) not in have]
    if not missing:
        return []
    out = [f"DOORBELL PROMPT: {len(missing)} ACTION recipient(s) have no {DOORBELL} row. Check each by step 9b;"
           " write a row unless the desk is shown LIVE (L1-UNKNOWN and IN-FLIGHT get rows; BOARD_CONSUMPTION_SPEC"
           " §3.5.7). Template (date desk sig_id referent gate doorbelled disposition yield drained consumed_at notes):"]
    out += [f"  {sid[6:10]}-{sid[10:12]}-{sid[12:14]}\t{r}\t{sid}\tNONE\t<L1-UNKNOWN|IN-FLIGHT|gate legs>\tNO\tNA\tNA\tNA\t\t<basis>"
            for sid, r in missing]
    return out


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def q(v):
    return json.dumps(v, ensure_ascii=False)


def body_lines(body):
    return [ln for ln in body.strip().splitlines() if ln.strip() and not ln.lstrip().startswith("#")]


def is_small_items(card):
    """A card is small-items when it says so (card key small_items) or, by default, when its title starts
    'Small items'. small_items: false sends a 'Small items' card whole."""
    if "small_items" in card:
        return bool(card["small_items"])
    return str(card.get("title", "")).strip().lower().startswith("small items")


def _cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def small_items_slices(card, root, board_rel):
    """WQ-849 E (Will 2026-12-05 12:39 ET; BOARD_CONSUMPTION_SPEC, handoff content): for a small-items card, the body of
    each INFO recipient's copy holds the text before and after the owner table, a line 'rows N of M; whole card
    at /BOARD/<file>', the table header and only that desk's rows. Returns (errors, {recipient: body}). A
    recipient missing from the dict gets the whole card: every ACTION recipient, and a desk that owns no row.
    Refuses (fail closed): no table with an Owner column; a row with the wrong cell count; an owner cell
    naming a desk that is not on the card's action or info line; an owner cell naming no desk and not
    marked none (combo:none rows stay on the BOARD card and go to no inbox)."""
    if "\r" in card["body"]:
        return ["small-items body holds a carriage return (CRLF); save it with LF line ends (DAEDALUS E1)"], {}
    lines = card["body"].strip().split("\n")
    hi = next((i for i, ln in enumerate(lines[:-1]) if ln.lstrip().startswith("|")
               and any(c.lower() == "owner" for c in _cells(ln))
               and re.fullmatch(r"\|?[\s:|-]+\|?", lines[i + 1].strip())), None)
    if hi is None:
        return ["small-items card has no table with an Owner column; fix the table or set small_items: false"], {}
    head = _cells(lines[hi])
    oc = [c.lower() for c in head].index("owner")
    end = hi + 2
    while end < len(lines) and lines[end].lstrip().startswith("|"):
        end += 1
    rows = lines[hi + 2:end]
    if any(ln.lstrip().startswith("|") for ln in lines[end:]):
        return ["small-items card has a table line after the owner table ends (a blank line inside the table,"
                " or a second table); only one unbroken owner table can be sliced (DAEDALUS E2)"], {}
    recips = set(card["action"]) | set(card["info"])
    desks = {p.name for p in (root / "AGENTS").iterdir() if p.is_dir()} | {"PROME"}
    errs, owners = [], []
    for n, row in enumerate(rows, 1):
        cells = _cells(row)
        if len(cells) != len(head):
            errs.append(f"small-items row {n} has {len(cells)} cells, the header has {len(head)}")
            owners.append(set())
            continue
        named = {t for t in re.findall(r"\b[A-Z][A-Z0-9_-]+\b", cells[oc]) if t in desks}
        for t in sorted(named - recips):
            errs.append(f"small-items row {n} names owner {t}, who is not on the action or info line")
        if not named and "none" not in cells[oc].lower():
            errs.append(f"small-items row {n} owner cell names no desk; name one or write combo:none")
        owners.append(named)
    if errs:
        return errs, {}
    out, m = {}, len(rows)
    for r in card["info"]:
        mine = [i for i in range(m) if r in owners[i]]
        if not mine:
            continue
        label = ", ".join("#" + (_cells(rows[i])[0] or str(i + 1)) for i in mine)
        out[r] = "\n".join([f"rows {len(mine)} of {m} ({label}); whole card at /{board_rel}", ""] + lines[:hi]
                           + lines[hi:hi + 2] + [rows[i] for i in mine] + lines[end:]).strip()
    return [], out


def _board_card(root, sid):
    """{title, body, action, info} of a card already on BOARD, or None when it cannot be read."""
    hits = list((root / "BOARD").glob(f"{sid}-*.md"))
    if len(hits) != 1:
        return None
    try:
        head, body = hits[0].read_text(encoding="utf-8").split("\n---\n", 1)
        get = {k: json.loads(re.search(rf"^{k}: (.*)$", head, re.M).group(1)) for k in ("action", "info")}
    except (ValueError, AttributeError):
        return None
    m = re.search(r"^# (.*)$", body, re.M)
    return dict(title=m.group(1) if m else "", body=body, file=hits[0].name, **get)


def _copies(root, sid):
    """{desk: True when every copy logged for it was a slice} from delivery_log.tsv (DAEDALUS F2)."""
    path = root / "AGENTS" / "WALTER" / "routed" / "delivery_log.tsv"
    if not path.is_file():
        return {}
    rows = [ln.split("\t") for ln in path.read_text(encoding="utf-8").splitlines()]
    out = {}
    for f in rows:
        if len(f) > 8 and f[1] == sid:
            out[f[2]] = out.get(f[2], True) and "small-items slice" in f[8].lower()
    return out


def _norm(text):
    """Lower case, one form for a figure in prose and in a filename ('16%' and '16pct', '$1,250' and '1250')."""
    t = re.sub(r"(?<=\d),(?=\d)", "", text.lower()).replace("%", "pct").replace("$", "")
    return re.sub(r"[^a-z0-9.]+", " ", t).strip()


def _owner_table(body):
    """(lines outside the owner table, its row lines), or None when there is no owner table."""
    lines = body.split("\n")
    hi = next((i for i, ln in enumerate(lines) if ln.lstrip().startswith("|")
               and any(c.lower() == "owner" for c in _cells(ln))), None)
    if hi is None:
        return None
    end = hi + 2
    while end < len(lines) and lines[end].lstrip().startswith("|"):
        end += 1
    return lines[:hi] + lines[end:], lines[hi + 2:end]


def shared_text_problems(old, labels, declared, kill):
    """DAEDALUS F1: every slice carries the title, the filename and the text outside the table, so a wrong claim
    there reached every desk. Refuses when that is undeclared, or when a kill string is there or in a row the
    author did not name. A correction banner already on the card quotes the wrong figure and is not read."""
    parts = _owner_table(old["body"])
    if parts is None:
        return []  # no holders can be told: goes wide
    outside = [ln for ln in parts[0] if ln.strip() and not (ln.lstrip().startswith(">") and "correct" in ln.lower())]
    if declared not in ("carries it", "does not carry it"):
        return ['outside_text must say "carries it" or "does not carry it": does any of this make the wrong claim, in'
                " any words? FILENAME: " + old["file"] + " | TITLE: " + old["title"] + " | TEXT: " + " / ".join(outside)]
    if declared == "carries it":
        return []
    places = [("title", old["title"]), ("filename", old["file"]), ("text outside the table", "\n".join(outside))]
    places += [(f"row {_cells(ln)[0]}, not named in corrects_rows", ln) for ln in parts[1]
               if _cells(ln)[0].lstrip("#") not in labels]
    return [f'kill string "{k}" is also in the corrected card\'s {where}: name that row, or use "all"'
            for k in kill if not k.strip().upper().startswith("NONE") and _norm(k)
            for where, text in places if _norm(k) in _norm(text)]


def _copy_differs(root, desk, sid, planned):
    """DAEDALUS F4: True when the desk's own inbox copy is found and is not the slice today's BOARD table gives
    (an owner cell or a row edited after dispatch)."""
    for p in (root / "AGENTS" / desk / "inbox").rglob(f"{sid}*.md"):
        text = p.read_text(encoding="utf-8")
        if "rows " in text and (planned.split(";", 1)[0] not in text
                                or any(ln not in text.split("\n") for ln in planned.split("\n") if ln.startswith("|"))):
            return True
    return False


def _row_holders(old, copies, labels, root):
    """(errors, desks, why_wide). desks = holders of the named rows, ACTION recipients, whole-card holders and
    the pull-complete desks. why_wide is set, and desks is None, whenever the holders cannot be told."""
    e, slices = small_items_slices(old, root, "x")
    if e:
        return [], None, "the corrected card's owner table cannot be read"
    got = [r for r in old["info"] if r not in PULL_INFO_ONLY | BOARD_ONLY | {"PROME"}]
    if any(r not in copies or copies[r] != (r in slices) for r in got):
        return [], None, "the delivery log does not show the copies this table would produce"
    if set(copies) - set(old["action"]) - set(old["info"]):
        return [], None, "the delivery log names a desk that is not on the corrected card"
    if any(r in slices and _copy_differs(root, r, old["sid"], slices[r]) for r in got):
        return [], None, "a desk's inbox copy does not match the BOARD table"
    table = _owner_table(old["body"])[1]
    hit = []
    for lab in labels:
        same = [ln for ln in table if _cells(ln)[0].lstrip("#") == lab]
        if not same:
            return [f"corrects_rows names row {lab}, which is not in the corrected card's table"], None, None
        if len(same) > 1 or table.count(same[0]) > 1:
            return [], None, f"row label {lab} appears more than once"
        hit += same
    keep = {r for r in got if r not in slices or any(ln in slices[r].split("\n") for ln in hit)}
    pull = {r for r in old["info"] if r in PULL_INFO_ONLY | {"PROME"}}
    return [], keep | pull | set(old["action"]), None


def correction_recipients(card, root):
    """WQ-970 (Will 2026-12-23 14:57 ET; BOARD_CONSUMPTION_SPEC section 3.2 condition 5): who gets a correction to
    a small-items card. Returns (errors, card); the card comes back with its info line and correction_delivery
    filled in. A correction whose targets are all single-topic cards is returned untouched."""
    keys = [k for k in ("corrects_rows", "outside_text", "reported_by", "register") if k in card]
    if "correction_delivery" in card:
        return ["correction_delivery is written by the tool; remove it"], card
    cor = card.get("corrects")
    if card.get("signal_type") != "correction" or not isinstance(cor, list) or not cor or correction_problems(card):
        return ([f"{k} belongs only on a valid correction card" for k in keys], card)
    olds = {sid: _board_card(root, sid) for sid in cor}
    logs = {sid: _copies(root, sid) for sid in cor}
    small = {sid for sid, o in olds.items() if any(logs[sid].values()) or (o and is_small_items(o))}
    if not small:
        return ([f"{k} is only for a correction to a small-items card" for k in keys], card)
    rows, rep, reg = card.get("corrects_rows"), card.get("reported_by"), card.get("register")
    errs = [f"{sid} is not one readable card on BOARD" for sid, o in olds.items() if o is None]
    if not isinstance(rows, dict) or set(rows) != small or not all(
            v == "all" or (isinstance(v, list) and v and all(isinstance(x, str) and x.strip() for x in v))
            for v in rows.values()):
        errs.append(f'corrects_rows must map each of {sorted(small)} to a list of row labels, or to "all" when the'
                    " error is in the card's text outside its owner table")
    if not isinstance(rep, list) or not all(isinstance(r, str) and (r == "PROME" or (root / "AGENTS" / r).is_dir()) for r in rep):
        errs.append("reported_by must list the desk(s) that reported the error ([] when no desk did)")
    if card["info"]:
        errs.append("info must be [] on a correction to a small-items card: the tool fills it (WQ-970)")
    if not isinstance(reg, dict) or not all(isinstance(reg.get(k), str) and reg[k].strip()
                                            and not re.search(r"[\t\r\n]", reg[k]) for k in ("summary", "direction")):
        errs.append("register must carry one-line summary and direction for registry/CORRECTIONS.tsv")
    if errs:
        return errs, card
    said = card.get("outside_text", {})
    named = {sid for sid in small if rows[sid] != "all"}
    if not isinstance(said, dict) or set(said) - named:
        return [f"outside_text must map only the card(s) whose rows are named: {sorted(named)}"], card
    want, wide = set(rep) - {"WALTER"}, []
    for sid, old in olds.items():
        everyone = set(old["action"]) | set(old["info"]) | (set(logs[sid]) if sid in small else set())
        if sid not in small:
            want |= everyone
        elif rows[sid] == "all":
            want |= everyone
            wide.append(f"{sid}: text outside the table")
        elif said.get(sid) == "carries it":
            want |= everyone
            wide.append(f"{sid}: text outside the table carries the claim")
        else:
            labels = [x.strip().lstrip("#") for x in rows[sid]]
            errs += [f"{sid}: {x}" for x in shared_text_problems(old, labels, said.get(sid), card["kill_strings"])]
            e, desks, why = _row_holders(dict(old, sid=sid), logs[sid], labels, root)
            errs += [f"{sid}: {x}" for x in e]
            want |= everyone if desks is None else desks
            if why:
                wide.append(f"{sid}: {why}")
    try:
        never = roster_never_route(root)
    except ValueError:
        never = {}  # plan() fails closed on the same roster
    for r in sorted(want & set(never)):
        print(f"NOTE {card['id']}: {r} received the corrected card and no longer runs; dropped")
    want -= set(never)
    if "TERRY" in want and "TERRY" not in card["action"]:
        errs.append("TERRY was an ACTION recipient of the corrected card: put TERRY on action (never on INFO)")
    info = sorted(want - set(card["action"]))
    how = "WIDE (" + "; ".join(wide) + ")" if wide else "ROW-HOLDERS"
    return errs, dict(card, info=info, correction_delivery=how)


def register_row(card, board_rel):
    """The CORRECTIONS.tsv row. Its targets are the card's own action and info lines, so they equal the delivery list."""
    day = datetime.date(int(card["id"][6:10]), int(card["id"][10:12]), int(card["id"][12:14]))
    cap = card["register"].get("date_cap") or (day + datetime.timedelta(days=14)).isoformat()
    return "\t".join([f"COR-{card['id'][6:14]}-{int(card['id'][-3:]):02d}", day.isoformat(), "WALTER",
                      ",".join(card["action"] + card["info"]), board_rel, cap, "LIVE",
                      card["register"]["summary"].strip(), card["register"]["direction"].strip()])


def register_problems(card, root):
    path = root / REGISTER
    if not path.is_file():
        return [f"{REGISTER} not found"]
    text = path.read_text(encoding="utf-8")
    out = []
    if "\t".join(REGISTER_COLS) not in text.split("\n"):
        out.append(f"{REGISTER} header is not the expected nine columns")
    if not text.endswith("\n"):
        out.append(f"{REGISTER} does not end with a newline")
    cid = register_row(card, "x").split("\t")[0]
    if re.search(rf"^{cid}\t", text, re.M):
        out.append(f"{REGISTER} already has {cid}")
    return out


def plan(card, root, runtime, clusters=None):
    """(errors, plan dict). No file is touched. clusters: the taxonomy names (main reads them once a batch);
    None reads them here."""
    errs = [f"missing key {k}" for k in REQUIRED if k not in card]
    if errs:
        return errs, None
    sid, body = card["id"], card["body"]
    if clusters is None:
        try:
            clusters = taxonomy_clusters(root)
        except ValueError as e:
            errs.append(f"taxonomy check failed closed, every card refused: {e}")
            clusters = set()
    if not clusters:
        if not any(e.startswith("taxonomy check failed closed") for e in errs):
            errs.append("taxonomy check failed closed, every card refused: no cluster names were supplied")
    elif not isinstance(card["cluster"], str) or card["cluster"] not in clusters:  # a list is refused, not a TypeError (PROME FYI 05eefde7b6)
        errs.append(f"cluster {card['cluster']!r} is not a {TAXONOMY_REL} cluster (one of: {', '.join(sorted(clusters))})")
    if not re.fullmatch(r"SIG-W-\d{8}-\d{3}", sid):
        errs.append(f"id {sid!r} is not SIG-W-YYYYMMDD-NNN")
    if not body_lines(body):
        errs.append("body is empty or has headings only")
    for field in ("title", "body", "route_summary"):
        for rx, why in DAMAGE:
            m = rx.search(str(card[field]))
            if m:
                errs.append(f"{field} has {why}: {m.group(0)!r}")
    if re.fullmatch(r"SIG-W-\d{8}-\d{3}", sid):
        wk = weekday_problems(card)
        override = str(card.get("weekday_override", "")).strip()
        if wk and len(override) >= 10:
            for w in wk:
                print(f"WEEKDAY OVERRIDDEN {sid}: {w} (reason: {override})")
        elif wk:
            errs += [f"weekday mismatch, {w} (fix it, or set weekday_override with a stated reason)" for w in wk]
    errs += correction_problems(card)
    if re.fullmatch(r"SIG-W-\d{8}-\d{3}", sid):
        e, card = correction_recipients(card, root)
        errs += e
        if "correction_delivery" in card and not e:
            errs += register_problems(card, root)
    errs += search_summary_problems(card)
    recips = [(r, "ACTION") for r in card["action"]] + [(r, "INFO") for r in card["info"]]
    names = [r for r, _ in recips]
    for r in sorted({n for n in names if names.count(n) > 1}):
        errs.append(f"{r} appears more than once on action/info")
    try:
        never = roster_never_route(root)
    except ValueError as e:
        errs.append(f"roster check failed closed, every recipient refused: {e}")
        never = {}
    for r, role in recips:
        if r in never:
            errs.append(f"{r} on {role}: never routed ({never[r]})")
        if r == "TERRY" and role == "INFO":
            errs.append("TERRY never on INFO (BOARD-only)")
        if r != "PROME" and not (root / "AGENTS" / r).is_dir():
            errs.append(f"no AGENTS/{r}/ directory")
    slug = re.sub(r"[^A-Za-z0-9.]+", "-", card["slug"]).strip("-")
    board_rel = f"BOARD/{sid}-{slug}.md"
    if len(board_rel.split("/")[-1].encode()) > 240:  # 11/18: a 300-byte name crashed mid-write (ENAMETOOLONG)
        errs.append(f"BOARD filename is {len(board_rel.split('/')[-1].encode())} bytes; shorten the slug (limit 240)")
    if list((root / "BOARD").glob(f"{sid}-*.md")):
        errs.append(f"a BOARD card for {sid} already exists")
    slices = {}
    if is_small_items(card) and body_lines(body):
        e, slices = small_items_slices(card, root, board_rel)
        errs += e
    handoffs = []
    for r, role in recips:
        if r in BOARD_ONLY or (r in PULL_INFO_ONLY and role == "INFO") or (r == "PROME" and role == "INFO"):
            continue
        if r == "PROME":
            rel = f"PROME/inbox/{sid[6:10]}-{sid[10:12]}-{sid[12:14]}_from-WALTER_{sid}.md"
            note = NOTE + " PROME on action by a registered owner row; board_scan rc 1 expected."
        else:
            rel = f"AGENTS/{r}/inbox/WALTER/{sid}.md"
            note = NOTE
        if (root / rel).exists():
            errs.append(f"handoff exists: {rel}")
        handoffs.append((r, role, rel, f"{runtime}; {note}" + (" Small-items slice." if r in slices else ""),
                         slices.get(r)))
    return errs, dict(card=card, board_rel=board_rel, handoffs=handoffs)


def write(p, root):
    c, ts = p["card"], now()
    body = c["body"].strip()
    fm = ["---", f"signal_id: {q(c['id'])}", f"date: {q(ts[:10])}", f"timestamp: {q(ts)}", f"dispatched: {q(ts)}",
          f"source: {q(c['source'])}", f"origin: {q(c['origin'])}", f"action: {q(c['action'])}",
          f"info: {q(c['info'])}", f"precedence: {q(c['precedence'])}", f"signal_type: {q(c['signal_type'])}"]
    fm += [f"{k}: {q(c[k])}" for k in CORRECTION_FIELDS if k in c]
    fm += [f"confidence: {c['confidence']}", f"confidence_language: {q(c['confidence_language'])}",
          "resources: 1", f"safety_net: {q(c.get('safety_net', 'clear'))}", f"cluster: {q(c['cluster'])}",
          f"domain: {q(c['domain'])}", f"entities: {q(c['entities'])}", f"word_count: {len(body.split())}",
          f"dispatch_note: {q(c['dispatch_note'])}", f"event_window: {q(c.get('event_window', 'open'))}"]
    fm += [f"{k}: {q(v)}" for k, v in c.get("extra_fm", {}).items()]
    if str(c.get("weekday_override", "")).strip():
        fm.append(f"weekday_override: {q(str(c['weekday_override']).strip())}")
    fm.append("---")
    (root / p["board_rel"]).write_text("\n".join(fm) + f"\n# {c['title']}\n\n{body}\n", encoding="utf-8")
    rows = []
    for r, role, rel, note, piece in p["handoffs"]:
        hp = root / rel
        hp.parent.mkdir(parents=True, exist_ok=True)
        hp.write_text(f"# {c['id']} — {c['title']}\nBOARD: /{p['board_rel']}\nPriority: {c['precedence']}\n"
                      f"Role: {role}\nFrom: WALTER\nDate: {ts[:10]}\n\n{piece or body}\n", encoding="utf-8")
        rows.append("\t".join([ts, c["id"], r, role, "CLAUDE_CODE", c["precedence"], rel,
                               "written_not_delivered_pending_push", note]))
    route = "\t".join([ts, c["id"], c["route_origin"], c["route_summary"], c["precedence"],
                       ",".join(c["action"]), ",".join(c["info"]), str(c["confidence"])])
    routed = root / "AGENTS" / "WALTER" / "routed"
    with open(routed / "route_log.tsv", "a", encoding="utf-8") as f:
        f.write(route + "\n")
    if rows:
        with open(routed / "delivery_log.tsv", "a", encoding="utf-8") as f:
            f.write("\n".join(rows) + "\n")
    if "correction_delivery" in c:
        with open(root / REGISTER, "a", encoding="utf-8") as f:
            f.write(register_row(c, p["board_rel"]) + "\n")
    # post-write verification: every handoff carries the card's body verbatim (11/13 header-only failure),
    # or, for a small-items slice, exactly its planned slice, and each slice's rows are rows of the BOARD card
    board_text = (root / p["board_rel"]).read_text(encoding="utf-8")
    board_body = board_text.split("\n---\n", 1)[1].split("\n\n", 1)[1]
    board_rows = {ln for ln in board_body.splitlines() if ln.lstrip().startswith("|")}
    for _, _, rel, _, piece in p["handoffs"]:
        hb = (root / rel).read_text(encoding="utf-8").split("\n\n", 1)[1]
        if hb != (piece + "\n" if piece else board_body):
            raise RuntimeError(f"handoff body differs from the BOARD card or its planned slice: {rel}")
        if piece and not {ln for ln in hb.splitlines() if ln.lstrip().startswith("|")} <= board_rows:
            raise RuntimeError(f"small-items slice holds a row that is not on the BOARD card: {rel}")
    return ts, [h[2] for h in p["handoffs"]]


def _say_delivery(card):
    if "correction_delivery" in card:
        print(f"  correction list {card['correction_delivery']}: action {card['action']} info {card['info']}")


def main(argv=None):
    ap = argparse.ArgumentParser(description="WALTER card dispatcher (step 11)")
    ap.add_argument("cards")
    ap.add_argument("--out")
    ap.add_argument("--check", action="store_true", help="validate only; write nothing")
    ap.add_argument("--root", default=str(ROOT), help=argparse.SUPPRESS)
    ap.add_argument("--runtime", default="walter Claude Code", help="runtime attribution for delivery notes")
    a = ap.parse_args(argv)
    root = Path(a.root)
    cards = json.loads(Path(a.cards).read_text(encoding="utf-8"))
    if isinstance(cards, dict):
        cards = [cards]
    plans, errors = [], []
    try:
        clusters = taxonomy_clusters(root)
    except ValueError:
        clusters = None  # plan() re-reads, fails again and refuses each card with the reason
    ids = [c.get("id") for c in cards]
    for d in sorted({i for i in ids if ids.count(i) > 1}):
        errors.append(f"{d}: id repeated in this batch")
    for c in cards:
        e, p = plan(c, root, a.runtime, clusters)
        errors += [f"{c.get('id', '?')}: {x}" for x in e]
        plans.append(p)
    if errors:
        print("REFUSED, nothing written:")
        for e in errors:
            print("  " + e)
        return 2
    if a.check:
        for p in plans:
            print(f"OK {p['card']['id']}  {p['board_rel']}  handoffs: {len(p['handoffs'])}")
            _say_delivery(p["card"])
        for line in doorbell_prompt(cards, root):
            print(line)
        return 0
    out, new = [], []
    for p in plans:
        ts, hs = write(p, root)
        print(f"{p['card']['id']} {ts} {p['board_rel']} handoffs: {len(hs)}")
        _say_delivery(p["card"])
        out.append([p["board_rel"], hs])
        new += [p["board_rel"]] + hs
    if a.out:
        Path(a.out).write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    for line in doorbell_prompt(cards, root):
        print(line)
    print("Next: python3 AGENTS/WALTER/tools/gen_board_index.py --write BOARD/INDEX.md --cutover")
    logs = ["AGENTS/WALTER/routed/route_log.tsv"]
    if any(p["handoffs"] for p in plans):
        logs.append("AGENTS/WALTER/routed/delivery_log.tsv")
    if any("correction_delivery" in p["card"] for p in plans):
        logs.append(str(REGISTER))
    print("Commit paths (new files, git add then commit by path):")
    for rel in new:
        print("  " + rel)
    print("Commit paths (modified): " + " ".join(logs + ["BOARD/INDEX.md"]))
    print("Also commit by path any DOORBELL_LOG.tsv row, correction banner or registry/CORRECTIONS.tsv row this batch needs.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
