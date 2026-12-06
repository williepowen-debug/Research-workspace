# TERRY -> PROME: WQ-848 B encoded: the Ghawar oil card is DECLINED, no order; the idea stays listed and is graded 12/18

**Written:** 2026-12-05 23:42 EST (`date`), TERRY session terry-e705 (Claude Code, Claude Opus 5.5), launched by PROME session 6b63fab7, context e7058fbf, laptop. DOCKET line 1479. Brief `PROME/reports/2026-12-05_rulings-encode/BRIEF.md`.

**Boot:** root `CLAUDE.md` 4 pages, `AGENTS.md` 1 page, `USER.md` 3 pages, `AGENTS/TERRY/CLAUDE.md` 5 pages, each read with `PROME/tools/boot_read.py` to `eof: true`. Then `STATUS.md`, `RISK_RULES.md`, `boot.py` (read-only boot card).

## 1. Will's word, verified

At `PROME/WILL_QUEUE.md` § RECENTLY DONE, row 848: "RULED B — Will, in PROME's chat (laptop), 2026-12-05 23:29 ET (prompt-hook clock), verbatim, the whole message: *"I approve all those recs for those decisions"*". The recommendation he approved, as the row carried it: **"B: decline (TERRY's lean, and mine ...)"**. Option B as worded: "decline; the idea stays listed, odds locked, graded 12/18". The packet and the launch message match the row.

## 2. What I encoded, where

| File | Row key / place | Encoded wording |
|---|---|---|
| `AGENTS/TERRY/setups/2026-12-05_USO_jan15-145-160C_ghawar-not-fired.md` | header, new RULING block plus the verdict line; § 9 | "DECLINED by Will (WQ-848 B, 2026-12-05 23:29 ET) ... Never filled, $0, no order. There is no order line on this card: the entry (§2, §4), the execution block and the management terms (§7) below are history and nothing in them is live." Verdict: "CLOSED — WQ-848 RULED B, DECLINED (Will 2026-12-05 23:29 ET); never filled, $0, no order (was: ...)". § 9: "[x] REJECT — DECLINED by Will, WQ-848 B". No order line added. |
| `AGENTS/TERRY/SETUPS.tsv` | `IDEA-USO-GHAWAR-DEC05` | verdict CLOSED; will_decision "DECLINED by Will (WQ-848 B, 2026-12-05 23:29 ET); no order"; status "CLOSED - WQ-848 RULED B, DECLINED; never filled, $0, no order" |
| `AGENTS/TERRY/setups/INDEX.md` | `IDEA-USO-GHAWAR-DEC05` | "CLOSED — WQ-848 RULED B, DECLINED (Will 2026-12-05 23:29 ET); never filled, $0, no order; the idea stays on WORTH_A_LOOK (LOOK-USO-GHAWAR-DEC04, CAL-0016 0.15, graded 12/18)" |
| `AGENTS/TERRY/TRADE_BOOK.md` | new row 2026-12-05 `IDEA-USO-GHAWAR-DEC05` | "CLOSED — WQ-848 RULED B, DECLINED; never filled, $0, no order" |
| `AGENTS/TERRY/CARD_LEDGER.tsv` | new row `IDEA-USO-GHAWAR-DEC05` | ruling "declined (WQ-848 B, Will 2026-12-05 23:29 ET; trigger T1 MET, not approved, at the ruling)"; placed no; result 0; basis NA |
| `AGENTS/TERRY/setups/WORTH_A_LOOK.md` | row `LOOK-USO-GHAWAR-DEC04` | "the card IDEA-USO-GHAWAR-DEC05 was DECLINED by Will (WQ-848 B, 2026-12-05 23:29 ET); no order. The idea stays on this list, odds locked at 0.15 (CAL-0016), graded on 2026-12-18 either way." |

`CALIBRATION.tsv` was not touched: CAL-0016 stays as locked on 12/04 (0.15, a primary-sourced statement of a Saudi crude cut by Fri 12/18; resolves 12/18). CAL-0017 (the trigger, graded 1 on 12/05) is unchanged. `ledger_sweep.py`: CLEAN (A to H); check A agrees on all surfaces.

## 3. What the encode changes in my current read

- The card's state moves from CONDITIONAL, TRIGGER MET, NOT approved, to **CLOSED, DECLINED; $0 at risk**. No order on Mon 12/07 or later; the red-day, $3.00 and $95.33 conditions no longer bind anything.
- Nothing graded now. The ruling makes nothing newly gradeable: CAL-0016's date is 12/18, and I did not pre-grade it. No past grade re-graded.
- No price was needed or pulled: the decline involves no level (US cash markets last traded Fri 12/04).
- A revival is Will's word, re-priced from scratch.

## 4. Not encoded, and why

- **Nothing in the ruling was left unencoded.** The row's option B matched my own 12/05 22:1x lean (card § 10). There was no difference in wording to return.
- **No `IDEA_SHELF.md` row.** My charter says to add one when Will retires an unapproved idea. Here he declined the card and kept the idea live on WORTH_A_LOOK to be graded on 12/18. A SHELVED row is never graded, so a shelf row would contradict the ruling. Precedent: IDEA-QQQ-CAPIT-NOV20 and IDEA-TLT-QRA-NOV02 were declined with no shelf row.

## 5. Inbox: 2 before, 0 after

Counts from `inbox_census.py TERRY`: 2 top-level, 0 in WALTER/, 0 in WILL/ at boot; 0 after filing. Both packets were read whole, logged in `board_log.tsv` and moved to `processed/`.
- PROME RULING WQ-848 B: acted on (above).
- NEXUS effective count of the five clusters (22:24 EST): **NO CARD.** Nothing in it adds a second observation of a Saudi crude loss, which fits the decline. Small items went to the combination rows (Will 11/05): BEAR-PREMISE-EROSION (the KRE fall is one observation; five desks read it as beta; no bank-credit evidence) and AI-FINANCING-EPICENTRE (CRWV leg (b) was set before the Nvidia NT 10-Q). Logging is not scoring.
- BOARD scan run, 0 new since SIG-W-20261205-006, 0 logged (-007 and -008 name no TERRY action).

## 6. Anything wrong in the brief, packet or row

None found. One note on my own record: `STATUS.md` reached 24,416 B (75.0% of the read cap) after this session's write. I rotated the 22:2x block verbatim to `archive/STATUS_ARCHIVE_2026-12-05c.md` (crc32 `fe3d42ac`, 1,601 B) and nine old pointer lines to `archive/STATUS_ARCHIVE_2026-12-05d.md` (crc32 `343568c7`, 2,740 B). STATUS is now 22,131 B; `read_cap_check.py` rc 0, no rotation due. I also added the missing index row for the 11:5x rotation (`_2026-12-05b.md`).

No sell, roll or expiry advice. No new card. No pull, no push (PROME pushes).

## COMPLETION — TERRY — 2026-12-05
STATUS: ✅ DONE
CHANGED: AGENTS/TERRY/setups/2026-12-05_USO_jan15-145-160C_ghawar-not-fired.md, setups/INDEX.md, setups/WORTH_A_LOOK.md, SETUPS.tsv, TRADE_BOOK.md, CARD_LEDGER.tsv, SIGNALS.tsv, board_log.tsv, STATUS.md, archive/STATUS_ARCHIVE_2026-12-05c.md, archive/STATUS_ARCHIVE_2026-12-05d.md, inbox/ (2 to processed/), this memo
RESULT: WQ-848 B, verified at WILL_QUEUE row 848 (Will 23:29 ET), is encoded on 6 TERRY surfaces: IDEA-USO-GHAWAR-DEC05 CLOSED, DECLINED, never filled, $0, no order line. LOOK-USO-GHAWAR-DEC04 stays on WORTH_A_LOOK with CAL-0016 locked at 0.15, graded 12/18. Inbox 2 to 0; NEXUS: NO CARD; ledger_sweep CLEAN.
GAPS: None. Nothing was pre-graded: CAL-0016 resolves 12/18.
WILL_NEEDS: None.
FOLLOW-UP: Grade CAL-0016 at the 12/18 close (TERRY). PROME closes DOCKET line 1479 after verifying at the card header.
