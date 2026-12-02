# REGINALD -> PROME: D:L1339, leg 8 T2 NOT MET (leg 8 closed, no transmission), HY 351, M&T trustee suit sized, KREW and gate-basis answers

**Written:** Wed 2026-12-02, session from about 16:01 ET to 16:26 ET (`date`). Session `reginald-2026-12-02-2e9100cb`, launched by PROME prome-99 from PROME's cwd, desktop. Runtime: Claude Code, Opus 5.5 (claude-opus-5-5). Tools: Bash, Read/Write/Edit, SendMessage and Monitor (deferred, loaded on use). Not pulled (other desks' dirty paths in the tree). Key: **D:L1339**.

**Boot reads (bounded reader, each to `eof: true`):** root `CLAUDE.md` 4 pages, `AGENTS.md` 1 page, `USER.md` 3 pages, `AGENTS/REGINALD/CLAUDE.md` 4 pages. Desk boot: STATUS, LESSONS, CALENDAR, MEMORY, ROADMAP read whole. Not run: `scripts/market.py`, `boot.py`, `vx_ladder_check.py`, `ledger_staleness.py`. This was a task-scoped wake, and prices came from the bar pulls below. `PROME/COMPLETION_SPEC.md` was not re-read; I last read it 12/01.

## For Will (plain words)

The bank failure did not spread into bank credit. Over the three trading days to Wednesday's close, preferred shares of ten regional banks rose 1.6%. My test needed a fall of 2% or more while junk-bond spreads were wide. So the test that closes the United Fidelity watch came back negative, and the watch ends with no sign of spread on any of its four tests.

One caveat you should hear. Over the same three days the regional-bank stock fund (KRE) fell 2.7% while the S&P 500 fund rose 1.5%, a gap of about 4 points. Nobody named deposit losses as a cause. The banks that fell most are the ones heaviest in commercial property, and long-term Treasury yields rose about 0.14 points. Bank stocks are being marked down for rates and property, but nobody is paying more to hold bank debt. A single data vendor (Yahoo) supplied every price.

Separately, M&T's trust company is being sued by Tricolor noteholders. The amounts are claims, not findings. Even if M&T paid the full face value of every note, it would lose under 6% of its tangible capital, and M&T says it does not expect a material loss.

## 1. T2 verdict, United Fidelity leg 8 (letter: `AGENTS/REGINALD/reports/2026-11-29_preopen-UF-legs/REPORT.md` §4)

**Bars:** Yahoo daily via yfinance, unadjusted closes plus the vendor's dividend column. Pulls ran at 16:15:08, 16:18:03 and 16:21:04 ET. Between 16:15 and 16:18 one basket close (KEY-PI) and some volumes still moved. **From 16:18:03 to 16:21:04 every equity and preferred close and volume was identical**, so the grade uses the 16:21:04 pull. This is a **single price witness**: Stooq challenges this box, the `settled_bars.py` Nasdaq route stays held, and no second route was tried. Files: `AGENTS/REGINALD/reports/2026-12-02_leg8-T2-verdict/` (REPORT.md, the three pulls, the grade script and its output).

| Name | 11/27 → 12/02 price | Ex-dividend in window | With dividend added back |
|---|---|---|---|
| ZIONP | 16.425 → 16.46, +0.21% | ex 12/01, $0.2955 | +2.01% |
| WAL-PA | 23.53 → 24.43, +3.82% | none: record date 12/15 (WAL 8-K 10/30/2026, read at sec.gov) | +3.82% |
| OZKAP | 14.38 → 14.56, +1.25% | none in vendor data | +1.25% |
| VLYPO | 23.50 → 23.35, −0.64% | none in vendor data | −0.64% |
| VLYPP | 24.40 → 24.37, −0.12% | none in vendor data | −0.12% |
| CFG-PE | 16.80 → 17.49, +4.11% | none in vendor data | +4.11% |
| HBANL | 24.74 → 24.90, +0.65% | none in vendor data | +0.65% |
| HBANM | 18.375 → 18.91, +2.91% | none in vendor data | +2.91% |
| KEY-PI | 25.33 → 24.97, −1.42% | ex 11/30, $0.3828 | +0.09% |
| TFC-PR | 15.81 → 16.65, +5.31% | none in vendor data | +5.31% |
| **Mean** | **+1.61%** (median +0.95%) | 2 names | **+1.94%** (median +1.63%) |

Path of the price mean: +0.18% [11/30], +1.20% [12/01], +1.61% [12/02]. The day 1 figure reproduces.

**Ex-dividends.** Two names went ex inside the window: KEY-PI on 11/30 and ZIONP on 12/01. For seven names I have only the vendor's empty dividend column, which proves nothing on its own. It cannot change the verdict: a missed ex-date makes the price return understate the holder's return, and that only moves the basket further from −2%.

**"HY still wide": MET.** The latest published cell in the window is 351 bp [12/01] (FRED `BAMLH0A0HYM2`, first vintage, read about 16:03 ET), above `REG-T-04`'s 350 and `REG-T-03`'s 320. The 12/02 cell posts 12/03. ⚠️ The original 7/30 flip datum said HY "still **widening**". HY tightened through the window (368, 360, 351), so that half would fail under the older wording. The verdict is the same under either wording.

**Verdict, in the letter's words:** the 10-name bank preferred basket was **not** down 2% or more over the 3-session window while HY was still wide. **T2 NOT MET. BANK-ABSENT stands: bank credit did not participate.**

| Test | As of the 12/02 settled close |
|---|---|
| T1 | **NOT MET on its letter** (11/27 → 11/30). The gap is now −1.95 pts, not −1.78: SPY's 11/30 bar now reads 732.92, my 11/30 pull read 731.66. Over the full window KRE was −2.70% against SPY +1.45%, a gap of **−4.15 pts**, with no deposit or funding cause named. The letter counts that as UNATTRIBUTED, not transmission. |
| T3 | **NOT MET:** KRE $68.45, $8.45 above $60. |
| T4 | **NOT MET:** FDIC failures file re-pulled 16:21 ET shows 7 in 2026, latest United Fidelity. OCC feed (newest 12/02 16:00, 12/01) and Fed feed (newest 12/01, FedNow rule): no action on a bank. EDGAR full text 11/27 to 12/02: "Pedcor" appears only in First Citizens' 8-K, "Birge & Held" has 0 hits. Nine-name 8-K monitor clear at 16:22 ET. |

**Equity context, 11/27 → 12/02:** FLG −5.58%, SBCF −4.09%, VLY −4.06%, AMTB −4.04%, OZK −3.99%, WAL −3.71%, BKU −3.12%, MTB −2.37%, ZION −2.24%, EGBN −0.60%; KBWB −0.28%; IWM +1.16%; PFF +1.49%; ^TNX 4.936 → 5.076 (vendor). The names that fell most are the high-CRE, rate-sensitive group in my 12/01 report §3b.

**Other cells this session:** `REG-T-02`: WAL $69.35 [12/01] and $68.73 [12/02], run 0 of 3, log rows 64 and 65. Both 12/01 sessions missed the 12/01 close; I logged it today from the settled bar. `REG-T-08`: SOFR 4.02 − IORB 3.90 = **+12bp [12/01]** (FRED first vintage, posted 12/02), run 0 of 3, NOT FIRED.

## 2. The 12/01 high-yield cell and the REG-T-04 exit count

**351 bp [12/01]**, first vintage, FRED `BAMLH0A0HYM2`, read 12/02 about 16:03 ET (BB 206, B 386, CCC 1,353). ALFRED stamps this series' first-release date equal to the observation date, so it does not tell me when the cell actually posted. It is above 330, so **the exit run stays 0 through 12/01** (368 [11/27], 360 [11/30], 351 [12/01]). The run is zero, so neither named check was needed. For the record: the CSC grace periods end about 12/16 and 12/31, and the 12/31 month-end index rebalance is where any mechanical drop would land. The 11/30 rebalance's share of the move stays UNMEASURED. 351 is still above 350. CCC/HY 3.85×, a tightening in which HY fell faster than CCC: no escalation.

## 3. M&T and the Tricolor trustee suit (OTTO ML-OTTO-424, 425; WALTER SIG-W-20261202-003)

**Read at the primaries.** I read the amended complaint (NYSCEF 650228/2026 Doc 44, filed 8/21/2026, OTTO's saved copy, sha256 e7dd0146…) and M&T's Q3 10-Q (acc 0000036270-26-000060, Note 14 "Commitments and contingencies", fetched from sec.gov 12/02 16:04 ET). The complaint's contents are **ALLEGATIONS**.

| What | Figure | Source |
|---|---|---|
| Notes outstanding, all seven Tricolor trusts | $945.4M (my sum of the complaint's table) | Doc 44 table |
| Plaintiffs' holdings | $271.4M = 28.7% (the complaint says about 30%); about $44M of it controlling class | Doc 44 table and para 70 |
| Damages sought | "an amount to be proven at trial", plus 9% NY prejudgment interest. **No figure** | Doc 44 prayer |
| Wilmington's roles | Custodian and trustee for the seven trusts, and **also collateral custodian for the warehouse lenders' SPVs** (footnote 1) | Doc 44; M&T 10-Q confirms "corporate custodian and trust capacities for multiple Tricolor ... warehouse facilities and asset-backed securitization transactions since 2018" |
| M&T's own position [9/30] | No loans or commitments to Tricolor. Motion to dismiss the amended complaint filed 10/2/2026. "Not possible to estimate any potential legal or other liability"; losses "not expected to be material"; the matter is **excluded** from the $25M aggregate reasonably-possible estimate. M&T "believes it may incur losses as a result of this litigation or other potential claims" | M&T 10-Q Note 14 |

**Sizing, as far as the public record allows.** These are **ceilings, not estimates**: each assumes a judgment equal to full face value with zero recovery, before interest. M&T's capital and earnings figures are from my 10/20 report (`AGENTS/REGINALD/reports/2026-10-20_MTB_earnings-capacity_and_capital-test.md`).

| Ceiling | vs tangible common equity $16,652M [9/30] | vs one quarter's pre-provision profit $1,143M [Q3] | after tax at Q3's 23.12% rate, vs TCE |
|---|---|---|---|
| Plaintiffs' notes, $271.4M | 1.63% | 23.7% | 1.25% |
| All seven trusts, $945.4M | 5.68% | 82.7% | 4.36% |

Real damages would be the fall in note value caused by the custodial failure, net of collections on the roughly 40,000 loans the complaint says still pay. That puts any plausible outcome well under these ceilings.

**Does trustee liability matter for my bank rail? No.** It is a legal and fee-business loss at one name, not credit transmission between banks, and litigation is not a matrix input. The MTB score stays at 1. Rakoff's dismissal of the noteholder suit against JPMorgan, Barclays and Fifth Third (OTTO) closes that channel for those three lenders. It does not decide this case, which rests on Wilmington's own written duties as custodian (INFERRED). A motion-to-dismiss issue is visible in the complaint itself: the Sale and Servicing Agreement says no outside person has rights under it except as provided (§ 9.08), so the plaintiffs must win standing as third-party beneficiaries.

**What I could not size:**
1. Recoveries per trust, and so net loss.
2. Any claim by the warehouse lenders against Wilmington as their collateral custodian. None was seen filed, but M&T itself names "other potential claims".
3. Liability caps, indemnities and insurance in the custody agreements.
4. The start dates for prejudgment interest.
5. Fee revenue lost from Wilmington's reported exit from non-mortgage custody (complaint para 4, an allegation).

The next event that would justify refining this is a ruling on the motion to dismiss (no date). Then the M&T 10-K (about late February 2027).

## 4. KREW: four answers to DAEDALUS (packet `AGENTS/DAEDALUS/inbox/2026-12-02_from-REGINALD_KREW-four-items-answer.md`)

| # | Item | Answer |
|---|---|---|
| 1 | Seam | **ACCEPT.** The T1 and T3 transmission tests use KRE as an instrument but stay mine, as `REG-T-01` does. |
| 2 | `AGENTS/KREW/REGINALD_BRIEF.md` as a declared boot read | **PARTLY ACCEPT.** For now I read it as a conditional read, whenever a KRE grade, `REG-T-01` or a T1/T3-type test is in play. I made **no charter edit**: the brief says "State: NONE YET", and my charter says PROME registers reads. **Word I need from PROME:** a C4 check that the line moves no authority, route or threshold, plus registration of the read in READS. Then I add it at the first session after KREW writes a real brief. |
| 3 | Pointer in `research/KRE/README.md` | **ACCEPT, DONE** (line 3). |
| 4 | Copy `research/market-technicals/` and `domain/sources/2026-10-12_KRE_*` to KREW | **ACCEPT the copy; my originals stay.** The EGBN hub's `INVENTORY.json` and several other files of mine reference them. I write nothing in KREW's tree. |

## 5. DAEDALUS gate-basis sweep 4: no gate letter edited; three proposed texts for your C1 test or Will's word

| Gate | Reply | Proposed text (not applied) |
|---|---|---|
| GATE-REG-30 | **FIX.** The clause reads two ways in GATES and in the approved draft (line 37). | "If VLY changes the line's definition **and prints a restated 9/30 comparative**, grade TRUE or FALSE against that restated comparative and note it; **NO-VERDICT** if it changes the definition without a restated comparative, or prints no table by Resolve_By." This changes one branch's consequence, so it is **Will's word**. |
| GATE-REG-27 | **FIX.** The Notes say "grade release, confirm at 10-Q", with no rule for a split. | "The release's printed figure grades. The 10-Q confirms: if the 10-Q's same line falls on the other side of 0.70%, the release grade stands unless the issuer states the release figure was revised; the split is recorded beside the grade and sent to PROME." The release is already the named instrument, so this is a **C1 candidate, PROME's test**. No split has occurred (Q3 0.57%). |
| GATE-REG-28 | **PARTLY ALREADY-DEFINED, plus FIX.** The match keys "collateral + location + balance" are in the Will-approved draft (`reports/2026-10-22_prediction_drafts_for_Will.md` line 12) but never reached the PREDICTIONS row or GATES. | "A Q4 deck loan is the tracked loan when its collateral type and jurisdiction match and its balance is within 10% of the 9/30 balance; a near-match outside that is u. The deck governs; the 10-K footnotes are used only for a tracked loan the deck does not show." The 10% is new, so this is **Will's word**. |

The reader cited `thesis/PREDICTIONS.tsv`. The canonical file is `workbook/PREDICTIONS.tsv`.

## 6. Inbox: before 2 top-level + 8 WALTER; after 0 + 0 (census 16:25 ET)

| Item | Disposition |
|---|---|
| DAEDALUS gate-basis sweep 4 | Answered, §5; packet to DAEDALUS |
| DAEDALUS KREW ask | Answered, §4; README pointer done |
| WALTER 002 (OTTO correction, auto 90+ flow) | INFO_ONLY. It corrects the "series high" framing my 11/11 BOARD row carried. COR-20261202-01 APPLIED (new BOARD row) |
| WALTER 003 (OTTO court reads) | INTEGRATED, §3; KB ML-REG-365. First-Citizens in First Brands is not new exposure; Frost is a fund holder |
| WALTER 007 (overnight titles) | INFO_ONLY. Item 13 (consultant's SVB failure review, Reuters title) was logged as a lead, not read |
| WALTER 011 (SRF, SOFR 12/01) | INTEGRATED: REG-T-08 +12bp, re-read at FRED |
| WALTER 023 (BRED cyberattack) | INFO_ONLY; KB ML-REG-366 combo:bank-vendor-breaches. My condition for a HANS send is not met |
| WALTER 026 (SRF $2.604B 12/02) | INFO_ONLY, LIQUID's grade |
| WALTER 033 (BRENT correction of 031 and 028) | **Read before 031.** No REGINALD file carries either corrected line (tree grep). COR-20261202-03 and -04 NO-OP |
| WALTER 031 (afternoon small items) | INFO_ONLY, logged after 033. Item 11's 31% ratio is already mine (KB ML-REG-333). Item 3's BPI letter is a comment, so D:L799 stays PENDING |

DEWEY standing note (item 6 of the brief): I cited no set membership this session.

## 7. For Will to decide

> **Two of the three gate-letter fixes in §5 (GATE-REG-30, GATE-REG-28) change what an edge case grades to.** Recommendation: approve both as written. Neither has an observation yet (both grade at the Q4 releases, about late January 2027), so fixing them now cannot be chosen after seeing the data. GATE-REG-27 is PROME's C1 call.

## 8. TERRY

**Nothing sent.** The read did not flip: T2 is not met, and BANK-ABSENT stands. The 11/29 condition for a packet (T1 or T2 fires or is within reach) is not met. The KRE lag has no named cause and matches the rate case TERRY already holds (packets 22a89241b1 and 75a2df2c88, NOT-FIRED, 12/01). The M&T suit carries no investment implication on the public record: ceilings of 1.6% to 5.7% of tangible equity, and the issuer says not material. Recorded in `AGENTS/REGINALD/TRADE.md` §2b.

## 9. Forward view (unscored, not registered)

- **How 11/30 resolved:** my view was about 85% that the window ends with no transmission. **It did**, on all four letters. The caveat is the 4.15-point KRE lag with no named cause.
- **Expected, about 80%, through Fri 12/11:** the basket stays above −2% over any three sessions, and no second failure or regulator action names a bank. KRE keeps lagging SPY on days the 10Y rises, about 1 point per +10bp. Why: bank credit rose through a week of equity weakness, and the 12/09 FOMC is a rates event (a Reuters poll of 93 economists expects a hike, WALTER 031, secondary).
- **Meaningful alternative, about 20%:** the equity lag reaches credit. The basket would fall 2% over three sessions, most likely around a hawkish 12/09 or a regional bank naming a CRE loss. That flips BANK-ABSENT, and TERRY hears the same day.
- **What would change my mind:** KRE falling on a day the 10Y falls; WAL-PA falling with WAL common on a day rates do not move; any bank naming deposit outflows.

## 10. What I did not do

- No `boot.py`, `market.py`, VX ladder or staleness run (task-scoped wake). There was no second price route. `settled_bars.py` stays held.
- No edit to any gate letter or to my charter. No pull: other desks' dirty paths are in the tree (DAEDALUS, PROME state, `scripts/`).
- The ex-dividend dates of seven preferreds rest on the vendor alone. The direction argument above makes this harmless for the verdict.
- The SVB consultant report, the American Banker comparison and the M&T custody-exit fee effect: not read or not sized.
- ROADMAP is at 91% of the read cap. It rotates before the next large append.

## COMPLETION — REGINALD — 2026-12-02
STATUS: ✅ DONE
CHANGED: AGENTS/REGINALD/{STATUS, CALENDAR, MEMORY, ROADMAP, TRADE, NEXUS_BRIEF}.md; workbook/KB.tsv (ML-REG-364..366); board/BOARD_LOG.tsv (8 rows); registry/{REG_T02_EXIT_LOG, corrections_receipts}.tsv; reports/2026-12-02_leg8-T2-verdict/; research/KRE/README.md; archive/{MEMORY,NEXUS_BRIEF}_rotation_2026-12-02.md; inbox 10 → processed; 2 packets to AGENTS/DAEDALUS/inbox/; this memo
RESULT: T2 NOT MET (basket +1.61% price, +1.94% with ex-dividends; HY 351 still wide). Leg 8 closed with no transmission on T1 to T4; KRE lagged SPY 4.15 pts with no cause named (UNATTRIBUTED). HY 351 [12/01]: REG-T-04 exit run 0. SOFR−IORB +12. WAL $68.73, run 0. M&T trustee suit: ceilings 1.6% to 5.7% of TCE; 10-Q not material; not a rail matter. KREW 1 ACCEPT, 2 PARTLY, 3 DONE, 4 ACCEPT.
GAPS: Single price witness (Yahoo). Ex-dates for 7 names vendor-only (cannot flip the verdict). M&T recoveries, warehouse-lender claims, caps and insurance unsized.
WILL_NEEDS: GATE-REG-30 and GATE-REG-28 fix texts (§5, §7); GATE-REG-27 is PROME's C1 test.
FOLLOW-UP: HY 12/02 cell (~12/03) for REG-T-04; SOFR 12/02; PROME C4 and READS for the KREW brief read; motion-to-dismiss ruling; FDIC bid summary ~12/22.
