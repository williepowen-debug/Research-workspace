# Slice C: the rules, the line, the dates (PJM data-center exposure)

Researcher C for WALTER. Research done 2026-12-23 evening ET (first clock reading 23:36 UTC). Grid read is WATT's, companies VULCAN's, trades TERRY's.
**Tags:** READ = page or filing opened (for some web pages, through a fetch tool that summarises). SEARCH = search summary only. WATT = taken from WATT's knowledge base. INFERENCE and ARITHMETIC are mine.

## 0. Answer first

**No rule in force today lets PJM refuse a data center. The live proposal is to make new ones interruptible, and it draws the line at power flowing by June 1, 2027, not at a signed contract.** PJM showed it to members on Dec 14 and tentatively plans to file with FERC (the federal regulator) at the end of January.

| Position | Today (in force) | If PJM's Dec 14 draft is filed and approved as shown |
|---|---|---|
| In service before 6/1/2027 | Firm. In an emergency, can be ordered onto backup generators under a one-off Energy Department order | **Protected**: "Existing", not subject to interruptible service |
| Existing campus adding load after 6/1/2027 | Same | **Added MW exposed**; the original MW are not |
| Signed, energizing 6/1/2027 to about 3Q 2029 | Same, plus utility timing risk | **EXPOSED.** Interruptible unless backed by NEW capacity that first cleared as "planned" in the 2027/28, 2028/29 or 2029/30 auctions |
| Utility study finished and agreements signed by 1/1/2028 | n/a | Skips PJM's new study queue, but **does not by itself escape interruption** |
| No finished study and agreement by 1/1/2028 | Utility queue only | New PJM queue; earliest firm service about 3Q 2029, and only with new capacity |
| Power bought from an EXISTING plant | Commercially valuable | **Does not qualify as new capacity** (uprates, repowering and demand response can, if "planned"). INFERENCE from the definition |
| Served by a utility that self-supplies outside the auction ("FRR", several AEP companies) | Same | August version excluded them from curtailment. **Whether the new draft does is UNKNOWN**: the slides do not mention FRR |

**"Exposed" means called earlier, not shut down.** Curtailment would come at emergency level 1, before demand response, with the utility completing it in 10 minutes. Switching to on-site generators counts. In exchange, these loads would not pay auction capacity charges in the transition years.

Source: PJM IRAS updated proposal, Dec 14 2026, slides 2-21, READ [S1]. The Jan 1 2028 definition ("complete" = study finished AND agreements executed): PJM FAQ draft Dec 2026, Q8, READ [S2].

**Three findings that matter most**
1. **A signed contract is not the protection; energization date and new capacity are.** Few can use the new-capacity exit: new plants and uprates clearing were 524.7 MW in 2028/29 and 1,343.7 MW in 2029/30, 1,868 MW together (ARITHMETIC on WATT KB-286; 2027/28 not checked).
2. **The near-term physical risk is local: Baltimore (BGE), Washington (Pepco) and Dominion.** It is a transmission problem, so buying generation elsewhere may not cure it (INFERENCE).
3. **The practical gate today is the utility, not PJM.** Dominion has given no connection date to 45 GW; AEP Ohio told 13,023 MW they cannot be reliably served before about Q4 2031.

## 1. The market monitor's proposal

| Item | Evidence |
|---|---|
| Formal request, Nov 25 2025 (EL26-30) | "PJM has the authority to add large new data center loads only when they can be served reliably as defined both by transmission and capacity adequacy." Also: PJM can require "large new data center loads to **wait to be added** to the system until the loads can be served reliably" and "has the authority to create a load queue." READ [S3] |
| FERC's answer, Mar 23 2026 | Denied unanimously. The monitor "failed to meet its burden" to show the tariff unjust or violated. FERC called it "a procedurally inadequate complaint" and said its rejection "is unrelated to the gravity of the issues". READ (New York reliability council summary quoting para 39) [S4]; date SEARCH (Public Citizen). I did not read the order |
| Dec 22 2026 statement | Stop connecting large new data centers PJM lacks capacity to serve; "predictable self-inflicted wound"; bring your own generation, with a backstop auction for the rest. SECONDARY: card 20261223-012; same account in SEARCH |
| New filing after Dec 22 | **None found** (searches only; FERC's docket system not checked) |
| New requests only, or signed projects too? | The wording is "wait to be **added to the system**", so it would reach signed but unenergized projects unless a cutoff were written in. INFERENCE. I found no grandfathering clause in keyword checks of the complaint, and did not read it end to end |

**So what:** the refusal route lost on proof and procedure, not on a finding that the idea is unlawful. It would need a new complaint.

**PJM's own version, rejected Oct 9 2026 (ER26-3515, 197 FERC para 61,019), READ:**
- **Accepted:** the definition of a large load (50 MW or more at one site) and a registry.
- **Rejected:** curtailment and bring-your-own-capacity. Parts "appear to present an impermissible intrusion on retail rate regulation" (para 77).
- **Also faulted:** charging capacity to load PJM buys no capacity for; ignoring plant location; treating a 49 MW site that adds 1 MW as wholly new.
- **Door left open:** non-firm transmission service is "another possible avenue" (para 111). One commissioner wrote that PJM must justify cutting these loads before volunteers in demand response. The Dec 14 draft takes that avenue but still cuts them first.

## 2. PJM's live proposals

| Proposal | Status | Next date | Who is grandfathered |
|---|---|---|---|
| **Interruptible service, second try (IRAS)** | Draft, not filed [S1] | Meeting 1/12; member consultation 1/20 (tentative); filing end-January (tentative); proposed start 6/1/2027 | In service before 6/1/2027 |
| **Fast Energization and new services (ER27-531)**: one study for plants and loads; adds interim and non-firm service | Filed 11/16/2026, no order found [S2, S5] | 3/16/2027 requested for some parts; first cycle finishes 2029 | Utility study and agreements complete by 1/1/2028 |
| **Technical rules (ER27-522)**: staying connected through grid disturbances | Filed 11/16 [S5] | 1/16/2027 requested | Not checked |
| **Who pays for wires (ER27-520)**, filed by the utilities | Filed 11/16 [S5] | 3/16/2027 requested for some parts. SECONDARY (WATT KB-267): terms of 10+ years, 80 to 100% minimums | Not checked |
| **Backstop purchase (ER27-454)** | Amended filing; comments closed 11/30 (WATT KB-288, 197) | Ruling asked by 1/29; bids 3/1 to 3/28; results 5/10 | Not a connection rule. Costs go to zones by large-load growth since summer 2026. Still sized to the older 6.8 GW gap |
| **Move the 2030/31 auction from May 2027 to 2030** | Member poll 54% yes, 40% no (WATT KB-281) | FERC filing planned February 2027 | n/a |
| **Consumer advocates' complaint on the 2029/30 auction (EL27-21)** | Auction ran anyway; no order found | PJM asked to answer by 1/8/2027 (WATT KB-240) | n/a |
| **13 states plus DC on PJM governance (EL27-27)** | Filed 12/16. Seeks state filing rights and governance change, not a data-center rule. READ Utility Dive [S6]; docket SEARCH | No action date found. A default 20-day answer would fall about 1/5 (INFERENCE) | n/a |

**Voluntary versus mandatory matters.** Under ER27-531 a customer may choose interim or non-firm service to connect sooner. The IRAS draft makes that the default for anyone without new capacity.

## 3. States and utilities

| Place | Rule or queue now | Contract terms | Evidence |
|---|---|---|---|
| **Virginia, Dominion** | Energization dates assigned to 25 GW through 2031; **another 45 GW has none**. State law affirms its "option to delay the provision of service if necessary" for reliability, including generation limits. It "generally cannot outright refuse" | From 1/1/2027: 14 years including a 4-year ramp. Minimums 85% of wires, 60% of generation (SEARCH). Exit fee = remaining minimums | Dominion report, May 2026, READ [S7] |
| Virginia queue, local press | 111 projects, about 27 GW, approved to 2031; 220 applicants, about 50 GW, waiting; 2 to 3 GW a year approved. Amazon's estimate of up to 24 years was called "speculative" by Dominion | | Prince William Times, 7/15/2026, READ [S8] |
| Virginia regulator | Working with the Data Center Coalition on model tariffs to curtail large customers or run their backup **before** broad load shedding; target 2/1/2027 | | Letter 6/30/2026, READ [S9] |
| NOVEC | **UNKNOWN**: no pause, wait or tariff found | | |
| Rappahannock (REC) | Requested data-center capacity 22,426 MW in 2026 | Large-power tariff from 4/15/2026; customers buy power through separate affiliates | SEARCH |
| **Ohio, AEP Ohio** | Of 36 newer sites, **"None of the 13,022.7 MW ... can be reliably served"** before a regional line, about Q4 2031; 4,353 MW of it about 2033. Older "grandfathered" contracts sit ahead. Since then 5,642 MW signed under the tariff, plus 12,219 MW before it (WATT KB-244) | 85% minimum, up to 12 years (SEARCH) | AEP Ohio letter 11/7/2025, READ [S10]. Later line selection not checked |
| Ohio, FirstEnergy | Data-center tariff filed 6/12/2026, pending | | FirstEnergy 10-Q, READ [S11] |
| **Pennsylvania** | State model tariff, final order May 2026, for 50 MW and up. Existing customers keep current terms; sources differ on whether it binds. No pause found at PPL or PECO | PPL has a settlement supporting a new large-load class (10-Q, READ [S12]) | SEARCH for the order |
| **New Jersey** | Law approved 7/7/2026: large data centers cut **before homes** in system emergencies. State standards due within 12 months, utility tariffs 180 days later | Guarantees for at least 85% of requested supply for 10 years | Chapter 32, READ [S13]. MW approved before the Act are exempt from some payment terms |
| **Maryland** | BGE, Pepco, Delmarva and Potomac Edison tariffs filed September, pending (docket PC 72). Consumer advocate wants mandatory curtailment | Pending | SEARCH; Potomac Edison READ in [S11] |
| **Illinois, ComEd** | **Asked the state for permission to reduce data-center service on strained days**; no ruling found. Connected sites exempt from new deposits (SEARCH) | Transmission security agreements, about 10 years | Sun-Times 10/22/2026, READ [S14] |
| **Indiana, I&M** | No pause found | 12-year minimum plus ramp of up to 5 years; cuts above 20% need state review | SEARCH |

**Governors since Dec 22:** no statement found in three searches. Governors were already party to the Dec 16 complaint.

## 4. "Controlled customer outages as early as summer 2027": where, and who

**Where: BGE, Pepco and Dominion.** PJM's fact sheet says so in terms: "specifically in the BGE, Dominion and Pepco service areas" [S15, READ]. Its Dec 3 operations deck says load shedding there "is anticipated beginning in the summer 2027 and winter 2027/2028" [S16, READ].

**Who, in order:**
1. **Data centers first, if a government authorizes it.** They "would first be directed to disconnect from the grid and use their own backup generation" [S15].
2. **Homes and other businesses, if that order is absent or insufficient.** "In the absence of an emergency order, it could also mean temporary, controlled customer outages" [S15].

So card 20261222-019's caution was right: the outage warning itself concerns all customers. Data centers come first only through a separate federal or state order.

**Why there, and how tight** [S16]:
- On July 2, 2026, with Dominion near 25,793 MW, adding about **450 MW** of data-center load made PJM's model fail to solve. PJM equates that with shedding load in advance.
- Upgrades needed for 2027 are now targeted for 2030 to 2031.
- In progress: remote-controlled shedding of Dominion data centers within five minutes. Under consideration: a permanent federal order putting data centers first.

The deck is marked "Confidential: Limited External Use" but is posted on PJM's public site.

## 5. Precedents since 2024

| Case | What happened | Strength |
|---|---|---|
| **AEP Ohio, central Ohio** | Pause on new agreements, then 13,023 MW told about Q4 2031 or 2033 [S10] | Strong. A class; customers not named |
| **Nebius/DataOne, Vineland NJ (Microsoft)** | Remaining tranches pushed to 2Q 2027 as on-site power is swapped (WATT KB-244). SemiAnalysis: first 50 MW took 10 to 11 months against a 4-month target [S17, READ] | Best named, contracted delay. **On-site power, not a PJM refusal** |
| **Remington Technology Park, Fauquier VA** | Fuel cells approved 7/9/2026 because Dominion said a grid connection would take five years [S8] | Named; a power-driven redesign |
| **Amazon Village Place, Gainesville VA** | Four buildings built, being "brought online in phases"; nearby substation unfinished [S8] | Suggestive. Amazon does not call it a delay |
| **PSE&G zone, NJ** | 2026 large-load forecast cut from 450 to 308 MW on later energization dates | SEARCH only |

**No named PJM data center found that was formally refused, or moved out of PJM, because of power.** Bounded search; not proof of absence.

**Counter-evidence**
- Dominion says it has "current or soon-to-be-connected capacity" for the 25 GW with dates [S7]. PJM measured average Dominion summer load rising from 16,860 MW (2025) to 18,213 MW (2026, through August) [S16].
- AEP says new data-processing load is already lifting sales [S18, READ].
- SemiAnalysis (June 18 2026) disputes that half of 2026 US capacity will slip; its own forecasts moved about 1% for hyperscalers and under 5% for colocation [S17]. It is national, not PJM.
- I did **not** find a named large PJM site documented as energized on time in 2026. That is a gap, not a finding.

## 6. Regulated utilities

**Overall (INFERENCE): minimum-take contracts protect money already spent; they do not protect growth.** They bill a customer that shows up late or small. They do not help if a rule or a missing line delays the start. Interruptible service could even help utilities, by connecting load sooner.

| Utility | Growth at risk | Protection | Read |
|---|---|---|---|
| **Dominion** | Highest: summer 2027 zone, 45 GW undated. More than 12 GW under service agreements (SEARCH) | 14-year minimums and exit fees; legal right to delay | Contracts strong, timing weak |
| **AEP** | Ohio sites wait on a line to 2031. The October rejection removed a proposed 6/1/2027 cap on existing generation for new load at its self-supplying utilities; a refiling could revive it | Take-or-pay on 80% to 90% of contracted demand, up to 20 years. 10-Q: impact cannot be estimated [S18] | Best protected on paper; watch the refiling |
| **Exelon** | BGE and Pepco in the summer 2027 zone. About 11 GW high-probability pipeline, about 10% online by 2028 (SEARCH) | Security agreements; ComEd costs about $3.1B against $721M of deposits and commitments [S14] | Mixed; little near-term dependence |
| **PPL** | 35.3 GW advanced pipeline, 11.4 GW signed, 8.5 GW under construction (SEARCH). WATT: 10.6 GW of planned load lacks a contract | New rate class; 51% of a venture to build plants for data centers [S12] | Large uncontracted share, but a route to new capacity |
| **FirstEnergy** | 7.9 GW contracted (SEARCH) | Ohio and Maryland tariffs still pending [S11] | Terms less settled |
| **PSEG** | Least: about 11.8 GW of inquiries, no agreement to announce (SEARCH) | New Jersey's 85% guarantee law | Little growth to lose |

## 7. Calendar, Dec 24 2026 to Dec 31 2027

(T) = PJM's own tentative date. A requested FERC date is not a promised one.

| Date | Event |
|---|---|
| 2027-01-01 | Dominion's large-load rate class starts |
| about 01-05 | Default answer date, states' governance complaint (INFERENCE) |
| 01-08 | Date PJM asked for to answer the auction complaint; utilities' load papers due |
| **01-12** | PJM meeting on updated interruptible-service proposal (T) |
| 01-13 | FERC order expected on New England's filing, which PJM is watching as a guide |
| by 01-15 | PJM 2027 load forecast; review 01-26 |
| 01-16 | Requested effect, technical rules (ER27-522) |
| 01-20 | Member consultation on interruptible service (T) |
| **01-29** | FERC ruling requested on the backstop purchase |
| **end January** | PJM files interruptible service (T). Sixty days puts a FERC decision around end-March to early April (INFERENCE) |
| 02-01 | Virginia and Data Center Coalition model curtailment tariffs due |
| February | PJM files to move the 2030/31 auction |
| 03-01 | Existing large loads report to registry; backstop bids open, close 03-28 |
| **03-16** | Requested effect, parts of ER27-531 and ER27-520; deadline to recognise existing large-load service |
| May | 2030/31 auction, if not moved |
| 05-10 | Backstop results |
| **06-01** | **Proposed line between existing and new load.** 2027/28 power year starts about 6.5 GW short |
| June to September | First summer PJM names for possible controlled outages in BGE, Pepco, Dominion |
| by 07-07 | New Jersey standards due; utility tariffs within 180 days after |
| September and November | PJM road map: seasonal products, then long-term commitments |
| about September to late November | New study process opens (PJM documents differ) |
| 12-31 | Last full day before the 2028-01-01 study-and-agreement cutoff |

## 8. Odds by Dec 31 2027 (MY JUDGMENT, not a model)

| Question | Odds | For | Against |
|---|---:|---|---|
| **(a) FERC approves any rule letting PJM refuse or make interruptible new large loads** | **85%** | FERC itself pushed non-firm services and named them as an avenue | State-authority objections or a long suspension could run past year-end |
| (a1) narrower: **mandatory** interruption for those without new capacity | **50%** | Summer 2027 risk and a second draft built on FERC's guidance | FERC rejected it once, and the draft still cuts these loads before volunteers |
| (a2) narrower: outright power to **refuse** | **7%** | Shortfall doubled and the monitor is pressing | Denied unanimously in March; PJM is not asking for it |
| **(b) a named contracted PJM data center publicly slips because of power** (new disclosure after today; on-site power counts) | **85%** | Many sites, long queues, and Vineland already did | Companies blame weather, equipment or "phasing" instead |
| (b1) narrower: 100 MW or more, blamed on the **grid or utility** by the company, utility or a regulator | **55%** | Ohio and Virginia lines run to 2030 and later | Contracts are confidential and dates are given as ranges |

**Use (a1) for exposure.** The 85% is mostly voluntary service, which can help data centers connect sooner.

## 9. Weaknesses

1. The central line rests on a **draft slide deck**. "Contract required" details are marked to be decided, and the filing may differ.
2. FRR treatment in the new draft is UNKNOWN, and it matters most for AEP-area sites.
3. How often interruptible load would actually be called is UNKNOWN; no hours-per-year estimate found.
4. I read parts, not all, of the October order and of ER27-531 and ER27-454, and none of the states' complaint.
5. Several utility pipeline figures and state terms are SEARCH only. NOVEC is blank; Indiana, Maryland and Pennsylvania are thin.
6. The monitor's Dec 22 words are second-hand. The absence of governors' statements is "not found by my search".

**Sites that refused:** ctol.digital (403, not retried). **My error:** it was already on the fleet stop list (PROME/registry/SITE_STOPS.md line 184) and I opened it without checking that list first; I checked the other article sites only afterwards, and none was listed. Also refused: www.njoag.gov (403, Incapsula block page, not retried). A guessed thenextweb.com address returned 404, which is not a refusal.

## Sources

- [S1] https://www.pjm.com/-/media/DotCom/committees-groups/cifp-rbp/2026/20261214/20261214-item-01---interim-resource-adequacy-service-updated-proposal---presentation.pdf
- [S2] https://www.pjm.com/-/media/DotCom/committees-groups/workshops/cllsco/2026/20261215/20261215-fast-energization-stakeholder-faq---informational-only.pdf ; also AGENTS/WATT/sources/2026-12-15/pjm-er27-531-transmittal-and-declaration-text.txt
- [S3] https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2025/20251125-el26-30-000.pdf
- [S4] https://www.nysrc.org/wp-content/uploads/2026/04/NYSRC-LLWG-4-Att.-9-FERC-Denies-PJM-LL-Complaint.pdf
- October order: AGENTS/WATT/sources/2026-10-12/IRAS-order.txt
- [S5] https://www.pjm.com/-/media/DotCom/committees-groups/workshops/cllsco/2026/20261123/20261123-item-02---november-16-large-load-and-co-located-load-filings-chart.pdf
- [S6] https://www.utilitydive.com/news/states-file-ferc-complaint-over-pjm-governance-citing-permitting-reform-law/886137/ (2026-12-17)
- [S7] https://sustainability.dominionenergy.com/GS-5%20Large%20Load%20Rate%20Class%20Report.pdf (May 2026)
- [S8] https://www.princewilliamtimes.com/localnews/the-big-bottleneck-power-crunch-keeps-data-centers-in-the-dark/article_3b45f243-defa-573c-8ed1-c8709f73ce94.html
- [S9] https://www.pjm.com/-/media/DotCom/committees-groups/cifp-rbp/2026/20260630/20260630-written-comments---va-scc-and-data-center-coalition.pdf
- [S10] https://www.aepohio.com/lib/docs/ratesandtariffs/ohio/AEP-Ohio_DCT_Load_Study_Letter_25.11.7.pdf
- [S11] https://www.sec.gov/Archives/edgar/data/1031296/000103129626000144/fe-20260930.htm (filed 2026-10-28)
- [S12] https://www.sec.gov/Archives/edgar/data/922224/000092222426000052/ppl-20260930.htm (filed 2026-11-06)
- [S13] https://pub.njleg.gov/Bills/2026/PL26/32_.HTM
- [S14] https://chicago.suntimes.com/the-watchdogs/2026/10/22/data-centers-comed-3-billion-icc-consumer-groups-cub-illinois-households
- [S15] https://wjla.com/resources/pdf/3bf6c5b8-7445-413c-9fc6-c751c7f54d5a-20261201OnePagerUnderstandingGridReliability.pdf (PJM fact sheet hosted by WJLA). Dec 16 coverage: https://wjla.com/news/local/data-centers-dc-maryland-virginia-northern-outage-pjm-cutting-power-grid-operater-pjm-power-plans-high-voltage-transmission-lines-customers-rolling-outages
- [S16] https://www.pjm.com/-/media/DotCom/committees-groups/committees/oc/2026/20261203/20261203-item-06---1---system-operations-trends---presentation.pdf
- [S17] https://newsletter.semianalysis.com/p/stop-saying-half-of-2026-us-datacenter (2026-06-18)
- [S18] https://www.sec.gov/Archives/edgar/data/4904/000000490426000072/aep-20260930.htm (filed 2026-10-28)
- SEARCH items: Dominion rate minimums, https://insideclimatenews.org/news/07012026/virginia-regulators-approve-new-dominion-rates/ ; March order date, https://www.citizen.org/wp-content/uploads/Level3Alert-1.pdf ; Pennsylvania, https://www.utilitydive.com/news/pennsylvania-releases-first-of-its-kind-large-load-model-tariff/820456/ ; FirstEnergy, https://mgrid.org/2026/10/29/firstenergy-sees-26-gw-of-data-center-demand-by-2036-with-7-9-gw-contracted-and-a-2-7-billion-plant-awaiting-an-order/ ; Exelon, https://247wallst.com/cards/exelon-q3-2026-earnings-exc-01m667mx7v4x7zhm37e0svt14w ; Indiana, https://utilitydive.com/news/indiana-iurc-large-load-interconnection-data-center-aep-amazon-google/740452 ; Rappahannock, https://www.pjm.com/-/media/DotCom/committees-groups/subcommittees/las/2026/20260929/20260929-item-5c---rappahannock.pdf ; Maryland, https://content.govdelivery.com/accounts/MDOPC/bulletins/432fd0f ; New Jersey PSEG, https://www.tradingkey.com/news/transcripts/262265228-
