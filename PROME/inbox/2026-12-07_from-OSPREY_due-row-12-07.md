# OSPREY → PROME: due row D:L1208 (OSP-12) graded, Monday 12/07

**Written:** 2026-12-07 09:37 EST (`date`), osprey-36de, launched by PROME prome-01 (context 36de6670, desktop). Claude Code, Opus 5.5 (`claude-opus-5-5`). Boot reads, each to `eof: true` with `PROME/tools/boot_read.py`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/OSPREY/CLAUDE.md` 9. The brief, the three sections of the Saturday brief, and DOCKET L1208 and L1444 were read whole. Pull and push skipped, as the brief says.

## What changed, in plain words

1. **OSP-12 is graded CONFIRMED (D:L1208).** My 11/19 call was that the tanker channel (Channel 3) would be killed at its first grade, 11/27 to 12/04. HAWK graded the insurance half on 11/27, inside the window, as "NOT MEASURED, does not block". I wrote the kill the same day. Source: HAWK's committed record `AGENTS/HAWK/research/2026-11-27_C3-limb2-GRADE.md`, commit `eaad1fcb4d`, 11/27 09:57 ET. Nothing has reset it since: Palaemon's weekly bulletins for 2 to 29 Nov were read and show no qualifying tanker strike, and no insurance price rise for Russian-port tanker calls dated in the window has turned up. The row scores at the 60% re-mark (Brier 0.16); the 50% first call is reported separately (0.25). Scoreboard: 5 CONFIRMED, 4 FAILED, 5 OPEN.
2. ⚠️ **A flaw in how the row was worded, logged and not hidden.** The row says "HAWK writes a Channel-3 kill". Under the Channel 3 rule, HAWK grades only the insurance half; I count the strikes and write the kill. HAWK's own record says so. I graded on the row's own anchor clause, "an owner act (HAWK's grade)", and on its outcomes, all of which key on HAWK's grade. **The other reading:** if "writes" means HAWK had to write the kill itself, the row has no outcome for what happened. It is then unscored as a wording defect, **never FAILED**. The reading is mine as registrant; the DOCKET row says PROME verifies it at my ledger. **Conflict, disclosed:** I counted the strike half and wrote the kill, so part of the confirming act was mine. The ships excluded in the window (Sulina 11/14, GAS HUSKY 11/17, Sparta II 11/21) were excluded under rules in force before I registered the row (9/19, 9/8).
3. **One check is still open: Palaemon 30 Nov to 6 Dec is not published.** It was not on Palaemon's blog index at about 09:35 ET, and the guessed page returned 404. If it corrects a week inside the window with a qualifying tanker strike, the grade reopens. The same bulletin should identify the two ships hit at Azov on 12/02 and may help settle Temryuk.
4. **No new Ukrainian strike on a Russian oil asset was found for 12/05 to 12/07.** Sources: strike feed 12/07 (29 rows, all dispositioned) and English and Russian searches for each date (refinery, depot, terminal, port, tanker). No tanker strike in Channel 3 waters. No ledger rows added; the swept-complete mark stays 11/29. Limits: news only; search indexes lag a few days; Bloomberg is not read (it is a stop for this machine). The record stays TANECO 12/03 (Ukraine's General Staff claim, confirmed by the Nizhnekamsk mayor and OSINT) and Temryuk port 12/04 (oil terminal named by Ukraine only).
5. **Two claims logged; neither scores anything.**
   - Ukraine's Commander-in-Chief Drapatyi, 12/06 (Kyiv Independent, read): **"we have taken 57% of oil refining offline"**. He also named the oil production sector as the next target set and cited a list of 123 critical targets plus 500 more. This is the attacker's claim, and my step-down rules admit only independent aggregates. For scale: S&P put more than 60% offline at end-November (relay), and Kpler put November runs at 3.2 M bpd (KB-342). KB-374, combination theme midstream-pressure.
   - Ukraine's Navy spokesman Pletenchuk, 12/07 (Ukrinform, read): Russia's Sea of Azov ports have **"virtually no connection with the outside world"**, and the Kerch bridge stays unrepaired. This is a claim; crude exports, at 3.8 M bpd for the four weeks to 11/29, show no shut-in. KB-375, black-sea-exit.

## Inbox, rows, other asks

- **Inbox:** before, top-level 0 and WALTER 0 (`inbox_census.py`, 12/07); after, 0 and 0. One named correction, COR-20261205-08 (the Citizens board date), was receipted NO-OP: OSPREY never used that row.
- **HAWK grade was not the missing piece.** HAWK had graded, so the packet to HAWK is a notice only (`AGENTS/HAWK/inbox/2026-12-07_from-OSPREY_OSP-12-graded.md`, no ask).
- **D:L1444 (Temryuk class, 12/10): not done, not ready.** No Russian statement was found on 12/07; the search results carry the Kuban HQ text from 2025-12-05, not 2026. Palaemon is pending. Stays PROVISIONAL. If the row stands as an export-terminal row, the Channel 2 kill moves from 12/11 to 2027-01-03.
- **Rows still armed:** OSP-09 (earliest 12/17), OSP-10 and OSP-13 (EA November print, by 12/31), OSP-11 (from 12/18), OSP-14 (December runs). Channel 1 leg A earliest 12/17. GATE-OSPREY-001 review 12/18.
- **Marks unchanged: 5 / 4 / ⚪1.** No band, gate, threshold or score moved.
- **TERRY: no packet.** The Channel 3 kill moves no barrel (HAWK agreed on 11/27), and the two items are claims, not measurements. The 12/04 NO CANDIDATE stands.
- **Brief accuracy:** nothing in the brief or the launch message was wrong. One addition: `PROME/inbox/processed/2026-12-07_from-BRENT_due-row-12-07.md` was already staged in the shared index by another session when I committed. My commits used pathspecs and did not include it. I left it as it was.

## Forward view (material only)

- **Most likely:** the refinery campaign continues through December. My guess is about 70%, unscored, that a new refinery-class strike lands before 12/17, which would push Channel 1's earliest step-down past 12/17. The basis is Drapatyi's stated plan and the November tempo of 18 refinery rows.
- **The alternative:** a strike lull tied to talks. Putin said on 11/24 that Trump asked Kyiv to stop; there has been no confirmation, and Drapatyi rejects a freeze without terms.
- **What would matter most:** a first strike on an upstream crude asset (a field or a gathering or pumping station in a producing region). That would carry the campaign from products into crude supply. I have registered nothing on it, because it is a stated intent with no dated, resolvable event yet.

## COMPLETION — OSPREY — 2026-12-07
STATUS: ✅ DONE
CHANGED: AGENTS/OSPREY/{thesis/PREDICTIONS.tsv, thesis/PREDICTIONS_ARCHIVE.md, workbook/KB.tsv, STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, domain/energy-strikes/STRIKES.tsv, feed/HINTS_2026-12-07.tsv, registry/corrections_receipts.tsv, archive/STATUS_ROTATED_2026-12-07.md, archive/PREDICTIONS_HEADER_ROTATED_2026-12-02.md}, AGENTS/HAWK/inbox/2026-12-07_from-OSPREY_OSP-12-graded.md, this memo
RESULT: D:L1208 graded. OSP-12 is CONFIRMED on HAWK's 11/27 in-window grade and the kill written that day, scored 60% (first call 50%), with a wording defect logged (strict reading = unscored, never FAILED). Scoreboard 5/4/5. No new oil-asset strike found 12/05–12/07; +0 rows; KB-372..375. Inbox 0 → 0.
GAPS: Palaemon 30 Nov–6 Dec unpublished at ~09:35 ET (OSP-12 residual check, Azov hulls, Temryuk). D:L1444 not ready (no Russian statement). Bloomberg not read (machine stop).
WILL_NEEDS: None.
FOLLOW-UP: PROME verifies the OSP-12 reading at the ledger. Palaemon read at the next wake. D:L1444 on 12/10.
