# 2026-12-12 banking-and-credit read: Cable One TRO and sponsor-owned insurers

**Written:** 2026-12-13 00:04 ET, at the closeout PROME asked for on Will's word (00:01 ET). Prices are Friday 12/11 closes or older. Each one is stated with its date and was pulled from the tools, never from a STATUS file.
**Session:** BROCK, Claude Code, Opus 5.5, launched by PROME (prome-e5b) 2026-12-12 21:57 ET.

## Files here

| File | What it is |
|---|---|
| `nav39.py`, `NAV_DISCOUNT_39_1211close.tsv` | 39-name BDC price-to-NAV, 12/11 closes. Median discount 31.88%, 18 of 39 above 35%, six-name median 21.12% (KB-BRK-618) |
| `cabo30.py` | Cable One 30-close average ($3.085 through 12/11) and the flat-price crossing of $2.64 (KB-BRK-617) |
| `insurer_mgr_daily.py`, `insurer_mgr_daily_out.txt` | Daily log returns 11/27–12/11 for the managers, the listed insurers and Brighthouse; window totals (KB-BRK-622) |

## 1. Cable One (CABO): the TRO was dissolved 12/11

| Item | Reading | Source | Status |
|---|---|---|---|
| Ruling | SDNY dissolved CoBank's 10/9 TRO on the Mega Broadband (MBI) purchase | 8-K 0000950157-26-001341, accepted 16:20:22 ET 12/11, read at primary | ESTABLISHED |
| Company's position | It may close, has the cash, and "intends to coordinate" any closing with financing for its maturities; "no assurances"; no Item 1.01 | same 8-K | ESTABLISHED |
| Special payment | About $10M on the 4.00% 2030 notes, paid to the trustee to keep talks going past 12/15 | 8-K 0000950157-26-001339, 06:45 ET 12/11 (KB-BRK-608) | ESTABLISHED; payment to holders to be read 12/16 |
| Price | $3.95 [12/11 close], +168.7%, set before the TRO 8-K was public | yfinance (KB-BRK-617) | ESTABLISHED |
| Delisting clock | 30-close average $3.085 (10/30–12/11). It never crosses $2.64 at a flat $3.95; at $2.00 it crosses in 5 sessions, at $1.50 in 4 | `cabo30.py` | DERIVED |
| CoBank's next step (appeal, injunction, settle) | No filing or press found | EDGAR feed to 12/11; web search 12/12 | NOT ESTABLISHED |
| Whether the MBI agreement lets Cable One wait, or lets the sellers force a closing | Unread; no free court source, and PACER is ask-first | — | NOT ESTABLISHED |
| Unscored odds to 12/31 | Executed financing deal ~35% (was 30), talks with no agreement ~55%, default or Chapter 11 ~10% (was 15). Moved on the primary ruling, which removed counsel's stated Chapter 11 trigger (KB-BRK-582), not on a named cause. BRK-37 (25%) and BRK-38 (55%) unchanged | KB-BRK-616 | Judgement |

Limit: the MBI cash is revolver money (KB-BRK-506). A closing without financing spends liquidity the creditors are counting on. TERRY packet: `AGENTS/TERRY/inbox/2026-12-12_from-BROCK_cable-one-tro-dissolved.md`.

## 2. Sponsor-owned insurers in the December fall (PROME ask for Will, 23:42 ET)

**Units:** every window figure is PERCENT from the 11/26 close to the 12/11 close, with LOG POINTS in brackets. Daily figures are log points.
**Correction:** my 23:47 ET message to PROME gave log points that read as percent. It is corrected here and in KB-BRK-622.

### 2a. Window, 11/26 close → 12/11 close

| Group | Names | Percent [log points] |
|---|---|---|
| REGINALD's life basket | MET PRU LNC CRBG EQH BHF | his −20.3 lp is a mean of log returns; simple-percent mean −17.9% |
| Brighthouse | BHF | −35.3% [−43.6] |
| Life without Brighthouse | MET −12.2%, PRU −13.2%, LNC −17.7%, EQH −14.4%, CRBG −14.9% | mean −14.5% |
| Insurers whose books lean on outside managers | FG −16.1%, JXN −15.5% | no worse than MET or PRU |
| Alternative managers | APO −9.9%, BX −7.1%, KKR −5.9%, ARES −4.9%, OWL −4.8%, BN +0.6% | mean −5.3% (REGINALD's six with BLK: −6.8 lp) |
| Brookfield Wealth Solutions (owns American Equity) | BNT | no data returned |

The FG and JXN comparison is ONE piece of evidence. Similar performance does not rule out a shared private-credit concern, and it is not a test.

### 2b. Sessions (daily means, log points; insurers = the five without BHF)

| Session | Managers | Insurers | Note |
|---|---|---|---|
| Fri 12/04 | −2.4 | −0.5 | jobs report day (REGINALD) |
| Mon 12/07 | −3.3 | −2.1 | Brighthouse −20.2 lp: Aquarian sale ended |
| Thu 12/10 | −5.0 | −8.1 | CPI plus AI-financing fears (REGINALD). The insurer-and-manager framing rests on one stock blog (TIKR), not a wire |
| Fri 12/11 | +1.3 | −3.4 | insurers moved with the banks; the managers rose and the BDC median narrowed to 31.88% |

No lead or lag is established at daily frequency (n = 10 sessions).

### 2c. Sponsor-owned insurers' holdings on my record

| Insurer | Holding | Source | Window valuation |
|---|---|---|---|
| Athene (Apollo) | Digital infrastructure $12.9B funded at 9/30. Within it: SoftBank SVF II $3,097M, Valor Compute $2,779M, xAI chips $2.72B, Oracle $2.4B, Anthropic chips $0.94B, Big Sky $691M (plus $1.3B at consolidated VIEs). Q3 investment loss $3,418M, of which $3,274M was mortgage and derivative marks | SHADE Q3 read via KB-BRK-462 | no new public valuation found for 11/27–12/11 (a disclosure gap; next are the Q4 filings, Feb–Mar 2027) |
| Apollo-managed lessor | SpaceX master equipment lease, up to about $51.3B; Athene's share undisclosed | SpaceX 8-K 12/4 (KB-BRK-586) | none |
| Global Atlantic (KKR), American Equity (Brookfield) | nothing specific held | — | — |
| Delaware Life (Group 1001) | Federal grand jury subpoenas Feb 2026; FHLB Indianapolis advances $4,963M at 6/30; no BDC discloses a relationship | KB-BRK-193/216/217 | "downgrades" named in REGINALD's study: NOT ESTABLISHED, not found in one search |
| Brighthouse (not sponsor-owned) | Aquarian merger terminated 12/7 (8-K Item 1.02). Outside date 12/6 passed without DE/NY/MA approvals, and Aquarian could not deliver binding commitment letters. Delaware questioned the source of funds, including a ~$3B Mubadala backstop (secondhand) | KB-BRK-592; BGov and Fool 12/7 | ESTABLISHED (termination); source-of-funds detail secondhand |

### 2d. Lenders to the AI borrowers that fell 12/11 (IREN −12.2%, APLD −8.4%, CRWV −7.2%; KB-BRK-618)

| Borrower | Named lenders | Insurer on the record? | Source |
|---|---|---|---|
| IREN (IE Mackenzie) | Loans: OCIC 370, OTF 180, OBDC 160, OTIC 20 = $730.0M of $1,223.6M; $493.6M unnamed. Notes: PIMCO-managed accounts and PALCO LVS 18 LP (PIMCO is Allianz-owned) | no; Allianz link NOT ESTABLISHED | KB-BRK-460 |
| Applied Digital (APLD) | Macquarie Infrastructure Fund: 47.30% of MIP HPC Feeder, FV $278.6M (equity). FBCC 7.00% 2031 bond, par $3.0M | no | KB-BRK-587 |
| CoreWeave (CRWV) | DDTL V and V-V: OBDC, OTF, OCIC, PSBD, GECC, ADS (Apollo's BDC), Ares Core Infrastructure. New $4.3B Meta-backed loan: no holders disclosed before the Q4 schedules | no | KB-BRK-425/457/533/557 |

Context: the Fed FSR (11/13) says the riskier AI-SPE tranches sit with HY funds, life insurers, BDCs and private debt vehicles (KB-BRK-510). Sub-threshold press puts US life insurers at $85.2B of AI debt at 6/30 (KB-BRK-505). Neither names a lender on these three borrowers.

### 2e. Read, kept in three columns

| Established | Candidate | Alleged / unread |
|---|---|---|
| BHF −35.3% after the Aquarian failure; life without BHF −14.5% vs managers −5.3%; insurers fell with the banks on 12/11 while managers rose; no insurer lender on IREN, APLD or CRWV | (a) private-credit stress priced through insurers; (b) rates after the 12/09 hike; (c) Brighthouse's failed private-capital funding; (d) moving with the banks; (e) positioning | Delaware Life downgrades; Rowan's "wave of insurer collapses in 2027" (KB-BRK-601, article unread); the 12/10 cause (blog only) |

Unscored first read, not moved by naming any cause:
- Insurers are mainly where private-credit stress is being priced: about 25%.
- Rates, Brighthouse and moving with the banks: about 45%.
- Mixed causes or positioning: about 30%.

What would move it: Q4 insurer marks on private or AI assets, an insurer named as a lender on an AI financing, or a regulator finding. No vector, gate or score moved. The Athene/insurance vector stays 🟠(3), because its threshold (an Athene RBC breach, or an insurer named as a lender on a gated fund's facility) is not met.

**Sends:** SHADE packet `AGENTS/SHADE/inbox/processed/2026-12-12_from-BROCK_insurers-vs-managers-december-fall.md` (SHADE consumed it); units correction `AGENTS/SHADE/inbox/2026-12-13_from-BROCK_correction-insurers-vs-managers-units.md`. The message to PROME was sent 23:47 ET.

## Sources (web, secondary)
- TIKR blog 12/10: "MetLife Sinks 8%, Brighthouse Down 12%" https://www.tikr.com/blog/metlife-sinks-8-brighthouse-down-12-as-life-insurers-sell-off-together
- Bloomberg Government: Brighthouse ends talks on $4.1B sale to Aquarian https://news.bgov.com/capital-markets/brighthouse-ends-talks-on-4-1-billion-sale-to-aquarian-1
- Motley Fool 12/7: Why Brighthouse plunged https://www.fool.com/investing/2026/12/07/why-brighthouse-financial-plunged-today/
- Broadband Breakfast and Light Reading on Cable One and CoBank (pre-ruling): listed in the PROME packet `PROME/inbox/2026-12-12_from-BROCK_banking-signals-read.md`
