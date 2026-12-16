# RESULT READ LEDGER (read2) — HEARTBEAT.md installed page, 2026-12-16 ~17:50-17:56 EST (`date`)
Fields: claim → artifact → command/read → observed → verdict

A1 page == CANDIDATE → HEARTBEAT.md → cmp → identical → ✅
A2 snapshot == HEAD page → PROME/archive/HEARTBEAT_PREREBASE_SNAPSHOT_2026-12-16.md → git show HEAD:HEARTBEAT.md | cmp → identical → ✅
A3 COLD = HEAD + newline + KOS20-DEMOTED → PROME/HEARTBEAT_COLD.md → cmp of constructed file → identical; headings only at L1369 (§KOS.20) and L1386 (§KOS.20-H); diff +35 lines only → ✅
A4 under 24,412 B → measure.py → 22721 B, 79 lines → ✅; no sentence states page's own size or stamp (read whole page; L76 "Byte budget 32,550 B" is a limit, not a size) → ✅
A5 Book line == will_brief.py --book-line → L62 → identical string → ✅
B1 tanker half → TERRY tanker-and-metals memo L7 "Tanker sunk ... NO CARD, WAIT" → true → ✅
B2 builders half → TERRY lennar-builders L1/L15 "NO CARD tonight, WAIT" → true → ✅
B3 "NO ORDER EXISTS", card list → HEARTBEAT L6 → both memos say "No order, $0"; USO 140/150 call spread priced "for the record, not a proposal" (tanker memo L15) is not on the page's card list but is not a card → ✅ (⚠️ minor: page L54 lists D.R. Horton and yen call as worth-a-look but omits the USO spread TERRY priced; harmless to "no order")
C1 files exist: dashboard-pull txt, CALENDAR.md, FORGE/STATUS.md, USER.md, all 31 desk STATUS.md paths → ls → all resolve → ✅
C2 cold sections §32.1/2/3/5/7/B, §30.4, §29.8, §KOS..KOS.20, §B.1 §D.2 §K §K.1 §R §R.2 §C §S §19.2R → grep headings in HEARTBEAT_COLD.md → all present → ✅
C3 GATE ids (LIQ-069/076/079, HY-REKILL, BRK-R2, FALCON-001, FERT-G5/G3, TERRY-QQQ-BOUNCEPUT-01, TERRY-KRE-FOLLOW-01, REG-T-02/04, LIQ-08, LIQ-12) in GATES.tsv; states match (076 NOT MET 1 of 3; KRE card RETIRED(TERMINAL); QQQ NOT TRIGGERED, window 12/31; FALCON-001 leg2 NOT MET) → ✅. Short ids REG-39, REG-T-01, RED-27, BND-*, QUB-*, KRW-*, HEN-66, VULCAN-189/190, HAW-22, T-SHADE-01 etc. are not in GATES.tsv (prediction/gate ids carried elsewhere); not checked → ⚠️ cannot verify from GATES.tsv
C4 D:L pointers (page HEARTBEAT L12,53-59): L1677 OTTO ✅, L1711 LIQUID wake ✅, L1623 REGINALD/REG-39 ✅, L1228 VIO-PRED-11 ✅, L1697 Cable One/Car-Mart ✅, L956 VULCAN-190 ✅, L955 VULCAN-189 ✅, L1625 MIDAS gold ✅, L1446 Ghawar (row text mentions night 19) ✅, L1719 FALCON override ✅, L914 OSPREY ✅, L1715 row 934 ✅, L1514 Vanke ✅
C4b "DOCKET L247" (HEARTBEAT L67, Kernel section) → DOCKET.tsv L247 is "KERNEL three-outcome projection vocabulary ... RESOLVED · PARKED BY WILL (WILL_QUEUE 843 RULED B)", dated 2026-12-11 → about Kernel but not about carve-out ④ being INACTIVE → ⚠️
C5 OPEN rows 933 935 930 928 931 907 728 858 929 are exactly the §OPEN rows (WILL_QUEUE L51-70); ruled 918,919,921-927,932,934 not in OPEN → ✅
D Files since 17:46-ish: processed TERRY tanker memo 17:41, HENRY close 17:36; commits c8c56f9356 17:42, e1c5aa9702, 72b75a218a, aae53ac2ea, d70e7c763c (all ≤17:42, i.e. before install). Nothing new in PROME/inbox (empty besides processed/). No contradiction found → ✅
E1 counterexample copper/dollar vs MIDAS memo → L22 "Copper closed $5.34 ... under $5.408 ... red, score 3, 13/20 from 11", "dollar index closed at 106.58, fifth" → MIDAS L6-8, L13 match; MIDAS L13 says copper HGH27 bar is "a vendor copy ... not an exchange settlement" → numbers ✅; wording see F
E2 counterexample HENRY arithmetic → L6/L16/L20: 62.96 under 7,037.04 (7037.04−6974.08 ✓), −10.80% from peak (7,818.93 ✓), KRE $0.54 away ✓, ~40% by Fri ✓ (HENRY memo L34); QQQ $13.06 under 652 ✓; HY 4 bp from 395 ✓ → ✅
E3 counterexample HOMER/Lennar → L22 15,954 vs 20,018 ✓, 12.2%/14.4% ✓, guide ~11% ✓, "about 9% lower after hours [vendor, not a close]" (HOMER: −9.2%) ✓ → ✅
E4 SOFR−IORB +5 bp (L32) vs "+12 bp" (L10, L53): different measures (SOFR vs SOFR99), both labeled → ✅
F1 expiry reminder: L59 "Fri 12/18: ... quarterly expiry" in near-term calendar; FORGE/STATUS L74-75 shows Will holds WAL Dec-18 puts → a reader could take it as an expiry prompt; not worded as a reminder → ⚠️ (L59)
F2 sell/roll suggestion: grep sell|roll → only L64 "No expiry reminders or sell/roll prompts" → ✅
F3 position named outside Book state: L34 "KRE / WAL / OZK" prices, L53 "REG-T-02 (WAL)"; FORGE/STATUS L47 calls WAL/OZK "Will-direct holdings" → tickers named as market data, positions not described; KRE/QQQ also held → ⚠️ (L34, L53; operator rule ambiguous on tickers vs positions)
F4 after-hours / vendor futures bar as close: L22 "Copper closed $5.34 [vendor bar]" (futures HGH27, vendor, MIDAS says not a settlement) and "dollar index closed at 106.58" (no vendor label on that clause; Yahoo vendor bar) → ⚠️ (L22). L8 Brent labeled proxy ✅; L22 Lennar after-hours labeled "not a close" ✅; L6/L16/L20 equity/ETF closes are vendor bars labeled PROVISIONAL or vendor ✅
