# Principal Financial, day 8: what the retirement freeze means for the insurer, the year-end collision, read-across, forward view; inbox drain 12/10

**Written:** 2026-12-10 from 22:51 ET (`date`), SHADE, PROME prome-59 one-touch session (WALTER SIG-W-20261211-002, PRIORITY, ACTION SHADE, at Will's request). Claude Code, Opus 5.5. SEC calls through `scripts/sec_contact.py` only (WQ-860 B). No trade, no spend, no score, band, threshold, X1 state or registered prediction moved.

Source classes: **[P]** primary read this session · **[F]** filing figure read this session at the SEC · **[S]** search summary, page not read · **INFERRED** my reasoning, not on any record.

## 0. Scope note

Principal Financial Group (PFG) is not a PE-owned insurer and is not on SHADE's watchlist. The questions below are answered inside SHADE's insurer lens (liabilities, capital, ratings, funding, regulators). Cause and actor are CYPHER's (CYB-INC-107); Principal Bank is REGINALD's; the equity tape is context.

## 1. What the company says (12/10 page)

| Item | Text | Source |
|---|---|---|
| Last updated | "Last updated: December 10, 2026" | principal.com/service-update [P], read 2026-12-11 ~03:58Z |
| Timeline | "Late on December 2, we identified suspicious activity in our technology environment"; customer-facing systems taken offline December 3 | same |
| Transactions | "We are actively working to be able to process retirement account-related transactions." (so not being processed) | same |
| Assets | "Your retirement savings are secure and remain invested." | same |
| Insurance claims | "actively processing claims, with some potential for delay" | same |
| Trading and asset management | "Our core trading and asset management functions are operating." | same |
| Data | "If we determine that personal information was affected, we will contact individuals as appropriate." (WALTER's read of the same page also quotes "including what information was involved, remains ongoing") | same; WALTER card 20261211-002 |
| Restore date | "We do not yet have a confirmed date for full restoration." | same |
| Not on the page | withdrawals, distributions, loans, contributions or payroll remittances, required minimum distributions (RMDs), rollovers, fees, penalties, tax deadlines, IRS, make-whole or price correction, plan-sponsor instructions, any alternative way to submit a transaction | same (absence on this page only) |
| Stated recovery goal | Principal Funds Distributor (broker-dealer) summary disclosure: "our goal is to otherwise resume operations within 24 hours of a disruption", with "Additional time may be required..."; page "Last Updated: January 2026" | principal.com business-continuity-planning [P] |

## 2. Question (a): what an eight-day freeze means for Principal as insurer and recordkeeper

### 2a. Sizes, from the filings [F]

| Figure | Value | Source |
|---|---|---|
| Defined contribution plans served (WSRS) | over 42,000 plans, $625.3B assets, about 11.3 million eligible participants, at 12/31/2025; plus over 1,600 defined benefit plans, $17.2B, over 371,000 participants | PFG 10-K FY2025, acc 0001104659-26-017031, Item 1 |
| Retirement and Income Solutions (RIS) segment, FY2025 | fees and other revenues $1,797.1M; net revenue $2,943.9M; pre-tax operating earnings $1,185.6M; average monthly account values $596.9B | same, MD&A segment table |
| RIS, Q3 2026 (quarter) | fees and other revenues $472.0M; net revenue $757.3M; pre-tax operating earnings $297.8M; average monthly account values $684.1B | PFG 10-Q Q3 2026, acc 0001104659-26-120103 |
| Principal Life statutory capital and surplus | $4,802.3M (12/31/2025); statutory net income $1,128.8M (FY2025) | 10-K FY2025, statutory note |
| PFG total stockholders' equity | $11,850.3M (9/30/2026) | 10-Q Q3 2026 balance sheet |
| Financial strength ratings, Principal Life (10-K date) | AM Best A+ stable; Fitch AA- stable; Moody's A1 stable; S&P A+ stable | 10-K FY2025 |
| Cyber statement in the last 10-K | "No risks from any known cybersecurity incidents have materially affected or are reasonably likely to materially affect our business strategy, results of operations or financial condition." | 10-K FY2025, Item 1C |
| 8-K | none since 10/26 (Item 2.02); latest filings two Form 4s dated 12/8 | EDGAR submissions JSON, read 2026-12-11T03:52Z [P] |

### 2b. Channel by channel

| Channel | Read | Size or sensitivity | Class |
|---|---|---|---|
| Revenue | RIS fees are mostly charged on account values, and the assets "remain invested", so the fee stream keeps accruing. Direct revenue loss is small. | RIS fees $472.0M a quarter = about $5.1M per calendar day (Q3 2026, 92 days). Even a full loss for 8 days would be about $41M, an upper bound that does not apply | figures [F]; accrual reading INFERRED |
| Make-whole liability | Participants who could not sell or move money since 12/3 and are later made whole at the earlier price create a cost; buyers who missed a lower price do not. Stocks fell over the window: SPY -4.79% from the 12/2 close to the 12/10 close (FORGE, read 22:52 ET). | Sensitivity only: about $10M per $1B of delayed sell or transfer instructions for each 1% adverse move. The volume of blocked instructions is UNKNOWN; no figure is estimated | INFERRED |
| Litigation | **Culp v. Principal Life Insurance Co., S.D. Iowa 4:26-cv-00537, filed 12/9** (WALTER read the complaint whole, card 20261211-003): ERISA fiduciary breach for no working backup channel to submit or confirm transactions; not a data-breach case; defendant Principal Life only; two classes (financial loss; unresolved transactions incl. distributions, loans, rollovers, contribution postings, investment instructions), pleaded as at least dozens; relief mainly an injunction for a backup channel plus surcharge for proved losses | small now; its weight is as a template if the freeze runs past 12/31 | WALTER [P] (complaint, CourtListener docket 75489225); my own search had not found it [S] |
| Data exposure | If personal data is confirmed, notification and monitoring costs scale with up to 11.3 million DC participants plus insurance and bank customers | UNKNOWN; no data loss is stated | INFERRED |
| Franchise | Plan sponsors switch recordkeepers slowly (a search, a contract, a conversion), so any attrition shows in 2027 RIS net cash flow, not in December | not sized | INFERRED |
| General-account liability (SHADE lens) | Participant money in Principal's guaranteed (general account) option cannot move now. After restoration, a burst of transfers out of that option is possible. Contract-level discontinuance terms usually protect the insurer from a plan-level run; participant-level transfers are at book value | size of DC general-account balances not pulled this session | INFERRED |
| Capital | A cost in the low hundreds of millions would be absorbable: about 2 to 6% of Principal Life's $4,802.3M statutory surplus per $100M to $300M, and a fraction of one year's $1,128.8M statutory earnings | illustrative range, not an estimate of the actual cost | figures [F]; range INFERRED |
| Ratings | No agency comment found; all four at the strong end at the 10-K date. Agencies treat this as operational and governance risk; an action needs franchise damage, a large loss or control findings | absence by search only | [S] negative |
| Regulators | Iowa Insurance Division (domiciliary, Principal Life); Department of Labor (ERISA service provider and fiduciary questions); SEC (8-K Item 1.05 if material; customer-notice rules if data is affected); FINRA (the broker-dealer's continuity rule); bank regulator for Principal Bank (REGINALD). None found to have acted or spoken | search [S] negative; the list of regulators is INFERRED from the entities, the rules not checked at source this session |

## 3. Question (b): does a freeze into late December collide with year-end deadlines?

| Item | Rule (primary) | Collision with a freeze | What is NOT established |
|---|---|---|---|
| RMDs, second and later years | Due by December 31 (IRS RMD FAQ Q3 states it by example: "Your second RMD is due by December 31, 2025"); missed amount "may be subject to an excise tax of 25%, 10% if the RMD is timely corrected within two years" (Q8); "the penalty may be waived if the account owner establishes that the shortfall in distributions was due to reasonable error", by filing Form 5329 with a letter (Q9) | **Yes, real.** A 401(k) retiree aged 73+ whose 2026 RMD from a Principal-kept plan is still unpaid on 12/31 has a shortfall. The waiver route exists, so the harm is mainly paperwork and delay, unless the IRS refuses a waiver | How many Principal participants still have an unpaid 2026 RMD (many plans pay RMDs automatically earlier in the year; Principal's practice not read). Whether the IRS will give blanket relief (none found; disaster-style relief applies to declared disasters, INFERRED) |
| RMDs, first year | First RMD can wait until April 1 of the following year (Q3) | **No** for those whose first RMD year is 2026; but anyone who deferred a 2025 first RMD to 4/1/2026 also owes the 2026 RMD by 12/31 (WALTER 20261211-003) | |
| No substitute account | "RMDs required from other types of retirement plans, such as 401(k) and 457(b) plans, must be taken separately from each of those plan accounts" (Q5); "the account owner is ultimately responsible" (Q6, per WALTER) | **Raises the collision:** a retiree cannot cover the Principal-plan RMD from an IRA or another plan | |
| RMDs, still working, Roth | Plan participants still working can delay unless a 5% owner (Q1); no RMDs from designated Roth accounts while the owner is alive (Q2) | Not affected | |
| Plan loans | Missed repayment: cure period "until the end of the calendar quarter following the quarter in which the repayment was missed" before a deemed distribution (IRS loans FAQ 5) | **Low.** A December payment missed has until 3/31/2027 | Whether payroll loan repayments are being received and credited |
| Hardship withdrawals | No calendar deadline | Harm is delay to people who need money now (the lawsuit's theory) | |
| Rollovers | 60-day rollover; automatic waiver when the deposit is late "solely because of an error on the part of the financial institution"; self-certification when contributed "as soon as practicable (usually within 30 days)" after the obstacle ends (IRS 60-day waiver FAQ) | **Low**; relief routes exist | |
| Payroll contributions | Employee deferrals become plan assets "as of the earliest date on which such contributions... can reasonably be segregated", outer limit "the 15th business day of the month following" (29 CFR 2510.3-102 (a)(1), (b)(1), LII); small-plan 7-business-day safe harbor (a)(2) | **Employer-side risk.** If Principal cannot accept remittances, sponsors face late-deposit questions. For December pay the outer limit falls about 2027-01-25 (my count of business days) | **Whether Principal is accepting and crediting payroll remittances now: not established** (company page silent; WALTER also not established) |
| Other year-end items I know of but did not check at a primary | Refunds of 2025 excess contributions after failed nondiscrimination tests are due within 12 months of plan-year end (12/31/2026 for calendar plans) to protect plan status; operational failures are corrected under the IRS correction program | Possible collision for sponsors with failed 2025 tests | Not checked at a primary this session; general knowledge only |

### 3a. Sizing the RMD collision (PROME's follow-up ask, 12/10 ~23:00 ET; builds on WALTER card 20261211-003, not a redo)

**Spot-check of WALTER's IRS read:** my own fetch of the IRS RMD FAQs this session matches WALTER on Q1 (still working, 5% owner), Q3 (first RMD by April 1), Q5 (401(k) RMDs taken separately per plan), Q8 (25%, 10% if corrected within two years) and Q9 (reasonable-error waiver, Form 5329 plus letter). I did not re-read the "updated 12/8/2026" topics page or Q6.

| Question | Answer | Class |
|---|---|---|
| How many Principal participants are exposed (73+, retired, balance still in a Principal-kept plan, 2026 RMD unpaid on the day the freeze ends) | **Cannot be established from public sources.** Principal does not publish an age split; "11.3 million eligible plan participants" (10-K) is not a count of retirees with balances. Scale only: each 1% of 11.3 million is about 113,000 people. Two things shrink the number: still-working participants (non-5% owners) owe nothing from that plan, and plans that pay RMDs automatically earlier in the year are already done. One thing enlarges it: people who deferred a 2025 first RMD to 4/1/2026 owe a second by 12/31 | figures [F]; the rest INFERRED |
| Size of the tax at stake per person | Vanguard's own IRA data (not 401(k)): among clients who took nothing in 2024, "the average RMD amount was $11,600", penalty $1,160 to $2,900 (10% to 25%) | vanguard.com article dated 2025-12-17 [P], IRA only |
| Illustrative aggregate | Per 10,000 participants left unpaid at 12/31 with an $11,600 RMD: shortfall $116M; excise $29.0M at 25%, $11.6M at 10%, near zero if waived. An illustration, not an estimate: the count is unknown | INFERRED arithmetic |
| Does Principal, as recordkeeper, bear cost or liability? | **Legally, the excise tax falls on the participant** (IRS Q6: "the account owner is ultimately responsible", per WALTER). Paying RMDs is the plan's qualification duty, so the **plan sponsor** owns the operational failure and its correction. Principal's exposure runs through (1) its service contracts with sponsors (indemnity for its own errors is common, terms not public), (2) the Culp suit, which already pleads a "Financial Loss Class" and seeks surcharge for proved losses from Principal Life as a fiduciary (a paid excise tax is a plausible claimed loss, INFERRED), and (3) any voluntary make-whole or fee coverage Principal offers to keep sponsors. None of these is disclosed | contract and suit mechanics INFERRED; suit facts WALTER [P] |
| Is there a plan-level waiver route? | **Yes.** Rev. Proc. 2021-30 §6.09(2): "As part of VCP and Audit CAP, if a failure involves the failure to satisfy the minimum required distribution requirements of § 401(a)(9), in appropriate cases, the IRS will waive the excise tax under § 4974 applicable to plan participants or beneficiaries"; under VCP "the Plan Sponsor, as part of the submission, must request the waiver". So a sponsor can ask for one waiver covering all its affected participants, instead of each filing Form 5329. User fees and any newer EPCRS revision not checked | irs.gov rp-21-30.pdf [P] |
| Precedent for IRS relief after a recordkeeper outage | **None found.** The IRS has waived the RMD excise by notice for rule uncertainty (inherited-account relief, Notices through 2024-35) and suspended RMDs by statute (2009, 2020), but no relief tied to a provider outage or cyberattack turned up, including for the Infosys McCamish event of late 2023. Closest: Rev. Proc. 2026-33, a new correction program for IRA service-provider errors (one listed failure is an RMD paid too small), starting 2027-05-01 with comments to 2027-01-20; IRA-only and not yet in force, so it does not cover a 401(k) RMD missed this month | search summaries [S], pages not read |
| What cannot be established | the exposed count; Principal's auto-RMD practice and whether scheduled RMD payments are running; contract indemnity terms; whether the IRS will issue outage-specific relief; whether Principal will pay or cover taxes and fees | |

## 4. Question (c): Principal-only, or read-across?

| Test | Finding | Source |
|---|---|---|
| Peer 8-Ks since 12/1 | None at PRU, MET, LNC, EQH, CRBG, AMP. VOYA filed an 8-K on 12/10, Items 3.03, 5.03, 9.01 (securities-holder rights, charter): not a cyber item; content not read | EDGAR submissions JSON, read 2026-12-11T03:55Z [P] |
| Shared vendor or platform | None established. Other retirement-provider incidents in 2026 in search results: TruStage (cyberattack 7/11/2026, retirement outage), Vestwell (personal-data notices mailed weeks of 12/7 and 12/14). Precedent for a shared-vendor event: Infosys McCamish (from November 2023) disrupted several recordkeepers and insurers at once | [S] only; NAPA-Net and PSCA December articles refused the fetch (403, one try each, stop) |
| Inside Principal | Principal Bank also offline (American Banker headline, "Principal Bank still offline days after suspicious activity") | [S], title only; REGINALD's lane |
| Equity tape (WALTER's test) | Closes, FORGE fetch 22:52 ET 12/10 [P]: 12/2 to 12/10: PFG -10.02%, PRU -9.84%, MET -9.27%, LNC -12.74%, VOYA -11.31%, EQH -12.29%, CRBG -12.59%, AMP -5.06%, KIE -4.98%, SPY -4.79%. Equal-weight life basket (PRU MET LNC VOYA EQH CRBG) -11.34%; **PFG beat it by 1.32 points.** 12/2 to 12/9 (outage days, before the sector drop): PFG -1.43% vs PRU -2.75%, MET -1.85%, LNC -5.56%. 12/10 alone: PFG -8.71% on 1.83x average volume; PRU -7.28%, MET -7.56%, EQH -8.25%, CRBG -8.36% on similar volume ratios | FORGE fetch.py [P] |

**SHADE's read:** I agree with WALTER. No discount specific to the outage is visible; PFG did slightly better than its life peers through the outage. The 12/10 fall was sector-wide. **What would show one:** PFG lagging the life basket by more than about 3 points over a window that contains an incident disclosure (an 8-K, a data-loss notice, a regulator statement); an outlook change at a rating agency; Principal Life funding-agreement or GIC spreads widening against peers (no free daily source; holder-side NPORT is quarterly); RIS net cash flow turning negative or plan terminations named in Q4 or Q1 results; a burst of transfers out of the guaranteed option after restoration.

## 5. Question (d): forward view, UNSCORED (not registered; no written SHADE rule requires it)

| Event | Horizon | Odds | Why | What would change my mind |
|---|---|---:|---|---|
| Retirement transactions being processed again, any channel | by 2026-12-31 | 70% | Company says it is "actively working"; core trading runs; a 4-week freeze would be extreme for a firm this size | No restore date by 12/18, or the scope of compromise widens |
| Full restoration of customer-facing systems | by 2026-12-31 | 45% | "rigorous security checks and testing", no date after 8 days; vendor-event precedent ran for weeks | A dated restore plan on the page |
| An 8-K that mentions the incident (any item) | by 2026-12-31 | 40% | Eight days without one implies no materiality finding yet; a confirmed data loss or a cost estimate would push one | A data-loss notice (raises), a restore inside a week (lowers) |
| Company confirms personal information affected | by 2027-01-31 | 35% | The 12/10 page no longer repeats the earlier "no impact to customer data" line (wording change; intent not established) | A forensic all-clear statement |
| A regulator publicly named as examining or acting (including a 10-K note of inquiries) | by 2027-03-31 | 30% | Size and duration make inquiries likely; public naming is less so. Formal enforcement in that window: about 5% | Any agency statement |
| Rating outlook or watch change on Principal Life | by 2027-03-31 | 7% | Strong capital and earnings; needs franchise loss or control findings | Large disclosed cost or plan-sponsor departures |
| Incident cost disclosed as a separate item in Q4 2026 results | by 2027-02-28 | 60% | A cost is near certain; separate disclosure is the norm at this size | |

Dated instruments that will speak: Q4 2026 results (prior-year pattern: 8-K Item 2.02 on 2026-02-09 for Q4 2025) and the FY2026 10-K (prior: 2026-02-18), whose Item 1C must address whether cyber incidents have materially affected the business (INFERRED from the item's wording above).

## 6. Question (e): tradeable?

**No card.** No outage-specific discount to capture or fade; the financial cost looks absorbable against $11,850.3M equity and $1,185.6M a year of RIS pre-tax earnings; the binary events (8-K, data loss) are not dated and the sector moved 7 to 8% in one day on other news. Nothing for TERRY's construction from SHADE. CYPHER packet sent for the peer 8-K sweep, the bank item and the continuity-goal text.

## 7. Owner note from NEXUS (12/10): $2,074.5M and $2,075.0M

Checked at `research/INSURERS_AI_CAMPUS_DEBT_2026-12-09.md` §2a and §2b. **Two different holdings at two different insurers, not one counted twice:**

| Figure | Holder | What | Date and basis | Class |
|---|---|---|---|---|
| ≈ $2,074.5M | AAIA (Athene Annuity and Life) | xAI/Valor GPU-lease loans, VCI Asset Holdings 1, 2, 3 (three loans) | par at 9/30/2026, rolled forward from the FY2025 annual through the Q1 to Q3 2026 purchase and sale schedules: VCI 1 202.6 + VCI 2 866.4 + VCI 3 1,005.5 | **INFERRED roll-forward, not printed** |
| $2,075.0M | AGL (American General Life, Corebridge) | 41 data-center lines: ABS $1,785.3M, Beignet $175.0M, Vantage OH11 $83.3M, CoreWeave TL $31.4M | book/adjusted carrying value at 12/31/2025, FY2025 annual Schedule D Part 1 | PRIMARY |

The near-equality is a coincidence. One rounding residue found: VCI 1's displayed components (66.3 + 157.3 - 21.1) sum to 202.5, not 202.6, so the AAIA total is $2,074.4M to $2,074.5M on displayed figures; immaterial and inside the INFERRED label. The INFERRED label is carried on STATUS §0ai and the NEXUS brief; it was missing from STATUS BOTTOM LINE ("about $2.07 billion") and is added there this session.

## 8. Inbox drain (2 top-level + 9 WALTER, two arriving mid-session), dispositions as logged in `board_log.tsv`

| Item | Disposition | Note |
|---|---|---|
| SIG-W-20261211-002 (Principal day 8, ACTION) | acted | this record §1 to §6; combo:cyber-life-insurer |
| SIG-W-20261211-003 (complaint read, RMD check; arrived mid-session) | acted | folded into §2b and §3; the complaint lists "contribution postings" among unresolved transactions (alleged, plaintiffs' framing); IRS RMD topics page updated 12/8/2026 states the Dec. 31 rule in words; no IRS relief found by WALTER either |
| SIG-W-20261210-018 (cyber follow-up incl. Principal) | noted | Principal row folded into §1; IIS CVE and Mercury rows CYPHER's |
| SIG-W-20261210-016 row 2 (Fitch cut Delaware Life) | acted | **verified PRIMARY at delawarelife.com business-highlights: Fitch BBB+ (Good), Negative Watch, as of 12/9/2026** (AM Best A- negative outlook as of 7/31/2026; S&P BBB+ CreditWatch Negative as of 12/2/2026). Ladder rung (2) further rating action: second agency. SHD-03 already HIT 12/2; no regrade. Vector #1 at max: basis change, score unchanged |
| SIG-W-20261210-012 (Nscale sale considered) | noted | combo:ai-credit-in-wrapper; no AAIA or AGL Nscale line (12/9 search) |
| SIG-W-20261210-005 (correction of 016) | noted | correction COR-20261210-05 receipted NO-OP |
| SIG-W-20261210-017 (correction of 005) | noted | correction COR-20261210-17 receipted NO-OP |
| SIG-W-20261210-014 (wire delays, IMMEDIATE) | info-only | banks and payments: CYPHER, REGINALD; no insurer link |
| SIG-W-20261211-001 (wire delays follow-up) | info-only | same |
| DEWEY packet 12/10 (Nvidia's two guaranteed vehicles; arrived mid-session) | noted | AP Compute and Big Sky cannot both be the two (one GPU, one power vehicle); either UNKNOWN; SB Energy lists no PORTS debt at 9/30; consistent with §0ai, nothing moves |
| DAEDALUS packet (declared-flat mark lapses 2027-02-27) | acted | dated action recorded: re-date the TRADE.md mark at a session before 2027-02-27 if still flat (SCRATCH next-session list) |

## 9. Stops and gaps this session

Stops (one try each, no retry): napa-net.org (HTTP 403), psca.org (HTTP 403), ecfr.gov (redirect to an unblock page, used Cornell LII instead). Not read by me: the lawsuit complaint (WALTER read it whole, card 20261211-003), Bloomberg Law, Iowa Capital Dispatch (WALTER's 403), any rating agency site (spglobal.com and ambest.com are standing stops).
