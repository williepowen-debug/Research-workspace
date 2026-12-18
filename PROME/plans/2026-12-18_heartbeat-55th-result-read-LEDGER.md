# HB55 result read ledger (start 17:44)
P1: 1 cmp SAME; 2 cold cmp SAME; 3 cmp SAME; 5 21,785 B 67% PASS; 6 Book line identical (will_brief output matches line 63)
## PART 1 (all PASS)
1 cmp HEAD:HEARTBEAT.md vs archive snapshot: identical (no output, SAME1)
2 expected cold = git show HEAD:PROME/HEARTBEAT_COLD.md + "\n" + KOS21-DEMOTED, cmp: identical
3 HEARTBEAT.md vs CANDIDATE: identical
4 backticked paths: all exist; brace paths AGENTS/{..}/STATUS.md: all 26 desk files exist; §KOS.21 (cold L1404), §KOS.21-H (L1419), §KOS (L407), §K (L109), §K.1 (L156), §B.1 (L411), §D.2 (L414), §R (L112), §R.2 (L199), §C (L194), §S (L197), §32.1/2/3/5/7/B, §30.4, §29.8, §19.2R (L555) all found. None missing.
5 measure.py: 21,785 B (<=22,700); read_cap_check: 67% of budget (<70%).
6 Book line (L63) = will_brief.py --book-line output, identical.
## PART 2
a ✅ Brent: BRENT 12/18 memo L34-35: window 90.0094 (12/17 89.66), reported 90.01 Reuters/90.02 CNBC. Old page: 86.1759 on 12/16, 83.17 on 12/15. Rise since 12/16 = +3.8 (86.18->90.01); "cause not established" = BRENT L40. Counterexample tried: proxy vs settle; page names both. Holds. (Small: page says "settled near $90.01" yet CNBC says 90.02; page cites relay.)
b ✅/⚠️ REGINALD 12/18 L32 "misses the falls of 12/10 to 12/15"; L130 "next release date not found". Page matches. ⚠️ page omits L32: Fed RE-BASED the series (12/02 borrowings now $288.4B not $299.3B) - a reader comparing to older H.8 levels is not warned. Also next weekly H.8 week ends Wed 12/16, so "first to cover 12/10 to 12/15" is REGINALD's span, not the release's.
c ✅ TERRY STATUS.md L10 (written 16:39:06): "twelve packets, NO CARD on all". After-close memo (16:31) L43 "nine packets". NOTE.md §9 (VIOLET, tenth, NO CARD) and §10 (QUBE and KREW, eleventh and twelfth, NO CARD on both) = 12. STATUS is the later; "NO CARD on all" true of all twelve. Page ✅. (Memo RESULT line still says 9; superseded by addenda.)
## PART 3 rows (claim | source | what source says | grade)
Ch2 HENRY Jan-hike 42% held | HENRY close memo L60 | "I hold my January-hike view at 0.42"; Cook pending | ✅
Ch2 ECB 2.75, BoE 4.00 [12/17 HANS] | HANS memo L10,L16 | ECB 2.75 "effective 12/23"; BoE held 4.00, 5-4 | ⚠️ page shows ECB 2.75% as a level; effective date 12/23 not on page
Ch2 claims 181,000 Texas short | LABOR 12/17 L5,L41,L46 | 181,000; Texas -51%; LABOR: "I picked out Texas after seeing the table... not proof" | ⚠️ page "with Texas filings short" firmer than LABOR's hedge (KOS line says "not attributed")
Ch2 FL unemployment 4.1 from 4.3 | LABOR FL memo L8 | 4.1% from 4.3%, fall was jobs | ✅ (LABOR correction paragraph L40 also matches)
Ch2 $22,732 / 52/70 | CARL 12/18 L17,L48 | $22,732; 52/70 v2.6.8 | ✅ ("less than CARL carried": Q2 25,799; Q3 prior 22,611 shown in same table)
Ch2 BOND 18/35 FLAT | BOND 12/17 L24 | 18 of 35, 4, FLAT | ✅
Ch2 Kalshi 79 / Polymarket 77.5 [12/16] | ORACLE 12/16 L57 | "Polymarket 77.5 / Kalshi 79" | ✅
Ch1 $85 FIRED, F-a CROSSED | BRENT 12/18 L40 "The 85 line stays FIRED and F-a stays CROSSED" | ✅ (⚠️-level: same memo L36 "Feb to April NOT MEASURABLE" on 12/18; F-a not measured that day)
Ch1 ~7% hull from 5%, one broker FALCON | FALCON 12/18 L5,L45 | McGill and Partners via Bloomberg/gCaptain: ~7% from ~5% | ✅
Ch1 HAWK, YURI last read 12/16 | HAWK STATUS L7 "Read 12/16"; YURI memo 12/16 | ✅
Ch3 default gauge ORANGE 6.2% | BROCK STATUS L21 | "6.2% October = ORANGE... SECONDARY source, not read at Fitch... measurement change, not a loan improvement" | ⚠️ page drops "secondary, not read at Fitch" and that ORANGE (was RED) is a method change; decision-adjacent
Ch3 Cable One due Mon 12/21 | DOCKET L1697 (2026-12-21 BROCK READ, Cable One 30-close avg vs $2.64) | ✅
Ch4 7-2, SAM-43 CONFIRMED, 161.496, thirteenth close, 0.69 in 15 min, 20%, 70% | SAM 12/18 L10,L14,L23,L30-31 | all match; "ministry's total about 12/30" not found in grep of SAM memo | ✅ ; ⚠️ "about 12/30" date not located
Ch4 ZHAO 29/60, 97.4 bp, 2.6 under, Vanke 12/23 | ZHAO STATUS L6,L69,L82 | match (12/16) | ✅
Ch6 PJM 37.7/57.4, about 1/12 less | WATT 12/18 L7,L12,L14 | 37.7 (-1.0), 57.4 (-11.6) | ✅
Ch6 Ornn $2.52 -14% | VULCAN 12/18 L44 | "$2.52, -14.0% in a week... noisy" | ✅
Ch6 47 firms, 43 chip-related | VULCAN 12/18 L29 | 43 "by my count" | ✅ (page does not carry "by my count")
Ch6 Micron -6.2% vs +-6.9% | VIOLET 12/18 L15 | match; composite 16/25, S2 3/5 per VULCAN | ✅
Ch7 H.8 +12.7B / -2.1B | REGINALD 12/18 L29-30 | match | ✅ (see ⚠️ re-base in Part 2b)
Ch7 FL condo 8.2 months [Nov] | MARCO STATUS L3 | 8.2, CRITICAL | ✅
Ch7 CYPHER 27/40, AEOLUS 13/30 [12/17] | CYPHER L29 "27/40 raw, 21/40 shared-root-adjusted"; AEOLUS L22 13/30 | ⚠️ page omits the 21/40 adjusted figure
Ch7 GIBBS last read 12/14 | GIBBS STATUS L3 | ✅
Ch8 dollar index 106.44 | MIDAS 12/18 L56 | "106.44 on 12/18 (vendor)" | ⚠️ page carries no date on this figure
Ch8 mortgages 7.15 [12/17] | HOMER STATUS L50 | 7.15% [12/17], RED | ✅
Ch8 pending home sales -18.8% | HOMER 12/17 L22,L38 | -18.8% YoY Nov; "level and 'low' from a Reuters relay" | ⚠️ secondary source not flagged (minor)
Ch8 Carnival +5.59, +2.8, Q1 -0.9, CRU-12/-14 CONFIRMED | CRUISE 12/18 L19,L23,L34-35 | +2.8% is CONSTANT CURRENCY (+0.7% current dollars); CRU-14 "on current deposits alone it would have failed" (L38) | ⚠️ page drops constant-currency basis and CRU-14 composition caveat
Thresholds dates | GATES review_by: LIQ-069/079/076 12/29, REKILL 12/31, FALCON-001 12/22, BRENT-COT-35B 12/23, FERT G5/G3 12/23, OSPREY-001 1/18 | all match. Cable One 12/21 DOCKET L1697; KB Home 12/22 DOCKET L1726; PJM 12/22 DOCKET L1747; Vanke 12/23 DOCKET L1514; MIDAS-22 CALENDAR (L1012; 12/18 row) | ✅ for listed. NOT FOUND in GATES.tsv by id: MIDAS-22/23, HAW-22, WATT-14/-15, QUB-03/06, BND-35, KRW-02/03, VIO-PRED-14, HEN-66 (they are DOCKET/desk-ledger items; not traced to a date) | ⚠️ UNVERIFIED (not reached)
Near-term calendar | CALENDAR.md has KB Home, PJM, Vanke only; NOT in CALENDAR: Nasdaq-100 changes 12/21, 20-year auction, 5-year TIPS, ex-div, ceasefire window, 12/31 rebalance, 1/04 cell. Found elsewhere: 20-year 12/22 and 5Y TIPS 12/23 (BOND 12/17), KRE ex-div 12/21 (HENRY/REGINALD), ceasefires 24-26.12 (YURI 12/16), 12/31 CSC exit (LIQUID L11). Nasdaq-100 changes 12/21: only "member list waits for 12/21" (QUBE) | page says "→ PROME/state/CALENDAR.md" | ⚠️ pointer's file does not carry most items
Cards CoreWeave "PASS (row 901 C)" | WILL_QUEUE L110: "RULED C: REWORK. The card is NOT approved and no order exists."; TERRY STATUS L16: "CRWV card: PASS, not approved"; GATES GATE-TERRY-CRWV-AIFIN-01: "LAPSED 2026-12-11 ... never ordered, $0" | page bullet is headed "none live" and "approval is not a fill", but "PASS (row 901 C)" does not say not-approved/lapsed or that C = REWORK | ⚠️ (not ❌: no contradiction, but a reader could take "PASS" as cleared/approved; KOS line adds "as approved (PASS, row 901 C)")
Open decisions 943 "A or B" | WILL_QUEUE L62 | options A, B, C (not yet: say what to change); PROME recommends A (L17); REGINALD caution on A | ⚠️ page drops option C and the recommendation; Will could be misled that only A/B exist
## PART 4 counterexamples
1 Firmer-than-owner: ECB 2.75% (HANS: effective 12/23) and "CSC leaves the index on 12/31" (LIQUID L11 states flat; BOND 12/17 calls it "(inferred)") -> page repeats LIQUID without "inferred". ⚠️
2 Date on page != observation date: dollar index 106.44 undated on page (12/18 per MIDAS); H.8 deposits dated 12/09 (ok). Dashboard "SOFR-IORB +2 bp [Dec 17]" vs Channel 2 "SOFR99-IORB +9 bp [12/17]": two different series, both 12/17; a reader sees two spreads for one date with no note. ⚠️
Not reached: GATES/DOCKET rows for MIDAS-22/23, HAW-22, WATT-14/15, QUB, BND-35, KRW, VIO-PRED-14, HEN-66 dates; "ministry's total about 12/30"; GATE-LIQ-069 "4 of 5"; Basra "undated" official; Ghawar "18 of 19" at BRENT (page matches BRENT STATUS wording only by memo).
