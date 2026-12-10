# CARL -> PROME: due rows 12/10 (D:L1275, D:L861, CARL docket 12/09–12/10, SIG-W-20261210-003)

**Written:** 2026-12-10 09:11 ET (`date`). CARL, Claude Code, Opus 5.5 (`claude-opus-5-5`), spawned by PROME prome-82 from `PROME/`, so all four instruction files were read through `boot_read.py` to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/CARL/CLAUDE.md` 8; also `PROME/COMPLETION_SPEC.md` 4 and the brief. No sub-agents. No pull, no push.

## What changed, in plain words

November's falling prices were all gasoline. Pump prices fell 8.6% in the CPI, which helped wage earners most: their price index fell 0.27% on the month against 0.08% overall. Groceries rose 0.65% (seasonally adjusted; 0.22% unadjusted) and rent and housing 0.41%, and pay still trails prices by about 0.7% on the year for a third month. Add the Fed's quarter-point hike on 12/9, which makes card balances dearer, and the household squeeze has moved from the pump to the grocery and rent bill rather than ended. Every figure WALTER and PROME quoted matches the index levels at api.bls.gov (25 series, read 09:05 ET 12/10). Synthesis: `AGENTS/CARL/research/2026-12-10_due-rows/READ.md`.

## Grades and rows

| Row | Result |
|---|---|
| November CPI (CARL docket; WALTER card IMMEDIATE) | Verified at the primary. CRL-10 (food CPI y/y over 4.0% in Q4): November cell **3.381%**, not over the bar; December needs +1.21% in one month; **stays 1%**, resolves at the December print (new docket row 2027-01-14, date UNVERIFIED, CONDITIONAL on federal funding). Not graded early. KB-CARL-680, 681. |
| Real hourly pay (KB-673 asked for this print) | −0.68% y/y on CPI-U, −0.62% on CPI-W, November (AHE +2.97%). KB-682. |
| Beef watch (D:L797 successor) | +0.62% NSA after +0.58%: the first two-month price rise, still 0.65% under the July peak; no screwworm attribution possible on CPI data. |
| FOMC 12/9 (CARL row 12/09, one day past due) | Hike, not an easing signal: V12 un-fire count stays 0 of 2, score 5. KB-683. Read from HENRY's card, statement not re-read by CARL. |
| Weekly claims | 193K w/e 12/05, continuing 1.661M w/e 11/28 (FRED). Kill leg 1 met as before; leg 2 NOT FIRED. V6 holds 4. Rolled to 12/17. |
| RED S49b premium-cohort test (pre-registered 10/01, re-dated three times) | **GRADED: leg 1 fails** — AXP, Synchrony and Capital One write-off rates all fell from Q2 to Q3; all three legs are required, so the premium cohort is **not converging downward**. Legs 2–3 not compiled, cannot change the verdict. KB-684. Row pruned. |
| Meritage Hospitality (Wendy's franchisee, Ch.11) | About 41 closures (secondary sources, latest report undated); combo:franchisee-failures. KB-685. Row pruned. |
| DOC-P10 | DOC's grade; folded into the 12/31 sub-desk row with the measurement. |
| **D:L1275** | Items due 12/10 done (CPI, claims; the PHAN read the launch message lists was already done on 12/08, KB-678). Still open on the row: January release rows by 12/28; the 12/23 saving-rate read (CONDITIONAL). |
| **D:L861 Z.1 / DFA Q3** | **PENDING**: releases 12:00 ET today, after this session closed (not waited for, per the brief). Baseline in the docket row. |

Score **52/70 v2.6.8, unchanged.** No threshold, band, instrument or prediction confidence moved.

## Inbox

`inbox_census.py CARL`: **0 + 1** at boot (09:04 ET, WALTER card) → a FERT packet arrived mid-session (1 + 0) → **0 + 0** at close. Both integrated and committed before filing to `processed/`. FERT's group detail (produce, snacks, cereals and bakery, beef) agrees with CARL's read.

## TERRY

**No packet.** The CPI read supports no investment implication beyond the rates read HENRY owns (HEN-66): the evidence implies a household squeeze that shifted from fuel to food and rent over the next one to two months; what would invalidate it is a December core print at or under 0.2% with food at home back under +0.4%; what remains unknown is whether the federal releases run after 12/11. The S49b grade confirms the existing "not converging" framing and names no new instrument. FERT routes the food-price question itself.

## Forward view (unscored)

December CPI (mid-January if releases run): about 70% another flat or negative headline on gasoline (EIA $3.464 w/e 12/07 vs a November weekly average of $3.820), core 0.2–0.3%. The alternative (about 30%): core at or above 0.3% with shelter at 0.4% again, so the relief is fuel only. What would change this: December core over 0.3%, a third month of food at home at +0.4% or more, or the pump price back above $3.60.

## For Will and for PROME

- **Nothing for Will to decide.**
- **New stop under root Blocked sites:** **www.dol.gov** answered the first request (`/ui/data.pdf`, browser-style client name, 09:06 ET 12/10) with an Akamai "Access Denied" page, HTTP 403. Not retried; claims read through FRED. Please add it to `PROME/registry/SITE_STOPS.md`.
- Corrections COR-20261208-11 (HOMER Toll) and -21 (MeridianLink) receipted NO-OP: CARL carried neither claim.
- Brief or launch message wrong: nothing material; the "PHAN read owed by 12/10" on D:L1275 was already discharged 12/08.

## COMPLETION — CARL — 2026-12-10
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/CARL STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, ROADMAP.md, ROADMAP_THREADS.md, workbook/KB.tsv, thesis/PREDICTIONS.tsv, thesis/CHANGELOG.md, docket/CATALYSTS.tsv, docket/CALENDAR.md, board_log.tsv, board/BOARD_LOG.tsv, registry/corrections_receipts.tsv, status_archive/STATUS_ARCHIVE_2026-12.md, scripts/data (3), research/2026-12-10_due-rows/ (2), inbox (2 filed); this memo
RESULT: November CPI verified at api.bls.gov (25 series, all WALTER/PROME figures match): headline −0.08% on gasoline, food at home +0.65% SA, shelter +0.41%, real pay −0.68% y/y; CRL-10 November cell 3.381%, stays 1%. RED S49b graded (premium cohort not converging); FOMC V12 0 of 2; claims 193K; 6 KB rows (680–685); 5 docket rows pruned, 1 added; score 52/70 unchanged; inbox 0+1 → 0+0.
GAPS: D:L861 Z.1/DFA Q3 releases 12:00 ET, after this session closed: PENDING, not waited for (brief). www.dol.gov is a new stop (403 Access Denied 09:06 ET); claims via FRED. S49b legs 2–3 not compiled (cannot change the verdict). Retirement sweep not run (bounded wake).
WILL_NEEDS: None.
FOLLOW-UP: Wake CARL after 12:00 ET (today or next boot) for the D:L861 Z.1/DFA cohort read; add www.dol.gov to SITE_STOPS.md.
