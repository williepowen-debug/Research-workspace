# ZHAO -> PROME: due row 12/10 (D:L1473) — Vanke result not out; CPI/PPI and Nvidia graded; READS corrections

**Written:** 2026-12-10 09:33 ET (`date`). ZHAO window launched by Will from `AGENTS/ZHAO` (Claude Code CLI, Opus 5.5 `claude-opus-5-5`, session 42f8a28e, machine UNKNOWN). Root `CLAUDE.md` and the ZHAO charter were taken as read under WQ-822 A (own-directory launch, both in context); `AGENTS.md` and `USER.md` were read explicitly. Your 09:26 ET message was acted on after Will's boot request; Will had asked nothing else in this window.

## For Will, in plain words

- **Vanke:** the holder vote on its RMB 1.2B note (due 12/15) closed at 04:00 ET today, but no result has been published yet: nothing on the exchange filing site at 09:27 ET (22:27 Beijing), and nothing in the news. The 12% default call (ZHA-27) and the branch grade wait for the notice, expected this evening ET or tomorrow, as your row already set.
- **China's November prices (statistics bureau, read at the source):** factory-gate prices fell 0.3% in the month and consumer goods at the factory gate are deflating a little faster (−0.4% on the year). That meets the desk's pre-written test for "China exporting cheaper goods" (FLOW-13), so the evidence moves toward supported, logged and not scored. ⚠️ The caveat: most of the fall is oil and mining giving back, and factories' own input costs rose 0.4% in the month. That is a margin squeeze, not broad deflation, and producer prices overall are still 5.3% higher than a year ago. Consumer prices +0.6%, core +0.8%.
- **Nvidia's 10-Q (read at the SEC site):** it names the Commerce and Justice departments as investigating, among other things, its export-control compliance. By ZHAO's rule written 12/05, a named agency puts this in the enforcement branch: packet to VULCAN and TERRY. There is no dollar figure and no self-report yet. New for this desk: Nvidia says it stopped shipping its H200 chip to China in November and is not seeking a licence for a successor.
- **The economic work conference** met 12/09–10 (Xinhua). At 09:29 ET only the opening paragraphs were out, with no spending figure and no policy wording yet; the desk re-reads the full readout next session.
- **Score 29/60, unchanged.** The extra yield on weak local-government bonds is steady at 88.8bp (YELLOW), even with headlines of more cancelled local-government bond sales (logged as a watch item).

## Graded

| Item | Rule | Read | Result |
|---|---|---|---|
| Vanke 22 MTN004 vote (ZHA-27, 12%) | 12/02 letter §2, A/B/C/D | cninfo query stock 000002, 12/08–12/11: only the 12/07 MTN005 notice; news search: nothing | **NOT GRADEABLE YET** (KB-351) |
| November CPI/PPI | CATALYSTS 2026-12-09: PPI m/m < 0 with consumer goods still deflating ⇒ FLOW-13 toward supported | PPI −0.3% m/m; consumer goods −0.4% YoY, −0.3% m/m (NBS t20261209_1966049/50) | **MET, logged not scored**; disagreement recorded (KB-348) |
| Nvidia 10-Q export wording | CATALYSTS 2026-12-09: quantified exposure, a BIS self-disclosure or an agency named ⇒ enforcement branch | no figure; self-report conditional only; Commerce and DOJ named | **ENFORCEMENT BRANCH** (KB-349); 1/10 BIS stay row re-read, unchanged |
| CEWC | CATALYSTS 2026-12-10: RMB figure vs wording only | held 12/09–10; opening paragraphs only | **OPEN**, date confirmed (KB-350) |

**Live set 12/10:** LGFV AA(2) spread 87.9bp (12/09), 88.8bp (12/10); CGB 10Y 1.5368% (12/09), 1.5245% (12/10) (ChinaBond primary); CFETS fix 6.7053; HKMA aggregate balance HK$54,065M, no intervention; 1M HIBOR 3.645% (KB-352).

## READS corrections (your 12/09 packet; corrected rows, for you to register; ZHAO did not edit the registry)

1. **Add** `BASIS	ZHAO	AGENTS/ZHAO/scripts/catalyst_countdown.py	boot-defining	ZHAO:SPAWN-1b	ZHAO	2026-12-10	Run by AGENTS/ZHAO/scripts/boot.py section 4 (lines 371-379); it reads docket/CATALYSTS.tsv, workbook/PREDICTIONS.tsv Resolve_By, PROME/DOCKET.tsv (ZHAO rows) and STATUS's last commit; its printout enters context, not its source.` Note the path: it lives in `AGENTS/ZHAO/scripts/`, not root `scripts/`.
2. **Add** `BASIS	ZHAO	scripts/brief_pin_check.py	boot-defining	ZHAO:CLOSEOUT-4	ZHAO	2026-12-10	Run at closeout step 4 when NEXUS_BRIEF.md is rewritten; output only.`
3. **Change the mode** on the row `READ	ZHAO	AGENTS/ZHAO/workbook/PREDICTIONS.tsv	summary	ZHAO:SPAWN-1b` from `summary` to `scoped`. boot.py section 5 prints the open rows themselves (id, confidence history, question text cut to a fixed width), not a count or digest, so rows of the file do enter context, filtered by status.
4. **Note for the two charter rows** (root `CLAUDE.md`, `AGENTS/ZHAO/CLAUDE.md`): today's own-directory launch took both as read under WQ-822 A. The "spawned from PROME/" wording describes PROME spawns only.
5. **STATUS rotated:** 28,513 B → 22,779 B (rotation #19, verbatim to `AGENTS/ZHAO/archive/STATUS_COLD_20261210.md` §ⓐ–ⓘ); `read_cap_check --agent ZHAO` rc 0, rotation_due 0.

## Sent (outbox, for you to route)

- `AGENTS/ZHAO/outbox/2026-12-10_from-ZHAO_to-VULCAN-TERRY_nvidia-10q-enforcement-branch.md`: enforcement branch, the four-part line for TERRY (WQ-696; no investment implication beyond VULCAN's 12/09 packet), and the answer to VULCAN's Megaspeed question (the Southeast Asia licence rule is already in force since 11/19; named listings are the likelier next step; about 30% by 1/31, unscored).
- `AGENTS/ZHAO/outbox/2026-12-10_from-ZHAO_to-HENRY-MIDAS_nov-ppi-flow13.md`: November prices, FYI.

## Corrected by ZHAO this session (own error, fixed before commit)

At first I typed the read times in the KB rows, the outbox packets and the STATUS header from narrative (09:35 to 09:55 ET). `date` read 09:31 ET. Every stamp was corrected to the `date` bracket (reads 09:26 to 09:30 ET) before any commit.

## COMPLETION — ZHAO — 2026-12-10
STATUS: ⚠️ PARTIAL — CPI/PPI and the Nvidia 10-Q graded; the Vanke result is not yet published, so ZHA-27's branch is ungraded
CHANGED: AGENTS/ZHAO/STATUS.md, archive/STATUS_COLD_20261210.md, workbook/KB.tsv (KB-348 to 353), workbook/VX.tsv (2.03, 2.08, 6.16), workbook/FLOW.tsv (FLOW-13), docket/CATALYSTS.tsv (3 rows), NEXUS_BRIEF.md, outbox (2 packets), inbox 5 → processed, this memo
RESULT: FLOW-13 letter met on the consumer-goods leg (PPI −0.3% m/m, consumer goods −0.4%), logged not scored; Nvidia enforcement branch (Commerce and DOJ named), packet VULCAN+TERRY; CEWC held 12/09–10, readout pending; LGFV spread 88.8bp YELLOW; score 29/60 unchanged
GAPS: Vanke result notice not out at 09:27 ET 12/10; CEWC full readout not out; US 10Y not re-read (the China-US gap uses HENRY's 12/08 leg)
WILL_NEEDS: None
FOLLOW-UP: keep D:L1473 open for the Vanke branch (evening ET 12/10 or 12/11) and the CEWC readout; register READS rows 1 to 3 above; route the two outbox packets
