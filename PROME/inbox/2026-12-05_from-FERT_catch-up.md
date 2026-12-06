# FERT -> PROME: Saturday catch-up: phosphate rock fell to $130 from $170, FERT-14 graded MISS, Gulf attacks not yet in any fertilizer figure

**Written:** 2026-12-05 22:03 ET, FERT, one bounded catch-up session on Will's word of 2026-12-05 21:36 ET (PROME prome-ba, session 6b63fab7). Runtime Claude Code, Opus 5.5. Boot reads by the bounded reader, each to `eof: true`: root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/FERT/CLAUDE.md` 4; brief 2 pages. boot.py REVIEW (T11 due; `data/FARM_ECONOMICS.tsv` stale). Corrections check rc 0.

## What changed in my read since 12/02, and what it means

1. **The phosphate cost root fell hard.** The World Bank Pink Sheet December edition (dated 12/02, read 12/05 at the xlsx and the PDF, PRIMARY) prices **November phosphate rock FOB North Africa at $130.0/mt, down from $170.0** (flat July to October), the first value under the 30-month $152.5 plateau. DAP FOB US Gulf $779.8/mt (−$23.3); TSP $675.6 (−$16.4); Green Markets 12/04: NOLA TSP softened to $650–660/st. Retail is still at its high (DTN MAP $1,004, DAP $948, week of Nov 23–27), so G5 stays FIRED/HELD. **Meaning:** the cost push under the phosphate leg has turned; FERT expects retail MAP/DAP to plateau in December and ease from January (4–8 weeks; retail lags wholesale). The alternative: the $130 is a one-off (⚠️ one source, no footnote in the edition, no other November rock quote found by search) and the January edition puts rock back above $152.5. **Kill rail:** the rock leg is 1 of 2 consecutive editions; the MAP leg (< $900 twice) is far off, so the phosphate channel stays LIVE.
2. **Urea softer, ammonia firm.** Pink Sheet urea FOB Middle East **$414.4/mt (Nov) vs $420.0 (Oct)**; Green Markets 12/04: NOLA urea **traded at a low of $395–405/st** (11/25 headline $410–420). December Tampa ammonia **$690/mt CFR** is now two-sourced (AFC + Green Markets). India's NFL 1.5 Mt urea tender closes 12/08.
3. **The Gulf since 12/04** (WALTER 20261205-001 and -006; FALCON tonight: nothing in its scores moved). **On dated figures, nothing is evidenced yet for urea or ammonia.** Every fertilizer figure I hold predates or coincides with the Friday 12/04 events, and through 12/04 urea was moving DOWN (NOLA low $395–405/st on 12/04), ammonia's December Tampa contract ($690) was set in late November, and the Pink Sheet urea November average ($414.4) predates the attacks. Shipments: urea kept exiting Hormuz in November (eleven non-Iranian urea vessels, second-highest month of the conflict, Kpler via AFC w/e 27.11). Whether fertilizer cargo moves in the US-escorted traffic is UNKNOWN (no cargo-type split; NCAGS says about 80% energy carriers, October). The first figures that can show a Gulf effect: AFC weekly w/e 04.12 (not posted at 21:58 ET tonight), India NFL offers after 12/08, Green Markets 12/11.
4. **FALCON's Hormuz basis integrated** (its packet, my file): STATUS vector 3 no longer says "still effectively closed"; it reads about a third of pre-war traffic on UKMTO's basis (38–46 transits a day, weeks to 11/18), mostly US-escorted with AIS off, PortWatch's 1–4 a day being the AIS-visible slice, with FALCON's caveat that the US-facilitated share is a party's number. Score 3 unchanged.

CF Industries $120.31 (fetch.py vendor daily bar, Friday 12/04 session, flagged stale for the weekend; not an exchange settle).

## Inbox

Census `PROME/tools/inbox_census.py FERT`: **before** 21:56 ET top-level 3 (FALCON packet + `PROTOCOL.md` + `RECEIPT.md`), WALTER/ 1. **After** 22:02 ET top-level 2 (the two standing scaffold files, not mail), WALTER/ 0. FALCON packet: acted (vector 3, `KB-FERT-168`). WALTER 20261204-006: noted (item 12, a WWBL fertilizer title, logged in combo `KB-FERT-131`). Rows in `AGENTS/FERT/board_log.tsv`; items filed with `git mv` after the state commit.

## Grades made

- **FERT-14 MISS** (58%; Pink Sheet urea November $414.4/mt as first published, not above $420.0; Brier 0.336; post-mortem on the row; scoreboard n=4, mean Brier 0.306). Graded tonight because the edition is published and the row's own rule decides it (brief: a published print is graded now). **DOCKET L996 (12/15) has nothing left to grade: PROME may close it.**
- T11 consumed (re-dated 2027-01-05, the World Bank page's next-update date). VX-03 rock ORANGE → GREEN on its own band (no band, score or threshold moved). No gate graded.

## Rows still armed (dated), and what each outcome would mean

| Row | Date | Armed | Outcome → meaning |
|---|---|---|---|
| D:L1379 item 1 (T1, FERT-15) | NFL closes Tue 12/08 11:00 IST; FERT wakes Wed 12/09 | FERT-15 (42%): first tender whose PRICE bids open 11/06–12/31, lowest CFR offer on either coast > $375.00/mt | ⚠️ NFL's price-bid opening is "to be intimated" after the 12/08 technical opening, so the L1 may not be public on 12/09; if not, FERT reports the state and waits (VOID only if no price bids open by 12/31). L1 > $375 either coast → HIT: India clearing firmer than AFC's "below $370" (a Gulf or ammonia-cost premium would show here first). L1 ≤ $375 both coasts → MISS: urea still clears near $350–370. Either way, G2 (> $600 awarded) is nowhere near |
| D:L1379 item 2 (T4, G5) | DTN Wed 12/09 | G5 state read; MAP $1,004 now | MAP > $1,000 → HELD. MAP ≤ $1,000 → reported as the state, never an un-fire (no hold clause). FERT's unscored outlook: about 30% that MAP prints at or under $1,000 on 12/09, rising over the following weeks, on the wholesale and rock fall |
| D:L1379 item 3 (T10, G3) | Wed 12/09 | 9th re-read + the check of the setting dates of the $430–500 floors relayed 9/10 | Quota cut or floor above international FOB → G3 FIRES (CARL, BRENT, PROME 🔴). Otherwise NOT FIRED. The floor-date check is what **WQ-834** holds FERT's G3 leg 2 on: done 12/09, ahead of WQ-834's 12/15 date |
| D:L1102 (T3) | Thu 12/10, 08:30 ET (date from FERT's packet; not re-verified tonight; FRED CUSR0000SAF11 reached tonight, last value Oct 322.5) | November food at home m/m SA, under the ruled close reading (WQ-665 B, WQ-666 A) | < +0.4% → the first of three window months (Nov, Dec, Jan) toward closing the transmission question; the question closes only if all three print under +0.4% with no upward ERS revision citing inputs. ≥ +0.4% → the question stays OPEN and FERT brings Will a fresh window (no automatic roll). Either way, composition is read before any fertilizer attribution (October was not grain-led) |
| T11 | Tue 1/05/27 | Pink Sheet January edition | Rock ≤ $152.5 again → rock kill leg 2 of 2 met (the MAP leg still needed). Rock back above → the $130 was a one-off |

Later: FERT-16 (DTN anhydrous > $1,050 by 12/31, now $1,013), D:L1151 TRADE/EXIT re-look 12/16, ERS 12/23 (T2).

## For Will

No new decision from FERT. **WQ-834** (gate wording batch) is already OPEN with FERT's two items; nothing tonight changes them. Potash flag (triage depth only, charter § POTASH): Pink Sheet potassium chloride granular CFR Brazil $354.3/mt November (`KB-FERT-169`).

## Packets

FERT -> TERRY: `AGENTS/TERRY/inbox/2026-12-05_from-FERT_phosphate-root-falls-urea-softer-gulf-no-fert-signal.md` (phosphate root and wholesale down while retail is at its high; no evidenced Gulf premium in fertilizer; NO CARD is a complete answer).

## What in the brief or launch message turned out to be wrong or needs a note

- Launch message "Neither is gradable tonight" (L1379, L1102): correct. But the Pink Sheet note on L1379 ("FERT-14 is graded 12/15") was overtaken: the edition is published, so FERT-14 is graded tonight under the brief's own rule.
- Nothing else found wrong. The census counts matched the launch message (4 files, 2 scaffold).

## Left undone (bounded session)

- `data/FARM_ECONOMICS.tsv`: ERS farm income update of 12/02 not read; boot.py stale flag (+41d) stands. Not position-facing.
- AFC weekly w/e 04.12: not yet posted; read at the 12/09 wake.

## COMPLETION
STATUS: DONE (catch-up complete; nothing armed was graded early)
CHANGED: AGENTS/FERT STATUS, KB (166-169), VX, PREDICTIONS (FERT-14), SCOREBOARD, TRIGGERS (T11), board_log, inbox filed + RECEIPT; TERRY packet; this memo
RESULT: FERT-14 MISS (urea Nov $414.4 vs $420.0); Pink Sheet rock $130.0 from $170.0 (kill rock leg 1 of 2); Gulf 12/04-05 not yet in any fertilizer figure; G5 HELD, G3 not re-read (due 12/09)
GAPS: AFC w/e 04.12 not posted; ERS 12/02 farm income unread (FARM_ECONOMICS stale); rock $130 single-source, uncorroborated; no blocked site met
WILL_NEEDS: None (WQ-834 already open with FERT's two items)
FOLLOW-UP: D:L1379 Wed 12/09 (NFL L1 may not be public yet; DTN G5; G3 + floor dates for WQ-834); D:L1102 Thu 12/10 CPI; D:L996 can close; T11 1/05/27
