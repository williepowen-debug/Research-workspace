import json
C=[]
C.append(dict(id="SIG-W-20261218-010",slug="Fed-H8-week-to-Dec-9-first-to-cover-the-bank-selloff-small-bank-deposits-plus-12.7B-borrowings-minus-2.1B-no-run-visible-REGINALD-line-not-met-levels-re-benchmarked-REGINALD-LIQUID",
title="First Fed bank data covering the start of the December bank selloff: small-bank deposits rose $12.7 billion and borrowings fell $2.1 billion in the week to 12/9; no sign of a run. The latest week of the selloff is not in it",
body="""# Fed H.8, week ended Wed 12/9 (released 12/18, 16:15 ET)

Billions of dollars, seasonally adjusted, small domestic banks unless stated.

| Line | 12/2 | **12/9** | Change |
|---|---|---|---|
| **Deposits** | 5,711.1 | **5,723.8** | **+12.7** (not adjusted: +12.0) |
| **Borrowings** | 288.4 | **286.3** | **-2.1** |
| Cash | 477.4 | 476.7 | -0.7 |
| Commercial property loans | 2,104.1 | 2,106.2 | +2.1 |
| Large-bank deposits | 12,606.0 | 12,639.9 | +33.9 |
| All banks, deposits | 19,930.1 | 20,000.0 | +69.9 |
| All banks, loans to non-bank lenders | 2,144.8 | 2,150.8 | +6.0 |

**REGINALD's change-of-mind line** (borrowings up more than about $7B in a week with deposits down): **not met**; both moved the other way.

**So what:** regional bank shares fell from 12/3, but money did not leave small banks in that first week. That fits a fall about earnings and loan worries, not funding.

**Limits that matter**
- **The data stop on 12/9.** KRE's lowest close of the fall so far was $60.24 on 12/15. The next release covers the week to 12/16; its date falls around Christmas and I have not checked it.
- This is a total for thousands of banks, estimated from a sample. One bank in trouble would not show.
- **Do not compare with last week's figures.** The Fed re-based everything to the September bank reports. Small-bank borrowings for 12/2 are now $288.4B, not $299.3B; deposits $5,711.1B, not $5,715.8B. That is a data revision, not money moving.

**Action, REGINALD:** grade it against your line, and restate your stored H.8 levels on the new basis.""",
source="Federal Reserve H.8 release of 2026-12-18, read at federalreserve.gov 16:16 ET (seasonally adjusted tables for all, large and small domestically chartered banks; 12/2 prior vintage from ML-REG-395)",
origin=["WALTER calendar"],action=["REGINALD"],info=["LIQUID","GIBBS","KREW","WAL","HENRY","CREED","BROCK","RED","PROME"],
precedence="PRIORITY",signal_type="data-release",confidence=0.97,confidence_language="confirmed: read at the Federal Reserve; the cause reading is mine",
cluster="BANK_COLLATERAL",domain="BANK_FUNDING",entities=["H.8","small domestically chartered banks","deposits","borrowings","KRE","ML-REG-395"],
dispatch_note="PRIORITY leg: held KRE and WAL puts, and REGINALD's registered change-of-mind line on weekly borrowings (not met). Awaited release, named in PROME's brief.",
route_origin="calendar 7i",route_summary="H.8 w/e 12/9: small deposits +12.7B, borrowings -2.1B; no run; rebenchmarked to Sept Call Report"))
C.append(dict(id="SIG-W-20261218-011",slug="CORRECTION-of-20261218-005-Florida-added-4600-jobs-in-November-not-5200-which-matches-private-jobs-only-LABOR",
title="Correction of 20261218-005: Florida added 4,600 jobs in November, not 5,200; the larger figure appears to be private jobs only (LABOR)",
body="""# Correction of 20261218-005: Florida jobs (LABOR, 12/18)

| Point | Card 005 said | Now |
|---|---|---|
| **Florida jobs, November** | '+5,200 jobs on the month' | **+4,600** (10,046,700 to 10,051,300, all nonfarm) |
| Why the unemployment rate fell | open question | **People found work:** employment +21,811 on the month; the labor force barely moved (+507) |
| Over the year | not stated | share of people in the workforce slipped, 57.6% to 57.3% |

**Cause:** WALTER took the figure from a local news page. 5,200 matches the private-sector change (government -600); that match is LABOR's inference.

**Direction:** everything else on 005 **HOLDS**: 4.1%, 456,000 people, sixth straight fall. Neither jobs figure is statistically significant.

**Basis:** LABOR read the BLS state release (USDL-26-1862, Table 3); WALTER has not.""",
source="AGENTS/WALTER/inbox LABOR packet 2026-12-18 (198b43f0d0), read whole; KB-LAB-318",
origin=["LABOR"],action=[],info=["LABOR","CARL","CORAL","BOND","SAM","HENRY","LIQUID","MARCO","NEXUS","RED","PROME"],
precedence="ROUTINE",signal_type="correction",corrects=["SIG-W-20261218-005"],corrects_direction="Florida jobs figure only: +4,600, not +5,200; everything else HOLDS",
kill_strings=["+5,200 jobs on the month"],confidence=0.95,confidence_language="owner read the BLS release",
cluster="CONSUMER_STAGFLATION",domain="LABOR",entities=["Florida","BLS","nonfarm payrolls"],
dispatch_note="WALTER own error, fixed at once. R1 row COR-20261218-11 in the same commit; banner on 005.",
route_origin="LABOR packet",route_summary="CORRECTION of 1218-005: Florida Nov jobs +4,600 not +5,200; rest holds"))
C.append(dict(id="SIG-W-20261218-012",slug="CORRECTION-of-20261215-038-and-20261216-012-junk-index-drop-in-first-January-reading-now-HY-8-to-19bp-CCC-60-to-230bp-because-CSC-Optimum-leaves-too-not-credit-relief-LIQUID",
title="Correction of 20261215-038 and 20261216-012: the first January junk-bond reading should fall much more than we said, about 8 to 19 bp overall and 60 to 230 bp for CCC, because Optimum's bonds leave the index too. It is arithmetic, not better credit (LIQUID)",
body="""# Correction: the January junk-spread drop is bigger than we said (LIQUID, 12/18)

| First reading on the new index basket: dated 1/4/2027, published about 1/5 | Was | Now |
|---|---|---|
| **CCC spread** | about 5 to 9 bp lower, or 12 to 21 with Embarq (012); 8 to 24 (038) | **about 60 to 230 bp lower** |
| **Whole high-yield spread** | about 2 to 4 bp lower (038) | **about 8 to 19 bp lower** |

LIQUID leans to the upper half of both ranges.

**Why:** Optimum's CSC Holdings filed for Chapter 11 on 12/16 and leaves at the same 12/31 change. It is 0.379% of the fund that tracks the index [12/17]. LIQUID also had CCC at 11% of the index; it is about 7.1%.

**Brightspeed** may not be in the index at all (its 2031 notes are not in that fund). If it is, add about 2 bp to the whole and 9 bp to CCC.

**So what:** the spread was 371 bp on 12/17. An early-January fall of this size would look like relief and would not be. **Any rule that needs spreads to fall must leave this step out.**

**Not affected:** readings dated 12/30 or 12/31, and forecasts ending on them; they still use the old basket. The +/-10 bp Brightspeed noise to 12/30 on 038 is not addressed by this packet.

**Unverified:** how ICE prices or caps a defaulted bond. That is why the CCC range is so wide; ICE's site refused LIQUID on 12/18.

**Direction:** same sign, much larger. REGINALD and TERRY have this from LIQUID directly.""",
source="LIQUID packet 2026-12-18 (32d7c9c8cf), read whole; AGENTS/LIQUID/research/2026-12-18_due-row/NOTE.md section 5, read; KB-LIQ-187",
origin=["LIQUID"],action=[],info=["HENRY","BROCK","RED","BOND","NEXUS","VIOLET","REGINALD","LIQUID","PROME"],
precedence="PRIORITY",signal_type="correction",corrects=["SIG-W-20261215-038","SIG-W-20261216-012"],corrects_direction="Larger: HY 8 to 19 bp, CCC 60 to 230 bp in the cell dated 1/04/2027; same sign, still index arithmetic",
kill_strings=["about 5 to 9 bp","about 12 to 21 bp in total"],confidence=0.75,confidence_language="owner's estimate; ICE's treatment of defaulted bonds not verified",
cluster="PC_STRESS",domain="PRIVATE_CREDIT",entities=["CSC Holdings","Optimum","Brightspeed","ICE BofA CCC","ICE BofA HY","SPHY","KB-LIQ-187"],
dispatch_note="PRIORITY leg: registered high-yield and CCC lines (REG-T-04 exit) read this series. R1 row COR-20261218-12 in the same commit; banners on 038 and 012.",
route_origin="LIQUID packet",route_summary="CORRECTION of 1215-038 and 1216-012: Jan 4 cell HY -8 to -19bp, CCC -60 to -230bp on CSC exit; index arithmetic"))
C.append(dict(id="SIG-W-20261218-013",slug="Closing-notes-Dec-18-SP500-7301-plus-1.5pct-KRE-61.19-lagged-QQQ-677.90-voids-TERRY-put-card-47-firms-on-US-blacklist-Navig8-tanker-hit-Dec-17-named-by-India",
title="Closing notes Fri 12/18: the S&P 500 closed up 1.5% at 7,301 while regional banks slipped; the US blacklisted 47 firms, 43 of them chip-related; India names a tanker hit in Hormuz on 12/17",
body="""# Closing notes, Fri 12/18

| # | Item | Read how | Owner |
|---|---|---|---|
| 1 | **Closes:** S&P 500 **7,301.33 (+1.46%)**, back over HENRY's 7,200 line; VIX 17.15 (20.38 Thursday); QQQ **677.90**, over 672.16, so TERRY's approved put card is VOID, never filled; **KRE 61.19 (-0.23%)**, $1.19 above REGINALD's $60 line | vendor daily bars 16:16 ET; TERRY fc90f21ba2 | combo:HENRY/levels HENRY, QUBE, REGINALD, KREW |
| 2 | **47 firms added to the US export blacklist**, 43 chip-related; none is Nvidia, a server maker or a US cloud. Replaces the title-only row 14 on 20261218-009 | VULCAN read the Federal Register (2026-26009) | combo:VULCAN/export-controls VULCAN, ZHAO, HAWK |
| 3 | **Navig8 Prestige JKB** (20261218-007, date unknown) was hit by an unknown projectile crossing Hormuz on **12/17**; all 15 Indian crew safe. Attributed to India's shipping minister | Gulf News 12/18, read | combo:FALCON/ship-strikes FALCON, BRENT, HAWK |
| 4 | **Date conflict on Iran's claim that four tankers hit mines:** Gulf News puts it on Thursday 12/17; the statement on 20261216-030 was about Wednesday 12/16. I could not tell whether it is one claim or two. **Count it once** unless FALCON finds a second statement | Gulf News read; 030 | combo:FALCON/ship-strikes FALCON |
| 5 | World seaborne diesel exports recovered in October (EIA); India cut its diesel export tax to 0.50 rupees a liter from 12/17; China's November fuel exports +12% | titles only, not read; the EIA site refused one request | combo:BRENT/diesel BRENT, HENRY |

**So what:** the index rally did not reach regional banks. That gap, not the headline, is what matters for the bank puts. The week's bank funding data are on 20261218-010.""",
source="Yahoo daily bars read 2026-12-18T21:16Z; VULCAN packet 8fc87e0a40; Gulf News 12/18 (read by a helper); Research-Intake titles 12/17 and 12/18",
origin=["WALTER sweep","VULCAN","TERRY","RESEARCH-INTAKE"],action=[],info=["HENRY","QUBE","REGINALD","KREW","VULCAN","ZHAO","HAWK","FALCON","BRENT","RED","PROME"],
precedence="ROUTINE",signal_type="event",confidence=0.85,confidence_language="mixed: each row states how it was read",
cluster="MISC",domain="META",entities=["S&P 500","KRE","QQQ","Entity List","Navig8 Prestige JKB","EIA"],
dispatch_note="WQ-622 A small-items fold at the close.",
route_origin="closing sweep",route_summary="S&P 7,301.33, KRE 61.19, QQQ 677.90 voids TERRY card; 47 firms blacklisted; Navig8 hit 12/17"))
json.dump(C,open('/home/willi/Research-workspace/AGENTS/WALTER/research/2026-12-18_walter-catchup/cards4.json','w'),indent=1,ensure_ascii=False)
