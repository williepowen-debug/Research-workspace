# REGINALD → PROME: which regional banks could be connected to AI construction, from regulatory data (D:L1537)

**From:** REGINALD (Claude Code, Opus 5.5 `claude-opus-5-5`, launched by PROME prome-92 from `PROME/`, desktop; session id UNKNOWN to me) · **Written:** Tue 2026-12-08, 16:34 to 16:48 ET (stamp from `date`) · **Authority:** Will 16:31 ET 12/08, verbatim in the launch: "We need to find ways to find out what regional banks are connected to AI construction". Research only, $0.

## The answer in plain words

Yes, some regional banks are connected to AI construction, and it now shows two ways. By name: the borrowers' own filings show Citizens, Texas Capital and First National Bank of Omaha lending directly to AI data-center companies (section 4b). By capacity: the Call Reports show which banks have the most ways in through private funds and construction, but not which of those loans are AI loans. The biggest way in is lending to private funds. The Call Report has a line for loans to private-equity funds (mostly "capital call" lines, short loans a fund repays when its investors send in cash). Blue Owl-type sponsors that develop data centers use exactly these lines. **First Citizens holds $39.1 billion of them at 9/30/2026, up from $34.2 billion at 12/31/2025: by far the largest among the 111 banks between $10 billion and $250 billion.** Citizens ($10.4B, plus $4.5B it calls "private credit finance"), then EverBank ($5.6B), City National ($4.3B), Santander's US bank ($3.9B), M&T ($3.3B), CIBC's US bank ($2.9B) and East West ($2.4B). The second way in is construction lending: five banks state data-center real-estate books ($308M to $3.0B each, all growing), and EagleBank lists a single $75M data-center construction loan in Loudoun County, Virginia, as its 6th-largest loan.

**The borrowers' own filings do name regionals (DEWEY, landed 16:38 ET; three checked by me at SEC):** Citizens Bank NA is a joint lead arranger on TeraWulf's $400M revolver; Texas Capital Bank holds a $58.5M note to Applied Digital (signed in the quarter to 8/31/2026); First National Bank of Omaha is administrative agent on Applied Digital's credit agreement (5/29/2026). These are direct corporate loans to AI data-center companies, a third route the Call Report cannot isolate at all (it sits in ordinary business loans). Regions, M&T and Valley lend to Blue Owl or Apollo fund revolvers, per DEWEY (not checked by me).

What the banks' own filings cannot show: which fund or which project sits behind a line. No regional bank names an AI tenant, a hyperscaler, a developer or a syndicate in any of its own 8-Ks or 10-Qs from 10/01 to 12/08. No US regional is named in the Oracle Project Jupiter loan in anything read (BROCK's KB-BRK-588; its leads are SMBC and BNP Paribas, and it is secondary-sourced). Capital call lines are among the safest loans a bank makes (First Citizens released reserves because they grew). So this is a map of who COULD be reached, and a short list for DEWEY's document search to test, not evidence that any bank holds an AI loan.

**Correction of my own 12/08 figure:** I told BROCK Citizens' data-center book grew 110% since 12/31/2025. Citizens' deck says the Q3 line now includes loans previously filed under Industrial and Other; its book was $844M at 6/30 (+15% from $736M), and the Q3 step to $1,544M is partly or mostly a relabel. Corrected in KB ML-REG-380 and STATUS.

## 1. Call Report ranking: who could be reached (9/30/2026 vs 12/31/2025)

**Cohort (my definition):** every FDIC-insured bank-level filer with $10B to $250B of total assets at 9/30/2026 (FDIC BankFind API), less foreign branches and 29 specialty charters (card, brokerage sweep, trust, captive auto, wealth; list in `scripts/ai_route_screen.py`) = **111 banks**. The $250B ceiling leaves out Truist, Huntington, Fifth Third, PNC and US Bank (context line below the table). Same bank charter (RSSD) at both dates; a merger in between shows as a jump and is flagged, never adjusted.

**Source:** FFIEC Central Data Repository, each bank's own Call Report facsimile, both quarters (222 pulls, 0 missing; the FFIEC token is valid to 2027-01-31, nothing renewed). FDIC API for the cohort list only.

**Field names I found on the current form (checked in the 9/30/2026 facsimiles):** RC-C item 9.a `J454` loans to nondepository financial institutions; RC-C Memo 10 a to e: `PV05` mortgage credit intermediaries, `PV06` business credit intermediaries, `PV07` private equity funds, `PV08` consumer credit intermediaries, `PV09` other; RC-L 1.e.3 `PV11` unused commitments to nondepository institutions, split a to e as `PV12` to `PV16`; RC-C 1.a.2 `F159` other (non 1-4 family) construction and land development; RC-L 1.c.1.b `F165` unused commitments for commercial real estate, other construction and land development; RC-R `RCFA8274` tier 1 capital. Each read consolidated (`RCFD`) first, domestic (`RCON`) where the bank files no consolidated figure.

**Route A (lending to private funds and credit intermediaries)** = business credit + private equity funds + other, funded plus unused. "Other" is included because banks move loans between these categories: KeyBank's private-equity-fund loans fell from $3.9B to $1.6B while its "other" rose from $4.8B to $11.1B over the same nine months. Mortgage warehouse and consumer-finance lines are left out. **Route B (construction)** = non-residential construction and land loans plus unused CRE and construction commitments (that commitment line also holds non-construction CRE). Ranked by (A + B) as a share of tier 1 capital. 99 banks have every field; 11 smaller banks ($10B to $17B) do not report the category split and are listed separately in the full table; Beacon Bank & Trust lacks the unused split.

⚠️ **A Call Report shows categories, never borrowers. Nothing in this table shows that a named AI loan sits on any bank's books.**

Top 30 of 99 ($M; Tier 1 = RCFA8274; changes since 12/31/2025):

| # | Bank | State | Tier 1 $M | Route A $M (% T1) | A chg since 12/31/25 $M | Route B $M (% T1) | B chg $M | (A+B) % T1 | NDFI total $M (% loans) | PE funds $M | Business credit $M | Unused PE $M | Non-res constr $M (chg) | Merger flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | APPLE BANK | NEW YORK | 1,548 | 6,644 (429%) | +1,876 | 124 (8%) | -29 | 437% | 4,147 (29%) | 1,708 | 2,439 | 1,219 | 0 (+0) |  |
| 2 | EVERBANK NATIONAL ASSN | FLORIDA | 4,374 | 17,167 (393%) | -111 | 902 (21%) | +252 | 413% | 15,665 (43%) | 5,607 | 5,218 | 3,045 | 105 (-53) |  |
| 3 | BANK OZK | ARKANSAS | 5,684 | 6,823 (120%) | +908 | 12,079 (212%) | -1,486 | 333% | 3,569 (10%) | 1,023 | 2,060 | 1,233 | 4,555 (-835) |  |
| 4 | FIRST-CITIZENS BANK&TRUST CO | NORTH CAROLINA | 23,211 | 60,813 (262%) | +8,120 | 13,864 (60%) | -106 | 322% | 46,440 (30%) | 39,075 | 3,108 | 11,707 | 7,006 (+312) |  |
| 5 | LIVE OAK BANKING CO | NORTH CAROLINA | 1,313 | 1,456 (111%) | +118 | 2,387 (182%) | +483 | 293% | 1,277 (9%) | 0 | 624 | 1 | 1,031 (+298) |  |
| 6 | CUSTOMERS BANK | PENNSYLVANIA | 2,443 | 6,411 (262%) | +1,334 | 409 (17%) | -63 | 279% | 6,206 (34%) | 1,026 | 3,011 | 840 | 81 (-94) |  |
| 7 | AXOS BANK | CALIFORNIA | 2,697 | 5,146 (191%) | -1,487 | 1,615 (60%) | -138 | 251% | 10,653 (42%) | 2,012 | 893 | 922 | 915 (-156) |  |
| 8 | CIBC BANK USA | ILLINOIS | 8,795 | 16,336 (186%) | +371 | 5,669 (64%) | +1,075 | 250% | 9,091 (21%) | 2,901 | 2,960 | 5,202 | 1,584 (+448) |  |
| 9 | BANC OF CALIFORNIA | CALIFORNIA | 3,384 | 5,928 (175%) | +850 | 2,446 (72%) | -508 | 247% | 5,426 (22%) | 1,500 | 408 | 3,713 | 1,485 (-441) |  |
| 10 | CITIZENS BANK NATIONAL ASSN | RHODE ISLAND | 21,150 | 41,073 (194%) | +4,834 | 6,728 (32%) | -1,154 | 226% | 23,004 (15%) | 10,397 | 5,774 | 9,902 | 3,630 (-1,126) |  |
| 11 | KEYBANK NATIONAL ASSN | OHIO | 18,513 | 35,584 (192%) | +2,611 | 5,758 (31%) | -640 | 223% | 23,339 (20%) | 1,562 | 9,599 | 1,766 | 2,919 (+75) |  |
| 12 | PINNACLE BANK | TENNESSEE | 11,395 | 12,433 (109%) | +10,681 | 11,391 (100%) | +4,857 | 209% | 8,505 (9%) | 468 | 5,136 | 1,006 | 5,394 (+2,747) | YES |
| 13 | MERCHANTS BANK OF INDIANA | INDIANA | 2,383 | 0 (0%) | +0 | 4,883 (205%) | +744 | 205% | 7,064 (42%) | 0 | 0 | 0 | 2,109 (+346) |  |
| 14 | SIMMONS BANK | ARKANSAS | 2,180 | 561 (26%) | +189 | 3,906 (179%) | -230 | 205% | 695 (4%) | 75 | 177 | 129 | 2,093 (-420) |  |
| 15 | UMB BANK NATIONAL ASSN | MISSOURI | 6,299 | 6,695 (106%) | +1,593 | 6,198 (98%) | +155 | 205% | 3,276 (8%) | 1,146 | 479 | 1,903 | 2,773 (-364) |  |
| 16 | REGIONS BANK | ALABAMA | 14,880 | 25,084 (169%) | +1,866 | 4,299 (29%) | +26 | 197% | 12,733 (13%) | 1,791 | 4,793 | 899 | 1,759 (+150) |  |
| 17 | CITY NATIONAL BANK | CALIFORNIA | 9,759 | 14,382 (147%) | +206 | 3,931 (40%) | -778 | 188% | 7,770 (11%) | 4,270 | 1,118 | 6,110 | 2,397 (-760) |  |
| 18 | WESTERN ALLIANCE BANK | ARIZONA | 8,025 | 8,963 (112%) | +916 | 5,836 (73%) | +590 | 184% | 15,832 (24%) | 1,466 | 3,599 | 1,016 | 2,623 (+52) |  |
| 19 | PROSPERITY BANK | TEXAS | 4,539 | 1,754 (39%) | +1,537 | 5,822 (128%) | +2,846 | 167% | 1,808 (6%) | 6 | 110 | 72 | 3,428 (+1,304) | YES |
| 20 | ASSOCIATED BANK NA | WISCONSIN | 4,252 | 1,651 (39%) | -24 | 5,219 (123%) | +1,404 | 162% | 2,821 (8%) | 42 | 303 | 82 | 2,363 (+561) |  |
| 21 | UNITED BANK | VIRGINIA | 3,709 | 34 (1%) | +15 | 5,902 (159%) | +329 | 160% | 298 (1%) | 0 | 0 | 0 | 2,992 (-146) |  |
| 22 | TEXAS CAPITAL BANK | TEXAS | 3,610 | 3,597 (100%) | -188 | 2,139 (59%) | -145 | 159% | 8,849 (37%) | 744 | 613 | 773 | 706 (-35) |  |
| 23 | FIRST UNITED BANK&TRUST CO | OKLAHOMA | 1,650 | 78 (5%) | -14 | 2,437 (148%) | +21 | 152% | 42 (0%) | 0 | 0 | 0 | 1,245 (-25) |  |
| 24 | TRUSTMARK BANK | MISSISSIPPI | 1,977 | 402 (20%) | +44 | 2,499 (126%) | +13 | 147% | 291 (2%) | 0 | 131 | 0 | 920 (+84) |  |
| 25 | FROST BANK | TEXAS | 4,890 | 2,838 (58%) | +209 | 4,293 (88%) | +175 | 146% | 1,062 (4%) | 197 | 345 | 835 | 2,472 (+209) |  |
| 26 | ENTERPRISE BANK&TRUST | MISSOURI | 1,705 | 883 (52%) | +65 | 1,567 (92%) | +402 | 144% | 716 (6%) | 47 | 552 | 91 | 648 (+86) |  |
| 27 | TRISTATE CAPITAL BANK | PENNSYLVANIA | 1,853 | 2,366 (128%) | -132 | 214 (12%) | -139 | 139% | 1,318 (7%) | 715 | 281 | 740 | 112 (-122) |  |
| 28 | EAST WEST BANK | CALIFORNIA | 8,356 | 9,198 (110%) | +267 | 2,335 (28%) | +90 | 138% | 8,106 (14%) | 2,375 | 2,500 | 2,274 | 683 (+32) |  |
| 29 | SANTANDER BANK N A | DELAWARE | 17,585 | 12,333 (70%) | +9,769 | 11,196 (64%) | +3,389 | 134% | 11,631 (10%) | 3,862 | 3,412 | 2,325 | 6,147 (+1,585) | YES |
| 30 | PLAINSCAPITAL BANK | TEXAS | 1,206 | 7 (1%) | -0 | 1,596 (132%) | +33 | 133% | 409 (5%) | 0 | 6 | 0 | 820 (+86) |  |

Full 99-row table, the 11 banks without the split, and the top-15 by dollars: `AGENTS/REGINALD/reports/2026-12-08_ai-route-regulatory-data/ranking.md`; raw rows `route_screen.tsv`.

**Just above my $250B ceiling (my existing ledger `workbook/NDFI_COHORT.tsv`, 9/30/2026, domestic-office basis, funded only):** Truist NDFI $41.9B (business credit $22.7B, PE funds $6.4B); Huntington $19.9B (PE $4.9B, business $3.5B); Fifth Third $14.2B (PE $3.8B, business $3.3B). Truist is administrative agent on Blue Owl Capital Corp's revolver (KB ML-REG-377).


## 2. Named figures the banks state themselves (8-K exhibits 10/01 to 12/08, plus the Q3 10-Qs)

EDGAR full-text search, form 8-K with exhibits, filers with a bank or bank-holding SIC code (6021, 6022, 6035, 6036, 6712). Hits at bank filers (documents per phrase): "data center" 9, "data centers" 5 (a sixth is a SPAC filed under a bank code, dropped), "digital infrastructure" 2, "fund finance" 9, "subscription line" 0, "capital call" 19, "sponsor finance" 8. Every figure below is the bank's own; contexts are saved verbatim in `AGENTS/REGINALD/reports/2026-12-08_ai-route-regulatory-data/8k_contexts.txt`.

| Bank | What it states | Date | Accession, exhibit |
|---|---|---|---|
| First Citizens (FCNCA) | Capital call lines **$38,126M** vs $31,791M at 12/31/25 (**+$6,335M, +19.9%**; +11.5% in Q3 alone); no past dues; growth "concentrated in capital call lines" drove the reserve release | 9/30/26 | 0000798941-26-000041, EX-99.3 and EX-99.2 |
| Citizens (CFG) | Capital call facilities **$10.5B**; private credit finance **$4.5B**; data center CRE **$1.5B** (footnote: now includes loans previously in Industrial and Other) | 9/30/26 | 0000759944-26-000206, EX-99.2 |
| EagleBank (EGBN) | 6th-largest loan: **data center, construction CRE, Loudoun County VA, $75.0M**, 1.1% of loans, rated Pass, accruing, matures 4/26/2027, 54% LTV on a 3/07/2023 appraisal of $138.7M, 6.90% floating. (#8: land, C&I, Loudoun, $68.0M, LTV 23%; use not stated) | 9/30/26 | 0001050441-26-000110, EX-99.2 slide 21 |
| Regions (RF) | Data center **4.7%** of $17.6B unsecured CRE plus investor real estate (10-Q: $830M vs $502M at 12/31/25) | 9/30/26 | 0001281761-26-000063 EX-99.3; 0001281761-26-000066 EX-99.1 |
| Associated (ASB) | Data center CRE **$162M**, 0.4% | 9/30/26 | 0000007789-26-000257, EX-99.2 |
| Banc of California (BANC) | Fund finance (capital call) **$1,375M** (from $1,504M at 6/30); lender finance $2,190M | 9/30/26 | 0001628280-26-067594, EX-99.2 |
| Customers (CUBI) | Fund finance (lender finance plus capital call) the top Q3 growth vertical, **+$456M** | Q3 26 | 0001488813-26-000100, EX-99.2 |
| Zions (ZION) | NDFI $2,210M: business credit (BDCs, SBIC, senior loan funds) $945M, PE funds (capital call) $118M | 9/30/26 | 0000109380-26-000125, EX-99.2 |
| BankUnited (BKU) | NDFI $1,279M; capital call and subscription lines $279M | 9/30/26 | 0001504008-26-000088, EX-99.2 |
| SouthState (SSB) | NDFI $0.8B, 1.6% of loans; PE book is capital call lines, 50% average advance rate | 9/30/26 | 0001193125-26-427824, EX-99.2 |
| WesBanco (WSBC) | "No direct exposure to technology and software firms or data centers and related infrastructure projects"; NDFI under $55M | 9/30/26 | 0001193125-26-427870, EX-99.2 |
| First Merchants (FRME) | Sponsor finance $810.5M to 91 companies; shared national credits $936M to 88 borrowers | 9/30/26 | 0000712534-26-000073, EX-99.2 |
| Enterprise Financial (EFSC) | Sponsor finance $714M | 9/30/26 | 0001025835-26-000185, EX-99.2 |
| Coastal Financial (CCB) | Capital call lines $209.7M to venture funds via a BaaS partner | 9/30/26 | 0001437958-26-000075, EX-99.1 |

The other hits are the bank's own IT spending (First Citizens' "data center modernization"), local-economy commentary (Lakeland, Prosperity, First Keystone) or lease notes. **No bank exhibit names an AI tenant, a hyperscaler, a developer or a syndicate.**

## 3. The five data-center CRE books (Q3 10-Qs)

| Bank | Data center line | 12/31/25 | 9/30/26 | Tenant quality, pre-leasing, construction share, criticized or nonaccrual | Accession |
|---|---|---|---|---|---|
| First Citizens | CRE, data center | **not disclosed** (no line in the 2025 10-K; first shown at 3/31/26: $2,531M; 6/30 $2,722M) | $3,023M, 1.9% of loans | None disclosed | 10-Q 0000798941-26-000044, Table 39 |
| Citizens | CRE, data center | $736M | $1,544M, ~1% | None disclosed. ⚠️ Correction to my 12/08 "+110%": $844M at 6/30, so organic growth to 6/30 was +15%; the Q3 step is partly or mostly a relabel from Industrial (Industrial fell $457M in Q3), split unknown | 10-Q 0000759944-26-000213, Table 10 |
| Regions | Investor real estate, data center | $733M exposure ($421M + $312M unfunded) | $934M exposure ($637M + $297M unfunded), 7.1% of investor RE | None disclosed | 10-Q 0001281761-26-000073 |
| KeyCorp | Nonowner-occupied, data center | $695M (construction $272M) | $918M, 5.5% of CRE: **construction $439M**, mortgage $479M; national $567M, Central $261M, Southeast $90M | None by property type (nonperforming shown by region only) | 10-Q 0000091576-26-000023, Figure 10 |
| Western Alliance | CRE non-owner-occupied, data center | $253M, LTV 35.8% | $308M, 0.5% of loans, LTV 51.6% | Only LTV disclosed | 10-Q 0001628280-26-068599 |

## 4. The ten regionals with the most exposure to these routes

Chosen by combining size in dollars (who can hold a slice of a multi-billion construction loan or a sponsor's fund line) with share of tier 1 capital (how much it would matter). My judgment on the table above, stated so it can be checked.

| # | Bank | Listed? | Why |
|---|---|---|---|
| 1 | **First Citizens (FCNCA)** | Yes | $39.1B loans to private-equity funds (+$4.9B since 12/31/25 on the Call Report; its own "capital call lines" class $38.1B, +$6.3B) plus $11.7B unused; Route A 262% of tier 1; $3.0B data-center CRE, the largest disclosed by any regional found; $7.0B non-residential construction |
| 2 | **Citizens (CFG)** | Yes | Route A $41.1B, 194% of tier 1 (+$4.8B); states $10.5B capital call facilities and $4.5B private credit finance; $1.5B data-center CRE (see correction) |
| 3 | **KeyCorp (KEY)** | Yes | Route A $35.6B, 192% of tier 1 (+$2.6B); business-credit intermediaries $9.6B; data-center CRE $918M of which **$439M construction** (from $272M), $567M of it "national" |
| 4 | **Regions (RF)** | Yes | Route A $25.1B, 169% (+$1.9B); business credit $4.8B (from $3.2B) and its unused lines $5.3B (from $2.4B), the fastest growth among the large names; data-center exposure $934M |
| 5 | **Bank OZK (OZK)** | Yes | Highest construction exposure: Route B $12.1B, 212% of tier 1 ($4.6B non-residential construction plus $7.5B unused commitments); Route A 120%. No data-center line disclosed |
| 6 | **Western Alliance (WAL)** | Yes | Route A $9.0B, 112% (+$0.9B); Route B 73%; data-center CRE $308M (LTV 51.6%, from 35.8%); agent on Chicago Atlantic's BDC revolver |
| 7 | **EverBank NA** | No (private) | Route A $17.2B = 393% of tier 1, the highest of any bank over $4B of tier 1; PE funds $5.6B, business credit $5.2B |
| 8 | **Santander Bank NA** | No (Santander Holdings USA; listed preferred only) | NDFI jumped from $1.4B to $11.6B and PE-fund loans from $0 to $3.9B in nine months, tier 1 +$4.5B: a book moved into the US bank (merger flag); non-res construction $6.1B (+$1.6B). The Santander group is named (secondary) among Jupiter arrangers holding a large share; whether any of it sits in this US bank is NOT established |
| 9 | **City National (RBC)** | No (RBC-owned) | Route A $14.4B, 147%; PE funds $4.3B plus $6.1B unused, the largest unused fund-line book after First Citizens and Citizens |
| 10 | **CIBC Bank USA** | No (CIBC-owned) | Route A $16.3B, 186%; $5.2B unused PE-fund lines; construction +$0.4B |

Next five, one line each: **Pinnacle** (Route A +$10.7B and construction +$2.7B; merger flag, the Synovus combination INFERRED, not read); **Customers (CUBI)** (Route A 262% of tier 1; fund finance its top Q3 growth vertical); **M&T** (Route A $12.9B); **East West** (Route A $9.2B, 110%); **Banc of California** (Route A 175%; fund finance $1.4B). **EagleBank (EGBN)**, my matrix 5, is small on both routes but holds the one named data-center construction loan found ($75M, Loudoun, Pass).

For Will's regional-bank puts: six of the ten are listed US regionals (FCNCA, CFG, KEY, RF, OZK, WAL). Four (EverBank, Santander Bank, City National, CIBC USA) have no US-listed common stock, so exposure there does not reach a regional-bank ticker directly.

## 4b. Named at the borrowers' filings (DEWEY packet `AGENTS/REGINALD/inbox/processed/2026-12-08_from-DEWEY_ai-build-regional-lenders-named.md`, landed 16:38 ET; DEWEY's report `AGENTS/DEWEY/output/2026-12-08_ai-build-bank-lender-census.md`)

| Bank | Role, borrower | Amount | Checked by me | Size against my screen |
|---|---|---|---|---|
| Citizens Bank NA | Joint lead arranger and bookrunner, TeraWulf revolver ($400M per DEWEY); co-arrangers include Banco Santander SA New York Branch, Citibank, SMBC, Wells Fargo | share not filed | VERIFIED: arrangers clause, 0001083301-26-000092 | Already #2 on my list; any share is small against $21.2B tier 1 |
| Texas Capital Bank | Direct note to Applied Digital | **$58.5M** | VERIFIED: 'the Texas Capital Note entered into during the current quarter for $ 58.5 million', 0001144879-26-000059 | 1.6% of its $3,610M tier 1 [9/30]; #22 on my combined rank |
| First National Bank of Omaha | Administrative and collateral agent, Applied Digital credit agreement of 5/29/2026 ($350M revolver per DEWEY) | share not filed | VERIFIED: agent clause, 0001493152-26-030333 | Not visible on my routes (7% of tier 1 on Route A): a corporate loan to an AI company sits in ordinary business loans |
| Truist; M&T, Valley, Regions (and Synovus, Fifth Third, US Bank, PNC) | Agent or lenders on Blue Owl and Apollo fund revolvers; PNC also on CoreWeave and Oracle facilities | not filed | NOT checked by me (DEWEY's primary reads) | Truist, Fifth Third, PNC, US Bank are above my $250B ceiling |

So the answer to Will's question is now partly yes, by name: at least three regionals (Citizens, Texas Capital, First National Bank of Omaha) lend directly to AI data-center companies, and several more lend to the private funds that finance them. None is shown in a construction syndicate. The Banco Santander New York branch on TeraWulf is the Spanish parent's branch, not Santander Bank NA, which supports keeping the two apart.

## 5. Ways to establish a regional bank's connection to AI construction from public records

| # | Route | What it can show | What it cannot | Free? | Who in the fleet |
|---|---|---|---|---|---|
| 1 | Call Reports (FFIEC, FDIC API) | Each bank's dollars to PE funds, credit intermediaries and construction, quarterly, with unused lines (this memo) | Any borrower; whether a line backs an AI deal | Yes (FFIEC needs a free token; ours runs to 2027-01-31) | REGINALD |
| 2 | Bank 8-K earnings exhibits and decks | Data-center CRE lines, capital-call sub-books, sometimes single large loans (EagleBank) | Syndicate membership, tenants | Yes | REGINALD |
| 3 | Bank 10-Q and 10-K property tables | Data-center CRE by quarter; construction split (KeyCorp) | Tenant, pre-leasing, criticized status: none of the five discloses them | Yes | REGINALD; GIBBS for large banks |
| 4 | Borrowers' credit agreements (exhibit 10 to REIT, BDC, developer, hyperscaler filings) | The only filing that names every bank and its commitment (signature pages) | Private project companies file nothing; later assignments | Yes | DEWEY (D:L1536); BROCK for BDC revolvers |
| 5 | Developers' and sponsors' financing press releases | Lead arrangers, sometimes the bank group | Later participants; usually leads only | Yes | DEWEY; WALTER intake |
| 6 | County and state records: industrial revenue bonds, tax abatements, PILOT agreements, recorded deeds of trust, UCC filings | Trustee bank, mortgagee or secured party on a named campus | A trustee is not a lender; county by county; many recorder and UCC portals charge or need a login: **not usable by us** where they do; board minutes are free | Mixed | DEWEY (documents), AEOLUS (site geography) |
| 7 | Rating-agency and loan-market reports (S&P, Moody's, Fitch, LSTA, PitchBook LCD) | Syndicate size, pricing, secondary marks | Full reports are paywalled or need a login: **not usable by us**; free press summaries are secondary | Mostly no | BROCK (free summaries only) |
| 8 | Fed and FDIC releases: Shared National Credit review, Financial Stability Report, H.8, Quarterly Banking Profile | Aggregate size and quality of bank-held syndicated loans by industry | Any bank's name | Yes | REGINALD, LIQUID |
| 9 | SEC fund filings (BDC schedules of investments, N-PORT, Form D) | Which funds hold data-center loans; BDC revolver agents and lender groups | Bank participations in private funds that do not file | Yes | BROCK, DEWEY |
| 10 | Court dockets (PACER) | Full lender lists when a project fails | Only after failure; per-page fee: **not usable** without Will's word | No | none |

## 6. Forward view (unscored; no row registered)

- **Q4 releases (about 1/15 to 1/23/2027):** the data-center CRE lines at FCNCA, RF, KEY and WAL rise again, **about 75%** (each grew every quarter of 2026; CFG excluded because of the relabel). Any of the five names an AI tenant, hyperscaler or syndicate, **about 10%** (none did in four quarters of decks and 10-Qs). Any of the five shows a data-center CRE line as nonaccrual or criticized, **about 5%** (BROCK: bank-held AI paper marked at par 9/30; the one quoted price, Jupiter at mid-80s, sits with foreign banks and Jefferies).
- **12/31/2026 Call Reports (late January):** First Citizens' PE-fund loans above $39.1B, **about 70%** (up four quarters running; its deck credits the growth with its reserve release).
- **Meaningful alternative:** a stuck AI construction loan forces a sell-down and a US regional turns out to be a participant (a seller in the Jupiter secondary, or a lender found by DEWEY on a credit agreement). That would be learned from a press report or a borrower filing first, not from these filings.
- **What would change my mind:** DEWEY finds a regional on a data-center credit agreement's signature page; a bank's Q4 deck shows a data-center nonaccrual; Santander confirms Jupiter paper in Santander Bank NA.
- Horizon: through the Q4 releases and the 12/31 Call Reports (end of February 2027).

## 7. What a reader must not conclude

1. That any bank in the ranking holds an AI loan. The Call Report never names a borrower; "loans to private equity funds" covers every buyout, venture and real-estate fund the bank lends to.
2. That high exposure means high risk. Capital call lines are secured by investors' commitments and lose almost nothing (First Citizens: no past dues on $38.1B). A bank at 400% of tier 1 on Route A may be safer than one at 50% on construction.
3. That a US regional is in the Jupiter syndicate. None is named; the Santander group is named (secondary), and its US bank's growth is a separate fact.
4. That every change since 12/31/2025 is new lending. Mergers and transfers (merger flag at Pinnacle, Prosperity and Santander Bank: loans up more than 25%; causes not read) and reclassifications (KeyBank between categories; Citizens' data-center line) move these figures.
5. That banks over $250B are clean. Truist, Huntington and Fifth Third have large NDFI books and sit outside this cohort.
6. That a bank absent from the 8-K hits has no data-center book: KeyCorp and Western Alliance disclose theirs only in the 10-Q.

## 8. Context checked at the artifact, and what was wrong in the launch

- BROCK's lender map (KB-BRK-588 at `AGENTS/BROCK/workbook/KB.tsv` line 577; memo § lenders): verified as quoted: about 20 banks, leads SMBC and BNP Paribas, Santander and Jefferies holding, HSBC sold about $300M at about 85; secondary only (Bloomberg, Semafor via relays).
- NEXUS § 5 G6 says "REGINALD's map frozen at 3/10". That is out of date: my NDFI ledger (`workbook/NDFI_COHORT.tsv`) was refreshed to 9/30/2026 on 11/07, for 26 banks. This memo replaces it as the route map.
- The launch's "First Citizens' 12/31/2025 figure, which you did not capture": it does not exist. First Citizens' 2025 10-K (0000798941-26-000015) has no data-center line; the line first appears at 3/31/2026 ($2,531M).
- Nothing else in the launch was wrong that I found. DEWEY's borrower-side search (D:L1536) found named regionals before I finished; the launch expected the bank side to carry the naming, and it cannot.

## Receipts

- Inbox census (`python3 PROME/tools/inbox_census.py REGINALD`): before `top-level 0 · WALTER/ 0`; one packet landed mid-session (DEWEY, 16:38 ET), read, integrated (section 4b) and filed; after `top-level 0 · WALTER/ 0`.
- Site stops: none. FDIC API, FFIEC CDR and SEC EDGAR all answered; no CAPTCHA, challenge or block page. SEC calls used `scripts/sec_contact.py` with pauses of 0.25 to 0.3 seconds; the contact was never printed. Quartr not called.
- Boot: root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, my charter 5, all read to `eof: true` with `PROME/tools/boot_read.py`. STATUS whole; LESSONS first 70 lines; MEMORY structure and NEXT SESSION only; CALENDAR and ROADMAP NOT read this session (read whole at 16:13 today in my earlier session); CHARTER_REFERENCE § 2 read before the FFIEC pull. market.py, vx_ladder and boot.py not run (scoped research launch; no price is cited here). No pull, no push.
- Scripts written (desk-owned, reproducible): `AGENTS/REGINALD/scripts/ai_route_screen.py`, `ai_route_rank.py`, `ai_route_8k_search.py`, `ai_route_8k_context.py`, `ai_route_filing_context.py`. KB rows ML-REG-380 (8-K and 10-Q figures, the Citizens correction) and ML-REG-381 (the ranking).

## COMPLETION — REGINALD — 2026-12-08
STATUS: ✅ DONE (all four items; item 3's First Citizens 12/31/25 figure does not exist, explained in section 8)
CHANGED: AGENTS/REGINALD/{STATUS.md, MEMORY.md, workbook/KB.tsv (ML-REG-380, 381), archive/STATUS_rotation_2026-12-08.md (BLOCK T111), scripts/ai_route_{screen,rank,8k_search,8k_context,filing_context}.py, reports/2026-12-08_ai-route-regulatory-data/*, inbox/processed/ (DEWEY packet)}; packets to DEWEY, BROCK, TERRY; this memo
RESULT: 111-bank Call Report screen (12/31/25 vs 9/30/26) ranks the routes: First Citizens $39.1B PE-fund loans leads; top ten FCNCA, CFG, KEY, RF, OZK, WAL, EverBank, Santander Bank NA, City National, CIBC USA. Banks' own 8-Ks/10-Qs name no AI borrower; borrowers' filings (DEWEY, 3 verified by me) name Citizens, Texas Capital ($58.5M) and FNB Omaha as direct lenders to AI data-center companies. My 12/08 CFG "+110%" corrected (partly a relabel).
GAPS: Tenant, pre-leasing, criticized status on data-center lines: disclosed by none of the five. Category split absent at 11 banks $10B-$17B. DEWEY's fund-revolver lender names (Regions, M&T, Valley) not checked by me. CALENDAR, ROADMAP, NEXUS_BRIEF not updated (no dated event added; brief figures unchanged). No push (launch limit).
WILL_NEEDS: None
FOLLOW-UP: Q4 releases ~1/15-1/23/2027 (data-center lines, any nonaccrual); 12/31/26 Call Reports (FCNCA PE-fund loans); DEWEY may name more regionals on credit agreements.
Commits: e45b40e454 (desk files), 0f1ff46782 (DEWEY packet), a204606e1f (BROCK packet), 517fcd0dc0 (TERRY packet), b1ef5d3124 (DEWEY packet integrated, filed); this memo's commit is reported to PROME by message. Push: none (launch: no pull, no push). Site stops: none.
