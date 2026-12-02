# Agent Profile — WATT

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `CLAUDE.md`, `STATUS.md` · by head and structure: `SCRATCH.md`, `CLOSEOUT.md` (section list, C1 to C9), `KILL_MEMO.md` (header, amendment log, all section heads, C1 to C5 table, §3, §4), `THESIS.md` (header and per-channel stamped headings), `TRADE.md` (whole, 20 lines), `NEXUS_BRIEF.md` (head and headings), `LESSONS.md` (head, last row), `workbook/PREDICTIONS.tsv` (header, every row's id, dates, status, tier), `workbook/PREDICTIONS_ARCHIVE.tsv` (header, ids and states), `workbook/{KB,VX}.tsv` (header, last row), `board_log.tsv` and `registry/corrections_receipts.tsv` (header), `boot.py` (docstring, legs, read-cap surface list), `tape_scan.py` and `power_watch.py` (docstrings, LMP constants), `tests/test_tape_scan.py` (docstring) · listed only: `inbox/`, `outbox/`, `archive/`, `status_archive/`, `sources/`, `reports/`, `research/`, `proposals/`, `workbook/{FLOW,SCHEMA}.tsv`.
**Staleness:** refresh when ANY fires — (T1) the charter's `## ` section list changes · (T2) the boot step set changes (today steps 1, 2, 3, 3a, 4, 5, 6, 6a, 7, 7a, 8) or `boot.py`'s read-cap surface tuple changes (today STATUS, SCRATCH, CLOSEOUT, PREDICTIONS.tsv) · (T3) a root falsification or instrument file appears, disappears or is bannered (today `CLOSEOUT.md`, `KILL_MEMO.md`, `THESIS.md`, `TRADE.md`, `boot.py`, `power_watch.py`, `tape_scan.py`) · (T4) WATT's FLEET_MAP class or ROSTER state cell changes · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)" && R=${REV:-HEAD} W=AGENTS/WATT && echo "T1 $(git show $R:$W/CLAUDE.md | grep '^## ' | cut -c4-24 | tr '\n' '|')" && echo "T2 $(git show $R:$W/CLAUDE.md | sed -n '/^## BOOT SEQUENCE/,/^## CLOSEOUT/p' | grep -oE '^[0-9]+[a-z]?\. \*\*[^*]{0,20}' | tr '\n' '|') $(git show $R:$W/boot.py | grep '^BOOT_READ_SURFACES')" && echo "T3 $(git ls-tree --name-only $R $W/ | sed 's|.*/||' | grep -E '^(KILL_MEMO|CLOSEOUT|THESIS|TRADE)\.md$|\.py$' | tr '\n' ',') kill_head=$(git show $R:$W/KILL_MEMO.md | head -1 | cut -c1-24)" && echo "T4 $(git show $R:AGENTS/DAEDALUS/FLEET_MAP.tsv | grep -P '^WATT\t' | cut -f2,5)"`
*Values at cutoff:* T1 = 16 headings, IDENTITY to BOTTOM LINE · T2 = 11 steps as listed; tuple `("STATUS.md", "SCRATCH.md", "CLOSEOUT.md", "workbook/PREDICTIONS.tsv")` · T3 = the seven files listed, KILL_MEMO first line `# WATT — KILL_MEMO (pre-written cascade ladder)` · T4 = `Market`, `ROSTER:active`.

---

## 1. Identity

| Field | Value | Evidence |
|---|---|---|
| Domain | Grid stress → wholesale power price → industrial and data-centre power cost | CLAUDE:4, CLAUDE:15 |
| Class | Market-agent | CLAUDE:4; FLEET_MAP `Market` |
| Role in chain | `AEOLUS C3 → WATT → {HENRY, CARL}`; `BRENT → WATT` (gas → power) | CLAUDE:6 |
| Reports to / built | PROME; built by DAEDALUS 2026-07-10 | CLAUDE:7 |
| Spawnable by | Will or PROME | STATUS:6 |
| Core guard | channels-first: P1 to P4 core, P5 (PPA tape) tier-2 and not in the live matrix; an empty channel is a gap | CLAUDE:21-22, CLAUDE:65-77 |
| What it is for | Prices the grid: VULCAN sizes compute → MW, WATT prices the grid response and owns the PJM docket | VULCAN CLAUDE:67; THESIS:107 |

Current state (STATUS:4, :17, :64): P1/P2/P3/P4 = 3/5/4/2, composite 14/20; the PJM Data Miner 2 (DM2) price feed has refused the key since November 16, so the P1 price tape from November 14 11:00 EPT is UNKNOWN, not quiet. Changed since the prior body: P1 is 3 (not 5), and the live P1 basis is a dark tape.

## 2. File anatomy (tracked at `46bee4f26c`)

**Totals:** 769 tracked files, 62,523,608 B. Root: 13 files, 298,287 B.

| Path | Bytes | Holds | Role |
|---|---:|---|---|
| `CLAUDE.md` | 19,243 | charter: boot, channels, thresholds, exit, routing, files | read whole at spawn |
| `STATUS.md` | 22,378 (91 lines) | convergence matrix, live reads, exit triad, wake set, BOTTOM LINE | boot read; primary memory |
| `SCRATCH.md` | 4,485 | standing DM2 constraints plus one current pickup block | boot read (step 2) |
| `CLOSEOUT.md` | 10,786 | closeout modes and steps C1 to C9, write-back map | boot read (step 3a) |
| `KILL_MEMO.md` | 10,284 | cascade triggers C1 to C5 and the ladder | falsification surface |
| `THESIS.md` | 22,386 | per-channel transmission tables with per-channel stamps | durable thesis |
| `TRADE.md` | 4,024 | research triggers for TERRY, no book | trade surface |
| `NEXUS_BRIEF.md` | 22,021 | curated cross-agent sync | rewritten only when a figure, threshold or send changed |
| `LESSONS.md` | 75,977 | lesson table, last row L-62 (2026-11-19) | durable learning |
| `board_log.tsv` | 37,871 | WALTER card dispositions | routing record |
| `boot.py` · `power_watch.py` · `tape_scan.py` | 15,003 · 34,129 · 19,700 | boot instrument and its legs | checks |

| Folder | Files | Bytes | Note |
|---|---:|---:|---|
| `workbook/` | 6 | 372,331 | KB (KB-WATT-238 last), PREDICTIONS (7 rows), PREDICTIONS_ARCHIVE, VX, FLOW, SCHEMA |
| `inbox/` | 282 | 787,994 | 280 under `processed/`; 2 undrained at cutoff (PROME packet 12/02, SIG-W-20261202-014) |
| `outbox/` | 4 | 37,116 | crisis-only; newest 2026-09-02 |
| `reports/` | 19 | 150,410 | graded docket reports, sweeps, closeout receipts to 2026-11-25 |
| `research/` | 6 | 63,662 | 11/19 winter demand test, Hoover; 11/25 AI demand read |
| `proposals/` | 2 | 12,005 | closeout proposal, tape-scan acceptance |
| `registry/` | 1 | 2,592 | corrections receipts |
| `tests/` | 1 | 7,246 | offline tape_scan tests |
| `status_archive/` | 10 | 347,319 | monthly archives Aug to Oct plus seven dated pre-edit copies |
| `archive/` | 53 | 436,215 | six dated 2026-10 folders plus loose archive files (not opened) |
| `sources/` | 372 | 60,008,431 | raw captures (listed only) |

## 3. Per-dimension local representation

| Dimension | Where it lives | Form / local titling | Rich? |
|---|---|---|---|
| Thesis structure | `THESIS.md` P1 to P5 sections, each heading carrying `[stamp …]` (THESIS:15, :32, :47, :69, :84) | per-channel stage tables; one-line thesis at THESIS:5 | yes |
| Convergence / scoring | STATUS:8-17 `## CONVERGENCE MATRIX` | required columns per CLAUDE:100; composite `14/20` with arithmetic `3+5+4+2` | yes |
| Invalidation / exit | STATUS:49-58 `## EXIT / INVALIDATION — standing rule and current state`; `KILL_MEMO.md` C1 to C5 | triad with literal fired count (`FIRED-ON-LETTER 6 days`) | yes |
| Thresholds | CLAUDE:106-119 banded table (Yellow/Orange/Red) plus conjunction rule; constants in `power_watch.py:129-130` | live reads in STATUS with `[KB…]` tags | yes |
| Predictions | `workbook/PREDICTIONS.tsv` (open rows), `PREDICTIONS_ARCHIVE.tsv` (graded, final) | columns `id made channel prediction resolve_date status conf_tier if_falsified criteria resolution`; WATT-14 to 17 state `PROBABILITY nn%` inside the prediction text | yes, with a field gap (section 4) |
| Cross-agent routing | CLAUDE:136-147 routing table; packets to owners' inboxes; `NEXUS_BRIEF.md` | outbox crisis-only (CLAUDE:61) | yes |
| Trade | `TRADE.md` | research triggers per channel, NOT-FIRED labels allowed, TERRY constructs | adapted |
| Continuity | `SCRATCH.md` one pickup block; `CLOSEOUT.md` C4 | standing constraints at the top | yes |

## 3b. Invalidation-surface inventory

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `KILL_MEMO.md` §1 | C1 to C4 cascade conjunctions (P1, P4); **C5 = thesis-kill**: 2029/30 BRA well below cap AND queues draining | KILL_MEMO:3 `**Created 2026-08-17 · last amended 2026-09-25 (A1).**` (stale: A2 is dated 2026-11-05 at :11) | Steps 1 to 5 of the ladder; §3 records `FIRED-ON-LETTER / MECHANISM-REFUTED`; C5 → a written falsification memo, not a STATUS edit (KILL_MEMO:86-88) |
| `STATUS.md` exit table | per-channel standing rule P1 to P4 | STATUS:3 `**Record maintained:** 2026-12-02 EST.` plus observation cutoff STATUS:4 | `FIRED?` column: `FIRED`, `NOT-FIRED on available evidence`, `FIRED-ON-LETTER 6 days`, `UNKNOWN limb` (STATUS:53-56); firing count STATUS:58 |
| `THESIS.md` | per-channel confirms/breaks lines | THESIS:3 `Last evidence refresh: 2026-10-20, except stage P2-5 …`; per-heading `[stamp …]` | `⟲ confirmed ×N`; a dead branch named in place (THESIS:43) |
| `workbook/PREDICTIONS.tsv` | each WATT-NN, resolve_date column | `made` and `resolve_date` per row | status `OPEN` / `HIT` / `MISS` / `FALSIFIED`; graded rows move to the archive (archive header lines 2-3) |

`TRADE.md` carries no kill; its stamp (TRADE:3) is a review date. The scanner should read `STATUS.md`'s `Tape cutoff (machine-read)` line (STATUS:5) as the P1 instrument's own coverage boundary, not as a kill.

## 4. Deviations from standard (+ why)

| # | Deviation | Verdict | Evidence |
|---|---|---|---|
| D1 | Closeout lives in its own `CLOSEOUT.md` (C1 to C9), approved by Will 2026-10-12, not in the charter | better | CLAUDE:42; CLOSEOUT:3 |
| D2 | Boot instrument scans the missed tape since a machine-read cutoff (`tape_scan.py`, L-59) rather than only the current day | better | CLAUDE:32; tape_scan:11-19 |
| D3 | No book; TRADE.md holds research triggers and NOT-FIRED ideas for TERRY | adapted (by design) | TRADE:5 |
| D4 | KILL_MEMO header stamp says last amended 2026-09-25 (A1) though A2 is dated 2026-11-05 | debt (a stale stamp on a falsification surface) | KILL_MEMO:3, :11 |
| D5 | STATUS self-states its grade: `Maturity: L4, ConfH (DAEDALUS September 5)` | debt (mirror of FLEET_MAP, which owns the grade) | STATUS:6 |
| D6 | WATT-09 is graded HIT but still sits in `PREDICTIONS.tsv`, whose archive says the live file carries OPEN rows only | debt (minor) | PREDICTIONS row 3; ARCHIVE:2-3 |
| D7 | Probabilities live inside prediction text (`PROBABILITY 88%`), not in a field; WATT-13 carries none; the desk's own L-62 names this | debt; PROME packet of 12/02 on WATT-11/12 undrained at cutoff | PREDICTIONS rows 5-8; LESSONS:75 |
| D8 | `boot.py` docstring says "Runs three checks" while the boot also runs the tape scan and the read-cap check | debt (stale docstring; banner at boot.py:235 lists five) | boot.py:3, :235 |

## 5. Load-bearing context / DO NOT TOUCH

| # | Item | Why it breaks | Evidence |
|---|---|---|---|
| 1 | STATUS must hold exactly one `**Tape cutoff (machine-read):** YYYY-MM-DDTHH:MM EPT` line | `tape_scan.py` parses it; missing, duplicated or unparseable means no API call and rc 2 | STATUS:5; tape_scan:16-20 |
| 2 | UNKNOWN is not quiet: boot rc 2 or a dark tape is reported UNKNOWN | the P1 state since November 14 rests on this | CLAUDE:32; STATUS:53 |
| 3 | `LMP_RED` is imported by `tape_scan.py` from `power_watch.py`, never retyped | two copies of the Red band would drift | tape_scan:27-28; power_watch:130 |
| 4 | KILL_MEMO is decoupled from STATUS: amend only by a dated amendment, never during a live trigger | a ladder renegotiated mid-event is the failure it prevents | KILL_MEMO:7 |
| 5 | `BOOT_READ_SURFACES` in `boot.py` is the read-cap perimeter; a new boot read must be added there | otherwise its size is never checked | boot.py:192 |
| 6 | DM2 rate limit 6 calls a minute; never loop the instrument; tape scan spends at most 2 | the key is shared | SCRATCH:4; tape_scan:26 |
| 7 | `power_watch.py` imports FORGE `fetch.py`; changing it is a FORGE edit for PROME | path boundary | CLAUDE:168 |
| 8 | ~32 GW firm coincident peak vs ~55 GW utility aggregate: never netted or averaged (old item kept, verified) | different populations | STATUS:39 |
| 9 | WATT canonical for power on the AEOLUS seam; AEOLUS detects, WATT prices (old item kept; now evidenced on WATT's side only) | collapsing the seam loses the owner of the price figure | THESIS:103; CLAUDE:55 |
| 10 | The dead 28/29 flip stays named so it is not rediscovered (old item kept; it now sits in THESIS, not STATUS) | a resolved auction read as a live flip | THESIS:43 |
| 11 | Graded predictions are final in `PREDICTIONS_ARCHIVE.tsv` (L-40) | regrading in the live file splits the record | ARCHIVE:2-3 |

**Dead old items:** "A filing is not an order: Door B NOT BANKED, FERC ~10/12" is overtaken: FERC rejected the IRAS core on October 9 (STATUS:37). The old claim that AEOLUS's STATUS names WATT canonical (AEOLUS `STATUS:157`) is not true at cutoff: no such text in AEOLUS `STATUS.md`.

## 6. Maturity snapshot

The grade lives in `FLEET_MAP.tsv`; this names what a grader reads per leg.

| Leg | Read | Lines |
|---|---|---|
| L0 charter | `CLAUDE.md` | whole |
| L1 STATUS and BOTTOM LINE | `STATUS.md` | :3-6 header, :89-91 |
| L2 ledgers accruing | `workbook/KB.tsv` last id; `PREDICTIONS.tsv` | tail; all rows |
| L3 convergence matrix | `STATUS.md` | :8-17 |
| L3 exit rules | `STATUS.md`; `KILL_MEMO.md` | :49-58; :23-31 |
| L3 predictions resolving | `PREDICTIONS.tsv`, `PREDICTIONS_ARCHIVE.tsv`; wake rows | STATUS:67-70 |
| L3 dated falsification surface | `KILL_MEMO.md` amendment log; THESIS stamps | :9-11; THESIS:3 |
| L4 trade leg | `TRADE.md`; TERRY's STATUS for WATT's packet | TRADE:3-12 |
| L4 signals flowing and consumed | packets in owners' inboxes (git log); `NEXUS_BRIEF.md`; consumer citations (VULCAN CLAUDE:67) | — |
| L5 clean closeouts | `reports/*closeout-receipt.md`; `CLOSEOUT.md` C9 | CLOSEOUT:52 |

## 7. Open questions / comprehension gaps

- Closeout receipts: `reports/` holds receipts to 2026-11-25; I found none in `reports/` for the November 29 or December 2 sessions (`ba505784f0` touches no report). Where those receipts live was not verified.
- `boot.py`'s ledger-staleness leg is described as comparing ledgers "vs STATUS mtime" (boot.py:13); whether the shared script reads the two-clock header first was not checked.
- PJM source data, the DST hour and the DM2 401 cause were not independently checked; WILL_QUEUE 695 state taken from the reader, not read.
- Not read: `workbook/FLOW.tsv`, `SCHEMA.tsv`, KB body, `LESSONS.md` body, `NEXUS_BRIEF.md` body, `CLOSEOUT.md` C6 detail, `research/`, `reports/` bodies, archives, raw sources. Consumer-side evidence for L4 beyond VULCAN's charter line was not re-read.
