**Verdict: HOLDS WITH CORRECTIONS.** The figures hold: price tables, hotel tax, union wages, hotel rooms and filings, with all DERIVED arithmetic reproducing. Four readings are too strong or wrong, and each changes how the report should be quoted. (1) The $104 entry price is not a three-year freeze. It has held since 2018 or 2019 (KTLA; Disney Tourist Blog 2024), so it is a long-standing price anchor, not evidence of recent refusal. (2) "Discounts got richer through 2026" is partly a change of timing and product: the cheapest resident option rose from $199 to $249, the children's offer moved seasons, and the 2025 adult summer deal disappeared. (3) "Budgeted flat for the year to June 2026" has no source. (4) The early-2025 hotel offer the report says it did not find does exist. The verdict sentence survives only in a weaker form (see §5).

**Checker:** independent checker for PROME, 2026-12-16, run about 10:00 to 10:21 ET (stamp by `date`). No git writes. Downloads: `/tmp/claude-1000/s/840888924019/scratchpad/dlr-check/` (my own copy of the Anaheim annual report PDF, pages 10, 35 and 183 re-extracted with pdfminer). Every web figure below was retrieved 2026-12-16.

---

## 1. Claim table

| # | Claim | Where in REPORT.md | What I did | What I found | Result |
|---|---|---|---|---|---|
| 1 | Disney publishes nothing about Disneyland on its own (no attendance, per-visitor spending, occupancy or profit split) | §0 item 1; §1 | Grepped `raw_fy26_10k.txt`, the three `raw_q*_call_transcript.txt` files and `raw_q4fy26_recast_segments.txt` for disneyland / anaheim / california (10-K 49 / 1 / 25 hits; Q1 4; Q3 3 and Anaheim 2; Q4 1 and Anaheim 1). Read the 10-K key-metrics table (lines 4300 to 4405) | Every 10-K hit is descriptive (land, themed areas, rooms, segment lists). The metrics table has only Domestic and International columns: Domestic attendance +3% FY26 / −1% FY25, per capita +4% / +5%, occupancy 88% / 87%. No Disneyland figure in any transcript; the Q3 hits are the analyst's question and an attraction mention; the Q4 hit is Avengers Campus "double in size by 2028" (lines 579 to 581) | CONFIRMED |
| 2 | $104 lowest tier unchanged over three yearly rounds | §0 item 2; §2a; §6b "same $104 entry day for three years" | Fetched DTB 2024-10-09, 2025-10-08 and 2026-10-06; KTLA 2025 article; Laughing Place 2026-10-06 | $104 in all three rounds (DTB ×3, Laughing Place 2026). **But** KTLA (2025 round) says Tier 0 has been $104 "since 2018", and DTB 2024-10-09 says "the base price has not gone up in 5 years". A search result puts it at "unchanged since 2019". The entry freeze therefore runs about 6 to 7 years, through the 2021 to 2023 demand boom | TOO STRONG / incomplete: the right statement is "unchanged since about 2018 to 2019 (KTLA; DTB), not since 2024" |
| 3 | 2026-10-06 round froze Tiers 5 and 6, all multi-day tickets, all Magic Keys and parking; Tiers 1 to 4 +$5 | §0 item 2; §2a | DTB 2026-10-06 and Laughing Place 2026-10-06 (two sources) | Both sources give Tiers 1 to 4 +$5 and Tiers 0, 5 and 6 unchanged, and both report no increase on multi-day tickets, Magic Keys or parking. DTB lists every Magic Key and parking price unchanged (car $40). The Laughing Place table matches DTB cell for cell | CONFIRMED |
| 4 | Park Hopper add-on raised in 2026 ("from 75 to 140"); "Disney moved price to the add-ons" | §2a table and point (4) | Same two sources | DTB says the add-on "now starts at $75 and can cost up to $140", but the same article also says the hopper is unchanged (internally inconsistent). Laughing Place says multi-day tickets **and Park Hopper** saw no increase. Only the Lightning Lane Multi Pass rise ($34 to $35 pre-arrival, $37 to $38 same-day) is confirmed by both | TOO STRONG: the hopper rise is disputed between sources and inside DTB. "Moved price to the add-ons" rests on +$1 Lightning Lane only |
| 5 | Unweighted mean tier rise +5.4% / +3.3% / +1.8% | §0 item 2; §2a; `price_history.csv` | Recomputed in Python from the csv cells | 5.37 / 3.26 / 1.84. All 7×3 tier changes reproduce to one decimal | CONFIRMED (arithmetic). The measure is weak: Tier 0 adds 0% every year, and day mix is unknown |
| 6 | csv cells against two sources | `price_history.csv` | DTB ×3 rounds; KTLA (2025); Laughing Place (2026); Visit Anaheim (Oct 2024 kids/hotel release) | All 1-day tiers, 2/3/4/5-day, Lightning Lane $30/$32/$34/$35, Magic Keys (Inspire 1,649/1,749/1,899; Believe 1,249/1,374/1,474; Enchant 849/974/974; Imagine 499/599/599) and parking $35 to $40 (2025) match DTB. KTLA independently confirms Tier 6 $206 to $224, 5-day $511 to $520, the Inspire and Believe moves, the Enchant and Imagine freeze and parking +$5 | CONFIRMED |
| 7 | Calendar mix: Tier 0 days 26 to 46 (2025); 2026 "Tier 0 gained days"; Tier 6 holiday-only; "list average may have risen less ... or fallen" | §2a "Calendar mix" | KTLA; DTB 2026-10-06 | 26 to 46 confirmed (KTLA). DTB 2026 also says **"there are now more Tier 3 and Tier 4 days"**, the tiers that were raised. The report omits this. Mix moves both ways | TOO STRONG (one-sided): mix shifted toward both the cheapest tier and the raised middle tiers; the direction of the effective price is UNKNOWN, not "less, or fallen" |
| 8 | Discounts "richer through 2026": residents, Jan to May | §0 item 3; §2c row 1 | ABC7 2024-12-06; WDWNT 2025-10-08; DTB 2026-12-01; Disney 2027 offer page | 2025 offer: 3-day **1-park $199** or hopper $289. 2026 and 2027 offers: **3-day Park Hopper only, $249**; the Disney 2027 page shows no 1-park option. The hopper is 13.8% cheaper (reproduces), but the cheapest entry to the offer rose $199 to $249 (+25%, DERIVED). Eligibility: DTB says all Californians in 2026. WDWNT's body says "California residents" but its page description says "Southern California residents", and no ZIP range is sourced. 2026 sales stopped about April 1 or 2 (DTB gives both dates) because reservations ran out | TOO STRONG: richer for hopper buyers and non-SoCal Californians, dearer for a 1-park buyer. It is a product change, not a like-for-like discount |
| 9 | Children's offer "2026 much richer than 2025" | §2c row 4 | Visit Anaheim (Disney release dated 2024-10-03); search results showing Disney's own offer pages | 2025: ages 3 to 9, $50, 1-park, Jan 7 to Mar 20 (73 days), hopper an add-on. 2026: summer, hopper included, May 22 to Sep 7 (109 days). This compares an early-year offer with a summer offer, which breaks the report's own "same season the year before" rule. No early-2026 children's offer was found, and no summer-2025 one | TOO STRONG: partly a change of timing. Early 2026 lost a children's offer that early 2025 had |
| 10 | Disney hotels Jan to May: 2025 "not found" | §2c row 3; csv | Visit Anaheim, Disney release dated 2024-10-03 | **An early-2025 hotel offer existed**: up to 25% off 4+ night stays, Jan 7 to Mar 20, 2025 (73 days), booking from 2024-10-22. Also up to 20% at the Grand Californian and Disneyland Hotel, and 10% Sun to Thu at Pixar Place. The series is 2025: 25% / 4+ nights / 73 days → 2026: 25% / 3+ nights / 141 days → 2027 so far: 20% / Sun to Thu / 53 days | WRONG ("not found"). The direction stands: 2026 richer than 2025, 2027 so far less rich than 2026 |
| 11 | Summer general public: the 2025 adult deal was replaced by children's and evening offers | §2c row 5 | DTB 2026-12-01 (lists the 2025 summer deal at $360 3-day / $400 4-day) | Confirmed. This cuts against "richer through 2026" for adults who are not Anaheim residents | CONFIRMED (and it undercuts claim 8) |
| 12 | Anaheim residents: 2025 $70 all ages 3+, 53 days, phone only; 2026 $71 / $104 hopper / $50 ages 3 to 9, 81 days | §2c row 6 | KTVU 2025-07-24; Fox LA 2026-07-07 | All terms match; day counts reproduce (53, 81) | CONFIRMED |
| 13 | Anaheim hotel tax FY2025 $243.757M, −1.5% | §3a; csv | Downloaded the ACFR PDF myself (ocauditor.gov) and extracted pages 35 and 183 | p35: "$243,757 and had a decrease of $3,827 (2%)"; p183: 243,757 / 247,584 / 224,352 / 177,057 / 29,797 / 122,735 / 161,948 / 154,925 / 149,566 / 137,570. −1.55% reproduces. City causes quoted correctly | CONFIRMED |
| 14 | FY2026 "about flat", "budgeted flat for the year to June 2026"; +3.8% "on the city's 2026 estimate" | §0 item 4; §3a; §6a; csv | Fetched Voice of OC 2026-06-24 | The article gives "a 3.8% increase ... hitting $253 million" for FY2027 but **does not say what the 3.8% is measured against** (actual, estimate or budget), and gives **no FY2026 figure**. "Budgeted flat for FY2026" appears in no source. 253 ÷ 1.038 = 243.7 reproduces, but its label is an assumption | TOO STRONG: FY2026 should read UNKNOWN. If the base is the FY2026 adopted budget, 243.7 is a budget set before FY2025's decline was known, not an estimate |
| 15 | Hotel rooms 2,400 of 25,400, 9.4%; US hotel figures about 91% Orlando | §0 item 1; §1 | 10-K lines 1029 to 1031, 1076 to 1077 | 23,000 rooms + 3,900 vacation club units (WDW); 2,400 + 180 (DLR); both as of 2026-10-03. 2,400 / 25,400 = 9.45%; 23,000 / 25,400 = 90.6%. With vacation club units included it is 91.2%, so the statement holds either way | CONFIRMED |
| 16 | Union contract: $19.90 to $24.00 (nearly 21%), to $26.00 (+30.7%); $1 in years 2 and 3; longevity; 90% new-hire; back pay from 2024-06-17 | §5 | Fetched the Disney Experiences page 2024-07-29 | All terms match. 24 / 19.90 = +20.6%; 26 / 19.90 = +30.7% | CONFIRMED |
| 17 | "Nearly 9,000" covered | §5 | CBS LA 2024-07-24; search result (OCBJ) | CBS LA: about **14,000** workers in the four-union coalition. OCBJ: about **9,500** eligible to vote. Neither says 9,000 | WRONG / unsourced: use "about 14,000 represented (CBS LA 2024-07-24); about 9,500 eligible to vote (OCBJ)" |
| 18 | Contract expiry "about June 2027 (INFERRED)" | §5; §7 | CBS LA | The prior contracts expired on **different dates**: Disneyland Park June 16 (2024), California Adventure and Downtown Disney **Sept 30** (2024). No 2027 date is stated anywhere I found | TOO STRONG as a single date: about June to September 2027 by inference. Still INFERRED |
| 19 | TEA 2025 visits and the 36% share | §1; §3c | Fetched Attractions Magazine 2026-10-27 | All figures match. Magic Kingdom, EPCOT, Hollywood Studios and Animal Kingdom sum to 49,003,000. (17.406 + 10.090) / 76.499 = 35.9% | CONFIRMED |
| 20 | CoStar October 2026: Anaheim RevPAR −2.1% to $169.69; US +9.0% | §0 item 4; §3b | Fetched Hospitality Net | Matches. The release gives no date and no Anaheim occupancy or rate | CONFIRMED |
| 21 | CEO's "local resident growth" read as Anaheim | §6a "Disney's own words" (Anaheim column) | Read Q3 transcript lines 690 to 780 | D'Amaro (CEO) is answering about "our domestic parks specifically", i.e. Walt Disney World plus Disneyland. The Q4 call names "Florida residents" for targeted promotions | TOO STRONG in §6a: not Anaheim-specific (§1 quotes it correctly) |
| 22 | Walt Disney World peak $209 to $229 | §2b | Not re-fetched (taken from the first-pass report); one search result instead gives Magic Kingdom peak $199 to $209 | Conflicting secondary reports | NOT CHECKABLE in the time box (the figure is inherited, not this report's own) |
| 23 | Comcast, Six Flags and United Parks quarterly figures | §4 | Not fetched | none | NOT CHECKABLE (time box) |

---

## 2. Counterexamples (mine, not in the report)

| # | Counterexample | Test | Result |
|---|---|---|---|
| C1 | **The entry freeze is a marketing anchor, not guest refusal.** If $104 held through the 2021 to 2023 boom, its holding in 2024 to 2026 says nothing new about the local guest | KTLA (2025 round): $104 "since 2018"; DTB 2024: "not gone up in 5 years" | **Holds against the report.** Two independent sources. The "three years running" entry-freeze argument in §2a(1) and §6b should be dropped. Only the 2026 freezes of the top tiers, multi-day tickets, passes and parking are new |
| C2 | **The freeze came with a mix shift toward raised tiers (an effective rise).** | DTB 2026-10-06: "there are now more Tier 3 and Tier 4 days"; Tier 0 also gained days; Tier 6 cut to holidays | **Partly holds.** Mix moved in both directions. The effective average list price is UNKNOWN, not "less, or fallen" |
| C3 | **The 2025 top-tier +8.7% and the 2026 "freeze" are a re-tiering, not a price pause.** Tier 6 was redefined as holiday-only in the 2025 round | DTB 2025-10-08: Tier 6 cut to fall-break Saturdays, Nov 8 and the Thanksgiving, Christmas and New Year weeks, none after 2026-01-03. 2026 round: none after 2027-01-02 | **Holds.** The $206 to $224 rise came with fewer Tier 6 days, so the 2025 rise was partly a re-tiering. The 2026 "top-tier freeze" freezes a top tier that had just been narrowed to holiday dates in 2025, not a broad one |
| C4 | **A regional or competitive pattern, not Disney's guest specifically.** | TEA 2025: Universal Studios Hollywood −8.0%, Knott's −4.2%, Magic Mountain −4.0%, SeaWorld San Diego −0.2%, Disneyland +0.4%. Comcast cites "increased promotional activity" (report §4, unverified by me). Universal Hollywood 2026 price changes: SEARCH-NOT-FOUND | **Partly holds (INFERRED).** The Southern California market fell in 2025 while Disneyland held. A Disney freeze could be a competitive response, or Disney holding share, rather than its own guest refusing. Whether competitors also froze is UNKNOWN |
| C5 | **Orlando holds its entry price too, so "a ceiling Orlando has not" is too strong at the low end.** | One search: WDW lowest 1-day "$119 ... the same as in 2025" (secondary, single source) | **Weakly holds (INFERRED, one secondary source).** Orlando differs at the peak, not at the floor |
| C6 | **Discounts "richer" is partly a change of product, timing and who qualifies.** | Claims 8 to 11 above | **Holds.** Resident 1-park option removed ($199 → $249 hopper only); children's offer moved from early year to summer; adult summer deal dropped; 2026 resident eligibility widened, then narrowed in 2027 |
| C7 | **A political or tax context explains a freeze.** Anaheim's gate tax and ticket tax debate (Oct 2025, continued 5-2, not adopted), the DisneylandForward obligations, and the CA affordability climate | Voice of OC 2026-06-24 confirms Councilwoman Rubalcava's unsuccessful gate-tax push | **Candidate, untested.** It coincides in time; there is no evidence it caused the freeze |
| C8 | **New-attraction cycle.** Disney raises price with new capacity. Anaheim's big projects (Avengers Campus doubled by 2028, Coco, Avatar) are not open, while Orlando gets capacity in 2027 (Q4 call) | Q4 FY26 call lines 579 to 581, 849 to 851 | **Candidate.** It also explains WDW's peak rise against Disneyland's freeze without any guest refusal |
| C9 | **Disney's stated reason.** | Laughing Place quotes Thomas Mazloum (via CNN): prices set "market by market, rather than with one broad brush"; Theme Park Insider (search result only, site reset the connection) reports Magic Key no-show penalties dropped | Management frames it as market-by-market yield, which is consistent with a ceiling but does not prove refusal |

---

## 3. Citation sample (operator standard: value, period, basis, source and location, class, retrieval date)

| # | Figure | Missing or defective part |
|---|---|---|
| 1 | US attendance +3% / −1% (§1) | complete (10-K lines, PRIMARY). OK |
| 2 | 2,400 rooms (§1) | complete. OK |
| 3 | 9.4% rooms share (§1) | DERIVED, reproduces. OK |
| 4 | About 36% visit share (§1) | DERIVED, reproduces; SECONDARY labelled. OK |
| 5 | Tier prices (§2a) | complete in the csv. OK |
| 6 | +5.4 / +3.3 / +1.8% (§2a) | reproduces; basis stated. OK |
| 7 | Tier 0 days 26 to 46 (§2a) | **no article date** (the KTLA URL is undated); period loosely "2025 calendar" |
| 8 | Park Hopper $75 to $140 (§2a) | **source conflict not disclosed** (Laughing Place: no hopper increase; DTB contradicts itself) |
| 9 | Parking $35 / $40 (§2a) | conflict disclosed. OK |
| 10 | Hotel tax $243.757M (§3a) | complete, PRIMARY, page cited, reproduced. OK |
| 11 | FY2026 about $243.7M (§3a, csv) | **basis asserted without source** ("on the city's 2026 estimate"; the source gives no base) |
| 12 | Week ending 2025-09-13 −24.2% to $149.80 (§3b) | **no URL, no date, no location**: "search extract of CoStar release" |
| 13 | Jan to Apr 2026 RevPAR "nearly 12%" (§3b) | publication date inferred ("June 24 (2026 by its data)"). Weak |
| 14 | Comcast −4.4%, $2.60B, EBITDA −17.1% to $780M (§4) | release figures **"via search extract", no URL** for the Morningstar copy |
| 15 | United Parks figures (§4) | **truncated URL** (`tradingkey.com/news/transcripts/262283681-`) |
| 16 | Six Flags figures (§4) | "PRIMARY content via SECONDARY hosts". Acceptable as labelled; unverified |
| 17 | Union $19.90 / $24 / $26 (§5) | complete, PRIMARY, verified. OK |
| 18 | "Nearly 9,000" covered (§5) | **no URL, no date**; **figure contradicted** (about 14,000 represented; about 9,500 eligible voters) |
| 19 | Kids 2025 offer (csv) | class **"PRIMARY via search extract"** overstates: the primary page now redirects, so the figure is a search snippet. Terms are correct (Visit Anaheim republication of the Disney release) |
| 20 | Early-2027 hotel offer 20% / 53 days (csv) | **no specific URL** ("Disney offers listing") |
| 21 | Fall-2026 hotel offer (csv) | URL is an unrelated offer page that "redirects to current listing". Location defective |
| 22 | 2026 resident eligibility "ALL California (ZIP 90000-96199 per search extract)" (csv) | **ZIP range unsourced**; WDWNT's page description says "Southern California". Conflict not disclosed |
| 23 | WDW peak $209 to $229 (§2b) | inherited from the first-pass report; conflicting secondary ($199 to $209) seen in search |

No DERIVED figure failed to reproduce: tier changes, means, 9.4%, 91%, 36%, −1.5%, 243.7, −13.8%, 54.7%, +30.7%, +20.6%, +9.6% and all ten day counts reproduce. No SECONDARY figure is presented as PRIMARY except #19 (a search snippet labelled primary).

---

## 4. The verdict sentence

The report says: "supports 'price power is capped' more than 'price power is cracking'" and "strengthens the price leg".

- **What survives:** in October 2026 Disney froze Disneyland's top tiers, multi-day tickets, every Magic Key and parking (two sources), while raising Orlando's peak. Discounts were reshuffled toward locals and children, and volume held (TEA +0.4% in 2025; resident offer sold out). That is consistent with a cap.
- **What does not survive:** (a) the "$104 for three years" evidence: it is a 6 to 7 year anchor; (b) "the payer refusing list price": nothing observed here shows refusal, and the volume data (hotel tax −1.5% FY2025, RevPAR −2.1% Oct 2026) are hotel-guest measures, not day-tripper measures; (c) "richer discounts through 2026": mixed once timing and product are matched; (d) "Disney moved price to the add-ons": only Lightning Lane +$1 is confirmed.
- **Alternatives the evidence does not exclude** (candidates, none tested): a regional competitive response (USH −8%, Knott's −4.2% in 2025); a capacity and new-attraction cycle (Anaheim expansions open 2027 to 2028); a pause after the large 2025 step (Inspire +8.6%, Believe +7.3%, parking +14.3%, Tier 6 +8.7%); a re-tiering of Tier 6; a political or tax context (gate tax debate, DisneylandForward); a mix shift toward Tier 3 and 4 days, which may make the freeze smaller than it looks.
- **Fair wording:** "Disneyland's October 2026 round is consistent with a cap on list price for repeat local products (passes, parking, multi-day). It is equally consistent with a competitive or capacity-cycle pause, and it is not evidence of price power cracking."

---

## 5. What PROME should correct before quoting this (most consequential first)

1. **Drop "the $104 entry day for three years" as evidence.** Tier 0 has been $104 since about 2018 to 2019 (KTLA 2025: "since 2018"; DTB 2024-10-09: "not gone up in 5 years"). It held through the boom, so it is an anchor, not refusal. This affects §0 item 2, §2a(1), §6a and §6b.
2. **Replace "Discounts got richer through 2026" with "reshuffled".** Richer for hopper buyers, non-SoCal Californians, Anaheim residents and summer children. Dearer or removed for 1-park residents ($199 to $249 hopper only), early-year children, and summer adults (2025's $360/$400 deal gone). The children's row compares different seasons.
3. **FY2026 Anaheim hotel tax is UNKNOWN.** Delete "budgeted flat for the year to June 2026" and "on the city's 2026 estimate". Voice of OC gives no base for the 3.8% and no FY2026 figure. Affects §0 item 4, §3a, §6a and the csv.
4. **Calendar mix is two-sided.** Add DTB 2026-10-06's "more Tier 3 and Tier 4 days" and state that the direction of the effective price is UNKNOWN.
5. **"Disney moved price to the add-ons" is unsupported.** The Park Hopper rise is disputed (Laughing Place: no increase; DTB contradicts itself). Only Lightning Lane +$1 is confirmed.
6. **The early-2025 hotel offer exists:** up to 25% off 4+ nights, Jan 7 to Mar 20, 2025 (Disney release 2024-10-03 via Visit Anaheim). Correct "not found"; the direction is unchanged.
7. **"Local resident growth" in §6a is Disney-wide (Florida included),** not Anaheim.
8. **Union coverage:** about 14,000 represented (CBS LA 2024-07-24), not "nearly 9,000". The expiry is inferred as about June 2027 for Disneyland Park and about September 2027 for California Adventure and Downtown Disney, because the prior contracts expired June 16 and Sept 30, 2024.
9. **Citation repairs:** the URL for the week ending 2025-09-13; the full United Parks URL; the Comcast release URL; the KTLA article date; the early-2027 and fall-2026 hotel offer URLs; the 2026 resident ZIP range (unsourced) and the WDWNT "Southern California" conflict; reclassify the kids-2025 cell as a search snippet.
10. **"A ceiling Orlando has not"** holds at the peak only. One secondary source puts WDW's floor flat at $119 in 2025 to 2026 (INFERRED, single source).

---

## 6. Site stops and access log (this check)

| Site | What happened | Action |
|---|---|---|
| themeparkinsider.com | connection reset (ECONNRESET) on one request | not a refusal page; not retried; content seen only as a search snippet |
| ocauditor.gov | HTTP 200, PDF served | used |
| disneyland.disney.go.com | offer detail page answered normally | read the 2027 SoCal offer page only; no purchase or booking flow |
| disneytouristblog.com, laughingplace.com, ktla.com, wdwnt.com, abc7.com, visitanaheim.org, voiceofoc.org, disneyexperiences.com, cbsnews.com, attractionsmagazine.com, hospitalitynet.org, foxla.com, ktvu.com | answered normally | used |
| All listed do-not-contact sites, SEC EDGAR, anaheim.net | not contacted | none |

No CAPTCHA, challenge or block page was met. No stops were triggered.

**Not checked (time box):** the Comcast, Six Flags and United Parks figures (§4); the Walt Disney World $209 to $229 peak; Universal Hollywood and Knott's 2026 price moves; the Magic Key Explore $999 on Disney's passes page; the Visit Anaheim 26.5M; the HVS Jan to Apr +12%; the DTB 2026-11-10 general-public 20% offer (the 2027 20% deal was confirmed via DTB 2026-12-01).
