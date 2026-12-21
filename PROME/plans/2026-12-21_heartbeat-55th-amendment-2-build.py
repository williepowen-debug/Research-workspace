#!/usr/bin/env python3
"""HEARTBEAT fifty-fifth base, amendment 2: build the candidate from exact replacements.

Usage: build.py <repo_root> <out_dir> [--stamp "YYYY-MM-DD HH:MM ET"]
Writes <out_dir>/HEARTBEAT.candidate.md, <out_dir>/COLD.append.md, <out_dir>/EDITS.md.
Every old string must occur exactly once in the text as it stands when its edit is applied.
"""
import sys, pathlib

root = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2])
stamp = "STAMP-AT-INSTALL"
if "--stamp" in sys.argv:
    stamp = sys.argv[sys.argv.index("--stamp") + 1]
src = (root / "HEARTBEAT.md").read_text(encoding="utf-8")

# (id, class, where, old, new, why)   class: FIG figure/date refresh · SUP superseded by an owner return
# ROT rotated out verbatim (old text kept in cold §55.A2) · WORD logged wording correction · KOS kill-on-sight
E = []
def e(i, cls, where, old, new, why): E.append((i, cls, where, old, new, why))

# ---------- header ----------
e("H1", "FIG", "Base line",
  "FRED cells with observation dates (through 12/17; the 12/18 cells post Mon 12/21)",
  "FRED cells with observation dates (through 12/18, read Mon 12/21)",
  "HENRY read the 12/18 cells at 12:19 ET 12/21 (its leg-1 memo).")
e("H2", "ROT", "Base line, amendment chain",
  "**Amendment chain: 1, folded into the text (2026-12-19 10:38 ET, `date`, PROME session prome-a33, context a33b25e4, desktop; markets closed, every level is still Friday's):** Cboe's official 12/18 VIX (VIOLET), Ghawar night 21 (BRENT), AM Best's cut of the Group 1001 insurers (SHADE), row 944 (BOND), FRED's chart page, and two sourced clauses restored (DOCKET line 1760). The Kill-on-sight cell is untouched.",
  "**Amendment chain:** 1 (2026-12-19 10:38 ET, PROME prome-a33; its list is in cold §55.A2). In-place edits after it, all folded at amendment 2: 12/19 21:34 ET (Ghawar night 22), 12/20 16:46 and 16:57 ET (the LILAC correction and FALCON's re-grade), 12/20 17:18 ET (row 943; one read). **2, folded into the text (" + stamp + ", `date`, PROME session prome-4f8, context 4f85684d, desktop; MIDDAY Mon 12/21: no 12/21 close is on this page, and every 12/21 price here is intraday and labelled):** the official 12/18 cells (HENRY, MIDAS); HENRY's January-hike re-mark; the 12/21 desk returns where they supersede a line here; rows 942, 945 and 950; the open-decisions list; Kill-on-sight retirements, rewordings and one new entry (cold §KOS.21-A2); a rotation to cold §55.A2 (DOCKET line 1760).",
  "DOCKET 1760 item (c): the chain names every dated in-place edit since amendment 1. Amendment 1's own list moves to cold verbatim.")

# ---------- central judgment ----------
e("C1", "FIG", "Central judgment",
  "(vendor, PROVISIONAL until FRED Mon). KRE fell",
  "(FRED, official, read 12/21). KRE fell",
  "FRED SP500 for 2026-12-18 is 7,301.33, equal to the vendor (HENRY 12/21).")
e("C2", "FIG", "Central judgment",
  "High yield is 371 bp [12/17, FRED], from 391 [12/15], and LIQUID dropped its view that junk was starting to break by itself.",
  "High yield is 365 bp [12/18, FRED], from 391 [12/15]; LIQUID dropped its view that junk was starting to break by itself [12/18].",
  "FRED BAMLH0A0HYM2 for 2026-12-18 is 365 bp (HENRY 12/21). LIQUID's change of view is dated so it is not read as a grade of the 365 cell.")
e("C3", "ROT", "Central judgment, 'Since the close'",
  "**Since the close [12/19]:** Ghawar's heat fell (night 21 low, the first after 18 elevated in 20 observed) and AM Best took the Group 1001 insurers below A-; neither moves a score, a gate or a card.",
  "**Since the close:** Ghawar's episode ENDED on night 22 [12/19, BRENT]: 18 elevated nights in 21 read, no barrel measured lost, repair or shut-in not established. AM Best took the Group 1001 insurers below A- [12/18]. **Returns of Mon 12/21 (midday; no 12/21 close here):** the official 12/18 cells equal the vendor reads (HENRY); Brent February about $90.75 intraday with no barrel shown lost (BRENT); Florida's net domestic migration rose to +63,565 while net international fell to +19,914 (Census Vintage 2026, MARCO; MAR-31 MISS); 81.2% of 2026 apartment conduit loans were written at negative leverage, yet none covers its payment less than 1.00 times (CREED): a risk to value and refinancing, not to payment today. None moves a score, a gate or a card.",
  "DOCKET 1760 completion condition (2): the Ghawar conclusion agrees with the episode ENDED on night 22. The 12/21 returns are named once, with their owners.")
e("C4", "ROT", "Central judgment, bold line",
  " Correction: the last page showed the QQQ bounce-put card as live; it is VOID before a fill and DEAD from the 12/18 close.",
  "",
  "A correction of the fifty-fourth base's page; the Kill-on-sight entry on the card still stands hot. Moved verbatim.")

# ---------- 1 energy ----------
e("E1", "SUP", "1. Energy",
  "up over 6% on the week (Reuters, by WALTER's relay); cause",
  "up over 6% on the week (Reuters, by WALTER's relay); about $90.75 intraday [09:53 ET 12/21, BRENT; not a settlement]; cause",
  "BRENT's 12/21 memo RESULT line.")
e("E2", "ROT", "1. Energy, the LILAC and the weekend",
  " The LILAC is still unclaimed; BG-02 NOT MET. **Correction [12/20]:** the LILAC has NOT sunk: UKMTO's update of 12/17 says it \"has not sunk\", is on fire, 4 crew missing (WALTER's card 20261220-019, from the email read whole; JMIC 12/20 the same). The attack stands. FALCON re-graded it 12/20: confirmed total losses 8 to 7; its exit-rewrite trigger WITHDRAWN; the GATE-FALCON-001 review override STANDS (keyed on the attack, not the sinking); no mark moves. New [12/20, UKMTO 255-26, third-party report]: a tanker reports a projectile strike 22.5 NM south of Al Faw, Iraq, no casualties; ship, hour and attribution unknown (card 018); about 11 to 18 NM from the Basra Oil Terminal by FALCON's arithmetic, not at a terminal; no rung moves [added and updated 2026-12-20 16:57 ET, PROME prome-6ab, from FALCON's 12/20 memo; unreviewed until amendment 2].",
  " The LILAC is unclaimed and has NOT sunk [UKMTO's update of 12/17, by WALTER's relay: on fire, 4 crew missing]; the attack stands. FALCON's re-grade [12/20]: confirmed total losses 7, not 8; its exit-rewrite trigger WITHDRAWN; the GATE-FALCON-001 review override STANDS (keyed on the attack); no mark moves. BG-02 NOT MET. **Weekend [BRENT 12/21]:** a tanker struck 22.5 NM south of Al Faw [12/20, UKMTO 255-26], not at a terminal; a drone hit in Basra's ship-to-ship area [12/20], \"no material damage\" (Iraq), with a precautionary pumping pause resting on ONE unnamed source and no operator, state-marketer or ministry statement found; two hulls hit in Hormuz [12/20] and a tanker 8 NM north of Sohar, Oman [12/21], the first outside the Strait in this run; Saudi Arabia's Energy Ministry confirmed a hit on a berth at Jazan port, one worker killed, \"without affecting operations\". No ship named, no sinking, no measured export loss in any of them; none moves BG-02 or a registered line (BRENT); FALCON grades its own gate 12/22.",
  "DOCKET 1760 sixth item: the two unreviewed in-place passes of 12/20 are condensed (checked against FALCON's memo: losses 8 to 7, trigger WITHDRAWN, override STANDS, no mark moves) and BRENT's 12/21 weekend table is added. The old passage moves to cold verbatim.")
e("E3", "ROT", "1. Energy, Ghawar",
  "Ghawar night 21 [UTC 12/18, counted late 12/19]: NOT ELEVATED in both boxes (whole field 83.5 MW, 1.4x normal; Uthmaniyah 30.8 MW, 2.1x; clear sky); night 20 was NO READING. Night 22 [UTC 12/19, counted 21:30 ET 12/19]: NOT ELEVATED in both boxes (whole field 50.0 MW, 0.8x normal; Uthmaniyah 17.7 MW, 1.2x; clear sky). The episode has ENDED by BRENT's rule: 11/28 to 12/16, 18 elevated nights in 21 read, last elevated 12/16 [updated 2026-12-19 21:34 ET, PROME prome-4c9, from BRENT's night-22 memo].",
  "Ghawar: the episode ENDED by BRENT's rule on night 22 [12/19]: 11/28 to 12/16, 18 elevated nights in 21 read, last elevated 12/16; nights 21 and 22 NOT ELEVATED, night 20 NO READING.",
  "The per-night megawatt detail moves to cold verbatim; the conclusion stays.")
e("E4", "SUP", "1. Energy, HAWK",
  "HAWK: last read 12/19 (Gulf financial infrastructure, FININFRA-01, moved YELLOW to ORANGE on Will's ruling of row 930: physical exposure, no operational interruption established).",
  "HAWK: last read 12/21 (no mark moved; a Romanian Article 4 request UNRESOLVED at primary; Gulf financial infrastructure, FININFRA-01, ORANGE since Will's ruling of row 930: physical exposure, no operational interruption established).",
  "HAWK's 12/21 memo RESULT line.")

# ---------- 2 rates ----------
e("F1", "SUP", "2. Rates",
  "NOT FIRED, 3 bp away; cause",
  "NOT FIRED, 3 bp away; 5.02 intraday at 12:18 ET 12/21 (vendor, not a close; HENRY grades tonight's par); cause",
  "HENRY's leg-1 memo, midday tape: the 10-year over 5.0 intraday only.")
e("F2", "SUP", "2. Rates, January hike",
  "HENRY's own view 42%, held 12/18 with a White House report on removing Governor Cook pending (no decision, no date).",
  "HENRY's own view 0.75, discretionary [re-marked from 0.42 at 17:58 ET 12/19; HEN-66 scored at 0.40, unchanged]; RED's adversarial read leans 65 to 70% [12/21]; on Governor Cook a wish is stated, no decision or date.",
  "DOCKET 1760 note of 12/21 09:33 ET: the page's 42% was superseded by HENRY's re-mark (AGENTS/HENRY/STATUS.md line 5). RED's lean and the Cook card are from HENRY's leg-1 memo.")
e("F3", "ROT", "2. Rates, LABOR's correction",
  " **LABOR's correction:** the Texas outage reached continuing claims a week earlier than it wrote; no grade changes.",
  "",
  "A correction carried one base; no grade changed. Moved verbatim.")
e("F4", "SUP", "2. Rates, HANS",
  "Bank of England held 4.00% [12/17, HANS].",
  "Bank of England held 4.00% [12/17, HANS]. HANS's storage trigger MET (EU 7-day draw 0.28 through gas day 12/19): HNS-12 15 to 40%, HNS-15 35 to 40%; France's budget adopted 12/18 [HANS 12/21].",
  "HANS's 12/21 memo RESULT line; re-marks verified at HANS's predictions file this morning (DOCKET lines 1043, 1046).")

# ---------- 3 credit ----------
e("G1", "FIG", "3. Credit",
  "HY 371 bp, BB 222, CCC 1,354 [12/17, FRED], all narrower on an up day: LIQUID's junk test NOT MET.",
  "HY 365 bp, BB 217, B 409, CCC 1,349 [12/18, FRED, HENRY's read 12/21], narrower again (371 on 12/17); LIQUID's junk test NOT MET on the 12/17 cell, and LIQUID has not yet graded the 12/18 cell.",
  "HENRY's leg-1 memo table. LIQUID's grade is left where LIQUID put it.")
e("G2", "ROT", "3. Credit, correction",
  " **Correction:** this replaces the last page's CCC drop of 5 to 9 (or 12 to 21) bp, which LIQUID withdrew.",
  "",
  "A correction of the fifty-fourth base's page. Moved verbatim.")
e("G3", "SUP", "3. Credit, BROCK",
  "BROCK: last read 12/16 (default gauge ORANGE, 6.2%; Cable One due Mon 12/21).",
  "BROCK: last read 12/21 (default gauge ORANGE held; Fitch's rate 5.8% for November, secondary; Cable One: no filing since 12/11, noteholders' receipt unconfirmed; Car-Mart: bids 12/29, hearing 1/7, secondary).",
  "BROCK's 12/21 memo RESULT line.")

# ---------- 5 equity-vol ----------
e("J1", "FIG", "5. Equity-vol",
  "S&P 500 7,301.33 [12/18, vendor, PROVISIONAL until FRED Mon], +1.46%",
  "S&P 500 7,301.33 [12/18, FRED, official], +1.46%",
  "As C1.")
e("J2", "SUP", "5. Equity-vol, QUBE's repair test",
  "Its repair test is 2 of 3: high yield under 365 bp is missing, close to even for Monday's cell (unscored).",
  "Its repair test is 2 of 3 by its last grade: the third leg needs high yield under 365 bp, and the 12/18 cell printed 365 [HENRY's read]; the grade is QUBE's, at its 12/21 close routine.",
  "The cell is in; PROME does not grade QUBE's test.")

# ---------- 6 AI capex ----------
e("K1", "SUP", "6. AI capex",
  "RED: last read 12/16.",
  "Nscale's Monarch project: the collapse is reported by the FT only; Nscale's filing gives no termination right for missed financing, but late financing that delays a delivery reaches the customer's delivery-termination right, and the financing window is undisclosed (VULCAN, RED 12/21); VULCAN-195 stays 0.35. RED: last read 12/21.",
  "VULCAN's 12/21 memo RESULT line and RED's S85-b record (RED d9b78f393d), read by PROME this morning.")

# ---------- 7 banks / Florida ----------
e("L1", "SUP", "7. Banks",
  "KRE $61.19 [12/18, vendor and Nasdaq]; REG-T-01",
  "KRE $61.19 [12/18, vendor and Nasdaq historical]; $60.71 at 12:18 ET 12/21, ex-dividend, intraday, not a close (HENRY); REG-T-01",
  "HENRY's leg-1 memo.")
e("L2", "WORD", "7. Banks, United Fidelity, CF Bankshares, row 950",
  "REGINALD ended United Fidelity's event on 12/20 on the FDIC's statement that no one lost money on deposits, read in an archived copy; that is not proof that brokered holders have cash. Huntington is a candidate with a caution; CF Bankshares is a lesser event at one bank.",
  "REGINALD ended United Fidelity's event on 12/20 on the FDIC's statement that no one lost money on deposits, read in an Internet Archive copy captured 12/09 (the FDIC's own site refused REGINALD's one request at 17:07 ET 12/20; its last read there was 12/18): an assurance to all depositors, not proof that brokered holders have cash, and 12/02 as a payment date is REGINALD's inference. Huntington keeps its caution; CF Bankshares is a linked lesser creditor or investment loss, currently insufficient to establish a second serious bank event or bank-wide stress. **Bank-wide [row 950, RULED 12/20]:** overlapping serious events are not bank-wide merely because their dates or labels match (a shared cause or channel needs documented evidence; REGINALD may still call it from an official report or documented stress across banks); \"no documented connection yet\" is not \"confirmed unrelated\"; one cleared event cannot restore the odds while another serious event stays open.",
  "DOCKET 1760 residue items (1), (3), (5), (6), (7): Will's row 950 ruling points 1, 2, 3 and 5 (PROME/proposals/2026-12-20_wq950-RULED.md) and REGINALD's STATUS lines 16 and 17.")
e("L3", "WORD", "7. Banks, KREW's odds and the order sentence",
  "KREW's odds are OFF until the Mon 12/21 settled close and return then only if KREW's checks at REGINALD's and LIQUID's files hold that day. No order exists and the KRE card stays DEAD [updated 2026-12-20 17:18 ET, PROME prome-6ab; one independent read: 1 blocking fixed 17:20 ET, unreviewed since; 4 minor declared on DOCKET line 1760].",
  "KREW's odds are OFF until the Mon 12/21 settled close and return then only if KREW's checks at REGINALD's and LIQUID's files hold that day, on a LIQUID assessment dated 12/21 (row 950). No order is on our records, nothing here cancels anything at the broker, and the KRE card stays DEAD.",
  "Residue item (2) and Will's row 950 point 4. The update stamp moves into the amendment chain.")
e("L4", "SUP", "7. Florida, OZK, desk stamps",
  "Florida condo supply 8.2 months [November, MARCO]. CYPHER 27/40 and AEOLUS 13/30 [12/17]; GIBBS: last read 12/14.",
  "Florida condo supply 8.2 months [November, MARCO]. Census Vintage 2026, year to July [MARCO 12/21]: Florida's net domestic migration +63,565 (from +29,444), net international +19,914 (from +179,586), total +78,530: the slowing is the international leg; MAR-31 MISS. OZK [12/21]: its taking of 808 Windsor (Somerville) by deed on 9/29/2026 is CONFIRMED at the assessor's record (the deed itself unread; an assessed value is not a market value); the separate Aperture claim ($422M maturity) is UNVERIFIED. CYPHER 27/40 [12/17]; AEOLUS 13/30 [12/21]; GIBBS: last read 12/14.",
  "MARCO's, OZK's and AEOLUS's 12/21 memos.")

# ---------- 8 metals / housing ----------
e("M1", "SUP", "8. Metals",
  "Gold's three-week test NOT MET, by $0.41 on its fund leg (PROVISIONAL to Mon); gold stays 2, metals 13/20.",
  "Gold's three-week test NOT MET, by $0.41 on its fund leg (the issuer's closes confirm it, MIDAS 12/21); gold stays 2, metals 13/20. The gold trust took in 14.24 t on 12/18, the first creation after its outflow run: one day, no score moves. MIDAS-22 MISS: LME copper stocks 345,150 t [12/18, a mirror] against 350,000.",
  "MIDAS's 12/21 memo.")
e("M2", "ROT", "8. Metals, correction",
  " **Correction:** on 12/16 copper fell 0.4% to $5.293 and gold fell 2.7% to $3,638.80; the last page had +0.4% at $5.34 and −1.60% at $3,678.40 (vendor bars since replaced).",
  "",
  "A correction of the fifty-fourth base's page. Moved verbatim.")
e("M3", "SUP", "8. CREED",
  "FERT: last read 12/16; CREED: 12/13.",
  "CREED [12/21, SEC loan tapes]: 81.2% of 240 apartment conduit loans of 2026 were written at negative leverage (cap rate 5.56%, coupon 6.29%), yet median coverage is 1.30x and none is under 1.00x: payments are covered today, the risk is to value and to refinancing at maturity; 30/45. FERT: last read 12/16.",
  "CREED's 12/21 memo.")

# ---------- dashboard / missing links ----------
e("N1", "FIG", "Stress dashboard",
  "| HY / CCC OAS | 371 / 1,354 bp [Dec 17] | FRED (LIQUID, HENRY) |",
  "| HY / CCC OAS | 365 / 1,349 bp [Dec 18] | FRED (HENRY 12/21) |",
  "As G1.")
e("N2", "FIG", "Stress dashboard",
  "| One vendor (QUBE); vendor, PROVISIONAL until FRED Mon (HENRY) |",
  "| One vendor (QUBE); FRED, official (HENRY 12/21) |",
  "As C1.")
e("O1", "SUP", "Missing links",
  "| Equity rally → credit | HY 371 [12/17], narrower with stocks | The 12/18 cell (Mon 12/21): under 365 completes QUBE's repair test |",
  "| Equity rally → credit | HY 365 [12/18], narrower with stocks | QUBE's grade of the 12/18 cell at its 12/21 close routine (its leg needs under 365); then the 12/21 cell (Tue 12/22) |",
  "As J2.")

# ---------- thresholds ----------
e("T1", "ROT", "Thresholds, Credit, GATE-LIQ-076",
  "**GATE-LIQ-076 INDETERMINATE on its letter. Correction: the last page, and LIQUID's first memo of 12/18, said NOT MET, 1 of 3;** the CFTC now reports twice a week and the letter names a Tuesday report (row 942).",
  "GATE-LIQ-076 INDETERMINATE, 1 leg met, no write-up owed [LIQUID 12/19; row 942 RULED A: each weekly CFTC report is graded against the one seven days earlier].",
  "DOCKET 1760 completion condition (3): row 942 reads as RULED A and encoded (PROME/GATES.tsv, GATE-LIQ-076 state cell, 12/19 17:47 ET).")
e("T2", "SUP", "Thresholds, Cards",
  "TERRY answered twelve desk packets on 12/18, NO CARD on all; Oracle stays WAIT.",
  "TERRY answered twelve desk packets on 12/18 and four findings on 12/21 (the Gulf attacks, apartment REITs, Florida migration, Flagstar), no card from any; Oracle stays WAIT.",
  "TERRY's three 12/21 memos and its Gulf-attacks disposition (TERRY f6bac0ba3d).")
e("T3", "SUP", "Thresholds, clocks",
  "PJM auction 12/22 (WATT-14, -15); Cable One and Car-Mart 12/21; GATE-FERT-G5",
  "PJM auction 12/22 (WATT-14, -15); Car-Mart bids 12/29 and hearing 1/7 (BROCK, secondary); GATE-FERT-G5",
  "BROCK returned 12/21.")
e("T4", "SUP", "Thresholds, clocks",
  "MIDAS-22 (LME copper stocks) 12/21; gold's next test",
  "MIDAS-22 MISS [12/21]; gold's next test",
  "MIDAS graded it 12/21.")
e("T5", "ROT", "Thresholds, Open decisions",
  "- **Open decisions (brought current 12/20 00:13 ET 2026, after the day's rulings; the live list is `PROME/WILL_QUEUE.md` § OPEN):** OPEN with Will, decisions: 943 (adopt the bank-event wording; what proves a failed bank's depositors were paid, A or B), 940 (who owns uranium), 938, 935, 946 (start the overdue spine audit), 947 (follow-up to his 12/16 TERRY question), 948 (the 12/11 backup branch); hands: 941 (PJM key), 907, 858, 728, 929. Ruled since the last base: 934 A with four refinements (12/16), 939 A with two clarifications (12/17), and on Sat 12/19: 936 (a direction, carried to 945, not a completed ruling), 945 B with bounded edits, 944, 930 with two clarifications, 931 and 942 (recorded), 928 A with amendments (ESPN watch to Disney's fiscal 2027 full-year release), 937 A with clarifications (HANS's ECB line closes below 2.75%), 933 custom (VULCAN's memory score: escalation unchanged, a durable 3 to 2 recovery rule; no score moved).",
  "- **Open decisions (as of amendment 2, midday 12/21; the live list is `PROME/WILL_QUEUE.md` § OPEN):** OPEN with Will, one decision: 951 (RED's calm-market VIX trigger RED-FT-06: retire it or replace it, by 12/31); hands: 941 (PJM key), 728, 858. Ruled or closed 12/20 and 12/21: 943 A with amendments, 950 A with clarifications, 949 A1, 946 A (run 12/20), 935 C, 938 A (the levels page stays), 907 restarted, 929 closed, 948 A (the backup branch is on GitHub), 947 A (the independent review of TERRY's passes: findings delivered 12/21, no policy change proposed), 940 A (uranium unassigned). Rulings of 12/16 to 12/19: cold §55.A2.",
  "DOCKET 1760 completion condition (4) and item (8): the list re-read against PROME/WILL_QUEUE.md § OPEN and its Last-reconciled line at 12/21 11:55 ET. The old line moves to cold verbatim.")
e("T6", "SUP", "Thresholds, calendar",
  "Mon 12/21: KRE ex-dividend (QQQ's estimated); the 12/18 high-yield cell; the Nasdaq-100 changes take effect.",
  "Mon 12/21: KRE ex-dividend (QQQ's estimated); the Nasdaq-100 changes take effect; the settled close (KRE against $60, the 10-year against 5.0).",
  "The 12/18 cell is in.")
e("T7", "WORD", "Thresholds, calendar",
  "Thu 12/24: claims and row 936;",
  "Thu 12/24: claims, with LABOR's Kill B rule as ruled in row 945 (B, bounded edits; DOCKET line 1723);",
  "DOCKET 1760 completion condition (3): row 936 was a direction carried to 945; 945 is RULED B with bounded edits.")
e("T8", "WORD", "Thresholds, calendar",
  "Tue 12/29: LIQUID's gates and row 942.",
  "Tue 12/29: LIQUID's gates (GATE-LIQ-076 under row 942 A).",
  "As T1.")
e("U1", "FIG", "Book state",
  "17d since receipt",
  "19d since receipt",
  "Pasted from `python3 PROME/tools/will_brief.py --book-line` at 12/21.")

# ---------- kill-on-sight ----------
e("KA", "KOS", "Kill-on-sight, Ghawar",
  "the Ghawar heat as lost crude, \"the Ghawar episode ended\" before nights 21 AND 22 both read low, night 20 as a low night (NO READING, cloud), or an end as a repair (BRENT 12/18)",
  "the Ghawar heat as lost crude, night 20 as a low night (NO READING, cloud), or the episode's end on night 22 as a repair (repair or shut-in not established, BRENT 12/19)",
  "REWORDED. The clause 'before nights 21 AND 22 both read low' is spent: both read NOT ELEVATED and BRENT ended the episode 12/19 (DOCKET line 1446 RESOLVED). The other three clauses keep their force.")
e("KB", "KOS", "Kill-on-sight, January hike",
  "January hike odds without naming the venue and read time (Kalshi 79, Polymarket 77.5, 10:15 ET 12/16, ORACLE)",
  "January hike odds without naming the venue and read time (Kalshi 79, Polymarket 77.5, 10:15 ET 12/16, ORACLE), or HENRY's 42% as its current view (0.75, discretionary, since 12/19)",
  "REWORDED, wider. This page printed 42% for two days after HENRY re-marked it.")
e("KC", "KOS", "Kill-on-sight, Huntington",
  "or the Huntington-only event as proof that data was taken or funding failed (REGINALD calls its evidence weak)",
  "or Huntington as an event (a candidate with a caution, REGINALD 12/20), or as proof that data was taken or funding failed (REGINALD calls its evidence weak)",
  "REWORDED, wider. The old text presumed an event (DOCKET 1760, the 12/20 17:20 ET note).")
e("KD", "KOS", "Kill-on-sight, Cable One",
  "(BROCK 12/16); KREW's odds as back",
  "(BROCK 12/21); KREW's odds as back",
  "Date only: BROCK's 12/21 return holds the same two statements (no filing since 12/11, receipt unconfirmed).")
e("KE", "KOS", "Kill-on-sight, the LILAC",
  "the LILAC sinking as a Houthi attack, or GATE-FALCON-001 as fired (only its review override is TRIGGERED, FALCON 12/16)",
  "the LILAC as sunk (UKMTO's update of 12/17: not sunk, on fire; FALCON 12/20), the attack on it as claimed or as a Houthi attack (unclaimed), or GATE-FALCON-001 as fired (only its review override is TRIGGERED, FALCON 12/16)",
  "REWORDED, wider. The old text presumed a sinking (DOCKET 1760 sixth item (a)).")
e("KF", "KOS", "Kill-on-sight, S&P official",
  ", or the S&P's 7,301.33 as official before FRED Mon 12/21;",
  ";",
  "RETIRED BY EVENT: FRED posted 7,301.33 for 12/18 (HENRY's read 12:19 ET 12/21). The first clause of the entry (the rally as an all-clear) stays hot.")
e("KG", "KOS", "Kill-on-sight, bank-wide",
  "or the same lesser trouble at two or more banks as bank-wide (row 943 RULED 12/20; REGINALD, KREW, TERRY 12/20)",
  "the same lesser trouble at two or more banks as bank-wide (row 943 RULED 12/20; REGINALD, KREW, TERRY 12/20), two serious events as bank-wide merely because their dates or labels match, \"no documented connection yet\" as \"confirmed unrelated\", or KREW's odds as back while any serious event stays open (row 950 RULED 12/20)",
  "REWORDED, wider: Will's row 950 ruling, points 1, 2 and 3 (DOCKET 1760 item (6)).")
e("KH", "KOS", "Kill-on-sight, high yield",
  "high yield's fall to 371 bp as credit leading or confirming a recovery by itself (it moved with stocks; HENRY, LIQUID 12/18)",
  "high yield's fall to 365 bp [12/18] as credit leading or confirming a recovery by itself (it moved with stocks; HENRY, LIQUID 12/18), or QUBE's repair test as completed by the 365 print before QUBE grades it (its leg needs under 365)",
  "REWORDED (figure) with one NEW clause: the cell printed exactly at QUBE's line.")
e("KI", "KOS", "Kill-on-sight, United Fidelity",
  "(REGINALD ended the event 12/20 on the FDIC's no-loss statement; payment, and 12/02 as its date, stay REGINALD's inference)",
  "(REGINALD ended the event 12/20 on the FDIC's no-loss statement, read in an archive copy; payment to brokered holders is not established, and 12/02 as its date is REGINALD's inference)",
  "REWORDED: residue item (1): only the date is REGINALD's inference; payment to brokered holders is not established at all.")
e("KJ", "KOS", "Kill-on-sight, the 12/18 strikes",
  "the Houthis' 12/18 strikes on Riyadh, Jizan or a gas plant as confirmed, or a hot Ghawar night 21 as proof of one (BRENT, FALCON)",
  "the Houthis' claimed 12/18 strikes on Riyadh, Jizan or a gas plant as confirmed (BRENT, FALCON; the Jazan berth hit the Saudi ministry confirmed on 12/20 or 12/21 is a separate event, \"without affecting operations\")",
  "REWORDED. The clause on a hot night 21 is spent (night 21 read NOT ELEVATED). The Jazan note keeps this entry from contradicting channel 1.")
e("KK", "KOS", "Kill-on-sight, VIX official",
  "; VIX 17.39 as official before Cboe posts it (VIOLET 12/18). Retirements and rewordings at this cut are named in cold §KOS.21-H.",
  ". Retirements and rewordings at this cut are named in cold §KOS.21-H; those of amendment 2 in cold §KOS.21-A2.",
  "RETIRED BY EVENT: Cboe's history file carries 17.39 for 12/18 (VIOLET 12/19; FRED VIXCLS the same, HENRY 12/21).")

# ---------- pointers / skip ----------
e("P1", "WORD", "Pointers",
  "§KOS through §KOS.21 binding except named retirements; §B.1/§D.2/§K/§K.1/§R/§R.2/§C/§S standing rules; §19.2R vendor defects. The prior base",
  "§KOS through §KOS.21 and §KOS.21-A2 binding except named retirements; §B.1/§D.2/§K/§K.1/§R/§R.2/§C/§S standing rules; §19.2R vendor defects; §55.A2 holds the text rotated out at amendment 2. The prior base",
  "Pointer to the new cold section.")
e("S1", "ROT", "Skip",
  "Unposted or pending at this cut: the 12/18 FRED cells (Mon 12/21; FRED's chart-download page refused this box at 10:20 ET 12/19, cause not established, and its keyed service answers), the 12/18 DTCC file, KRE's dividend amount, Japan's finance-ministry remarks of 12/18, India's urea result (not re-read since 12/16). PROVISIONAL, relayed or single-sourced: every 12/18 close from a vendor, the CoreWeave and Oracle 5-years, Brent's settlement and proxy, the Basra loading statement, the Hormuz insurance quote, the LILAC, the index-exit sizes (a model), Micron's call (transcripts), MOVE. Desks with no return since 12/16 or earlier: ZHAO, NEXUS, BROCK, YURI, FERT (12/16; HAWK and ORACLE returned 12/19); GIBBS (12/14); CREED (12/13).",
  "Unposted or pending at amendment 2 (midday Mon 12/21): every 12/21 close and grade; FRED's 10-year for 12/18 (Treasury's par 4.98 stands); LIQUID's read of the 12/18 high-yield cell and of the 12/18 DTCC file; KRE's dividend amount (not in the vendor's data at 12:18 ET); Japan's finance-ministry remarks of 12/18; India's urea result (not re-read since 12/16). FRED's chart-download page refused this box at 10:20 ET 12/19 (cause not established; not contacted 12/21); its keyed service answered at 12:19 ET 12/21. PROVISIONAL, relayed or single-sourced: every 12/21 intraday figure, QQQ's 12/18 close (one vendor), the CoreWeave and Oracle 5-years, Brent's settlement and proxy, the Basra loading statement and the 12/20 pumping pause, the Hormuz insurance quote, the LILAC, the index-exit sizes (a model), Micron's call (transcripts), MOVE, the Monarch report (the FT only), Fitch's default rate and Car-Mart's dates (secondary). Returned 12/21: AEOLUS, BRENT, BROCK, CREED, CRUISE, FLG, HANS, HAWK, HENRY (first leg), MARCO, MIDAS, OZK, RED, REGINALD (part), TERRY, VULCAN. No return since 12/16 or earlier: ZHAO, NEXUS, YURI, FERT (12/16); GIBBS (12/14).",
  "Residue item (7): a refusal is written with its date. The pending list and the desk lists are brought to midday 12/21. The old paragraph moves to cold verbatim.")

# ---------- lean pass: shorter new text, more verbatim rotation, kill-on-sight demotions ----------
OV = {
 "H2": "**Amendment chain:** 1 (2026-12-19 10:38 ET, PROME prome-a33; its list is in cold §55.A2). In-place edits after it, all folded at amendment 2: 12/19 21:34 ET (Ghawar night 22), 12/20 16:46 and 16:57 ET (the LILAC), 12/20 17:18 ET (row 943; one read). **2 (" + stamp + ", `date`, PROME prome-4f8, context 4f85684d, desktop; MIDDAY Mon 12/21: no 12/21 close is on this page, every 12/21 price is intraday and labelled):** the official 12/18 cells; HENRY's January-hike re-mark; the 12/21 desk returns where they supersede a line; rows 942, 945, 950; the open-decisions list; Kill-on-sight changes (cold §KOS.21-A2); a rotation to cold §55.A2 (DOCKET line 1760).",
 "C3": "**Since the close:** Ghawar's episode ENDED on night 22 [12/19, BRENT]: no barrel measured lost, repair or shut-in not established. AM Best took the Group 1001 insurers below A- [12/18]. **Returns of Mon 12/21 (midday; no 12/21 close here):** Friday's official cells equal the vendor reads (HENRY); more Gulf hits with no barrel shown lost (BRENT, channel 1); Florida's domestic migration rose while its international migration collapsed (MARCO, channel 7); new apartment loans carry negative leverage yet cover their payments (CREED, channel 8). None moves a score, a gate or a card.",
 "E2": " The LILAC is unclaimed and has NOT sunk [UKMTO's update of 12/17, by WALTER's relay: on fire, 4 crew missing]; the attack stands. FALCON's re-grade [12/20]: confirmed total losses 7, not 8; its exit-rewrite trigger WITHDRAWN; the GATE-FALCON-001 review override STANDS (keyed on the attack); no mark moves. BG-02 NOT MET. **Weekend [BRENT 12/21]:** five more ship hits (22.5 NM south of Al Faw, Basra's ship-to-ship area, two in Hormuz, one 8 NM north of Sohar, the first outside the Strait in this run) and a Saudi-confirmed hit on a berth at Jazan port, one worker killed, \"without affecting operations\"; no sinking and no measured export loss. A precautionary pumping pause at Basra rests on ONE unnamed source; no operator, state-marketer or ministry statement was found. None moves BG-02 or a registered line (BRENT); FALCON grades its own gate 12/22.",
 "F4": "Bank of England held 4.00% [12/17, HANS]. HANS [12/21]: its gas-storage trigger MET; HNS-12 and HNS-15 re-marked to 40% (from 15 and 35); France's budget adopted 12/18.",
 "K1": "Nscale's Monarch project: the collapse is reported by the FT only; no termination right is keyed to financing, but a financing delay that delays delivery reaches the customer's delivery-termination right, and the financing window is undisclosed (VULCAN, RED 12/21); VULCAN-195 stays 0.35. RED: last read 12/21.",
 "L2": "REGINALD ended United Fidelity's event on 12/20 on the FDIC's statement that no one lost money on deposits, read in an Internet Archive copy captured 12/09 (the FDIC's own site refused REGINALD's one request at 17:07 ET 12/20; its last read there was 12/18): an assurance to all depositors, not proof that brokered holders have cash; 12/02 as a payment date is REGINALD's inference. Huntington keeps its caution; CF Bankshares is a linked lesser creditor or investment loss, currently insufficient to establish a second serious bank event or bank-wide stress. Bank-wide is read as Will ruled in row 950 [12/20]; its three limits are in Kill-on-sight below.",
 "L4": "Florida condo supply 8.2 months [November, MARCO]. Census Vintage 2026, year to July [MARCO 12/21]: Florida's net domestic migration +63,565 (from +29,444), net international +19,914 (from +179,586): the slowing is the international leg; MAR-31 MISS. OZK [12/21]: its taking of 808 Windsor by deed (9/29/2026) CONFIRMED at the assessor's record (the deed itself unread; an assessed value is not a market value); the separate Aperture claim UNVERIFIED. CYPHER 27/40 [12/17]; AEOLUS 13/30 [12/21]; GIBBS: last read 12/14.",
 "M1": "Gold's three-week test NOT MET, by $0.41 on its fund leg (the issuer's closes confirm it, MIDAS 12/21); gold stays 2, metals 13/20. The gold trust took in 14.24 t on 12/18, one day, no score moves. MIDAS-22 MISS: LME copper stocks 345,150 t [12/18, a mirror] against 350,000.",
 "M3": "CREED [12/21, SEC loan tapes]: 81.2% of 240 apartment conduit loans of 2026 written at negative leverage (cap rate 5.56%, coupon 6.29%); median coverage 1.30x, none under 1.00x: payment is covered today, the risk is to value and to refinancing; 30/45. FERT: last read 12/16.",
 "T2": "TERRY: no card from the twelve desk packets of 12/18 or from four findings on 12/21 (the Gulf attacks, apartment REITs, Florida migration, Flagstar); Oracle stays WAIT.",
 "T5": "- **Open decisions (midday 12/21; the live list is `PROME/WILL_QUEUE.md` § OPEN):** OPEN with Will, one decision: 951 (RED's calm-market VIX trigger RED-FT-06: retire it or replace it, by 12/31); hands: 941 (PJM key), 728, 858. Every row the 12/20 list showed as open is ruled or closed (943, 940, 938, 935, 946, 947, 948, 907, 929) and row 950 was ruled 12/20: `PROME/WILL_QUEUE.md` § RECENTLY DONE. The 12/20 list is in cold §55.A2.",
 "S1": "Unposted or pending at amendment 2 (midday Mon 12/21): every 12/21 close and grade; FRED's 10-year for 12/18 (Treasury's par 4.98 stands); LIQUID's read of the 12/18 high-yield cell and DTCC file; KRE's dividend amount; Japan's finance-ministry remarks of 12/18; India's urea result (not re-read since 12/16). FRED's chart-download page refused this box at 10:20 ET 12/19 (cause not established; not contacted 12/21); its keyed service answered at 12:19 ET 12/21. PROVISIONAL, relayed or single-sourced: every 12/21 intraday figure, QQQ's 12/18 close, the CoreWeave and Oracle 5-years, Brent's settlement and proxy, the Basra loading statement and pumping pause, the Hormuz insurance quote, the LILAC, the index-exit sizes (a model), Micron's call (transcripts), MOVE, the Monarch report, Fitch's default rate and Car-Mart's dates. No return since 12/16 or earlier: ZHAO, NEXUS, YURI, FERT (12/16); GIBBS (12/14).",
 "KG": "the same lesser trouble at two or more banks as bank-wide (row 943 RULED 12/20; REGINALD, KREW, TERRY 12/20), two serious events as bank-wide merely because their dates or labels match (a shared cause or channel needs documented evidence; REGINALD may still call it from an official report or documented stress across banks), \"no documented connection yet\" as \"confirmed unrelated\", or KREW's odds as back while any serious event stays open (row 950 RULED 12/20)",
}
E = [(i, c, w, o, OV.get(i, n), y) for (i, c, w, o, n, y) in E]

e("R1", "ROT", "3. Credit, insurers",
  "**Insurers [12/19, SHADE]:** AM Best cut the Group 1001 insurers (Delaware Life, Clear Spring, Gainbridge) to B++ from A- on 12/18, under review negative, the third agency this month. Ladder rung (2) was already met; no score moves (20/30). An A- floor for annuity sales is NOT established (EquiTrust sells at B++); B+ is the next line. Fitch cut EquiTrust too (an excerpt only): one borrower network, two insurer groups, no loss shown at either. SHADE expects a slow squeeze to mid-2027, not a run (unscored); SHD-07, a cut below B++ by 6/30/2027, 25%.",
  "**Insurers [12/19, SHADE]:** AM Best cut the Group 1001 insurers to B++ from A- on 12/18, the third agency this month; no score moves (20/30); SHADE expects a slow squeeze to mid-2027, not a run (unscored); detail in cold §55.A2.",
  "Unchanged since amendment 1; the conclusion stays, the detail moves verbatim.")
e("R2", "ROT", "7. Banks, KREW's old view",
  " **KREW's old view ENDED as written; the new one has no direction. Its own error:** the ending test would have been met in 97% of past periods, so it says nothing about KRE.",
  " KREW's old view ENDED; the new one has no direction (detail in cold §55.A2).",
  "Unchanged since the base; the Kill-on-sight clause on KREW's old view stays hot.")
e("R3", "ROT", "7. Banks, where the bank-event rule lives",
  " [12/20: Will ruled row 943, A with amendments; the rule lives in REGINALD's `registry/BANK_EVENTS.md`, LIQUID's charter, TERRY's card template and KREW's `THESIS.md` § 3a]",
  " [row 943, RULED 12/20; the rule's four homes are listed in cold §55.A2]",
  "A list of file homes; moved verbatim.")
e("R4", "ROT", "1. Energy, older detail",
  " Hawiyah: no unusual heat at four clear passes, which does not settle the claim.",
  "",
  "Unchanged since the base; moved verbatim.")
e("R5", "ROT", "6. AI capex, older detail",
  " Strain sits with small GPU clouds: Ornn's H100 rent index fell 14% in a week to $2.52 (noisy).",
  "",
  "Unchanged since the base; moved verbatim.")
e("R6", "ROT", "5. Equity-vol, older detail",
  " The quarterly expiry passed without a shock.",
  "",
  "A 12/18 event; moved verbatim.")

DEM = [
 "any earlier print as the latest CoreWeave 5-year (latest 1,104 to 1,135 clean [12/17], DTCC, PROVISIONAL, LIQUID 12/18), or any other swap level as a 5-year; ",
 "the QQQ bounce-put card as live, ordered or filled, or its approval as covering a later idea (VOID and DEAD 12/18, TERRY), or the Fed card as approved or live (VOID, row 885); ",
 "any KRE order as placed, filled or live, or the KRE card as reinstated (void from 16:15 ET 12/15; both orders dropped, row 921 B), or the CoreWeave card as approved (PASS, row 901 C); ",
 "GATE-LIQ-069 leg 1 as a credit or funding event, or as caused by AI borrowers (LIQUID 12/15), or QUBE's stack as fired; ",
 "the 181,000 claims print as clean (Texas filings ran short, not attributed, LABOR), or Santander's \"turn\" as fired (missed by 0.02 point, OTTO); ",
 "QUBE's lower lean as standing (WITHDRAWN 12/17), or its 25% and 80% as evidence apart from price (QUBE 12/18); ",
 "Micron's report as naming a data-center order cut (none is named; some neocloud demand was \"impacted\", VULCAN 12/18); ",
 "a lower high-yield or CCC spread from the 1/04 cell as healing (CSC Holdings' index exit, LIQUID's model), or its range as a measurement; ",
 "copper's red as new selling or as a fresh alarm (the comparison line moves each day; a close at or under $5.288 would be new selling, MIDAS 12/18); ",
]
for k, d in enumerate(DEM, 1):
    e(f"D{k}", "DEM", "Kill-on-sight, demoted verbatim (STILL BINDS)", d, "", "Demoted for space; unchanged; binding from cold §KOS.21-A2.")

# the hot cell's trailer must say the demoted entries bind
E = [(i, c, w, o, (". Retirements and rewordings at this cut are named in cold §KOS.21-H; amendment 2's changes, and nine entries it demoted verbatim that STILL BIND, in cold §KOS.21-A2." if i == "KK" else n), y) for (i, c, w, o, n, y) in E]

# ---------- lean pass 2 ----------
OV2 = {
 "H2": "**Amendment chain:** 1 (12/19 10:38 ET, prome-a33; its list is in cold §55.A2); in-place edits of 12/19 21:34 ET and 12/20 16:46, 16:57 and 17:18 ET, all folded at 2. **2 (" + stamp + ", `date`, PROME prome-4f8, context 4f85684d, desktop; MIDDAY Mon 12/21: no 12/21 close is on this page, every 12/21 price is intraday and labelled):** the official 12/18 cells; HENRY's January-hike re-mark; the 12/21 desk returns where they supersede a line; rows 942, 945, 950; open decisions; Kill-on-sight changes (cold §KOS.21-A2); a rotation (cold §55.A2); DOCKET line 1760.",
 "E2": " The LILAC is unclaimed and has NOT sunk [UKMTO's update of 12/17, by WALTER's relay: on fire, 4 crew missing]; the attack stands. FALCON's re-grade [12/20]: confirmed total losses 7, not 8; its exit-rewrite trigger WITHDRAWN; the GATE-FALCON-001 review override STANDS (keyed on the attack); no mark moves. BG-02 NOT MET. **Weekend [BRENT 12/21]:** five more ship hits (Iraq's approaches and Basra's ship-to-ship area, two in Hormuz, one off Sohar, the first outside the Strait in this run) and a Saudi-confirmed hit on a berth at Jazan port (one worker killed, \"without affecting operations\"): no sinking, no measured export loss. A pumping pause at Basra rests on ONE unnamed source; no official statement was found. No registered line moves (BRENT); FALCON grades its gate 12/22.",
 "KJ": "the Houthis' claimed 12/18 strikes on Riyadh, Jizan or a gas plant as confirmed (BRENT, FALCON; the Jazan berth hit of 12/20 or 12/21 is a separate, ministry-confirmed event)",
 "T5": "- **Open decisions (midday 12/21; the live list is `PROME/WILL_QUEUE.md` § OPEN):** OPEN with Will, one decision: 951 (RED's calm-market VIX trigger RED-FT-06: retire it or replace it, by 12/31); hands: 941 (PJM key), 728, 858. Every row the 12/20 list showed open is ruled or closed, and row 950 was ruled 12/20 (§ RECENTLY DONE there; the 12/20 list is in cold §55.A2).",
 "S1": "Unposted or pending at amendment 2 (midday Mon 12/21): every 12/21 close and grade; FRED's 10-year for 12/18 (Treasury's par 4.98 stands); LIQUID's read of the 12/18 high-yield cell and DTCC file; KRE's dividend amount; Japan's finance-ministry remarks of 12/18; India's urea result (not re-read since 12/16). FRED's chart-download page refused this box at 10:20 ET 12/19 (cause not established; not contacted 12/21); its keyed service answered at 12:19 ET 12/21. PROVISIONAL, relayed or single-sourced: every 12/21 intraday figure, QQQ's 12/18 close, the two 5-year swaps, Brent's settlement and proxy, the Basra statement and pumping pause, the Hormuz insurance quote, the LILAC, the index-exit sizes (a model), Micron's call, MOVE, the Monarch report, Fitch's default rate, Car-Mart's dates. No return since 12/16 or earlier: ZHAO, NEXUS, YURI, FERT (12/16); GIBBS (12/14).",
}
E = [(i, c, w, o, OV2.get(i, n), y) for (i, c, w, o, n, y) in E if i not in ("N1", "N2")]

_a = src.index("Source: PROME's one dashboard pull"); _z = "| Initial claims | 181,000 [w/e Dec 12] | DOL (LABOR) |"
e("R7", "ROT", "Stress dashboard, the 12/18 pull's table",
  src[_a:src.index(_z) + len(_z)],
  "The 12/18 pull's table is in cold §55.A2 (orientation only, never cited forward; its high-yield and S&P cells are superseded by the official 12/18 figures in channels 3 and 5). Levels it held that no channel carries: SOFR 4.17 and SOFR−IORB +2 bp [12/17, FRED]; MOVE 87.04 [12/18, one vendor, uncorroborated].",
  "A three-day-old orientation table whose other cells repeat the channels. Moved verbatim.")
e("R8", "ROT", "1. Energy, older detail",
  " At least eight tankers were hit in a day around 12/16 (Reuters, unnamed sources). The cost shows in insurance: about 7% of hull value to cross Hormuz, from 5% (one broker, FALCON).",
  " The cost shows in insurance (about 7% of hull value to cross Hormuz, one broker, FALCON).",
  "Unchanged since the base; the conclusion stays, the detail moves verbatim.")
e("R9", "ROT", "1. Energy, older detail",
  " Low heat fits a repair and also a shut-in, and no barrel was ever measured lost; OPEC's report about 1/14 is the first test of output.",
  " Repair or shut-in is not established; OPEC's report about 1/14 is the first test of output.",
  "Unchanged since 12/19; restated in the Missing-links row.")
e("R10", "ROT", "1. Energy, older detail",
  " The Houthis' 12/18 claims on Saudi refineries and a gas site are unconfirmed.",
  "",
  "The Kill-on-sight entry on the 12/18 claims stays hot.")
e("R11", "ROT", "3. Credit, older detail",
  " GATE-LIQ-069 leg 1 fired on the 12/16 cell and not on 12/17.",
  "",
  "The gate's state is in Thresholds.")
e("R12", "ROT", "6. AI capex, older detail",
  " The stock fell 6.2% on 12/18 [vendor] against ±6.9% priced.",
  "",
  "A 12/18 price; moved verbatim.")
e("R13", "ROT", "8. Carnival",
  "Carnival beat: deposits +5.59%, 2027 net yield guided about +2.8% but Q1 about −0.9%; CRU-12, -14 CONFIRMED (CRUISE).",
  "Carnival beat; CRU-12, -14 CONFIRMED (CRUISE: last read 12/21, no new reading; figures in cold §55.A2).",
  "Unchanged since the base; CRUISE returned 12/21 with no new reading.")
e("R14", "ROT", "8. Metals, older detail",
  " Dollar index 106.44 [vendor].",
  "",
  "A 12/18 vendor level; moved verbatim.")
e("R15", "ROT", "2. Rates, CARL",
  " The poorest 40% hold $22,732 a household in deposits [Q3, the Fed's model], less than CARL carried; score 52/70.",
  " CARL 52/70 (its deposit figure: cold §55.A2).",
  "Unchanged since the base; the score stays.")
e("R16", "ROT", "Missing links, one row",
  "| Lower spreads → healing | CSC Holdings' index exit, sized by a model (LIQUID) | The 1/04 cell, read by LIQUID on 1/05 |\n",
  "",
  "Channel 3's January trap carries it; the row's test date is two weeks out. Moved verbatim.")
e("R17", "ROT", "Book state, reconcile detail",
  " (the Fidelity rows are ANVIL's reconcile of Will's 12/02 intraday captures, commit 0772611286; the Robinhood section was reconciled to his 12/10 card, commit c3cf663f88, and is not in the book total; no newer Fidelity export)",
  " (the Robinhood section is not in the book total; reconcile detail lives in that file's header)",
  "Root CLAUDE.md: the reconcile vintage lives in FORGE/STATUS.md's own header. The caveat that Robinhood is outside the total stays.")
e("D10", "DEM", "Kill-on-sight, demoted verbatim (STILL BINDS)",
  "any cause of the 12/16 to 12/18 rises in Brent or in stocks, of KRE's lag, or of the 12/17 fall in bonds, as established; ",
  "", "Demoted for space; unchanged; binding from cold §KOS.21-A2. The Central judgment still says no cause is established.")
E = [(i, c, w, o, (n.replace("nine entries", "ten entries") if i == "KK" else n), y) for (i, c, w, o, n, y) in E]

# ---------- lean pass 3 ----------
OV3 = {
 "C3": "**Since the close:** Ghawar's episode ENDED on night 22 [12/19, BRENT]: no barrel measured lost, repair or shut-in not established. AM Best took the Group 1001 insurers below A- [12/18]. **Mon 12/21 (midday; no 12/21 close here):** Friday's official cells equal the vendor reads (HENRY); the day's desk returns are in the channels below. None moves a score, a gate or a card.",
 "E2": " The LILAC is unclaimed and has NOT sunk [UKMTO's update of 12/17, by WALTER's relay: on fire, 4 crew missing]; the attack stands. FALCON's re-grade [12/20]: confirmed total losses 7, not 8; its exit-rewrite trigger WITHDRAWN; the GATE-FALCON-001 review override STANDS (keyed on the attack); no mark moves. BG-02 NOT MET. **Weekend [BRENT 12/21]:** five more ship hits (Iraq's approaches, Hormuz, one off Sohar, the first outside the Strait) and a Saudi-confirmed hit on a Jazan berth (one worker killed, \"without affecting operations\"): no sinking, no measured export loss. A pumping pause at Basra rests on ONE unnamed source, no official statement found. No registered line moves (BRENT); FALCON grades its gate 12/22.",
 "K1": "Nscale's Monarch collapse is reported by the FT only; no termination right is keyed to financing, but a financing delay that delays delivery reaches the customer's delivery-termination right; the financing window is undisclosed (VULCAN, RED 12/21); VULCAN-195 stays 0.35. RED: last read 12/21.",
 "L4": "Florida condo supply 8.2 months [November, MARCO]. Census Vintage 2026 [MARCO 12/21]: Florida's net domestic migration +63,565 (from +29,444), net international +19,914 (from +179,586); MAR-31 MISS. OZK [12/21]: 808 Windsor taken by deed, CONFIRMED at the assessor's record (deed unread; an assessed value is not a market value); the separate Aperture claim UNVERIFIED. CYPHER 27/40 [12/17]; AEOLUS 13/30 [12/21]; GIBBS: last read 12/14.",
 "M3": "CREED [12/21, SEC loan tapes]: 81.2% of 2026 apartment conduit loans written at negative leverage; median coverage 1.30x, none under 1.00x: payment is covered today, the risk is to value and refinancing; 30/45. FERT: last read 12/16.",
 "KG": "the same lesser trouble at two or more banks as bank-wide (row 943 RULED 12/20; REGINALD, KREW, TERRY 12/20), two serious events as bank-wide merely because their dates or labels match (a shared cause or channel needs documented evidence), \"no documented connection yet\" as \"confirmed unrelated\", or KREW's odds as back while any serious event stays open (row 950 RULED 12/20)",
 "T5": "- **Open decisions (midday 12/21; live list: `PROME/WILL_QUEUE.md` § OPEN):** one decision OPEN with Will: 951 (RED's calm-market VIX trigger RED-FT-06: retire or replace, by 12/31); hands: 941 (PJM key), 728, 858. Every row the 12/20 list showed open is ruled or closed, and 950 was ruled 12/20 (the old list: cold §55.A2).",
 "S1": "Unposted or pending at amendment 2 (midday Mon 12/21): every 12/21 close and grade; FRED's 10-year for 12/18 (Treasury's par 4.98 stands); LIQUID's read of the 12/18 high-yield cell and DTCC file; KRE's dividend amount; Japan's finance-ministry remarks of 12/18; India's urea result (not re-read since 12/16). FRED's chart-download page refused this box at 10:20 ET 12/19 (cause not established; not contacted 12/21); its keyed service answered at 12:19 ET 12/21. PROVISIONAL, relayed or single-sourced: every 12/21 intraday figure, QQQ's 12/18 close, the two 5-year swaps, Brent's settlement and proxy, the Basra statement and pause, the insurance quote, the LILAC, the index-exit sizes (a model), Micron's call, MOVE, the Monarch report, Fitch's rate, Car-Mart's dates. No return since 12/16 or earlier: ZHAO, NEXUS, YURI, FERT (12/16); GIBBS (12/14).",
 "R7": "The 12/18 pull's table is in cold §55.A2 (orientation only; its high-yield and S&P cells are superseded in channels 3 and 5). Held there and in no channel: SOFR 4.17, SOFR−IORB +2 bp [12/17, FRED]; MOVE 87.04 [12/18, one vendor, uncorroborated].",
 "R2": " KREW's old view ENDED; the new one has no direction (detail in cold §55.A2).",
}
OV3["R7"] = "The 12/18 pull's table: cold §55.A2 (orientation only; its high-yield and S&P cells are superseded in channels 3 and 5). In no channel: SOFR 4.17, SOFR−IORB +2 bp [12/17, FRED]; MOVE 87.04 [12/18, one vendor, uncorroborated]."
E = [(i, c, w, o, OV3.get(i, n), y) for (i, c, w, o, n, y) in E if i != "KD"]
e("R18", "ROT", "7. Banks, older detail",
  " Large banks rose 0.98%: a regional gap, cause not established.", "",
  "A 12/18 price fact; moved verbatim.")
e("R19", "ROT", "6. AI capex, older detail",
  " The US put 47 firms on the Entity List, 43 chip-related; the promised data-center and chip-location rules are not out (VULCAN by 1/15: 55% and 40%, unscored).",
  " The promised data-center and chip-location rules are not out (VULCAN by 1/15: 55% and 40%, unscored).",
  "The Entity List count moves verbatim; the open rules and VULCAN's odds stay.")
e("R20", "ROT", "8. Housing, older detail",
  " Mortgages 7.15% [12/17]; pending home sales −18.8% on the year [November].", "",
  "Unchanged since the base; moved verbatim.")
e("R21", "ROT", "Thresholds, MIDAS-23",
  "; MIDAS-23 names a report date the new CFTC schedule does not produce (MIDAS: leave it)", "",
  "A standing note on a row MIDAS left as is; moved verbatim.")
DEM2 = [
 "small-bank deposits as steady through the whole December fall, or the H.8 as an all-clear (it ends 12/09 and misses 12/10 to 12/15; one bank would not show in it, REGINALD 12/18); ",
 "\"Tokyo intervened\" or \"a rate check happened\", the yen's jump of 12/17 included (cause not established, SAM 12/18); ",
 "any of BRENT's settle-window figures (latest 90.0094) as an exchange settlement, or the $85 lapse as \"the thesis is broken\" or as undone by a price back above it (no registered revert); ",
 "Cable One as in default, or its noteholders' receipt as confirmed (BROCK 12/16); ",
 "GATE-LIQ-076 as met or as NOT MET (INDETERMINATE, LIQUID 12/18); ",
 "; PJM's lower load figures as falling demand, or its missing prices as a quiet grid (WATT 12/18)",
]
for k, d in enumerate(DEM2, 11):
    e(f"D{k}", "DEM", "Kill-on-sight, demoted verbatim (STILL BINDS)", d, "", "Demoted for space; unchanged; binding from cold §KOS.21-A2; the channel text above still states it.")
E = [(i, c, w, o, (n.replace("ten entries", "sixteen entries") if i == "KK" else n), y) for (i, c, w, o, n, y) in E]

# ---------- lean pass 4 ----------
OV4 = {
 "H2": "**Amendment chain:** 1 (12/19 10:38 ET, prome-a33; its list: cold §55.A2); in-place edits of 12/19 21:34 ET and 12/20 16:46, 16:57 and 17:18 ET, all folded at 2. **2 (" + stamp + ", `date`, PROME prome-4f8, context 4f85684d, desktop; MIDDAY Mon 12/21: no 12/21 close is here, every 12/21 price is intraday and labelled):** the official 12/18 cells; HENRY's January-hike re-mark; the 12/21 desk returns where they supersede a line; rows 942, 945, 950; open decisions; Kill-on-sight changes (cold §KOS.21-A2); a rotation (cold §55.A2); DOCKET line 1760.",
 "C3": "**Since the close:** Ghawar's episode ENDED on night 22 [12/19, BRENT]: no barrel measured lost, repair or shut-in not established. **Mon 12/21 (midday; no 12/21 close here):** Friday's official cells equal the vendor reads (HENRY); the day's desk returns are in the channels below. None moves a score, a gate or a card.",
 "E4": "HAWK: last read 12/21 (no mark moved; Gulf financial infrastructure, FININFRA-01, ORANGE since Will's ruling of row 930: physical exposure, no operational interruption established).",
 "F2": "HENRY's own view 0.75, discretionary [re-marked from 0.42 at 17:58 ET 12/19; HEN-66 scored at 0.40, unchanged]; on Governor Cook a wish is stated, no decision or date.",
 "G3": "BROCK: last read 12/21 (default gauge ORANGE held; Fitch's rate 5.8% for November, secondary; Cable One: no filing since 12/11, noteholders' receipt unconfirmed).",
 "L2": "REGINALD ended United Fidelity's event on 12/20 on the FDIC's statement that no one lost money on deposits, read in an Internet Archive copy of 12/09 (the FDIC's site refused its one request at 17:07 ET 12/20; last read there 12/18): an assurance to all depositors, not proof that brokered holders have cash; 12/02 as the payment date is its inference. Huntington keeps its caution; CF Bankshares is a linked lesser creditor or investment loss, currently insufficient to establish a second serious bank event or bank-wide stress. Bank-wide is read under row 950 [RULED 12/20]; its limits are in Kill-on-sight below.",
 "T2": "TERRY: no card from the twelve packets of 12/18 or four findings on 12/21 (Gulf attacks, apartment REITs, Florida migration, Flagstar); Oracle stays WAIT.",
 "T6": "Mon 12/21: KRE ex-dividend (QQQ's estimated); the Nasdaq-100 changes take effect.",
}
E = [(i, c, w, o, OV4.get(i, n), y) for (i, c, w, o, n, y) in E]
e("R22", "ROT", "Central judgment, older detail",
  " The Bank of Japan raised to 1.5% without a shock.", "",
  "Channel 4 carries the decision; moved verbatim.")
e("R23", "ROT", "1. Energy, older detail",
  " Russia's seaborne crude exports held up (OSP-11 FAILED, OSPREY).", "",
  "Unchanged since the base; OSPREY's clocks stay in Thresholds. Moved verbatim.")
e("R24", "ROT", "Thresholds, calendar tail",
  " Thu 12/31: index rebalance; year-end grades. Mon 1/04: the first cell on the new index.", "",
  "Channel 3's January trap carries both dates; the calendar pointer follows. Moved verbatim.")
e("D17", "DEM", "Kill-on-sight, demoted verbatim (STILL BINDS)",
  "the holiday ceasefires as in force before 12/24, or as naming energy sites, ports or ships (Russia's order covers all strikes on Ukraine but names none, YURI 12/16); ",
  "", "Demoted for space; unchanged; binding from cold §KOS.21-A2; the calendar line still dates the first ceasefire window 12/24.")
E = [(i, c, w, o, (n.replace("sixteen entries", "seventeen entries") if i == "KK" else n), y) for (i, c, w, o, n, y) in E]

# ---------- pass 5: fixes from the plan read (ledger: reads/PLAN_READ_LEDGER.md) ----------
OV5 = {
 # read row 13: the chain names 17:20 too
 "H2": "**Amendment chain:** 1 (12/19 10:38 ET, prome-a33; its list: cold §55.A2); in-place edits of 12/19 21:34 ET and 12/20 16:46, 16:57, 17:18 and 17:20 ET, all folded at 2. **2 (" + stamp + ", `date`, PROME prome-4f8, context 4f85684d, desktop; MIDDAY Mon 12/21: no 12/21 close is here, every 12/21 price is intraday and labelled):** the official 12/18 cells; HENRY's January-hike re-mark; the 12/21 desk returns where they supersede a line; rows 942, 945, 950; open decisions; Kill-on-sight changes (cold §KOS.21-A2); a rotation (cold §55.A2); DOCKET line 1760.",
 # read row 18
 "C3": "**Since the close:** Ghawar's episode ENDED on night 22 [12/19, BRENT]: no barrel measured lost, repair or shut-in not established. **Mon 12/21 (midday; no 12/21 close here):** Friday's official cells equal the vendor reads (HENRY); the day's desk returns are folded below where they change a line. None moves a score, a gate or a card.",
 # read rows 4, 5
 "E2": " The LILAC is unclaimed and has NOT sunk [UKMTO's update of 12/17, by WALTER's relay: on fire, 4 crew missing]; the attack stands. FALCON's re-grade [12/20]: confirmed total losses 7, not 8; its exit-rewrite trigger WITHDRAWN; the GATE-FALCON-001 review override STANDS (keyed on the attack); no mark moves. BG-02 NOT MET. **Weekend [BRENT 12/21]:** five more ship hits (Iraq's approaches, Hormuz, one off Sohar, the first outside the Strait in this run), ships unnamed, attribution not established, and a Saudi-confirmed hit on a Jazan berth (one worker killed, \"without affecting operations\"): no sinking, no measured export loss. A pumping pause at Basra rests on ONE unnamed source, no official statement found. No registered line moves (BRENT); FALCON grades its gate 12/22.",
 # read row 8
 "F2": "HENRY's own view 0.75, discretionary [re-marked from 0.42 at 17:58 ET 12/19; HEN-66 scored at 0.40, unchanged]; Trump says he would like to remove Governor Cook; a White House report is still to come, no decision or date [WALTER's card 20261220-001].",
 # read rows 6, 7
 "K1": "A partial steel-frame collapse at Nscale's Monarch data-center site is reported by the FT only. Nscale's filing keys no termination right to financing, but a financing delay that delays delivery reaches Anthropic's late-delivery termination right; the financing window is undisclosed (VULCAN, RED 12/21). VULCAN-195 registered 0.35 (frozen); VULCAN's unscored view about 0.28. RED: last read 12/21.",
 # read rows 9, 20
 "L2": "REGINALD ended United Fidelity's event on 12/20 on the FDIC's statement that no one lost money on deposits, read in an Internet Archive copy of 12/09 (the FDIC's site refused its one request at 17:07 ET 12/20; last read there 12/18): an assurance to all depositors, not proof that brokered holders have cash; 12/02 as the payment date is REGINALD's inference. CF Bankshares is a linked lesser creditor or investment loss, currently insufficient to establish a second serious bank event or bank-wide stress. Bank-wide is read under row 950 [RULED 12/20]; its limits are in Kill-on-sight below.",
 "L4": "Florida condo supply 8.2 months [November, MARCO]. Census Vintage 2026 [MARCO 12/21]: Florida's net domestic migration +63,565 (from +29,444), net international +19,914 (from +179,586); MAR-31 MISS. OZK took 808 Windsor on 9/29 (the Q3 foreclosure it reported in October): CONFIRMED 12/21 at the assessor's record (deed unread; an assessed value is not a market value); the separate Aperture claim UNVERIFIED. CYPHER 27/40 [12/17]; AEOLUS 13/30 [12/21]; GIBBS: last read 12/14.",
 # read row 3
 "M3": "CREED [12/21, SEC loan tapes]: 81.2% of 2026 apartment conduit loans written at negative leverage; underwritten coverage at origination median 1.30x, none under 1.00x; CREED puts the risk in value and refinancing; 30/45. FERT: last read 12/16.",
 # read row 10
 "T1": "GATE-LIQ-076 INDETERMINATE, 1 leg met, no write-up owed [LIQUID 12/19; row 942 RULED A: both twice-weekly CFTC reports are graded, the cover test against the report seven days earlier].",
 "T2": "TERRY: no card from the twelve packets of 12/18 or from its 12/21 answers; Oracle stays WAIT.",
 "T4": "gold's next test",
 # read row 1
 "T5": "- **Open decisions (midday 12/21; live list: `PROME/WILL_QUEUE.md` § OPEN):** one decision OPEN with Will: 951 (RED's calm-market VIX trigger RED-FT-06: retire or replace, by 12/31); hands: 941 (PJM key), 728, 858. Every decision row the 12/20 list showed open is ruled, row 950 too; hands 907 and 929 are closed (the old list: cold §55.A2).",
 # read row 14
 "KG": "the same lesser trouble at two or more banks as bank-wide (row 943 RULED 12/20; REGINALD, KREW, TERRY 12/20), two serious events as bank-wide merely because their dates or labels match (a shared cause or channel needs documented evidence; REGINALD's official-report and documented-stress routes stand), \"no documented connection yet\" as \"confirmed unrelated\", or KREW's odds as back while any serious event stays open (row 950 RULED 12/20)",
 # read row 15
 "KH": "high yield's fall to 365 bp [12/18] as credit leading or confirming a recovery by itself (it moved with stocks; HENRY, LIQUID 12/18), or QUBE's repair test as completed by the 365 print (QUBE: complete at 364 or lower)",
 "J2": "Its repair test is 2 of 3 by its last grade: QUBE's third leg is complete at high yield of 364 bp or lower, and the 12/18 cell printed 365 [HENRY's read]; the grade is QUBE's, at its 12/21 close routine.",
 "O1": "| Equity rally → credit | HY 365 [12/18], narrower with stocks | QUBE's grade of the 12/18 cell at its 12/21 close routine (complete at 364 or lower); then the 12/21 cell (Tue 12/22) |",
}
# read row 2: Carnival is not rotated (R13 dropped); read row 16: the HANS line is not added (F4 dropped);
# read row 12: L3's old text, with its review note, goes to cold verbatim (class ROT)
E = [(i, ("ROT" if i == "L3" else c), w, o, OV5.get(i, n), y) for (i, c, w, o, n, y) in E if i not in ("R13", "F4")]
# T4 old must carry its separator so no orphan "; ;" is left
E = [((i, c, w, "MIDAS-22 (LME copper stocks) 12/21; gold's next test", n, y) if i == "T4" else (i, c, w, o, n, y)) for (i, c, w, o, n, y) in E]
e("B1", "WORD", "Banner", "(§KOS through §KOS.21 except named retirements)", "(§KOS through §KOS.21-A2 except named retirements)",
  "Plan-read row 11: the banner names the section where the demoted guards now bind.")
e("R25", "ROT", "Missing links, one row",
  "| Tankers → oil supply | Insurance cost up; no barrel shown lost | An anchorage closed, a laden tanker lost, a stated halt (FALCON) |\n", "",
  "Channel 1 and the Central judgment's 'What would change the read' carry it. Moved verbatim.")
e("R26", "ROT", "8. Housing, Lennar",
  "Lennar's fall in orders is mostly the market, its thin margin mainly its own (HOMER 12/17); KB Home on 12/22 is the next test.",
  "HOMER: last read 12/17 (Lennar: cold §55.A2); KB Home 12/22 is the next test.",
  "Unchanged since the base; moved verbatim.")
e("R27", "ROT", "6. AI capex, older detail", " VULCAN-189 TRUE.", "", "A grade recorded at the base; moved verbatim.")

# ---------- apply ----------
txt = src
for i, cls, where, old, new, why in E:
    n = txt.count(old)
    if n != 1:
        sys.exit(f"EDIT {i}: old text occurs {n} times, need exactly 1")
    txt = txt.replace(old, new)
out.mkdir(parents=True, exist_ok=True)
(out / "HEARTBEAT.candidate.md").write_text(txt, encoding="utf-8")

# cold append
rot = [x for x in E if x[1] == "ROT"]
kos = [x for x in E if x[1] == "KOS"]
c = []
c.append("\n## §55.A2 — text ROTATED OUT of the fifty-fifth base's hot page VERBATIM at amendment 2, 2026-12-21 (moved for space: some items are still current and unsuperseded, others are superseded figures, per-night detail, dated lists or corrections of the fifty-fourth base's page; where the hot page states a newer value, the hot page governs)\n")
c.append("Each block is the exact text removed, with the place it sat. Moved by PROME session prome-4f8 at amendment 2 (DOCKET line 1760); the build script and its edit list are `PROME/plans/2026-12-21_heartbeat-55th-amendment-2-PLAN.md`.\n")
for k, (i, cls, where, old, new, why) in enumerate(rot, 1):
    c.append(f"**[{k}] {where}.** Why moved: {why}\n")
    c.append("> " + old.strip() + "\n")
dem = [x for x in E if x[1] == "DEM"]
c.append("\n## §KOS.21-A2 — kill-on-sight at amendment 2 to the fifty-fifth base, 2026-12-21: entries DEMOTED from the hot cell VERBATIM (EVERY ENTRY STILL BINDS: moved for space, never retired), then retirements and rewordings\n")
c.append(f"**DEMOTED VERBATIM ({len(dem)}), each still binding:**\n")
for i, cls, where, old, new, why in dem:
    c.append("- " + old.strip().strip(";").strip())
c.append("\n**RETIRED BY EVENT, REWORDED, or NEW CLAUSE:** the new text stands in the hot cell. Every entry of the fifty-fifth base's hot list not named in this section stands unchanged in the hot cell.\n")
for i, cls, where, old, new, why in kos:
    c.append(f"- [{i}] {where}. Old: \"{old}\". New: \"{new}\". Why: {why}")
c.append("")
(out / "COLD.append.md").write_text("\n".join(c), encoding="utf-8")

# edits list for the plan
m = ["| ID | Class | Where | Why |", "|---|---|---|---|"]
for i, cls, where, old, new, why in E:
    m.append(f"| {i} | {cls} | {where} | {why} |")
m.append("")
for i, cls, where, old, new, why in E:
    m.append(f"### {i} ({cls}) — {where}\n\n**Old:** {old.strip() or '(nothing)'}\n\n**New:** {new.strip() or '(removed; the old text is in cold §55.A2)'}\n")
(out / "EDITS.md").write_text("\n".join(m), encoding="utf-8")

# ---------- audit ----------
cold = (out / "COLD.append.md").read_text(encoding="utf-8")
bad = []
for i, cls, where, old, new, why in E:
    if cls in ("ROT", "DEM"):
        key = old.strip().strip(";").strip()
        if cls == "ROT":
            for line in key.split("\n"):
                if line.strip() and line.strip() not in cold: bad.append(f"{i}: rotated text not verbatim in cold append")
        else:
            if key not in cold: bad.append(f"{i}: demoted entry not verbatim in cold append")
            if key in txt: bad.append(f"{i}: demoted entry still in candidate")
    if cls == "KOS" and old in txt and not new.startswith(old): bad.append(f"{i}: old kill-on-sight text still in candidate")
    if new.strip() and new not in txt: bad.append(f"{i}: new text not in candidate")
kline_old = [l for l in src.split("\n") if l.startswith("Do not assert:")][0]
kline_new = [l for l in txt.split("\n") if l.startswith("Do not assert:")][0]
audit_lines = [f"edits {len(E)}: " + ", ".join(f"{k} {sum(1 for x in E if x[1]==k)}" for k in ("FIG","SUP","WORD","ROT","KOS","DEM")),
               f"kill-on-sight cell: {len(kline_old.encode())} B before, {len(kline_new.encode())} B after",
               f"candidate {len(txt.encode())} B against the 70% line 22,785 B (budget 32,550 B); source {len(src.encode())} B",
               "audit failures: " + ("; ".join(bad) if bad else "none")]
(out / "AUDIT.txt").write_text("\n".join(audit_lines) + "\n", encoding="utf-8")
print("\n".join(audit_lines))
print(f"edits {len(E)} (ROT {len(rot)}, KOS {len(kos)}); candidate {len(txt.encode())} B, source {len(src.encode())} B")
