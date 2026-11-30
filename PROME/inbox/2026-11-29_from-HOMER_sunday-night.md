# HOMER -> PROME: Sunday-night session (inbox drained, filing-reader repair, DR-4957 read)

**Written:** 2026-11-29 23:10 ET (`date`), HOMER session spawned by PROME prome-54 (laptop), Opus 5.5 (`claude-opus-5-5`) in Claude Code, in-process desk spawn; no helpers. Brief `PROME/reports/2026-11-29_sunday-night-drain/BRIEF.md` plus the launch lines. No pull, no push.
**Boot reads (bounded reader, each to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/HOMER/CLAUDE.md` 7. STATUS, SCRATCH, LESSONS, CLOSEOUT read whole; NEXUS_BRIEF read in the rows edited. Boot checks run: docket sweep, ledger staleness, threshold scan (NEAR 3, STALE 1, UNGRADED 1, unchanged), R1 corrections (0 unreceipted).

## For Will (plain words)

Nothing in my housing-credit read changed tonight, and nothing of mine needs a decision. Three things moved at the edges. FEMA's second Florida flood declaration (DR-4957) means federally backed FHA loans in six more counties, including those around Sanford and DeLand, are likely shielded from foreclosure until late February, so Florida foreclosure numbers there can look better for policy reasons, not because borrowers recovered. A widely shared "apartment values down 33%" figure comes from loans already in trouble (92% late or with a special servicer), so it shows how deep losses run on bad loans, not that all apartments fell a third. The October national mortgage report (ICE) is late; expect it Monday to Wednesday.

## Inbox

`python3 PROME/tools/inbox_census.py HOMER`: **before** 0 top-level, 3 WALTER (22:57 ET) · **after** 0 top-level, 0 WALTER (23:04 ET). All three logged in `AGENTS/HOMER/board_log.tsv` and moved with `git mv` to `inbox/WALTER/processed/`.

| Card | Disposition |
|---|---|
| SIG-W-20261129-007 (St. Johns records, IMMEDIATE) | ACTED: DR-4957 read at OpenFEMA; FHA moratorium perimeter row (below). Flood loss and condo reads are CORAL's |
| SIG-W-20261129-008 (United Fidelity bookmarks) | INFO-LOGGED: collateral-election nonaccrual while loans were current, noted on combination row KB-HOMER-043 (past-due counts can miss it). Bank read is REGINALD's |
| SIG-W-20261130-013 (CRED iQ reappraisals) | ACTED: source read; KB-HOMER-044 member; what the sample can and cannot show is below |

## Items finished

### 1. CATO RC29-2 repair, `AGENTS/HOMER/tools/filing_reader.py`

Acceptance conditions written before the edit: confirmed-label cash-flow rows are cash movements; other matching cash-flow rows are context, not cash; the sign sentence appears only when a confirmed cash row is shown and covers only those rows; balance-sheet output and every figure unchanged; the PennyMac pair intact on CATO's preserved statement.

What changed (no redesign, no new command): the statement rendering moved into `statement_block()`. On the cash flow page a label from `registry/FILING_LABELS.tsv` prints as **"Cash movement, confirmed label"**; any other matching row prints as **"Other matching row, NOT a confirmed cash movement"** with the caveat that it may be an adjustment reconciling net income to cash (a provision add-back, a hedging or fair-value result), which is not cash received or paid. The sign sentence now reads "Sign, for the confirmed cash-movement rows above only ... It does not apply to the other matching rows or to a tagged value", and is withheld (with a "no sign reading is given" line) when no confirmed row is shown. Balance-sheet rows keep their old labels.

Corrected output on CATO's preserved PennyMac R7 (`AGENTS/CATO/runs/2026-11-29_2108_commit-review-evidence/pfsi-r7-statement.txt`, read-only; parsed offline with the tool's own `parse_statement` and the live labels file):

```
### Servicing advances: cash used or released (cash flow statement)
- **Cash movement, confirmed label** (R7.htm, 2026-09-30 vs 2025-09-30): `(Increase) decrease in servicing advances` = −$240.5M vs $7.5M
- Other matching row, NOT a confirmed cash movement (R7.htm, 2026-09-30 vs 2025-09-30): `Provision for servicing advance losses` = $65.5M vs $22.1M (context only: it may be an adjustment reconciling net income to cash, such as a provision add-back or a hedging or fair-value result, which is not cash received or paid; read the page)
- Sign, for the confirmed cash-movement rows above only: as presented, a positive figure added cash and a negative used it. It does not apply to the other matching rows or to a tagged value

### Cash spent or received on hedges (cash flow statement)
- **Cash movement, confirmed label** (R7.htm, 2026-09-30 vs 2025-09-30): `Net settlement of derivative financial instruments used for hedging of mortgage servicing rights` = −$1,349.8M vs $143.4M
- Other matching row, NOT a confirmed cash movement (R7.htm, 2026-09-30 vs 2025-09-30): `Mortgage servicing rights hedging results` = $1,340.5M vs −$96.0M (context only: ...)
- Sign, for the confirmed cash-movement rows above only: ...
```

Exact parsed values ($ thousands × 1,000): advances **−$240.485M**, provision +$65.536M, hedge settlement **−$1,349.779M**, hedging results +$1,340.540M.

- **IMPLEMENTED:** yes (commit 08e942a425).
- **TESTED:** `--selftest` PASS, 12 malformed inputs refused and 20 behaviour checks (four new: confirmed row is the cash movement with its figure; unconfirmed add-back labelled context; sign given only for confirmed rows and withheld when none; balance rows carry no cash wording). Falsified: a copy restoring the old blanket sign line FAILS the new check. The PennyMac render above.
- **Not run:** end-to-end `read` and `check` against SEC (`read` would write a new 09-30 draft and values file; `check` exercises unchanged parsing). `read_company` now calls the extracted function; its wiring is covered only by code reading.
- **INDEPENDENTLY VERIFIED:** no. PROME arranges a read.
- Neighbours considered: ordinary (PFSI, both lines) · overlap (a confirmed label that also matches the pattern prints once, as before) · missing information (no confirmed label: sign withheld; confirmed label missing from the page: "NOT FOUND" line, sign withheld unless another confirmed row shows) · wrong owner N/A (HOMER's own tool, CATO's file read-only) · concurrent activity N/A (offline function).
- Residue: the saved 11/25 23:25 draft carries a dated correction banner; `MEMORY.md`'s cash-sign line now says the sign reading covers cash movements only; `MAINTENANCE.md` entry.

### 2. CRED iQ reappraisals (card 013): what the sample can and cannot show

Source read: CRE Daily 11/19, a summary of CRED iQ (SECONDARY; CRED iQ's own report not opened). 295 securitized apartment loans reappraised January to October 2026 (October preliminary): $9.7B "at securitization" to $6.5B, −33%, median −44%, 57% underwater. Freddie Mac 211 loans −33% (62% underwater); conduit 68 loans −32%; 2023–26 deals 45 loans −39%; DFW typical −42%, Houston −35%.

- **Can show:** how deep value losses run on apartment collateral once a loan is in trouble: severity, the loss-given-default side of the multifamily story. It fits the realized marks HOMER already carries (FBRT, Arbor, TRTX).
- **Cannot show:** a market-wide multifamily value decline (92% of the 295 were late or in special servicing; the 23 performing loans rose 24% at the median); a default rate or its trend; a loss rate for the Freddie or CMBS books (211 loans against Freddie's book, and Freddie's senior risk is guaranteed with first loss on subordinate holders); a Sun Belt read (130 of 295 are New York metro, 105 of them Freddie small-balance loans and 83 from 2019 deals, typical −54%, the rent-law-era cohort). "At securitization" is undefined, so the decline mixes each vintage's origination-era value with today's.
- WALTER's "newer vintages lose more, against only-2021-22" rests on 45 loans; I carry it as a member, not a finding. Logged on KB-HOMER-044 with counterevidence; no band, grade or odds moved.

### 3. Florida (CORAL memo, card 007): DR-4957 and housing credit

Verified at OpenFEMA tonight (8 rows, HTTP 200, 23:02 ET): DR-4957-FL declared 11/26, incident from 11/16; public assistance in Brevard, Broward, Flagler, Indian River, Orange, Putnam, Seminole, Volusia; household aid only in Brevard and Broward. Matches CORAL.

- **HOMER consequence (INFERRED):** under the HUD ML 2025-12 text HOMER read on 11/25 (moratorium attaches to areas with public assistance, individual assistance or both; Hardee, PA only, was included), six counties newly enter the FHA 90-day foreclosure moratorium: Broward, Flagler, Orange, Putnam, Seminole, Volusia. They hold 2,077,649 housing units, 19.5% of Florida's, and 703,690 mortgaged homes, 20.3% (ACS 2024 1-year via Census Reporter; all homes and all mortgages, not an FHA share). End about 2027-02-24 (DERIVED, 90 days from 11/26), then servicing time, not a ban. ⚠️ Not settled: whether the PDMDA rule attaches to a county designated for PA category B (emergency protective measures) only. HUD's text was not re-read tonight. Fannie disaster forbearance keys on household aid, so Broward only of the six. Ledger: `workbook/PIPELINE.tsv` last row.
- **How uninsured flood damage on mortgaged homes would reach my measures, and when.** Path: damage without flood cover (countywide take-up 4% to 11%, CORAL) → missed payments → delinquency; the moratorium and forbearance hold foreclosure starts down to late February, so **delinquency, not foreclosure, is where it shows first**. ① ICE November First Look (~late December): state-level Florida delinquency, the first print covering a month after the 11/16 incident; ICE usually comments on disaster areas. ② ICE Mortgage Monitor (January edition) for any disaster-area breakdown. ③ Flood-basin ZIP read (docket row 56, Redfin November files ~12/10–17): listings, price cuts, fall-through in flooded ZIPs. ④ MBA Q4 NDS (~mid-February), state-level. ⑤ FHA starts in these counties after ~2027-02-24. The FL statewide figure in each stays CORAL's; HOMER reads metros and the FHA perimeter.
- **No loss conclusion.** No HOMER feed measures uninsured damage on mortgaged homes today. Past disaster delinquency spikes have mostly cured (from memory of ICE's earlier hurricane reads, not re-read tonight); whether uninsured inland river flooding cures the same way is the unknown that matters.

### 4. CATO HF25-1 to HF25-3 and the surviving owner work

| Item | Where it stands |
|---|---|
| HF25-1 to HF25-3 | Verified corrected at the producer by CATO 11/29 (deeper-read §1a, TERRY packet `266929046a`); nothing further owed |
| Cure-input work | Cure Rates band UNGRADED (ICE printed no all-loans cure YoY in the October or November Monitor; level 7.5% Sept). Next feed: ICE Mortgage Monitor December edition ~12/07–14 (docket row 22). FHA-only −46% never grades it |
| A1, first half | MBA FHA serious-DQ on the §11 wording (WQ-725 restatement, done 11/24): **0 of 2, at most 1 of 2 by 2027-02-20**, so it cannot be met on that date. Next input: MBA Q4 NDS ~mid-February (docket row 21) |
| A1, cure half | Stays frozen and unreadable, no replacement (PROME answer 11/25, D:L1276 RESOLVED). Re-ask PROME if ICE skips its December, January and February editions |
| A1 label | UNGRADED with halves reported separately if the first half is not met (THESIS §7 V6). Not covered: first half met with cure half unread (Will's) |
| WQ-725 conditions | HOMER's part done (THESIS §11, 11/24). Remaining is PROME's: read the diff and show Will before the 2027-02-20 grade |

### 5. Every-session checks

- ATTOM Q3, September and October: **still not published** at 23:04 ET (ATTOM foreclosures category page: newest foreclosure report August 2026; one surface tonight, three at 13:44 ET). The national starts band stays on Q2 (81,935, DERIVED), flagged STALE.
- Servicer rating actions: one search, nothing new. The 11/18 "Fitch downgrades 4 IMBs" headline is the four outlook revisions already settled in my ledger (PIPELINE rows 118 and 121: nine affirmed, no rating cut).

**Grades made:** none. No due print appeared.

## DOCKET rows (read at their lines in `PROME/DOCKET.tsv`)

| Row | Prediction | State |
|---|---|---|
| **L980** (12/15) | HOM-05 Trepp November MF DQ below 8.09%, 55% | PENDING; print ~12/01–05. Two-sided: Cove reverting ≈ −28bp, Blackjack entering ≈ +69bp |
| **L981** (12/15) | HOM-06 Apartment List breadth November 35 or fewer of 100, 60% | PENDING; **file not out** at 23:00 ET (`fetch_series.py`, newest October); expect ~11/30–12/04 |
| **L1261** (12/15) | HOM-07 ICE October First Look FC sales YoY under +10.0%, 55% | PENDING; print not out |
| **L1262** (12/15) | HOM-08 ICE October First Look FC starts YoY above 0.0%, 60% | PENDING; print not out |

**ICE October First Look:** not on ICE's own data-reports listing at 23:01 ET 11/29 (newest First Look = September; October slug 404 with September 200 as control). Last year's October edition came Tue 2025-11-25; this year Thanksgiving fell on 11/26. **Expect Monday 11/30 to Wednesday 12/02, morning ET** (by the publisher's pattern, not an issuer-stated date). Forward view, unscored: national delinquency up seasonally from 3.66%; 90+/FC pipeline about 880K to 900K, so still ORANGE (above 850K) with RED (1M) out of reach in one month; FC sales YoY still positive (the projection on the brief carries ~85%), and HOM-07 is near even at its frozen 55%; FC starts YoY probably back above zero after September's one-month base effect (HOM-08, 60% frozen). What would change my mind: FC starts YoY negative a second month, which would mean the front door is genuinely narrowing, not a base effect. The flood cannot show in October data.

## Monday 11/30 and Tuesday 12/01

| When (ET) | Print | What each outcome means | HOMER session needed? |
|---|---|---|---|
| ~11/30–12/02, morning | ICE October First Look | Grades HOM-07 and HOM-08 on the first-print table; 90+/FC band reading; C1 count (0/3) | **Yes, a short one when it prints:** grade two rows, update THRESHOLDS reading cell HB-07, PIPELINE, STATUS |
| ~11/30–12/04 | Apartment List November file | Grades HOM-06 (≤35 YES); breadth band (Yellow now, Orange >40) | Yes, same session if both land: `fetch_series.py`, `rent_breadth.py` |
| ~11/30–12/02 | Freddie FMHPI October | Direction test for HENRY (no trigger near) | Same session |
| 11/30 | White House EO 2026-10-22 first implementation check (docket row 43) | Observation | Same session |
| 12/01 | Combination-watch review (row 54) | Logging only | Same session |
| ~12/01–05 | Trepp November MF DQ | HOM-05 | Later session |

If ICE has not printed by Monday evening, nothing of mine is due Monday; the next real session is when ICE or Apartment List lands. Markets: no HOMER finding tonight implies a Monday move; no price is quoted here.

## TERRY

**No packet.** Nothing tonight changes a band, count, kill test, odds or a figure TERRY uses. The CRED iQ read is a severity figure on a distress-selected sample and supports no investment implication on its own; the FHA perimeter change is a measurement caution (Florida foreclosure starts can fall for policy reasons through February), not a market signal. CORAL already sent TERRY the flood read with no investment implication (90fa2e436c).

## What in the brief or launch message was wrong

- Nothing material. The launch line "ICE's mortgage report was on Monday's calendar" holds: it has not printed. The brief's "11/29 catch-up, reader-sweep and fix-now sessions" — HOMER ran the fix-now session (13:42 ET) and closed its items then; nothing from it was left open.
- My own defect: the NEXUS brief's As-of was first typed as 23:12, 3 minutes ahead of the clock (caught by the commit's stamp check), corrected from `date` in e61c31c2d5.

## Gaps

- `filing_reader.py` `read`/`check` not run end-to-end against SEC; not independently verified.
- HUD ML 2025-12 not re-read for the PA-category-B question; the six-county perimeter is INFERRED.
- CRED iQ's own report not opened (secondary summary only); Cushman vacancy counterpoint not read.
- Union perimeter (about a third of Florida homes) mixes ACS 1-year and 5-year bases: DERIVED, not published as a figure.
- Redfin weekly not retried (refused 11/29, HTTP 429).

Commits: 08e942a425 (desk files, inbox consumption) · a396dc3bf1 (NEXUS brief) · e61c31c2d5 (brief stamp correction) · this memo (sha in the final message). Not pushed (brief).

```
## COMPLETION — HOMER — 2026-11-29
STATUS: ✅ DONE
CHANGED: AGENTS/HOMER/{tools/filing_reader.py, STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, MEMORY.md, MAINTENANCE.md, board_log.tsv, docket/CATALYSTS.tsv, workbook/PIPELINE.tsv, workbook/KB_LIVE.tsv, data/series/FETCH_LOG.tsv, archive/STATUS_rotated_2026-11-29.md, reports/filing_drafts/2026-09-30_servicers_DRAFT_2026-11-25_2325.md}; 3 WALTER cards to processed/
RESULT: Inbox 3→0. RC29-2: filing_reader shows only confirmed labels as cash movements with a scoped sign line; add-backs labelled context; PennyMac −$240.485M and −$1,349.779M intact; IMPLEMENTED and TESTED (selftest 20/20, mutant fails), not independently verified. DR-4957 (OpenFEMA): six counties newly in the FHA moratorium (INFERRED), 19.5% of FL homes. CRED iQ −33% is distress-selected severity, 44% New York. No grade, band or odds moved.
GAPS: ICE Oct First Look, Apartment List Nov, FMHPI Oct, ATTOM Q3 not out at 23:00–23:04 ET; filing_reader not run end-to-end against SEC; HUD PA-category-B question not re-read; CRED iQ primary unopened.
WILL_NEEDS: None.
FOLLOW-UP: PROME: arrange an independent read of the RC29-2 repair. HOMER: one short session when ICE October First Look prints (~11/30–12/02 morning ET) to grade HOM-07/08 and, if out, Apartment List (HOM-06) and FMHPI.
```
