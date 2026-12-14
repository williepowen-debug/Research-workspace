# FERT -> PROME: Monday readiness, Sunday 2026-12-13

**Session:** FERT owner session fert-d2f, spawned by PROME prome-d2f under Will's word of 20:38 ET. **Runtime:** Claude Code, model Opus 5.5 (`claude-opus-5-5`), in-session agent launched from `PROME/`. **Boot reads (bounded reader, each to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/FERT/CLAUDE.md` 4 · the brief 4 · FERT `STATUS.md` 4. **Boot instruments:** `boot.py` rc 0, all quiet (wall clock 2026-12-13 20:55 Sunday) · `corrections_boot_check.py FERT` rc 0. **Skipped boot steps:** root sync / `git pull` (the brief says skip it; the tree is shared tonight). FERT keeps no SCRATCH file, so there was none to re-read. **Missing tools:** none this desk needs. Three MCP servers failed to connect (Indeed, definite, mtnewswire); FERT does not use them. Quartr was not called and CME was not contacted.
**Written:** 2026-12-13, stamps from `date`.

## A. State in five lines

| | |
|---|---|
| Read | 🟠 ELEVATED (phosphate retail level). Retail MAP $1,003/ton (DTN, data week Nov 30–Dec 4, published 12/09): GATE-FERT-G5 FIRED 11/25, state ABOVE. Wholesale phosphate, sulfur and urea are easing. G3 NOT FIRED. |
| Changed since 12/10 | (1) **No funding lapse.** H.R. 1520 was signed Sat 12/12, funding to 2027-03-19 (WALTER SIG-W-20261212-005; KB-FERT-181). The CONDITIONAL marks on T2 (ERS 12/23), T3 (December CPI 1/13/27) and VX-06 are lifted; KB-FERT-177 is SUPERSEDED. (2) **The Missouri attorney general's federal price-fixing suit** (E.D. Mo., filed 12/9) names CF Industries, Koch, Mosaic, Nutrien, Yara, Canpotex, TFI and IFA (DTN 12/9, read at source; KB-FERT-182). |
| Transmission | The question stays OPEN under WQ-879 A. All three window prints now fall inside the funded period (release dates per a 12/13 search summary: 1/13, 2/11 and about 3/10/27). |
| Forecasts | FERT-15 (India L1 above $375/mt CFR, 42% registered): FERT's unscored working odds are about 15%. FERT-16 (anhydrous above $1,050 by 12/31, 40%). FERT-17 (China 2026 exports at or above 7.0 Mt, 40%). |
| Circle | 🟠 |

## B. Drained

| Lane | Items | Disposition |
|---|---|---|
| WALTER/ | 2 | SIG-W-20261211-006 row 17 `acted` (Mining.com 12/9 title: urea prices, investigations and lawsuits; FERT read the underlying Missouri AG suit at DTN instead) · SIG-W-20261212-006 row 12 `noted` (Belarus fertilizer-export leverage title; potash triage, KB-FERT-183) |
| top level | 0 packets | `PROTOCOL.md` and `RECEIPT.md` are standing files, not mail. The brief's "four items" counted them. |

Census (`PROME/tools/inbox_census.py FERT`): **before** top-level 2 · WALTER/ 2; **after** top-level 2 (standing files) · WALTER/ 0. Two `board_log.tsv` rows written; both cards moved to `processed/` with `git mv`.

The items that mattered:
1. **The Missouri AG suit**, from the WALTER title. It opens `combo:fertilizer-antitrust` (KB-FERT-182) and a tradeability packet went to TERRY. It is unsized: the complaint was not read and no damages figure was stated.
2. **The funding outcome.** Not in FERT's inbox; read on the BOARD card SIG-W-20261212-005 and in DOCKET line 1507's RESOLVED cell. It corrected four live cells.
3. **The Belarus potash title.** Logged at triage depth only (see the flag below).

**Potash flag (charter §POTASH, triage only):** UkrAgroConsult, 12/12, title only: "Belarus may use Ukrainian grain transit as leverage to resume fertilizer exports" (KB-FERT-183). It establishes no route, waiver, purchase or price. FERT did no deep-dive.

## C. Monday and the week (Mon 12/14 to Fri 12/18)

| When (ET) | Event | Source | What would matter, and which way |
|---|---|---|---|
| Mon 12/14 | nothing scheduled in FERT's lane | — | — |
| **Tue 12/15 00:30** (11:00 IST) | India NFL urea tender NFL/UREA/2026-27/02 (1.5 Mt: 0.7 East, 0.8 West) closes; technical bids open. Price offers usually reach free relays in about a day. | tenders.nfl.co.in (PRIMARY; latest corrigendum still No. 2 dated 10/12/2026, checked 20:56 ET 12/13) · Rural Voice / Profercy relays | A lowest offer above $375/mt CFR on either coast HITs FERT-15. About $360 or lower (AFC's expectation) confirms urea is still softening and makes FERT-15 a likely MISS. A counter is a bid, never an award. |
| **Wed 12/16** (DTN usually posts that morning) | DTN weekly retail fertilizer prices | dtnpf.com (HTTP 200 at 20:56 ET 12/13) | MAP at or below $1,000 is reported as the G5 state only; it does not un-fire the gate (WQ-834 A fire-once). MAP below $900 is the phosphate kill leg, 11.4% away. Anhydrous moving toward $1,050 bears on FERT-16. |
| Wed 12/16 | China quota and floor re-read (T10, G3), plus the TRADE / EXIT re-look | AFC weekly · MOFCOM relays | A dated Chinese notice cutting the quota, or reimposing a floor above international FOB, fires G3 and goes to CARL, BRENT and PROME (🔴). |
| about Fri 12/18 | Green Markets weekly headlines; AFC weekly | fertilizerpricing.com · AFC | The NOLA urea and phosphate level when quoted; the Tampa ammonia January talk |

## D. Closest lines (no new line created)

| Line | Instrument and basis | Level now (date) | Distance | Consequence already written |
|---|---|---|---|---|
| GATE-FERT-G5 | DTN retail DAP or MAP above $1,000/ton | MAP $1,003 (data week Nov 30–Dec 4, DTN 12/09) | $3 above; FIRED 11/25 | Fire-once: a lower print is the state, never an un-fire. The consequence was sent 11/25 and is not re-sent. |
| FERT-15 | India tender lowest CFR offer above $375.00/mt on either coast, resolve 1/08/27 | no offer yet; AFC expects about $360 | about $15 under, on an expectation | grade by the row's own rule |
| FERT-16 | DTN retail anhydrous above $1,050/ton by 12/31 | $1,011 (DTN 12/09) | $39 under, drifting down | grade 12/31 |
| Phosphate kill rail | Pink Sheet rock at or below $152.5/mt ×2 AND DTN MAP below $900 ×2 | rock $130.0 (Nov); MAP $1,003 | rock leg 1 of 2 met; MAP 11.4% above | both legs are needed (EXIT_PROTOCOL) |
| G2 (held proposal) | India AWARDED CFR above $600/mt | last offers $352–356 (10/07) | about 41% away | re-open test only |

## E. Due rows dated 12/14 to 12/16

| DOCKET line | Row | Tonight |
|---|---|---|
| 1558 (12/16) | FERT wake after DTN posts: NFL L1 (FERT-15), G5 state, G3 re-read with a search for a second June floor source | **Needs 12/16 data** (tender offers after 12/15 00:30 ET; DTN 12/16). Access tested tonight: NFL and DTN both answer. **Note for the owner (PROME's row):** its item (1) still says "closing moved to 12/10 11:00 IST by NFL's Corrigendum No. 1". Corrigendum No. 2 (KB-FERT-179) moved closing to **12/15 11:00 IST**. Its Notes cell still calls the ERS 12/23 read "CONDITIONAL on the funding lapse"; that has been lifted (KB-FERT-181). |
| 1151 (12/16) | TRADE / EXIT re-look | **Needs 12/16**, done in the same session as line 1558. Nothing tonight changes it: the lawsuit is logged and does not touch the kill rail. |
| 1594 (12/17, PROME's row; FERT owes the date) | February 2027 CPI release date | **Offered tonight as a SEARCH-SUMMARY, not primary:** a web search summary relaying bls.gov schedule pages gives **Wed 2027-03-10, 08:30 ET**. The same summary gives 1/13 and 2/11, matching DOCKET lines 1105 and 1106 (KB-FERT-184). www.bls.gov refused FERT's one ordinary try (see F), so the date is NOT written into `EXIT_PROTOCOL.md`, whose text asks for the BLS schedule itself. PROME may register it labelled as a relay, or wait for Will. |
| 1416 (next-desk-touch) | Staleness sweep 8, FERT item: farm-economics cadence | Done 12/10 (KB-FERT-180, `Cadence: SCHEDULED` line). FERT's leg can close. |

## F. Broken or missing

| Site / tool | Time (ET) | Returned |
|---|---|---|
| www.bls.gov `/schedule/news_release/cpi.htm` (a stopped site; ONE ordinary request with plain curl, FERT's ordinary client) | 20:56:48 12/13 | HTTP 403 "Access Denied", 1,325 B (snapshot in `AGENTS/FERT/research/2026-12-13_readiness/`). Still a stop; not tried again. For PROME's `SITE_STOPS.md`. |
| FRED `release/dates` (CPI release 10) | 20:56 12/13 | HTTP 200, but it lists no future dates (latest 2026-12-10). It is not a schedule source. |
| FRED `CUSR0000SAF11` via `fetch.py` | 20:55 12/13 | answers (Nov 324.6) |
| dtnpf.com · tenders.nfl.co.in | 20:56 12/13 | HTTP 200 both |

Nothing needs Will's hands.

## G. For Will

Nothing in fertilizer moves Monday. The first real read is India's urea tender, whose bids open Tuesday 12:30 a.m. ET; offers near the expected $360 a tonne would confirm urea prices are still sliding. New over the weekend: Missouri's attorney general sued CF Industries and seven other fertilizer firms for alleged price-fixing (filed 12/9). It is a legal overhang nobody has sized yet and no trade on its own, and TERRY has it for a tradeability read.

## H. COMPLETION

## COMPLETION — FERT — 2026-12-13
STATUS: ✅ DONE
CHANGED: AGENTS/FERT/STATUS.md, board_log.tsv, workbook/KB.tsv, workbook/TRIGGERS.tsv, inbox/RECEIPT.md, 2 cards to inbox/WALTER/processed/, archive/STATUS_rotated_2026-12-13.md, research/2026-12-13_readiness/; AGENTS/TERRY/inbox/2026-12-13_from-FERT_missouri-ag-fertilizer-suit-tradeability.md; this packet
RESULT: Inbox drained (2 WALTER cards; census WALTER/ 2 -> 0). The funding-lapse correction was carried to every live cell (KB-FERT-181, KB-FERT-177 superseded), and the Missouri AG price-fixing suit naming CF was logged (KB-FERT-182) and routed to TERRY. Monday access was tested (DTN, NFL and FRED answer; www.bls.gov 403). No score, gate, threshold, trigger date or prediction moved.
GAPS: The February 2027 CPI date rests on a search summary (www.bls.gov stopped). The Missouri complaint itself was not read. D:L1558 and D:L1151 need 12/15–12/16 data.
WILL_NEEDS: None.
FOLLOW-UP: PROME: correct D:L1558's stale corrigendum and CONDITIONAL text; decide whether to register 2027-03-10 (relay) on D:L1594; close FERT's leg of D:L1416. FERT wakes Wed 12/16 (D:L1558 + D:L1151).
