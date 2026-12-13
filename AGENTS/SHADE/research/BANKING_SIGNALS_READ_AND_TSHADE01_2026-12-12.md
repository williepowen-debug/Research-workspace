# SHADE — banking and credit desk sweep: inbox read, Delaware Life year-end gap, `T-SHADE-01` at the 12/11 close

**Opened:** 2026-12-12 21:59 ET (`date`), PROME prome-e5b launch on Will's word (seven banking and credit desks opened together). Claude Code, Opus 5.5 (model id claude-opus-5-5), launched from `AGENTS/SHADE/`; root `CLAUDE.md` and the desk charter were already in context (WQ-822 A exception); `AGENTS.md`, `USER.md` and `PROME/COMPLETION_SPEC.md` read explicitly. Corrections check rc 0. Markets closed: every price is the Friday 12/11 close or older (FORGE `fetch.py`, vendor bars, pulled 03:00Z 12/13). No trade, no spend, no gate, threshold, band or score moved.

## 1. Inbox census

| Lane | Census at launch (PROME) | My recount | After |
|---|---:|---:|---:|
| Top level `inbox/` | 0 | 0 | 0 |
| `inbox/WALTER/` | 4 | 4 | 0 (all `git mv` to `processed/`) |

## 2. Item reads

| Card | What it is | What it changes for SHADE | Theme (logging is not scoring) |
|---|---|---|---|
| SIG-W-20261211-018 (PRIORITY) | Huntington (HBAN) investigating a hacking group's emailed claim of a "Tier-1" breach; bank "not aware of any impacts"; no 8-K; HBAN $12.64, −6.65% on 12/11 on 117.4M shares (FORGE, 12/11 close); KRE $62.54, −1.90% | **Nothing.** A bank and a claim, not an insurer: no insurer-wrapper channel (no insurer, FHLB or funding-agreement link). REGINALD and CYPHER own it | Adjacent context on `combo:cyber-life-insurer`, **not a member** (a bank, and a claim) |
| SIG-W-20261212-002 (PRIORITY) | Velera (credit-union processor) website cyberattack, American Banker 12/11; "no evidence client data or portals were compromised" | **Nothing.** Credit-union payments plumbing, no insurer link. CYPHER owns | Same: adjacent context, not a member |
| SIG-W-20261212-004 row 1 | Principal: customers "furious", retirement accounts locked; insurance claims moving, some delays (titles only) | **Nothing new.** Same facts as the 12/11 8-K ("certain systems already being restored"). Restore by 12/31 stays 65% (UNSCORED); the 12/11→12/14 call (PFG beats basket, 60%) grades Monday | `combo:cyber-life-insurer` member (same root event; counted once) |
| SIG-W-20261212-004 row 6 | Bloomberg 12/11: Mark Walter's chief dealmaker (Rob Camacho) to exit "amid TWG scramble for cash" | **Material to vector #1 (Delaware Life), forward only. No score moves (vector #1 at maximum).** See §3 | `combo:walter-liquidity` member |
| SIG-W-20261212-006 row 9 | AM Best revised Ceres Life's long-term issuer rating outlook to negative (12/10) | **Small.** An asset-manager-owned annuity writer that grew faster than its capital. See §4 | `combo:annuities` member |

## 3. TWG "scramble for cash" against Delaware Life's year-end target

**Sources.** Bloomberg 12/11, "Mark Walter's Top Dealmaker Rob Camacho to Exit Amid TWG Scramble for Cash": headline and search summary only [S]. The search summary says TWG approached several firms for cash, including Point72, which declined; offered double-digit yields; and offered Walter's Guggenheim stake as collateral. All of that is **SECONDARY, not read at the page**. Crain's Chicago 12/11 returned HTTP 403 to the fetch helper; I did not retry. A Substack (eventhorizoniq) claims "$6.5 billion in December": **UNVERIFIED, and contradicted below.** Delaware Life's own page, read whole tonight (newest entry dated 12/9; Rule 9 helper, HTTP 200) [P]:

| Issuer page item (delawarelife.com, affiliated-investments-reduction-plan-update) | Figure |
|---|---|
| Purchase and Sale Agreement with TWG, 8/17 | Exchange **up to $6.5B** of reclassified private credit for "an equivalent amount of non-affiliated investments from TWG" |
| First approval, 10/21 | about **$3.8B** |
| Settled through 11/16 | about **$2.7B**; the rest "during the fourth quarter of 2026" |
| Filed for approval 11/16 | about **$1.2B** more, "subject to regulatory approval" |
| Asset Purchase Agreement (TWG buys more) | Targets affiliated assets of **"approximately 20-25% by year-end 2026, and to less than 10% by June 30, 2027"**; APA "subject to … required regulatory approval" (no approval stated) |
| Mandate | "under no regulatory requirement or external mandate to reduce … by the end of the year, or by any other date" |
| Affiliated assets, issuer basis (not Note 10) | 41% at 9/30 ($20,076M of $49,133M) → **35% pro forma 11/16 ($17,405M of $49,133M)** |

**Arithmetic (mine, on the issuer's figures; assumes the denominator holds at $49,133M and swaps are dollar-for-dollar):**

| Path | Affiliated $ | Share |
|---|---:|---:|
| 11/16 pro forma | $17,405M | 35.4% |
| + the approved remainder ($3.8B − $2.7B ≈ $1.1B) and the $1.2B filed, if both settle by 12/31 | ≈ $15,105M | ≈ 30.7% |
| Year-end target, top of band (25%) | $12,283M | needs ≈ **$5.1B** more after 11/16 |
| Year-end target, bottom of band (20%) | $9,827M | needs ≈ **$7.6B** more after 11/16 |

**Read.** Even if everything approved or filed settles in the 13 business days left, the share lands near 31%. Reaching 25% needs about $2.8B more from beyond that pipeline, through the APA (a TWG purchase) or a further approved exchange, and the APA has no approval on the record. A parent reported to be hunting for cash is the party that must buy under the APA. **Correction to the circulating figure:** the $6.5B is the exchange ceiling, not a December payment. The only year-end figure on the issuer page is the APA's 20–25% target, and the issuer says no regulator requires it.

**Mechanism (SHADE's question).** The exchange already gives Delaware Life TWG "debt, limited partnership and equity interests" for rated loans (Q3 deck p22, 11/18 record). If TWG is short of cash, the likely route is more asset-for-asset exchange and less cash purchase: the insurer takes more of whatever TWG can deliver. That is the wrapper absorbing the parent's liquidity problem. **INFERRED, unmeasured:** the composition of what TWG delivers is still undisclosed.

**Forward view (UNSCORED; candidate for registration, not registered tonight):**

| Call | Odds | Why | Meaningful alternative | Horizon | What changes my mind |
|---|---:|---|---|---|---|
| Delaware Life's next reported affiliated share (issuer page or FY2026 annual) is **≤25% at 12/31/2026** | **20%** | Pipeline arithmetic reaches ~31%; APA unapproved; the parent is reported short of cash | TWG closes a financing (for example against the Guggenheim stake) and Delaware approves the APA in December: target met | Issuer update ~Jan to Feb 2027; FY2026 annual ~2027-03-01 | A DOI approval of the APA; a TWG financing on the record; an issuer update showing ≥$5B more removed |
| At least one further cut by S&P or Fitch (both on negative watch since 12/2 and 12/9) **by 2027-03-31** | **35%** | Watches usually resolve within about 90 days; a year-end miss plus parent liquidity is the governance case they cited | Watch resolved with an affirmation once the APA is approved | 2027-03-31 | APA approval; a sizable cash purchase; charges or a Wells notice (ladder rung 1) would push it up |

**Ladder.** No rung moves tonight. Rung (4), remediation, stays EXECUTING. This is the first evidence from the parent's side that the cash leg may lag; recorded as context to rung (4), not a new rung.

## 4. Ceres Life (AM Best, 12/10)

Business Wire reprint of AM Best's 12/10 release, read whole [P]: FSR B++ affirmed, stable; long-term ICR "bbb+" affirmed, **outlook revised to negative from stable**. Rationale: "inability to effectively manage growth that resulted in an unanticipated and material decline in absolute capital through the first three quarters of 2026", "driven primarily by the company's acceleration of sales activity and resulting sales strain". The company is "executing several initiatives to restore capital"; AM Best "expects to see improvement in … governance and risk management". ThinkAdvisor 12/11 [P]: sells fixed indexed annuities and MYGAs; annuity sales **$256M in Q3 2026 against $4M a year earlier**. **Ownership:** a July 2026 AM Best item seen in search names the parent as **The Westaim Corporation**, with investments managed by **Arena Investors**, a Westaim subsidiary [S, not read at the page]. A sales site says CC Capital [S]. Neither is verified at a statutory filing.

Read: a small asset-manager-owned annuity writer that went from almost nothing to $256M a quarter and spent its capital on new-business strain. That is the growth-funding mechanism of the PE-insurer model at a small scale. It does not touch any SHADE vector score. Would matter: a capital raise funded by affiliated reinsurance or offshore cession, or a second small asset-manager-owned writer flagged for the same strain.

## 5. `T-SHADE-01` at the 12/11 close (letter: charter § REGISTERED TRIGGERS, 10/12 amendment, WQ-756 A)

| Leg | Input | Result |
|---|---|---|
| Endpoint | Latest completed regular-session close = **12/11** (Friday; read Saturday 22:02 ET). Eligible | — |
| Anchor (LIQUID owns) | 280 [2026-09-24], LIQUID packet `c140f86c4`, unchanged | used unchanged |
| Level: HY OAS >280 sustained ≥5 published sessions | LIQUID STATUS line 8 at `97afffcce2` (read 11:13 ET 12/11, first-published): **376 [12/10]**, 365 [12/09] (so 360 [12/08]); >320 sustained since 11/17; 2026 low 260 [8/28] predates the anchor. 12/11 cell not yet published | **MET** |
| Sign, primary window 9/24 → 12/11, RAW | Snapshot `research/L673_CLOSES_END_2026-12-11_read2026-12-12.json` (yfinance, retrieved 22:02:34 ET 12/12). Wrappers **−5.17%** (ARCC −3.55, FSK −3.13, OBDC −5.56, BIZD −8.45); managers **−0.07%** (APO −8.15, ARES +8.02) | **both down, wrappers more ⇒ MET** (raw basis governs the both-down case) |
| ADJ beside it | Wrappers −3.23%, managers +0.15% (would fall in the WQ-756 A branch; wrappers down on ADJ ⇒ MET either way) | shown, not grading |
| **Grade** | Both legs | **MET at the 12/11 close** |
| Diagnostic only (cannot grade), since last read 12/07 → 12/11 | Wrappers −2.59%, managers −3.86% (APO −6.02): both down, managers more | not the shape |

⚠️ **How firm, and what it measures.** The margin is 5.1 pp, not the 0.63 pp of 12/07. But the manager basket is flat only because Ares (+8.02%) offsets Apollo (−8.15%). The leg is satisfied by BDC wrappers drifting down over 11 weeks while the two managers split. This is the letter's grade on the vendor's served data; it supplies no insurer loss by itself.

**Consequence.** The pre-registered dig already ran on the 12/07 MET (12/8, D:L1523). A second MET does not order it again. The open legs are unchanged: the F&G and Brighthouse FY2025 schedules (Will's fetch) and AAIA's FY2026 annual (~2027-03-01). X1 is unchanged and separate.

**Environment band (a reading, not a move):** HY 376 [12/10] is **RED** on the charter band (>350), up from YELLOW 348 [12/02]. It is 1 bp under the 2026 high of 377 [11/25] (LIQUID's figures).

## 6. Prices cited (FORGE `fetch.py price`, 12/11 close, vendor)

PFG $89.64 (−8.63%) · HBAN $12.64 (−6.65%) · KRE $62.54 (−1.90%) · BHF $26.83 (−15.90%) · FG $19.51 (+5.69%) · APO $110.85 (−1.24%) · ARES $129.74 (+1.16%) · KKR $90.10 (+2.41%) · BN $41.62 (+2.16%) · PRU $105.94 · MET $88.72 · LNC $34.22 · VOYA $86.19 · EQH $46.60 · CRBG $30.16.

## 7. Access log (WQ-847 B / WQ-897 A)

- chicagobusiness.com: HTTP 403 to the WebFetch helper, no message, one try, **not retried**. Treated as unreachable this session.
- delawarelife.com, financialcontent.com, thinkadvisor.com: HTTP 200.
- Bloomberg not opened (search summary only).
