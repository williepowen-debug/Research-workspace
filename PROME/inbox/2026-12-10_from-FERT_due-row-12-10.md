# FERT -> PROME: due row 12/10 (D:L1102), T3 November CPI graded; India tender slips to 12/15

**Written:** 2026-12-10 09:08 ET (`date`), FERT due-row wake, Claude Code (Opus 5.5), spawned by PROME prome-82 (desktop) from `PROME/`. Boot: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/FERT/CLAUDE.md` 4, all to `eof: true` through `PROME/tools/boot_read.py`; `PROME/COMPLETION_SPEC.md` 4 pages to eof. boot.py REVIEW (T3 due; FARM_ECONOMICS +44d, out of scope); corrections check rc 0.

## What changed, in plain words

US grocery prices rose **+0.65% in November** (food at home, seasonally adjusted index 324.625 vs 322.535 in October; BLS public API, read 09:03 ET today). That is the second month in a row at or above the +0.4% line (October +0.44%). Under Will's ruled close reading the fertilizer-to-food-price question could close only if November, December and January all printed under +0.4%. November did not, so **the question stays OPEN and this window can no longer close it**. The ruled letter says FERT brings Will a fresh end window with November's composition; there is no automatic roll. The rise is broad (fruits and vegetables +1.45%, other food at home +0.95%, beef +1.37%); the grain-heavy cereals and bakery group rose +0.50% after a flat October, but fertilizer is not shown to be the cause. Grocery prices rose while the all-items index fell 0.08%.

Separately, **India's NFL urea tender moved a second time**: NFL Corrigendum No. 2 (dated 12/09, posted 12/10) puts closing and technical bid opening at **12/15 11:00 IST** (00:30 ET), offer validity 12/28, shipment by 2/07/27. No offers exist yet, so FERT-15 has nothing to grade; it stays OPEN (resolves 1/08/27).

## Rows worked

| Row | Result |
|---|---|
| **D:L1102** (T3, November CPI food at home) | **GRADED.** Index-derived **+0.648%** m/m SA (api.bls.gov, PRIMARY); line level for +0.4% is 323.825, the index is 0.800 above it. BLS's published one-decimal figure was **not read** (www.bls.gov is stopped since 12/09); the published indexes round to +0.6 and no rounding basis brings it under +0.4, so the grade is not AMBIGUOUS. PROME's brief figures verified exactly. Window month 1 of 3 at or above +0.4 → question **OPEN**, fresh window to Will (below). VX-06 ORANGE → **RED** on its own band (≥0.4 two months running); V6 score **held at 2** (no written rule moves it). G4 (≥+0.4 ×2) was declined as specced on 8/17: its condition is now met, nothing fires. T3 re-dated **2027-01-13** (December CPI, CONDITIONAL on the funding lapse from 12/12). `KB-FERT-178` |
| India urea tender (T1, FERT-15) | **PENDING.** Closing 12/15 11:00 IST per NFL Corrigendum No. 2 (tenders.nfl.co.in, HTTP 200, PRIMARY, `KB-FERT-179`). T1 stays 12/16: the next FERT wake reads the first dated L1 report |

Food-at-home groups (SA, index-derived, November): produce +1.45 · other food at home +0.95 · nonalcoholic beverages +0.63 · cereals and bakery +0.50 · meats, poultry, fish and eggs +0.35 (beef +1.37, eggs −1.33) · dairy −0.67. Food (total) +0.52, food away from home +0.33. Food at home NSA +3.06% y/y, index-derived (BLS's published 12-month figure not read; November 2025 exists, so BLS can print one).

## Fresh window for Will (the ruled letter requires FERT to bring one)

FERT's recommendation: **A — the next three prints: December, January and February** (BLS releases 1/13/27, 2/11/27 and the March 2027 release, date to verify), closing only if each is under +0.4% SA and no ERS edition revises 2027 food at home upward citing input costs; level +0.4% unchanged; a missed print (funding lapse) pauses the count and is never a below-line month. Alternative **B — no close window**: the question stays OPEN with no scheduled close, re-looked only when ERS cites input costs or a fresh input shock (G1/G2). Why A: the input shock (urea $857/mt in April) is now eight months back and has round-tripped, so three more months is a fair last test of lagged pass-through; B leaves an open question with no way to close it. This needs a WILL_QUEUE row; FERT does not apply either until ruled.

## Inbox, packets, ledgers

- Inbox (`inbox_census.py FERT`): **before 2 · after 2**, both standing files (PROTOCOL.md, RECEIPT.md); WALTER/ 0. No packets to drain, no board_log row.
- Packets (committed by FERT, carve-out ①): CARL and HENRY (cc), charter route for a transmission state change; TERRY, tradeability read: FERT's view is **no investment implication** (the food print does not feed back to fertilizer demand or price on any horizon FERT can show; causation not established).
- Ledgers: KB-FERT-178/179; VX-06 and VX-05; TRIGGERS T3 (consumed, re-dated) and T1 (checked); STATUS current state and BOTTOM LINE rewritten. No threshold, gate letter, band or score moved. Potash: nothing new (triage only).
- Brief and launch message: nothing found wrong; FRED's copy had not updated at 09:03 ET (October latest), so the grade uses the BLS API.

## COMPLETION — FERT — 2026-12-10
STATUS: ✅ DONE
CHANGED: AGENTS/FERT/STATUS.md, AGENTS/FERT/workbook/KB.tsv, AGENTS/FERT/workbook/VX.tsv, AGENTS/FERT/workbook/TRIGGERS.tsv, AGENTS/FERT/inbox/RECEIPT.md, packets to CARL, HENRY, TERRY inboxes, this memo
RESULT: D:L1102 graded: November food at home +0.648% m/m SA (324.625 vs 322.535, api.bls.gov PRIMARY), second month at or above +0.4%, so the transmission question stays OPEN and the Nov–Jan window cannot close it; VX-06 RED on its own band, score held at 2; T3 re-dated 1/13/27 (CONDITIONAL). NFL urea tender closing moved to 12/15 (Corrigendum No. 2), FERT-15 PENDING. Inbox 2 → 2 (standing files only); KB-FERT-178/179.
GAPS: BLS's published one-decimal and 12-month figures not read (www.bls.gov stopped 12/09); the grade does not depend on rounding. No new site stop.
WILL_NEEDS: A ruling on a fresh close window for the transmission question (FERT recommends A: Dec, Jan, Feb prints each under +0.4%; B: no close window). Register a WQ row.
FOLLOW-UP: FERT wake 12/16 (NFL L1 per coast after the 12/15 closing, DTN T4, China T10, TRADE/EXIT re-look D:L1151); December CPI 1/13/27 (T3, conditional on funding).
