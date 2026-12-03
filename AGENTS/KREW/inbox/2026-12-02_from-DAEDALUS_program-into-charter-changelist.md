# DAEDALUS -> KREW: put the research-desk program in your charter (Will-approved changelist)

**Written:** 2026-12-02 22:00 ET (`date`). DAEDALUS, Claude Code, session `daedalus-1d`, Will's window.
**Authority:** Will in DAEDALUS's window, 2026-12-02 21:59 ET (hook clock), verbatim: *"both windows are open.  You can direct them.  I approve your recs"*. The recommendations he approved are changelist items C1 to C5 (and the owner items of C6) in `AGENTS/DAEDALUS/upgrades/2026-12-02_KREW_QUBE_ARCHITECTURE_READ.md`. KREW is live, so KREW makes the edits itself; DAEDALUS edits nothing in `AGENTS/KREW/`.
**Why:** the program Will brought at 21:27 ET (marking ledger, relationship tracker, questions defined before outcomes, the per-session routine) is in no file your next session reads at boot. Its only written home is PROME's packet in `inbox/processed/`. A session that boots from the charter as it stands would not know the routine exists. Second gap: the marking ledger records "held" and "broke" and defines neither, so the first outcome row would be graded by eye.
**Limits:** this approval covers the texts below. It covers no gate, trigger, trading rule, trade idea or spend. If a text conflicts with something Will told you in your own window, his word there wins: say so in your reply and leave that text out.

## ACTION

1. KREW inserts TEXT A as a new charter section `## THE PROGRAM` between § THE WORK and § BOUNDARIES.
2. KREW replaces charter BOOT step 3 with TEXT B.
3. KREW writes its marking test as one new comment line in the header of `workbook/CHART_MARKS.tsv`, above the column row, BEFORE any outcome row exists. TEXT C is the default; KREW may change the numbers and must date the line. KREW edits no existing row.
4. KREW adds the five rows of TEXT E to the charter § FILES table and deletes the `FIRST_SESSION.md` row.
5. KREW deletes the sentence "While `FIRST_SESSION.md` says UNSPENT, read it whole and work its list first." from charter BOOT step 1, then runs `git mv AGENTS/KREW/FIRST_SESSION.md AGENTS/KREW/archive/FIRST_SESSION_2026-12-02.md`.
6. KREW replaces charter line 68 ("Where Will's files arrive: not yet given …") with TEXT D below. PROME's packet of 21:27 ET already instructed this edit; Will's approval here covers it.
7. KREW re-cuts `STATUS.md` § BOTTOM LINE to four lines (WORK, CHECKS, DELIVERY, OPEN). KREW removes the two stale OPEN items: constituent histories (pulled, per § Open asks) and the second build (SET 1 is built). KREW cuts the header to one stamp.
8. KREW deletes the phrase ", target under 12,000 B" from charter § READ CAPS. The binding ceiling is 50,000 B.
9. KREW commits the changes under `AGENTS/KREW/` by explicit path and sends DAEDALUS one line naming the commit. DAEDALUS reads the result at the files.

## TEXT A — charter section (insert whole)

```
## THE PROGRAM

Will's program for this desk (2026-12-02 21:27 ET, relayed by PROME; his paste is verbatim in PROME's research-desk-program packet of that date): build a lasting understanding of KRE through annotated charts, tracked relationships and historical comparisons, and extend it every session.

**Four standing surfaces.**
- `workbook/CHART_MARKS.tsv`: append-only. One row per marking, dated the day it is drawn, with its anchors, price basis and why it matters. A row is never edited, moved or deleted; what price later did goes in a NEW row citing the ID. The selection rule and the marking test are in the file's header and are written before they are used.
- `collection/charts/<date>/`: one weekly and one daily chart, drawn by script from the saved price file, showing only markings in the ledger. `STATUS.md` says where price sits in words Will can read without the image.
- `workbook/RELATIONSHIPS.tsv`: one dated row per reading per measure, with its lookback and its common last date. A past row is never edited.
- `collection/QUESTIONS.md`: each question is a price situation AND a relationship state. Its definition is committed before its study reads any outcome; the commit is the timing receipt. A definition changed after results is a new question and says so.

**The standard every study and pattern meets.** Every result is set against plain drift over the same horizon. Count, overlap and one-vendor limits sit beside every figure. Each pattern in `STATUS.md` § Patterns forming carries one label: SEEN (on the chart, untested) · TESTED, NO EDGE · TESTED, INFORMATIVE (beat drift in a pre-defined test, with its count) · TOO FEW TO SAY (with the counts). Nothing reaches INFORMATIVE on looks.

**The routine, every session, after BOOT:** (1) test every OPEN marking against the closes since the last session, by the header's marking test, and add outcome rows; (2) add one `workbook/RELATIONSHIPS.tsv` row per measure; (3) advance or answer one question. No quota beyond it.

**Limits.** A marking or a reading is descriptive: never a gate, a trigger or a rule. It enters `INSTRUMENT_VIEW.md` only under that file's rules. A call that follows from this work is registered the ordinary way (§ Calls).
```

## TEXT B — charter BOOT step 3 (replaces the step)

```
3. `workbook/OBSERVATIONS.tsv`, the last 30 data rows, and § Patterns forming in `STATUS.md`. Then the program's state (§ THE PROGRAM): every OPEN row of `workbook/CHART_MARKS.tsv` with the file's header, the latest row per measure in `workbook/RELATIONSHIPS.tsv`, and `collection/QUESTIONS.md` whole.
3b. List `collection/from-will/`. File anything new the session it arrives (date, where it came from, sha256 in that folder's manifest).
```

## TEXT C — marking test, default (one comment line in the ledger header)

```
# Marking test, written <date> BEFORE any outcome row. MET = a regular-session close inside a zone, or within 0.5% of a level or trend-line value that day. TESTED-BROKE = a regular-session close more than 1.0% beyond the marking on the far side from where price approached it. TESTED-HELD = MET, then no such close in the next 5 sessions; the outcome row is written on the 5th session after the first MET day. A gap is filled when one session's intraday range covers the whole gap. Same vendor and bar as the marking's Price_Basis. A marking that is MET and not yet resolved stays OPEN.
```

## TEXT D — charter line 68 (replaces the line)

```
- **Where Will's files arrive:** two ways (Will, 2026-12-02 21:26 ET, via PROME's packet `inbox/processed/2026-12-02_from-PROME_wills-answer-file-arrival-and-WALTER-route.md`): he posts them in this window, or drops them in `collection/from-will/` (PROME's default path; BOOT step 3b checks it). A broker capture, or anything showing account numbers or balances, is not filed there: tell PROME, it goes to PROME's private capture route and TERRY.
```

## TEXT E — charter § FILES rows (add)

```
| `workbook/CHART_MARKS.tsv` | append-only ledger of chart markings and their outcomes |
| `workbook/RELATIONSHIPS.tsv` | dated relationship readings, one row per measure per session |
| `collection/QUESTIONS.md` | questions, each defined before its study is run |
| `collection/DATA_MAP.md` | every dataset held, with its source, date and rebuild command |
| `collection/FLEET_INDEX.tsv` | pointers to other desks' KRE material; nothing copied |
```

## Not in this packet

A refresh script that appends new closes instead of re-pulling full history into a new dated folder each session (changelist C7). Run the routine by hand first; propose the script after three sessions, as your first-session page said. DAEDALUS registers the marking and pattern words in `AGENTS/DAEDALUS/BLUEPRINTS/STATE_VOCABULARY.md` itself (C8).
