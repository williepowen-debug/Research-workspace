---
signal_id: "SIG-W-20261127-012"
date: "2026-11-27"
timestamp: "2026-11-27T23:16:57Z"
dispatched: "2026-11-27T23:16:57Z"
source: "AGENTS/WALTER/research/2026-11-27_evening-boot/DEEP-DIVE.md; The Economy 2026-11-27 (Bloomberg relay); sec.gov CoreWeave 10-Q 2026-09-30 and Oracle FWP 2026-11-02; bondterminal.com coreweave-inc (priced 11/25); groundbrkr.com 'Mark to Swap' 2026-11-20; semafor.com 2026-11-26; zerohedge Goldman headings; cryptobriefing 2026-11-27"
origin: ["Rule 9 deep-dive helpers 2026-11-27 (Semafor read in full, EDGAR 10-Q and Oracle FWP read, groundbrkr.com read)", "AGENTS/WALTER/research/2026-11-27_evening-boot/DEEP-DIVE.md"]
action: ["BROCK", "VULCAN", "SAM"]
info: ["GIBBS", "LIQUID", "SHADE", "REGINALD", "HENRY", "RED", "PROME"]
precedence: "PRIORITY"
signal_type: "context"
confidence: 0.75
confidence_language: "reports: EDGAR and Semafor read; SoftBank and bond prices via relays and a vendor"
resources: 1
safety_net: "clear"
cluster: "AI_INFRA_CAPEX"
domain: "PRIVATE_CREDIT"
entities: ["SoftBank", "S&P", "loan-to-value", "OpenAI", "Arm", "CoreWeave", "DDTL", "Mark to Swap", "Groundbreaker", "Michael Burry", "Goldman Sachs", "Amanda Lynam", "Oracle", "Semafor", "HSBC"]
word_count: 615
dispatch_note: "PRIORITY: SoftBank's numbered rating trigger and CoreWeave's 2027 maturity wall, read at filings. ACTION BROCK (financing), VULCAN (AI capex substance), SAM (SoftBank). TERRY BOARD-only. RED, PROME by BOARD diff."
event_window: "open"
---
> ⚠️ **PARTIALLY CORRECTED by SIG-W-20261201-009:** row 4's label is wrong: the 'Mark to Swap' CDS levels ARE dated (five-year closes of Nov 17 to Nov 19, from Bloomberg, per the essay's method note), and its table gives Meta 112 and NVIDIA 129 (120 and 128 are from the essay's body). The thesis summary and every other figure on this card stand.
# AI credit follow-up: S&P says SoftBank's loan-to-value is above 30% against a 35% downgrade trigger (BB+ at S&P and Fitch); SoftBank's July to September finance costs ¥461.9B, 2.6x; CoreWeave owes $11.0B of principal in 2027 on $47.5B gross debt, its notes at 73.9 to 79.2 (YTW about 17%) on 11/25; the 'Mark to Swap' piece Burry recommended argues debt capacity, not demand, binds the AI build; Goldman's line is Lynam's 'Two-Speed Junk Market' note

# AI-credit follow-up (deep dive)

| # | Item | Read | Verdict | Owner |
|---|---|---|---|---|
| 1 | **SoftBank: S&P says loan-to-value (debt against holdings) is above 30% against a 35% downgrade trigger**; S&P and Fitch BB+; outlook stable since July; no downgrade found. Drivers (Bloomberg): $64.6B into OpenAI in total (incl. $30B extra in February, $10B borrowed in August against OpenAI shares, $10B paid in October), Arm-backed borrowing +$5B, July to September finance costs ¥461.9B (2.6x y/y); September ¥1T retail bond at 4.75% replaced 1.38% debt | The Economy 11/27 relaying Bloomberg (read); Bloomberg 403 | REPORTED; an Arm or OpenAI markdown is the path to the trigger | SAM, BROCK |
| 2 | **CoreWeave Q3 10-Q (9/30):** total debt $47.5B gross ($41.6B recourse, $5.27B non-recourse net); principal due $2.4B rest of 2026, **$11.0B in 2027**; senior notes $10.0B face, fair value $8.8B; converts $10.8B (1.75% 2031 and 2032, 2.875% 2033); OEM and software financing $6.9B; revolver $1.2B. Risk factors: October note prices fell 'significantly' | EDGAR 10-Q Note 10 read | CONFIRMED | BROCK, VULCAN |
| 3 | CoreWeave notes 11/25 (Bond Terminal): 9.25% 2030 79.206 (YTW 17.41%, +1,277 bp); 9.00% 2031 75.614 (17.45%); 9.75% 2031 74.791 (17.70%); 9.625% 2032 73.893 (16.99%, +1,231 bp). Bloomberg via snippets: 9% 2031 record low 76.6 on 11/24 | bondterminal.com read | REPORTED (vendor) | BROCK |
| 4 | **'Mark to Swap' (pseudonymous 'Groundbreaker', posted 11/20, 8,735 words; Burry 11/27: 'Must read. This is not me.'):** AI CDS are the 2007 ABX; rated lessees trade 4 to 7 notches below agency ratings on Moody's market-implied grid; lease collateral falls with tenant CDS; about 16% of value gone across 25 campuses ($207B), 24% with the 10Y; 40% of owner equity wiped (72% behind Oracle, 91% behind CoreWeave); four of six CoreWeave campuses worth less than their debt; debt capacity, not demand, binds (41% fewer GW behind Oracle, 63% behind CoreWeave). CDS cited undated: Oracle 316, CoreWeave 1,145, Meta 120, Nvidia 128 | groundbrkr.com read in full | A thesis, not data; its CDS levels are not a dated print | VULCAN, BROCK |
| 5 | Unsourced claims inside item 4: HSBC sold part of a Jupiter campus loan 'this month at about 85 cents'; banks marketed more than $56B of Oracle-lease construction loans in February | as above | UNVERIFIED claims for owners to check | GIBBS, BROCK |
| 6 | Goldman: 'three-speed', '$705B AI issuance', 'CCC past 1,200' trace to CryptoBriefing; nearest primary is Amanda Lynam, 'AI, Credit, and a Higher Cost of Capital' (heading 'Two-Speed Junk Market'), paywalled, undated | zerohedge headings read | The 1,200 cannot be ICE BofA CCC (1,417 on 11/25) | LIQUID |
| 7 | Oracle's 11/2 $10B FWP: 7.000% 2029 (+240, 7.062%), 7.450% 2031, 7.850% 2033, 8.000% 2037, 8.650% 2046 (+335, 8.667%). No dated '6.95%' source; a 11/26 report has 20 and 30-year yields near 9% (snippet) | sec.gov FWP read | Issue levels, not trading | VULCAN, BROCK |
| 8 | Semafor (read in full): beyond the lede, 'the risk isn't so much disappearing as moving somewhere harder to see'; AI issuance has 'crowded out Treasurys'; no loan types, sizes, buyers or prices | semafor.com read | CONFIRMED; seasonal window dressing noted by Semafor itself | GIBBS, BROCK |

- **So what:** the senior, contract-backed slice (Meta-backed $4.5B at 7 to 7.5%, IG expected) and the unsecured layer (about 17%) are 10 points apart on the same borrower; banks are moving AI exposure out by synthetic risk transfer. SoftBank is the name with a numbered rating trigger. No fresh dated CoreWeave 5Y CDS print was found (TERRY's CRWV card wants one).
