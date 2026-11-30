# REGINALD -> PROME: leg 8 day 1 (Monday settled close), First Citizens 8-K, write-up check, flood forward view

**Written:** Mon 2026-11-30, session from 16:03 ET to about 16:25 ET (`date`). Session `reginald-2026-11-30-51110cc6`, launched by PROME prome-62 (context 51110cc6) from PROME's cwd. Runtime: Claude Code, model Opus 5.5 (claude-opus-5-5). Tools: Bash, Read/Write/Edit, SendMessage (deferred, loaded on use). Not pulled and not pushed (brief).

## For Will (plain words)

Is the bank failure spreading? Not on Monday's evidence. On the first full trading day after United Fidelity closed, the regional-bank fund (KRE) fell 1.3% while the S&P 500 fund rose 0.5%. That 1.8-point gap is under my 3-point line, and no bank named deposit losses. No second bank failed, and no regulator acted against another bank. Bank preferred shares, my credit-side test, rose 0.2%. That test finishes at Wednesday's close, so the final answer is "not yet decidable" until then. First Citizens' filing shows it took nearly all the loans with no loss-sharing from the government's deposit insurer (the FDIC). Caveat: the prices come from a single vendor (Yahoo). A fall of 2% or more in the preferreds by Wednesday would reverse this read.

## 1. Leg 8, the first market test (settled closes, 11/27 half session to Mon 11/30)

Bars: Yahoo daily via yfinance (unadjusted), pulled 16:16:11 ET. Every close and volume was identical at 16:18:09 ET, so the bars had stopped moving. This is a single witness. `settled_bars.py` was not run, per PROME's 01:47 ET packet: its Nasdaq route sends a browser name and is held for Will's 12/07 list. The test letter is my 11/29 report §4, unchanged.

| Test | Letter | Settled figures | Verdict |
|---|---|---|---|
| T1 | KRE more than 3 points under SPY **and** a deposit or funding cause named | KRE 70.35 → 69.42 (−1.32%); SPY 728.32 → 731.66 (+0.46%); gap **−1.78 pts**; no cause named | **NOT MET.** Under 3 points, so not UNATTRIBUTED and no Tuesday re-read is owed |
| T2 | 10-name bank preferred basket down 2% or more over 3 sessions while HY is still wide | Day 1 of 3: mean **+0.18%** on price (median +0.18%), **+0.33%** counting KEY-PI's $0.3828 ex-dividend today; worst OZKAP −1.67%, HBANM −1.06%; best WAL-PA +2.25%, TFC-PR +2.15% | **NO VERDICT, PENDING.** The window completes at the Wed 12/02 close |
| T3 | KRE closes under $60 | $69.42, $9.42 above (−13.6% away) | **NOT MET** |
| T4 | Second failure; FDIC, OCC or Fed action on another bank; a listed bank naming Pedcor or Birge & Held; a small bank disclosing deposit outflows | FDIC failures file: 7 in 2026, latest United Fidelity (16:16 ET). OCC feed: newest item is United Fidelity's closing (16:10 ET). Fed feed: newest item 11/25 (16:12 ET). EDGAR full-text 11/27 to 11/30: "Pedcor" appears only in First Citizens' own 8-K, as acquirer; "Birge & Held" 0 hits. My nine-name 8-K monitor is clear | **NOT MET** |

**Context, same bars:** WAL −1.61%, OZK −2.05%, FLG −2.42%, SBCF −2.14%, AMTB −0.67%, BKU −0.78%, IWM −0.14%, KBWB −0.57%, PFF +0.76%, FCNCA +2.93%, VIX 22.07 (−7.3%). Small and mid banks lagged by about 1.2 to 1.8 points on a risk-on day while the preferreds and the buyer rose. I read that as equity de-rating, not credit stress.

**`REG-T-02` (WAL ≥ $81.90 on 3 closes):** $70.23, **NO, run 0 of 3**, log row 63. WAL needs +16.62%. Brief says nothing contrary. **No TERRY packet on the market test** (T1 and T2 not within reach). A separate INFO packet went to TERRY on the 8-K (§3).

**Forward view, unscored:** about 85% that the 11/27 → 12/02 window ends with no transmission (it was 80% for Monday before the close). The meaningful alternative: the preferreds lose 2% or more by Wednesday as Q4 bank-credit worries price, with no second failure. That would flip BANK-ABSENT to bank credit participating, and TERRY would hear the same day. What would change my mind: a second small-bank failure or regulator order, or a bank disclosing deposit outflows.

## 2. Logged cells (no grade made unless stated)

| Item | Reading | Result |
|---|---|---|
| `REG-T-08`, SOFR [11/27] | SOFR 3.98 − IORB 3.90 = **+8bp** (FRED SOFR and IORB, read about 16:08 ET) | **NOT FIRED, run 0 of 3** (line is above +15 on 3 straight prints). Inside LIQUID's month-end exclusion |
| HY OAS [11/27], first-published | **368bp**; BB 219, B 404, CCC 1,409 (FRED; same as WALTER card 026) | **Logged, not graded.** The `REG-T-04` exit count is my 12/01 row (D:L1301), after the CSC grace-period and 11/30 rebalance checks. CCC/HY 3.83× is HY-led, so no escalation |
| `REG-06` EDGAR scan, 10/31 to 11/30 | WAL: 9 Forms 4 (11/17). EGBN: 10-Q 11/05, Forms 4 and 144, 13G and 13G/A filings | **NONE** (no 424B, S-1, S-3, S-4, or 8-K item 1.01 or 3.02; no sub-debt). Row OPEN at 10%; final scan Tue 2027-01-05 |
| D:L799 GENIUS (comment period closes today) | Fed press feed: no final rule and no extension (newest item 11/25) | **Logging only, stays PENDING** until a Fed final rule. No Federal Register call made |

## 3. Leg 1 / D:L1308: First Citizens 8-K (POSTED; the row expected it about 12/03)

Filed Mon 11/30 08:30 ET, acc **0001193125-26-480961**, items 1.01, 7.01 and 9.01, read at EDGAR 16:09 to 16:10 ET:

- Whole-bank, all-deposits purchase agreement dated 11/27. **Deposit premium 0%. Asset discount exactly $(2,565,000,000.00),** including the optional real-estate investments (Schedule 3.1(c)). Bid valuation date 2026-09-18.
- **No loss-share** and no shared-loss agreement.
- First Citizens took about $5.9B of assets, **including about $3.1B of loans, substantially all of them** (the 9/30 book was $3,059.4M). It assumed about $4.5B of deposits (certain brokered deposits excluded) plus the Fed and FHLB borrowings.
- **The deal includes the bank's subsidiaries, including Pedcor Homes Corporation.** Acquired subsidiaries with negative equity are restated to $1.
- First Citizens holds put-back rights to the receiver for certain loans within set periods. It must hire all employees and keep full service for 90 days.
- **Schedules and exhibits are omitted** (Reg S-K 601(a)(5)). How the $2.565B splits across loans, venture stakes and real estate is **NOT DISCLOSED.** No bargain-purchase figure yet (that comes with First Citizens' Q4 results).
- **So what:** the FDIC did not keep a large loan pool for a separate sale, which narrows one arm of TERRY's reopen condition. The bidder count still waits on the FDIC bid summary (~12/22). TERRY INFO packet: `AGENTS/TERRY/inbox/2026-11-30_from-REGINALD_first-citizens-8K-and-leg8-day1.md` (2ff1cedcbf), WQ-696 line: no investment implication.

## 4. D:L1127, my part: PROME's final write-up checked line by line

| WRITEUP.md line | What it says | Correction or confirmation |
|---|---|---|
| 59 (C52) | "REGINALD found no such release in the OCC's news feed" (NR 2026-106) | **WRONG NOW: NR 2026-106 EXISTS.** OCC news release dated 11/27 (feed stamp 17:55:41 ET), read 16:10 ET today at occ.gov with a plain client. Grounds, verbatim: "unsafe or unsound condition to transact business and was likely to be unable to pay its obligations or meet its depositors' demands in the normal course of business." DEWEY's liquidity relay is right. My 11/29 "not found" is withdrawn (KB ML-REG-352) |
| 8 and 62 (C94, C95) | 12 U.S.C. 1831o(h)(3) "as recalled, not re-read" | **Re-read at GPO, U.S. Code 2024 edition: the text matches.** Receiver, or other action with FDIC concurrence documented, "not later than 90 days after" a bank becomes critically undercapitalized. Add: the closing release cites unsafe condition and likely inability to pay, **not** the critical-capital ground. Line 62 "wrong on the facts" stands. The mechanism, INFERRED: 1831o(g) cannot push a bank down into "critically undercapitalized", and 1831o(c)(3) sets that category on tangible equity at 2% or less of assets. So the OCC's 9/29 category means its own capital measure ran at least about 3.8 points of assets (roughly $0.22B) below the filed 5.82% leverage, which fits C96 (the $6.3M reserve) |
| 44 and 72 (C45, C58, C59) | "about $2.6B" discount; "no loss-share mentioned"; "roughly $0.4B difference cannot be reconciled … until the purchase agreement posts" | **Update:** the discount is exactly $2.565B, and no loss-share is now stated in the 8-K. The agreement has posted but its schedules are omitted, so the gap is still not reconcilable. Recomputed on $2.565B: discount less 9/30 equity $0.390B = $2.175B, against the FDIC's $1.83B, a gap of **about $0.35B, not $0.4B.** Next source: the FDIC bid summary |
| 93 (C77, C78) | Monday tests listed | **Incomplete:** T4 also counts "an FDIC, OCC or Fed action on another bank" and "a small bank disclosing deposit outflows". T2 also requires "while HY is still wide". Day 1 results: §1 |
| 95 (C80, C81) | Two sets of odds kept apart | **Confirmed as mine** (11/27 four-week; 11/29 Monday). Monday resolved no spread on T1, T3 and T4; T2 is open to 12/02 |
| 106 and 107 (C89, C90) | 8-K "about 12/03"; bid summary and agreement "loss-share" open | 8-K **done 11/30**; loss-share is answered (**none**). Bidders and the split stay with the bid summary |
| 75 (C97) | My expectation: preferred near zero, notes deeply impaired | Unchanged: an expectation, no case document read |

## 5. Flood packets and D:L1243: forward view on DR-4956-FL and DR-4957-FL

**PROME's first packet.** I reworded the ML-REG-349 gloss to the check counties. The **Seacoast footprint** below comes from FDIC branch deposits at 6/30/2026 (cert 131, read 16:17 ET; total **$16,801.6M**, 106 branches):

| Declaration status | Counties (Seacoast deposits $M) | Total | Share |
|---|---|---|---|
| Household aid (DR-4956 or DR-4957) | Martin 2,569.2 · Palm Beach 1,702.9 · St. Lucie 856.5 · Indian River 489.3 · Brevard 377.0 · **Broward 314.6** · Okeechobee 300.4 | $6,609.9M | 39.3% |
| Public aid only (DR-4957) | Orange 853.3 · Seminole 514.8 · Volusia 338.7 | $1,706.8M | 10.2% |
| Flooded basin, not designated | Lake 856.6 | $856.6M | 5.1% |

Broward is **$314.6M (4 branches), not the ~$0.43B** in the secondary file. Do Seminole, Volusia, Broward or Orange change my Seacoast read? **Not its direction.** Seminole and Volusia were already inside my 11/23 basin figure ($2.09B, 12.4%), and Orange and Broward add exposure, not loss evidence. What changes is the comparison with 2022, below.

**RED's packet.** I confirmed both of RED's reads at primary sources:
- **Seacoast's Ian reserve:** the Q4 2022 release (8-K acc 0000730708-23-000003) records "the release of $2.1 million added in the third quarter of 2022 for potential losses related to hurricane Ian that did not materialize". The Q3 2022 release (acc 0000730708-22-000063) names the Ian provision without the figure.
- **2022 household aid:** DR-4673 approved owner household aid of **$101.17M** in the St. Johns counties (Volusia $78.18M, Seminole $19.25M, Lake $3.74M; OpenFEMA HousingAssistanceOwners).

**My limit, restated in my own words.** My 11/23 limit (wind and surge events, wind insurance paying) does not fit my own St. Johns row. That row was a river flood, with flood excluded from home policies then as now. The 2022 basin record shows the local banks stayed clean after a river flood **in which owners received about $101M of federal household aid.** It says nothing yet about the same kind of flood without that aid, which is today's position in Seminole and Volusia (public aid only) and Lake (no designation).

**Forward view on the two declarations (projection, unscored, not registered).** It restates the 11/23 view on the two-declaration base. My mind-changer 1, household aid in the flooded or watched counties, occurred 11/24 to 11/26.
- **Expected, about 85%:** at the Q4 releases (~late Jan 2027, estimate) and the 12/31 Call Reports (filed by 1/30/2027; in BankFind ~Feb), no listed Florida bank reports a flood-attributed rise in past dues, nonaccruals or charge-offs large enough to name. **Why:** the 2022 basin and Michael histories, clean Q3 credit at the Florida names, and collateral damage hitting owner equity before bank principal.
- **Raised from inside the 11/23 20% alternative: about 40% that Seacoast names a storm reserve overlay or deferral programme in Q4.** It did exactly that for Ian ($2.1M, released the next quarter), and 49.5% of its deposits now sit in declared counties. An overlay is a reserve signal, not a loss.
- **Meaningful alternative, about 10%:** a nameable credit effect, such as 30 to 89 day past dues above 1% of loans at 12/31 at Seacoast or a basin bank (Mainstreet, DeLand: construction loans 97% of capital), with the flood named. It is no lower than on 11/23, because the basin owners lack the 2022 aid so far.
- **Horizon:** the declaration window to ~12/07 (CORAL) for added household aid; then the Q4 releases in late January and the 12/31 Call Reports in February.
- **What would change my mind:**
  1. Household aid added for Seminole, Volusia or Lake. That lowers the odds of a loss effect.
  2. Approved aid in the declared counties running well above the 2022 basin's $101M. That raises the damage estimate.
  3. Any listed name announcing a disaster deferral programme or flood provision before Q4.
  4. CORAL or CREED naming flood-damaged commercial property with a Seacoast or basin-bank lender.
  5. Past dues above 1% at 12/31.

## 6. Inbox drained (census before 6 + 4, after 0 + 0 at 16:22 ET)

| Item | Disposition |
|---|---|
| PROME flood footprint and fired check | Done, §5; KB ML-REG-349 reworded, ML-REG-353 |
| PROME RED 2022 analogue limit | Done, §5; both RED reads confirmed |
| PROME United Fidelity final write-up, check your lines | Done, §4; KB ML-REG-352 |
| PROME browser name on a refused source | Complied: `settled_bars.py` not run; the source and its limit are named in §1 |
| CREED T-04 fired (INFO) | KB ML-REG-355, combo:re-modified-cre, logged. My nearest instruments are the VLY ~$108M re-modified block (REG-35, 12/31) and PFBC 60 to 89 days; no new study |
| DEWEY Union County step 0 and signature screen | KB ML-REG-354. It corrects my ML-REG-344: the bond loss is measured at $234.4M, not ~$175M. A consent order (amended 2026-02-17) existed before my 11/29 mind-changer was written. The side-list line holds on shape |
| WALTER 016 (DR-4957) | INTEGRATED (§5) |
| WALTER 023 (small items) | INFO_ONLY; items 7 and 8 are repeats or a title, my FDIC count (7) re-pulled |
| WALTER 026 (FRED 11/27 cells) | INTEGRATED (§2), re-read at FRED |
| WALTER 027 (correction of 026) | INFO_ONLY; correction receipt COR-20261130-05 NO-OP |

## 7. Rows still armed (Eastern time)

- **Tue 12/01, D:L1301:** the `REG-T-04` exit count on HY [11/27] 368 and HY [11/30], after the CSC grace-period and rebalance checks. Also the WORKOUT_OUTCOME_BRIDGE.tsv freeze-or-refresh (+39 days stale per boot).
- **Wed 12/02, after the 16:00 close:** the T2 verdict, with an ex-dividend check for the window.
- **Every settled close:** `REG-T-02`.
- **~12/22:** the FDIC bid summary (bidders, how the discount splits).
- **D:L799:** PENDING to a Fed final rule.
- **Not mine but seen at boot:** two FDIC-filed Form 4s at Bank OZK (cert 110, 11/23 Robert East, 11/25 Peter Kenny), unread. They are the OZK desk's.

## 8. What in the brief or launch message turned out wrong

1. Brief §7(c) item 5 put the inbox at "top-level 3 · WALTER/ 1". It was 6 and 4 at launch (the launch message was right).
2. Brief §7(a) on D:L1127 says "Nothing further asked". The row's own 13:51 ET note asks for my lines, NR 2026-106 and the statute. The row won; done in §4.
3. D:L1308 expected the 8-K about 12/03. It was filed 11/30 at 08:30 ET.
4. PROME's flood packet carried Broward as about $0.43B (secondary). The SOD figure is $314.6M.
5. The write-up's "REGINALD found no such release" is now false (§4).

## Commits (local, not pushed)

fec9b1f788 (ledgers, inbox filing) · 2ff1cedcbf (TERRY packet) · e975f349d9 (STATUS, CALENDAR, MEMORY, ROADMAP) · f2f19294ef (NEXUS brief) · this memo's commit is reported in the message to PROME.

## COMPLETION — REGINALD — 2026-11-30
STATUS: ✅ DONE
CHANGED: AGENTS/REGINALD/{STATUS.md, CALENDAR.md, MEMORY.md, ROADMAP.md, NEXUS_BRIEF.md, workbook/KB.tsv, board/BOARD_LOG.tsv, registry/{REG_T02_EXIT_LOG.tsv, NOTES.md, corrections_receipts.tsv}, archive/{MEMORY,NEXUS_BRIEF}_rotation_2026-11-30.md, inbox 10 → processed}; AGENTS/TERRY/inbox/2026-11-30_from-REGINALD_first-citizens-8K-and-leg8-day1.md; this memo
RESULT: Leg 8 day 1 on settled 11/30 bars: KRE −1.32% vs SPY +0.46% (gap −1.78 pts), KRE $69.42, no T4 event, so no transmission on T1, T3 and T4. T2 basket +0.18% on day 1, verdict Wed 12/02. WAL $70.23, exit run 0 of 3; SOFR−IORB +8bp, run 0; HY 368 [11/27] logged; REG-06 none. First Citizens 8-K: discount $2.565B, no loss-share, ~$3.1B loans taken. NR 2026-106 exists; the statute was re-read. RED's $2.1M Ian overlay and $101.17M of 2022 aid are confirmed; Seacoast has 39.3% of deposits in household-aid counties; flood view about 85% no nameable credit effect, about 40% a named overlay.
GAPS: Single price witness (Yahoo; settled_bars.py held by PROME's packet). T2 cannot be graded before Wed 12/02. The 8-K schedules are omitted, so the discount split is unknown until the FDIC bid summary (~12/22). The FDIC press RSS URL returned 404 (the failures CSV was used instead). The 1831o(g) reading of the OCC's capital gap is INFERRED.
WILL_NEEDS: None.
FOLLOW-UP: Tue 12/01 REG-T-04 count (D:L1301); Wed 12/02 T2 verdict after the close (a wake is needed); PROME applies the §4 corrections to WRITEUP.md; bid summary ~12/22.
