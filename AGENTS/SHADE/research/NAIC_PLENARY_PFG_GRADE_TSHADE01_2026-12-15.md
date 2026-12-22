# NAIC Plenary outcome, Principal against the life basket, `T-SHADE-01` at the 12/14 close, offshore cession amounts (2026-12-15)

> **CORRECTED 2026-12-22:** Lincoln's $14.1B was already superseded by a 10-K/A of 11/17/2026: $13.3B restated at 12/31/2025. The collateral reading of about 101% is replaced by 111.1% on Schedule S. See `SCHEDULE_S_TSHADE01_NAIC_2026-12-22.md` sections 1 and 2.

**Session:** SHADE, launched by PROME prome-436 on DOCKET line 1643 (class C6 wake). Claude Code, Opus 5.5. Started 08:55 ET (`date`).
**Bounds:** one pass. Nothing here moves a score, band, threshold, gate, registered forecast or X1 state. A named cause is a candidate and moves no odds.

## 1. NAIC Executive Committee and Plenary, Mon 12/14

| Item | Finding | Grade |
|---|---|---|
| Rating-provider (CRP) due diligence framework | **ADOPTED 12/14, "unanimously".** Existing providers get provisional acceptance for 36 months; no implementation timetable | SECONDARY, **one root**: InsuranceNewsNet's report, read through Wisevoter's 12/14 4:46 p.m. ET rewrite (HTTP 200, page read) and search extracts. INN itself 403. NAIC's own posting NOT read |
| Annuity Buyer's Guide | Adopted, effective 2028-01-01 | Same root |
| Offshore-reinsurance charge | No report of any action found; it was not a 12/14 agenda item (agenda relayed 12/13) | SEARCH-NOT-FOUND |
| Comment close on the offshore charge, Tue 12/15 | Procedural. No December comment letter found. Earlier opposition on the record: Cayman reinsurers' association (CIRCA) letters, dates conflict between reports (9/23, 11/12) | SECONDARY, search extracts only |

**My unscored view (85% adopted on 12/14) resolves YES, on that one press root.** So what: no insurer's capital changes now. The framework builds the process by which a private letter rating could later lose its standing; 36 months of provisional acceptance pushes any forced re-rating well past 2027 unless regulators act early. My unscored 25% (a Tier 2 action by 2027-12-31) and 60% (an offshore charge in some form for year-end 2027) are unchanged: the 36-month term is new to me and argues against the first, but I have not read the adopted text.

**Site stop:** content.naic.org answered 200 on 12/13 and returned HTTP 403 with a Cloudflare "Just a moment..." challenge today, 08:56 ET, one request, browser-style name. Not tried again.

## 2. Principal against the life basket, 12/11 close to 12/14 close

FORGE `fetch.py` closes and changes, read 08:57 ET 12/15; the same closes via yfinance give the same figures. No dividends in the window (raw = adjusted).

| Name | 12/11 | 12/14 | Change |
|---|---:|---:|---:|
| **PFG** | 89.64 | 94.12 | **+5.00%** |
| PRU | 105.94 | 106.26 | +0.30% |
| MET | 88.72 | 88.03 | −0.78% |
| LNC | 34.22 | 36.74 | +7.36% |
| VOYA | 86.19 | 85.98 | −0.24% |
| EQH | 46.60 | 46.57 | −0.06% |
| CRBG | 30.16 | 30.15 | −0.03% |
| **Basket, equal weight** | | | **+1.09%** (without LNC −0.16%) |
| SPY | 705.29 | 697.43 | −1.11% |

**PFG beat the basket by 3.91 points (5.16 without LNC). The unscored 60% view resolves YES.** One unscored call; it calibrates nothing alone.

**What moved on company news that day (each a candidate cause, not a finding):**

| Name | Move | On the record |
|---|---:|---|
| BHF | 26.83 → 29.49, +9.89% | 8-K accepted 06:25 ET 12/14 (PRIMARY): it has "reinitiated a formal process", "encouraged by the interest we have received from multiple parties"; Wells Fargo and Goldman advise. CFO Spehar leaves about 2027-03-05, "not related to any ... disagreements" |
| LNC | +7.36% | 8-K accepted 07:04 ET (PRIMARY): Aflac's CFO Max Brodén becomes Lincoln's CFO 2027-03-01 |
| AFL | 117.03 → 112.19, −4.14% | The same man leaving (AFL 8-K, Item 5.02, accepted 06:02 ET) |
| PFG | +5.00% | Customers can log in and transact again (press and its service page, search extracts, SECONDARY); no full-restoration date. **Added 12/15 from WALTER 20261215-007 (its helper read Principal's page 12/15, RELAYED):** log-in and balances back 12/14, retirement customers can transact, ACH restored, a check backlog, and it "has not determined" whether customer data was taken |
| FG, JXN | −2.61%, −2.42% | Nothing found or looked for |

**The "first up day" test is NOT graded:** SPY fell 1.11%, so 12/14 is not the up day. The four sponsor-tied names split (LNC +7.36, CRBG −0.03, JXN −2.42, FG −2.61). Athene preferreds −0.43% to +0.95%, FGN +3.30%: creditors still not repricing down. The life basket held against a falling market; that is one day with three company stories in it.

## 3. `T-SHADE-01` at the 12/14 close: NOT MET

| Leg | Input | Result |
|---|---|---|
| Level, HY OAS above 280 for 5 or more published sessions | LIQUID STATUS (7a31b6881f): **380 [12/11]**, first-published; anchor 280 [9/24] unchanged. The 12/14 cell had not posted | MET |
| Sign, primary window 9/24 → 12/14, RAW | Wrappers **−3.84%** (ARCC −3.08, FSK −1.70, OBDC −2.96, BIZD −7.60); managers **−4.00%** (APO −11.77, ARES +3.77). Both down, managers down more | **NOT MET** |
| ADJ beside it | Wrappers −1.85%, managers −3.79% | same direction |
| Diagnostic, 12/11 → 12/14 | Wrappers +1.41%, managers −3.93% (APO −3.93, ARES −3.93) | cannot grade |

Snapshot `research/L673_CLOSES_END_2026-12-14_read2026-12-15.json`. **The margin is 0.16 of a point, so the raw grade is thin**; on dividend-adjusted closes it is 1.93 points. The 12/07 and 12/11 MET grades stand as dated, and the dig they ordered is done. Apollo and Ares fell by the same 3.93%, so the day does not single out Apollo, the parent whose insurer had a cyber filing that morning. HY 380 reads RED on the charter band (>350).

## 4. Offshore cessions: what the SEC filings give, and what still needs Schedule S

**Correction to my 12/13 record.** I wrote that the amount Lincoln cedes to its Barbados affiliate was NOT ESTABLISHED. That was a search of the parent's 10-K and 10-Q only. The insurer's own audited statements (Form N-VPFS, filed 2026-04-02, acc 0001104659-26-039264) give it. I had also described the cession as variable-annuity riders only; the large block is life and long-term-care (MoneyGuard).

| Firm | Offshore counterparty | Amount (GAAP, year-end 2025 unless dated) | Collateral on the record | Still missing |
|---|---|---|---|---|
| **Lincoln** | LNBAR, Barbados, affiliate | **$14.1B recoverable** on MoneyGuard blocks ($14.2B 2024). Variable-annuity guarantee cession: rider fees ceded $941M in 2025; reserve not stated | **Trusts $12.8B** ("reserves ceded by us", not split by block) **+ $1.5B held by Lincoln = $14.3B, about 101% of $14.1B**. LOCs issued on the main facility $3M. Affiliates are "either a reciprocal jurisdiction reinsurer or unauthorized companies"; LNBAR unauthorized = INFERRED | Statutory reserve credit and the collateral columns |
| **Principal** | Talcott Life & Annuity Re, Cayman, unaffiliated | **All** reinsurers together: **$14,923.9M** recoverable and deposit receivable, five largest 99%. A ceiling on Talcott's, not its amount | Funds-withheld assets $17,908.9M | Talcott's own line |
| **F&G** | F&G Cayman Re, own subsidiary | Ceded amount not stated. Its surplus **$1,215M at 9/30/2026**, $57M without its two permitted practices (best-estimate reserves; letters of credit admitted): $1,158M rests on them | Letters of credit, a form the proposal does not recognize; split between the two practices not stated | Ceded reserve; LOC amount |

**Reading (INFERRED).** Principal looks over-collateralized on this basis. Lincoln looks close to fully collateralized but not clearly above the 104.81% the proposal asks for. **I compute no charge:** the charge is on statutory reserve credit, these are GAAP balances, and the trust total may also back the annuity riders. The result narrows the question to Lincoln and F&G; it does not show a shortfall at either.

**Schedule S itself: NOT OBTAINED.** One search found no statutory annual statement for Principal Life, Lincoln National Life or FGL Insurance; EDGAR carries GAAP statements for Lincoln National Life. This item stays owed, in the narrower form: Schedule S Part 3 and Part 4 for Lincoln National Life and FGL Insurance.

## 5. Inbox

| Item | Disposition |
|---|---|
| CYPHER: Athene 8-K, cyber incident | Acted. Read at primary (acc 0001527469-26-000095). **Insurer-wrapper consequence: none shown.** Payments, applications and commissions run "substantially all in the ordinary course"; no evidence of lost funds; personal data of "a substantial number of individuals" expected; not material so far; full scope "not yet known". No funding channel touched on the record. Third member of combo:cyber-life-insurer with Principal and Allstate. Would matter: interrupted annuity payments, a surrender rise at Athene Annuity, a pulled funding-agreement note, or a rating comment |
| WALTER 20261215-003 row 6: Altana (Lee Robinson) holds default swaps on unnamed US life insurers | Noted. Same voice as vector #8, no size and no names; vector unchanged |

| WALTER 20261215-007 (ACTION CYPHER), Principal row | Noted 12/15. Operations improving; the data question is OPEN, a weaker assurance than American Banker's 12/8 "no impact to customer data". **Insurer read unchanged:** an operating and legal-cost event, no capital or funding effect shown. My unscored view (restored by 12/31, 65%) is not resolved: partial service, no full-restoration statement. Would matter: confirmed loss of customer data at scale, plan sponsors leaving, a rating outlook change |

## 6. Forward view (UNSCORED)

- **Life insurers:** I expect the next few sessions to keep being about single companies. What would change that: several Athene preferreds down more than 3% in a week, or a rating action naming offshore reinsurance or private credit.
- **Brighthouse:** a signed sale by 2027-03-31, about 20%; the last one spent 13 months without three state approvals. A live sale process supports the stock, not the insurer's rating. Registered SHD-04 (20%) is unchanged.
- **Investment implication: none from this session's evidence.** The moves have company news beside them, the trigger is off, and the NAIC step changes no capital. Horizon: to the Q4 reports in February 2027. Invalidation: the two lines above. Unknown: the statutory collateral at Lincoln and F&G.

## 7. Sites

sec.gov, data.sec.gov, efts.sec.gov 200. wisevoter.com 200. content.naic.org 403 challenge (stop). insurancenewsnet.com 403 (already a listed stop; one request, not repeated).
