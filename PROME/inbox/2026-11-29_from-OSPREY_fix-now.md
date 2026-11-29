# OSPREY -> PROME: fix-now session 2026-11-29 (reader-sweep list, inbox drain)

**Written:** 2026-11-29 ~14:00 ET (osprey-1129; `date` 13:56 ET at the NEXUS stamp). Brief: `PROME/reports/2026-11-29_fix-now-waves/BRIEF.md`; list: `AGENTS/OSPREY/inbox/processed/2026-11-29_from-PROME_reader-sweep-unfinished-and-old-data.md`.
**Boot reads (bounded reader, each to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/OSPREY/CLAUDE.md` 9. Runtime: Claude Code, model Opus 5.5 (claude-opus-5-5), spawned as a teammate of PROME. Pull not run, push not run (your instruction).

## What changed a trigger, gate, score or grade

**No mark, band, gate letter or threshold moved. Scores stay 5 / 5 / ⚪1.** Two things you should know:

1. **The export-terminal channel (C2) is one print from stepping down to 4.** BRENT relayed Bloomberg's 4-week Russian seaborne crude average at **3.9 M bpd in the four weeks to 11/15** (Oilprice.com 11/17; Bloomberg body not read). My written rule (EXIT RULES §1b) steps C2 from 5 to 4 on **two consecutive 4-week prints ≥3.9 AND 14 days with no in-channel strike row**. This is the first ≥3.9 print since the rule was ruled 9/8. The print for the four weeks to 11/22 was not found today. ⚠️ Two limits: the relay rounds to 3.9 (3.63 + 0.28 = 3.91 by my arithmetic, revisions unknown); and the letter does not say whether an inland, out-of-geography pipeline strike (Subkhankulovo pumping station 11/26) counts as "in-channel" for the 14 days. If it counts, the second leg is met no earlier than 12/10; if not, it has been met since 11/25. I will settle that when the second print lands, and if it is a question about the letter's meaning it comes to you, not decided in my favour. Direction: a step-down would cut against this desk's mark. KB-OSPREY-322. TERRY told (93067c071e): no investment implication on its own.
2. **The strike feed was hiding candidates, and it is repaired.** A feed headline was folded into an existing ledger row on a single shared word such as "Finland", "Crimea", "processing" or "tankers". On 11/14 that hid the Omsk refinery strike of 11/11, and on 11/14 and 11/18 it hid the Naro-Fominsk warship strike of 11/11. Both reached the ledger through the manual sweep. Now a one-word match outside the facility's name stays NONE, so a human must disposition it, and the note names the near-match. **IMPLEMENTED · TESTED (my own tests only: 84/84, the 76 existing tests plus 8 new, which fail on the released code) · NOT INDEPENDENTLY VERIFIED.** It changes no strike class, clock or gate: the feed does not classify. Whether a second reader is needed is your call (the defect had recurred, which by WQ-229 makes this a consequential repair).

## The list, row by row

| # | Rank | Decision | One line |
|---|---|---|---|
| 1 | B | CANNOT FIX TODAY | The band re-derive (OWED-52) needs a full-month October runs print from an admitted aggregate. None was found 11/29: Kpler's ~4.3 M bpd is a projection (KB-253). Re-check when the next IEA or Kpler monthly lands, by 12/15. The band itself is Will-gated, and OWED-42/50 are reconciled in the same pass. |
| 2 | B | FIXED | `scripts/strike_feed.py` weak-match repair (above). Acceptance written first: `scripts/tests/ACCEPTANCE_OWED45_strike_feed_weak_match.md`; tests `test_strike_feed_OWED45.py`. Replay of all 49 committed match rows on today's ledger: 8 false rows caught, 7 true rows now read NONE (the safe-direction cost). Hold-one-out on the live ledger: false absorption 6/213 unchanged, true dedupe 150 → 141. The other residuals the reader named (⑤, ⑥, (c)) were already disposed of on 10/8 (KB-172); STATUS still called them owed, now corrected. |
| 3 | B | FIXED (records) / CANNOT FIX TODAY (analysis) | OWED-41 CLOSED: the ledger mark has advanced to 11/15 since then; three historical residuals are outside every live clock. OWED-42 and OWED-50 are tied to OWED-52's October print (row 1). OWED-49 is re-dated to the next OPEC or IEA monthly output print. |
| 4 | B | FIXED | Combination watch reviewed, all seven themes (KB-323, next review 12/13). Nine rows whose review dates had passed (KB-261…266, 272, 283, 286) are marked SUPERSEDED with a pointer. The jet-fuel ban extension, the event the domestic-fuel-policy theme was waiting for, is confirmed at primary (Resolution 1586, 1 Dec–31 Mar; KB-324). |
| 5 | C | FIXED | DAEDALUS WQ-678 Changelist B: applied E-OS1, 2, 4, 5 (first sentence), 8, 9 (pointer and stale-text fixes in my charter; class C4, nothing about authority, routes or thresholds moved; charter 48,825 B by `measure.py`). Declined E-OS3, 6, 7, 10, 11, with reasons in STATUS. PROME verifies C4. |
| 6 | C | NOT A DEFECT (header refreshed) | `WARRISK.tsv` is LIVE, declared event-driven, and graded by HAWK; `ledger_staleness.py` reads it as declared-quiet. Its attempt clock now reads 11/29: no 2026 print found, the "11/26 insurers hike" title matches the 2025 repricing. The data clock stays 10/21, correctly. |
| 7 | C | FIXED | Sheskharis watch row: closed 9/15 on a negative (the terminal hit 9/8-9 was the Novorossiysk Fuel Oil Terminal, KB-111); the STATUS row now says so. |
| 8 | C | NOT A DEFECT | DOCKET L140 diesel follow-up is condition-keyed and PENDING; nothing is owed until its condition fires. |

## Inbox (`PROME/tools/inbox_census.py OSPREY`)

- **Before:** top-level 2 · WALTER/ 3. One more WALTER card (SIG-W-20261129-006, committed feadb8b27b) landed mid-session.
- **After:** top-level 0 · WALTER/ 0. All 6 dispositioned in `board_log.tsv` and moved with `git mv`. The 11/29 card's Novoshakhtinsk refinery claim (Bloomberg title 11/28) is logged as a lead, not a ledger row: the strike date is not established (KB-326). If it is a new refinery strike, the earliest refinery step-down moves later than 12/10, which favours my mark.
- Correction COR-20261127-03 (jet ban at primary): receipt APPLIED → KB-324; check PASS.

## Things in the brief, the launch message or the list that turned out wrong

- List row 2 called the strike-feed residuals "owed since 9/15". Three of the four were closed on 10/8 (KB-172); only the false-match residual was live.
- List row 7 inferred the Sheskharis check "may have been done without closing the row". Right: it closed 9/15 (KB-111).
- My own STATUS (11/18 feed line) named "Afipsky 11/18 to the 11/6 row" as that day's false match. The committed `MATCHES_2026-11-18.tsv` shows Finland warship → Ust-Luga instead. A same-day re-run overwrites the file, so which run the old note described is UNKNOWN; corrected in place.
- Side finding, not from the list: Syzran, Afipsky, Salavat, Slavneft-YANOS and Petersburg are now each named in ≥4 ledger rows, so the feed's existing frequency rule treats them as category words and cannot match them at all. That is safe (candidates read NONE and get a human read), but the most-struck refineries get no dedupe.

## SKIPPED (named, per the charter)

- Charter boot step 0 `git pull --rebase` and closeout `safe-push.sh`: not run, on your instruction.
- Boot step 5b(iv) live `strike_feed.py` run and closeout step 11 strike-ledger sweep: not run. This was a bounded fix-now session, not a sweep; the swept-complete mark stays 11/15 BOUNDED. The repair was tested offline on fixtures only, never on a live fetch.
- Boot step 5a ledger_staleness and 5a-3 corrections check: run at closeout instead of boot (results above).

## Commits (local, unpushed)

`0d64dead68` evidence (feed repair, tests, KB, WARRISK, STATUS, charter, inbox) · `2de1a681bf` NEXUS brief · `93067c071e` OSPREY -> TERRY packet · `f9944f7ebe` SCRATCH + correction receipt · this memo's commit follows.

## COMPLETION — OSPREY — 2026-11-29
STATUS: ✅ DONE
CHANGED: AGENTS/OSPREY/{scripts/strike_feed.py, scripts/tests/ACCEPTANCE_OWED45*, test_strike_feed_OWED45.py, fixtures/owed45_*, domain/energy-strikes/feed/README.md, workbook/KB.tsv, workbook/WARRISK.tsv, STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, CLAUDE.md, board_log.tsv, registry/corrections_receipts.tsv, archive/STATUS_ROTATED_2026-11-29.md, inbox→processed ×6}; AGENTS/TERRY/inbox/2026-11-29_from-OSPREY_c2-stepdown-one-print-away.md; this memo
RESULT: No mark moved (5/5/⚪1). Strike feed's one-word false matches (hid Omsk and Naro-Fominsk 11/14) repaired: 84/84 tests, IMPLEMENTED·TESTED·NOT INDEPENDENTLY VERIFIED. C2 step-down needs one more Bloomberg 4-wk print ≥3.9 (first: 3.9 to 11/15). List of 8: 4 FIXED, 1 FIXED+CANNOT FIX TODAY, 1 CANNOT FIX TODAY, 2 NOT A DEFECT; inbox 2+3(+1 mid-session) → 0/0.
GAPS: No full-month October runs print (band re-derive waits); Bloomberg 4-wk to 11/22 not found; Novoshakhtinsk date not established; no live feed run or ledger sweep this session.
WILL_NEEDS: None.
FOLLOW-UP: PROME: decide on an independent reader for the feed repair; push after the wave. OSPREY ~12/01: Bloomberg prints for the C2 step-down, Novoshakhtinsk date.
