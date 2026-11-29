# LIQUID fix-now session, 2026-11-29: LIQ-04 coverage, Test B grade, owed-list repairs

**Written:** 2026-11-29 13:38 ET, LIQUID (Claude Code, Opus 5.5, desktop; spawned by PROME prome-9b under Will's 13:29 ET "go"). Brief: `PROME/reports/2026-11-29_fix-now-waves/BRIEF.md`. List: `inbox/processed/2026-11-29_from-PROME_reader-sweep-unfinished-and-old-data.md`. No threshold, gate letter, band, instrument, forecast or resolver changed.

## 1. LIQ-04 source-coverage reconciliation (the 10/30 row)

**Question as registered (unchanged):** in at least one calendar month July to December 2026, the US BSL new-issue CLO AAA monthly average exceeds SOFR+150 bp. Forecast as made 25% (7/1), resolver LIQUID, verifier RED, Kernel question `Q-01a044fc-e591-73e8-a74d-2f675abc09a0`, `closes_at` 2027-02-15. The letter names the PitchBook LCD monthly-average basis; the Kernel companion (`workbook/LIQ-04_KERNEL_NATIVE_COMPANION.json`) accepts "a published monthly average" and sets a negative-search procedure with an EDGAR fallback.

**Coverage found 11/29 (pages read through a fetch agent, 11/29 13:3x ET):**

| Month | US new-issue BSL AAA average | Stated basis | Source (as published) | Read? | vs 150 |
|---|---|---|---|---|---|
| July | 124 bp | "unchanged from July" in the August brief | Trepp, via CRE Daily 9/17 | read (implied figure) | 26 below |
| August | 124 bp | "US new-issue BSL AAA spreads averaged 124 basis points" | Trepp, via CRE Daily 9/17 ("US CLO Issuance Slips to $43.8B in August") | read | 26 below |
| September | 122 bp | "U.S. new-issue AAA tranches priced at an average of 122 basis points over benchmark"; the sentence does not say BSL, the chart is titled "AAA Spreads, New Issue BSL" | Trepp (issuance attributed to Trepp; spread source not named), via CRE Daily 10/14 | read | 28 below |
| October | 121 bp (122 ex eight deals priced under 100 bp) | "New-issue AAA spreads on broadly syndicated loan deals tightened again, with U.S. deals averaging 121 basis points" | Trepp, via CRE Daily 11/17 ("U.S. CLO Issuance Slips to $40.3B as European Resets Surge") | read | 29 below |
| November | not yet published | — | Trepp monthly snapshot expected about mid-December | — | — |
| December | not yet published | — | about mid-January | — | — |

**What coverage does not exist:** no PitchBook LCD monthly figure for any month (the August 27 check found the LCD series not retrievable as a series; not re-tried today); the LCD public article stream was not searched month by month; Aristotle Pacific CLOIE not read; the VanEck Q3 recap appeared only in a search summary (an index-level spread, not a new-issue monthly average, so non-qualifying); the EDGAR fallback construction was not run. S&P Market Intelligence's October recap refused the fetch (HTTP 403).

**What this means (my reading, not a grade):** four of six months are covered by a published monthly average, every one 26 to 29 bp below the line, and the October figure moved tighter while HY OAS widened to its 2026 high (377 [11/25], first-published). The senior BSL benchmark stayed calm through the HY repricing, the same within-AAA split as LIQ-03 (KB-LIQ-065). A YES would need November or December to average above 150, about +30 bp in one month on a series that has moved 1 to 3 bp a month since July. **Whether a Trepp average satisfies the letter's "PitchBook LCD monthly-average basis" is the resolver decision at the grade, not made here;** the forecast as made, its resolver and the Kernel record are unchanged. Grade owed after the December figure publishes (about mid-January; `closes_at` 2027-02-15).

**Tradeability:** no TERRY packet. The coverage confirms the existing read (senior structured funding open, repricing concentrated below AAA) and no position or card keys on LIQ-04.

## 2. DECOUPLING Test B (due 8/24) and Test C (due 8/26)

**Test B GRADED 11/29 by its written mechanical rule** (`workbook/DECOUPLING_TESTS_VIX_HY_2026-08-10.md` § Test B; window 8/11 to 8/24):

| Leg | Line | Window readings | Result |
|---|---|---|---|
| VIX (raw close, yfinance `auto_adjust=False`, pulled 11/29) | at or under 14.77 | 15.28 [8/11], **14.55 [8/12], 14.63 [8/13], 14.25 [8/14]**, 15.19, 15.84, 14.89, 16.01, 15.13 [8/21], 15.85 [8/24] | FIRED |
| HY OAS (FRED `BAMLH0A0HYM2`, first-published, `fetch.fred_fetch_vintage` 11/29, no missing dates) | at or under 265 | 272 [8/11], 271, 271, **267 [8/14]**, 270, 275, 273, 275 [8/20], 270 [8/21], 269 [8/24] | NOT FIRED |

Verdict **DECOUPLING-TOWARD-VOL** (VIX leg fires, HY leg does not; HY stalled at 267 and reversed), the same as the 8/23 provisional read. The battery was registered "act on none" (Will, 8/10); no consequence follows. The "T4" label the 11/04 audit pairs with Test B is taken as this test on that audit's own pairing (INFERRED).

**Test C stays OPEN and overdue.** No instrument was named inside the 8/11 to 8/26 window. Choosing between the NO-DATA branch and a graded read needs a look-back over that window for a qualifying AI-infrastructure credit print, which is new work outside today's limits; PROME decides (DOCKET L19).

## 3. Other rows

| Row | Disposition | Evidence |
|---|---|---|
| Brazil buyback settlement and retained LFT (10/27) | CANNOT FIX TODAY | Tesouro official results files (`sisweb.tesouro.gov.br/.../historico-leiloes-2026.xlsx`, `-todos.xls`, linked from the Tesouro Transparente dataset) returned HTTP 500 at 11/29 13:3x ET; one web search found no settlement record. Retry on a weekday. |
| October HY issuance subtotal (~11/2) | CLOSED UNMEASURED | 11/29 search (Octus weeklies, White & Case) found no published October monthly total; SIFMA's HY workbook sits behind a contact form (an external send, ask-first). The freeze test (DOCKET L1257) reads issuance deal by deal and does not need the subtotal. |
| ICI money-fund coverage line | REFRESHED | ICI weekly release 11/25, week ended Tue 11/24: total $7,978.93B (+$2.49B), government $6,593.40B (+$5.01B), prime $1,224.13B (−$2.25B), tax-exempt $161.40B. Read through a fetch agent whose summary was model-generated past the page cut, so the figures are UNVERIFIED verbatim; the three categories sum exactly to the total and retail plus institutional to within $0.01B. A coverage line, in no gate. |
| Dealer positions date | CORRECTED | STATUS §5 said "measured through October 28"; the 076 review (`research/2026-11-20_gate076-review/REPORT.md`) read NY Fed dealer positions as-of 11/11. |
| Secondary credit $50M on the 11/25 H.4.1 | NOTED | United Fidelity Bank, fsb failed Fri 11/27 (WALTER SIG-W-20261127-020, FDIC primary). The Fed does not name discount-window borrowers until about two years later; any link between that bank and the 11/25 secondary-credit draw is INFERRED, not established. |
