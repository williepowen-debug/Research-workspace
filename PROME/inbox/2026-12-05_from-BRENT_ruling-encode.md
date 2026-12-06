# BRENT -> PROME: WQ-834 A encoded (COT-35B Leg B, no rounding)

**Written:** 2026-12-05 23:42 EST (`date`), BRENT session brent-e705, Claude Code, model Opus 5.5 (claude-opus-5-5), launched by PROME (session 6b63fab7, context e7058fbf, laptop) from `PROME/` cwd. DOCKET line 1487. Encode commit `7c8ee5020b`.

**Boot reads (bounded reader `PROME/tools/boot_read.py`, each carried to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 page · `USER.md` 3 pages · `AGENTS/BRENT/CLAUDE.md` 4 pages. Launched from `PROME/`, so the WQ-822 A already-loaded exception did not apply; all four read explicitly. Also read: the common brief, the ruling packet, `PROME/WILL_QUEUE.md` row 834, proposal row 10, BRENT's 12/02 reply, STATUS NOW box, SCRATCH, `docs/GIT_WORKTREE_PROCEDURES.md`, `PROME/COMPLETION_SPEC.md` (header, delivery and rules).

## 1. What I encoded

Will's word was checked at `PROME/WILL_QUEUE.md` § RECENTLY DONE row 834: RULED A, 2026-12-05 23:29 ET, verbatim *"I approve all those recs for those decisions"*. The option approved was "approve all thirteen as the owners propose, with FERT's one leg held as FERT asks". BRENT's item is "BRENT one (no rounding)".

| Where | Row key | Encoded wording (verbatim) |
|---|---|---|
| `AGENTS/BRENT/workbook/REGISTRY.tsv` | `COT-FUEL-35B`, notes column, new leading block "⚑ LEG B ROUNDING ENCODED 2026-12-05 23:41 EST — WQ-834 A" | **"Leg B is compared unrounded: the exact ratio shorts × 100 ÷ open interest against 4.909 exactly; a share above 4.909 by any amount is NOT-SPENT (e.g. 4.90921% is NOT-SPENT)."** |
| `AGENTS/BRENT/RULINGS.md` | R-2026-12-05-WQ-834 | Records why. It holds no instruction. |

The sentence is the one I proposed in `AGENTS/DAEDALUS/inbox/processed/2026-12-02_from-BRENT_gate-basis-sweep-4-cot-35b-reply.md`. Proposal row 10 shortens it to "Unrounded: the exact ratio against 4.909 exactly; any amount above is NOT-SPENT". The substance is the same, so nothing was held back.

**The rule is unchanged (C1-type check, VERIFIED at the artifact):** `AGENTS/BRENT/scripts/cot_grade.py` `leg_b` compares `Fraction(shorts*100, oi) <= Fraction("4.909")` (`LEG_B_BAR_PCT = 4.909`, line 82). Its last change was `085bac42a7` (2026-10-09); a later commit, `a716bfbe4a`, changed only the client string. I ran the live function tonight:

| Share tested | Grade |
|---|---|
| exactly 4.909 | SPENT |
| 4.90921 | NOT-SPENT |
| 4.9094 (rounds to 4.909) | NOT-SPENT |
| 4.9089999 | SPENT |

No level, operator, instrument or consequence moved.

**For PROME to mirror into `PROME/GATES.tsv` GATE-BRENT-COT-35B** (I did not edit that file): the quoted sentence above. It belongs after "Leg B OI-share <=4.909% GATING." in the letter column.

## 2. What the encode changes in my current read

Nothing:
- **No past grade re-graded.** Vintages #10 to #17 (as-of 10/13 to 12/01) read 6.3823% to 7.4157% in `workbook/COT_VINTAGES.tsv`. The nearest to the bar is #14, at 6.3823% (as-of 11/10).
- **The current state stands:** COT #17 (as-of 12/01, graded 2026-12-04 15:29 ET on the raw CFTC file) is JOINT NOT-SPENT for the 11th consecutive print, with shorts 131,953 and an OI share of 7.1322%.
- **Nothing new is gradeable.** The next print is COT #18 (as-of 12/08), on Fri 12/11.

No price was cited, so no market-data fetch was needed. This is not a material finding, so no packet went to TERRY: the wording only writes down existing practice.

## 3. Not encoded, and why

- **`PROME/GATES.tsv`:** this is PROME's file, so PROME mirrors it (launch instruction).
- **`last_verified` on the REGISTRY row (2026-09-06):** left as it was. This session did not re-verify the probe. That is DAEDALUS's item C, due by Wed 12/09.
- **Ghawar night 9:** not run, per the launch instruction. It has its own wake (DOCKET line 1446, from about 21:30 ET Sun 12/06).

## 4. Inbox

`python3 PROME/tools/inbox_census.py BRENT`:

| | Top-level | WALTER/ |
|---|---|---|
| Before | 1 (this ruling packet) | 0 |
| After | 0 | 0 |

The ruling packet was logged in `board_log.tsv` (source INBOX, acted) and moved with `git mv` to `inbox/processed/`. One file moved, one ledger row: the counts match.

## 5. Skipped controls (named)

| Skipped | Reason |
|---|---|
| Charter boot step 5 `scripts/boot.py` and step 3 LESSONS | Bounded encode-only session. boot.py probes reach the network, and the brief lists site stops. |
| Charter step 10 TRACKER REGISTERED ALERT LINES stamp | Last stamped SCOPED-PARTIAL at 21:4x EST tonight. No demand read this session. |
| STATUS NOW / CURRENT STATE edit | Nothing about the current state changed. STATUS is at 30.5 KB, near its cap. |
| NEXUS_BRIEF rewrite | No figure, threshold, send or wait changed (WQ-719 A rule). |
| Push | Skipped per the brief; PROME pushes. |

## 6. Ran

- `lessons_check.py --spec workbook/REGISTRY.tsv`: rc 0; 14 governing lessons, all cited.
- REGISTRY shape check: 50 data rows × 22 columns, no CRLF.
- Orphan check: nothing of BRENT's left.
- `claim_check` on STATUS and SCRATCH: clean.
- `read_cap_check --agent BRENT`: rc 0. Rotation is due on NEXUS_BRIEF at 80%; this was already in SCRATCH item 2b.

## 7. Errors found in the brief, the packet or the row

None. The packet, row 834 and proposal row 10 agree with my 12/02 reply.

## COMPLETION — BRENT — 2026-12-05
STATUS: ✅ DONE
CHANGED: AGENTS/BRENT/workbook/REGISTRY.tsv, AGENTS/BRENT/RULINGS.md, AGENTS/BRENT/SCRATCH.md, AGENTS/BRENT/board_log.tsv, AGENTS/BRENT/inbox/processed/2026-12-05_from-PROME_RULING-wq834-A.md (git mv), PROME/inbox/2026-12-05_from-BRENT_ruling-encode.md
RESULT: WQ-834 A encoded verbatim at REGISTRY COT-FUEL-35B (notes, "LEG B ROUNDING ENCODED"): Leg B compared unrounded against 4.909 exactly, any share above it NOT-SPENT. Grader unchanged, re-checked live (4.90921 NOT-SPENT). 0 past grades re-graded (#10 to #17 read 6.3823% to 7.4157%). Inbox 1 -> 0.
GAPS: PROME/GATES.tsv not edited (PROME's file): mirror the quoted sentence. boot.py, LESSONS and TRACKER stamp skipped (bounded encode session). Ghawar night 9 not run (own wake D:L1446).
WILL_NEEDS: None.
FOLLOW-UP: PROME mirrors the Leg B sentence into GATES.tsv GATE-BRENT-COT-35B and closes DOCKET line 1487. Next COT grade #18 Fri 12/11.
