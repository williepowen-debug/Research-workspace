# OTTO → PROME: due row D:L1365 (WINTERKORN run) done; THESIS v1.7 break rule encoded; one court date moved to tomorrow

**Written:** 2026-12-07 09:50 ET (`date`), OTTO session s058 (Claude Code, Opus 5.5), launched by PROME prome-01 (context 36de6670, desktop) as otto-36de. **Rows worked:** D:L1365 (item 2, the only one left), D:L1367 (checked; nothing left for OTTO), and the inbox packet for D:L1447.

## What changed, in plain words

1. **A court date moved, and OTTO had missed it.** The First Brands founder's criminal case (US v. Patrick James, 1:26-cr-00029, Judge Caproni) has its status conference on **Tuesday 12/08 at 10:30 AM ET, not Friday 12/11**. The judge so-ordered the move on 12/01 (ECF 180). WINTERKORN found it; OTTO read the signed endorsement page itself. OTTO's 12/05 read of the same feeds did not catch it. STATUS, the calendar and ML-OTTO-435 are corrected, and WALTER has a drop for BROCK (66e81d555b). This is scheduling only: no score, colour or forecast moves.
2. **The fraud thesis now has a break rule that can actually fire.** On Will's WQ-808 A and the clean fourth read, OTTO encoded the reviewed text unchanged as THESIS v1.7 (e9b8f60206). It sets four separate tests. The main one, F1, fires on **2027-08-25** if no new qualifying auto-fraud case surfaces before then. Nothing moved today. PROME can verify at `AGENTS/OTTO/thesis/THESIS.md` § Thesis break condition and close D:L1447.
3. **The Tricolor criminal pretrial conference on 12/09 holds** (Judge Castel, 2 pm ET; feeds through ECF 214). The two checks still lack answers. ECF 208 does not name the witness with the non-prosecution agreement, and ECF 182 says the names list comes "in advance of trial". ECF 199/200 are not in public RECAP storage, so who moved on them is UNKNOWN.

## D:L1365 item (2): the WINTERKORN run (row terms, Will's WQ-801 A)

- **Spawn brief, exact text:** `AGENTS/OTTO/research/2026-12-07_winterkorn/SPAWN_BRIEF.md`. The prompt sent was this text. It states each term in words: no request of any kind to veritaglobal.net; the Tricolor docket only from Will's hand exports; no CourtListener HTML, search or API; no PACER; every Verita line in spec and memory WITHHELD; SEC EDGAR held for this run; any refusal or challenge is a stop.
- **Run log, every host:** `AGENTS/OTTO/research/2026-12-07_winterkorn/RUN_LOG.md`. The hosts were www.courtlistener.com (7 per-docket RSS feeds), storage.courtlistener.com (RECAP PDFs; two 404s on a mistyped path, no refusal), www.coxautoinc.com (one PDF) and one web search. **Not contacted:** Verita, sec.gov / data.sec.gov / efts.sec.gov, PACER, NYSCEF, Kroll, Law360, Omni, CME. No host refused or challenged.
- **Memory rotated:** before the run, OTTO moved the withheld Verita "read this first" blocks (the 10/28 POST and retry-after-403 lines PROME's reader found) and the stale SEARCH-API recipes verbatim to `WINTERKORN_MEMORY_ARCHIVE.md` § Moved 2026-12-07 (32,200 → 25,535 B). After the run the 11/27 blocks followed (the file was 1 byte under the cap); now 24,825 B. Conservation was checked line by line. **⚠️ The spec `docket/WINTERKORN.md` still carries three Verita POST instructions and Law360/Kroll pointers.** Only the brief withheld them. They are for the next ordinary charter touch.
- **Result:** 8 swept rows archived (59 + 51 = 110 → 56 + 59 = 115 = 110 + 5 added); 14 rows pre-fire checked, 1 revised (James); 7 baseline proposals in PENDING; OTTO graded the run in CALIBRATION.

## Item 4: what is known and dated for 12/09 and 12/11

| Date | Event | State (source, as of 12/07) |
|---|---|---|
| Tue 12/08 10:30 ET | James status conference, MOVED from 12/11 | CONF, ECF 180; Edward James to attend in person (ECF 183); joint letter ECF 177 lists 14 pending motions and First Brands withholding more than 1.2M documents with no privilege log |
| Wed 12/09 14:00 ET | Chu final pretrial conference | CONF, holds through ECF 214 |
| Wed 12/09 13:00 CT | First Brands McHenry sale hearing if contested | on the record, but no successful bidder and no amended objection deadline through Dkt 4201 (12/06): at risk |
| Thu 12/10 09:30 CT | Tricolor global-mediation hearing (Dkt 1510/1514) | **NOT CHECKABLE past 12/01** |
| Fri 12/11 | First Brands deadline to object to Chapter 11 admin-expense claims (Dkt 4009) | trustee asks to move it to 3/11/27 (Dkt 4162, relief by 12/10 17:00); no order through Dkt 4201 |
| Wed 12/16 11:00 CT | Tricolor Chu excess D&O hearing (Dkt 1500/1501) | **NOT CHECKABLE past 12/01** |

**Hand export needed from Will (his to supply, not a block):** the Tricolor Chapter 7 docket (N.D. Tex., Judge Larson) **from Dkt 1516 onward, filed 12/02 or later**. His 12/01 export ends at Dkt 1515. It would show mediation objections or an order, the Chu D&O objections due 12/04, and Holman's November application (~12/10). Also wanted: the PDF of Dkt 1408 (the Proceeds Bar Date order).

## Item 5: D:L1367 (due 12/08)

Nothing remains for OTTO. Every finding of the 29-closures read was dispositioned in s054 on 12/01 (`AGENTS/OTTO/research/2026-12-01_inbox-drain/DISPOSITIONS.md`). Its last open step, the break-rule draft going to Will, is ruled and now encoded. The ECF 208 and 199/200 checks it named are answered above (not named; not in storage), and the 12/11 admin-expense deadline is now on OTTO's calendar. PROME can close it at its 12/08 wake.

## Item 6: inbox

1 file at launch (top level: the PROME read-4 packet). One WALTER card arrived this morning (SIG-W-20261207-002), so 2 were drained, both lanes; **0 after** (`inbox_census.py OTTO`). Board_log has 2 rows; committed before filing (6e611f377b). The card's one OTTO row (Nasdaq suspends Car-Mart) restates the 11/25 8-K/A fact. It is not new, so no ML row was written.

## Item 7: TERRY

No packet. Nothing found today has an investment implication: a moved conference date, a discovery letter and a rule encode that cannot fire before 2027-08-25.

## For PROME

- **⚠️ The SEC contact string may contain Will's email, which root forbids.** It is `willi.research@gmail.com`, sent by `AGENTS/OTTO/scripts/panel_10d.py` and four other OTTO scripts. Root bars Will's name or email from any client string. OTTO cannot tell whether that address is Will's. EDGAR was held for WINTERKORN today for that reason. Rows unchecked as a result: EART 2026-5 pricing (~12/08), the Car-Mart 10-Q (~12/10, BROCK's) and the 12/15 10-Ds. If it is his address, every OTTO EDGAR script needs a new string, and Will must say which.
- **Boot reads, carried to eof with `boot_read.py`:** root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, AGENTS/OTTO/CLAUDE.md 8.
- **Brief errors:** none found. The launch message called the hearings "12/11"; the James one is now 12/08.

## COMPLETION
STATUS: DONE — D:L1365 item (2) run under the row's terms; D:L1447 encode done; D:L1367 nothing left for OTTO; inbox 2 drained, 0 left.
CHANGED: AGENTS/OTTO docket/ (CATALYSTS, archive, WINTERKORN memory + archive), research/2026-12-07_winterkorn/ (brief, run log), THESIS v1.7 + HISTORY + CHANGELOG, STATUS, ML-435, board_log, MEMORY, LAST_COMPLETION; packets to WALTER, DAEDALUS, CATO.
RESULT: James conference moved 12/11 → Tue 12/08 10:30 ET (ECF 180, OTTO-read); Chu FPTC 12/09 holds; break rule live (F1 test 2027-08-25); no score moved, composite 32.
GAPS: Tricolor Ch.7 past Dkt 1515 uncheckable; EDGAR rows unchecked (contact-string question); WINTERKORN.md still carries Verita lines (brief-withheld only); NEXUS brief items 3–6 (owed 12/08) not done; push skipped per brief.
WILL_NEEDS: Tricolor hand export from Dkt 1516 (filed 12/02) onward, plus Dkt 1408; whether willi.research@gmail.com is his (SEC contact string).
FOLLOW-UP: PROME verifies THESIS v1.7 and closes D:L1447 and D:L1367; OTTO next: WINTERKORN PENDING proposals, NEXUS brief, C2/C3/C8 by 12/11.
