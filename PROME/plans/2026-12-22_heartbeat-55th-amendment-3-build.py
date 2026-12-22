#!/usr/bin/env python3
"""HEARTBEAT fifty-fifth base, amendment 3: build the candidate from exact replacements.
Usage: build.py <repo_root> <out_dir> [--stamp "YYYY-MM-DD HH:MM ET"] [--book "<book line>"]
Every old string must occur exactly once in the text as it stands when its edit is applied.
class: FIG figure/date refresh · SUP superseded by an owner return · ROT rotated out verbatim (old text kept in cold §55.A3) · PTR pointer"""
import sys, pathlib
root = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2])
stamp = "STAMP-AT-INSTALL"
if "--stamp" in sys.argv: stamp = sys.argv[sys.argv.index("--stamp") + 1]
book = None
if "--book" in sys.argv: book = sys.argv[sys.argv.index("--book") + 1]
src = (root / "HEARTBEAT.md").read_text(encoding="utf-8")
E = []
def e(i, cls, where, old, new, why): E.append((i, cls, where, old, new, why))

# ---------- header ----------
e("H1", "FIG", "Base line, kinds of level",
  "with Treasury's own par yields for 12/18; vendor prints for the 12/18 close as the named desks read them;",
  "with Treasury's own par yields for 12/18 and 12/21; vendor prints for the 12/18 and 12/21 closes as the named desks read them;",
  "Amendment 3 adds the 12/21 closes.")
e("H2", "ROT", "Base line, amendment chain",
  "**2 (2026-12-21 12:42 ET, `date`, PROME prome-4f8, context 4f85684d, desktop; MIDDAY Mon 12/21: no 12/21 close is here, every 12/21 price is intraday and labelled):** the official 12/18 cells; HENRY's January-hike re-mark; the 12/21 desk returns where they supersede a line; rows 942, 945, 950; open decisions; Kill-on-sight changes (cold §KOS.21-A2); a rotation (cold §55.A2); DOCKET line 1760.",
  "2 (12/21 12:42 ET, prome-4f8, midday; its list: cold §55.A3). **3 (" + stamp + ", `date`, PROME prome-fc5, context fc50c11d, laptop; MORNING Tue 12/22: the 12/21 closes as the desks graded them; no 12/22 close is here, every 12/22 price is intraday and labelled):** HENRY's 10-year red; the returns of 12/21 evening and 12/22 morning where they supersede a line; open decisions; the calendar; a rotation (cold §55.A3); Kill-on-sight NOT edited (see Skip); DOCKET line 1760.",
  "The chain names amendment 3; amendment 2's own list moves to cold verbatim.")

# ---------- central judgment ----------
e("C1", "SUP", "Central judgment, yields",
  "Yields jumped with stocks on 12/17 and have not come back (10Y 4.98 [12/18]), so this is not relief on rates. No cause is established for the rally, the banks' lag or Brent's rise to about $90.",
  "Yields jumped with stocks on 12/17 and kept rising: the 10-year closed at 5.02 on 12/21 [Treasury par], over HENRY's 5.0 line: RED FIRED by 2 bp, by HENRY a cross and not a regime, and by itself not a sell signal for stocks. No cause is established for the rally, the banks' lag, the rise in yields or Brent's rise.",
  "HENRY's 12/22 memo, table line 3 and § What the red line means.")
e("C2", "ROT", "Central judgment, 'Since the close' and Mon 12/21",
  "**Since the close:** Ghawar's episode ENDED on night 22 [12/19, BRENT]: no barrel measured lost, repair or shut-in not established. **Mon 12/21 (midday; no 12/21 close here):** Friday's official cells equal the vendor reads (HENRY); the day's desk returns are folded below where they change a line. None moves a score, a gate or a card.",
  "**Mon 12/21 close:** KRE $60.70, its whole fall the dividend ($61.17 with it; nothing fired); S&P 500 7,349.16 and VIX 17.00 (one vendor, PROVISIONAL). **Tue 12/22 morning:** ship attacks have spread to where ships wait and transfer cargo, and Brent is about $94 intraday (channel 1). HENRY's red is the only line that fired; no score or gate moved, and no card follows.",
  "HENRY 12/22 (table); FALCON 12/22 (§ The read). The Ghawar sentence stays in channel 1 and the Missing-links table; the old text moves to cold verbatim.")
e("C3", "SUP", "Central judgment, where the desks differ",
  "KRE under $60 by 12/31 is about 60% at REGINALD, about 55% at HENRY and 45% at KREW (about 56% with Monday's dividend; SUSPENDED): one price history, not three votes.",
  "KRE under $60 by 12/31 is about 55% at REGINALD [12/21, was 60%], about 55% at HENRY [12/22] and 55% at KREW (at or under $60.00; its odds are back ON from the 12/21 close, with cautions): one price history, not three votes.",
  "REGINALD after-close 12/21 (55%, was 60%); HENRY 12/22 (KRE under 60 at least once about 55%); KREW after-close 12/21 (ODDS ON, 55%).")

# ---------- 1 energy ----------
e("E1", "SUP", "1. Energy, Brent",
  "about $90.75 intraday [09:53 ET 12/21, BRENT; not a settlement]; cause of the rise since 12/16 not established.",
  "90.5963 in BRENT's 14:28 to 14:30 ET window [12/21; not a settlement]; about $94.17 intraday, up 3.9% [08:20 ET 12/22, FALCON's vendor quote, delayed]. FALCON infers from timing that the ship attacks, not the Kuwait missile claim, drive today's rise; no source states the cause.",
  "BRENT's 14:30 window addendum 12/21 (line 9, 90.5963); FALCON 12/22, 'Your context items', Brent row.")
e("E2", "ROT", "1. Energy, the LILAC, the weekend, the gate",
  "The LILAC is unclaimed and has NOT sunk [UKMTO's update of 12/17, by WALTER's relay: on fire, 4 crew missing]; the attack stands. FALCON's re-grade [12/20]: confirmed total losses 7, not 8; its exit-rewrite trigger WITHDRAWN; the GATE-FALCON-001 review override STANDS (keyed on the attack); no mark moves. BG-02 NOT MET. **Weekend [BRENT 12/21]:** more ship hits (Iraq's approaches, the tanker SHT2 among them; Hormuz; one off Sohar, the first outside the Strait in this run), attribution not established, and a Saudi-confirmed hit on a Jazan berth (one worker killed, \"without affecting operations\"): no sinking, no measured export loss. A pumping pause at Basra rests on ONE unnamed source, no official statement found. No registered line moves (BRENT); FALCON grades its gate 12/22.",
  "BG-02 NOT MET. **FALCON 12/22:** eleven ship events since 12/18, now off Khor Fakkan and Sohar (outside the Strait) and in Iraq's transfer area; none lost (losses stay 7), no authority names an attacker, and the ship names there rest on one security firm. Basra ship-to-ship transfers are reported suspended today by unnamed security sources; NO official word on whether crude is loading (BRENT asked); the operator denied the 12/20 pumping pause. The Jazan berth hit [12/20] is confirmed by the Saudi Energy Ministry (one killed, operations not affected). Marks HELD (B 1 / C 14 / D 85); GATE-FALCON-001 leg 2 NOT MET (tanker traffic 110.8% of the prior week on 12/21 against 65% or less); its casualty indicator is RED (8 killed in 30 days against 3) and moves no mark. The LILAC (not sunk; cold §55.A3) stays in Kill-on-sight.",
  "FALCON's 12/22 memo (§ The read, Due rows, context items). The LILAC and weekend passage moves to cold verbatim; its limits stay hot in Kill-on-sight.")
e("E3", "SUP", "1. Energy, HAWK",
  "HAWK: last read 12/21 (no mark moved; Gulf financial infrastructure, FININFRA-01, ORANGE since Will's ruling of row 930: physical exposure, no operational interruption established). YURI: last read 12/16.",
  "HAWK [12/22]: HAW-22 NO-VERDICT, not scored (the search its letter required inside 12/15 to 12/21 was not made); no mark moved; FININFRA-01 ORANGE (row 930: physical exposure, no operational interruption established). OSPREY [12/22]: the Ilsky refinery was hit 12/18 to 12/19, so its refinery score (5) cannot step down before 1/2/2027; Ryazan stays counted with the plant unconfirmed. YURI: last read 12/16.",
  "HAWK's 12/22 memo (§ The grade); OSPREY's 12/22 memo (story paragraph and Answers table).")

# ---------- 2 rates ----------
e("R1", "SUP", "2. Rates, Treasury par and HENRY's red",
  "Treasury par 12/18: 2Y 4.81, 10Y 4.98, 30Y 5.37; HENRY's 10Y red (over 5.0) NOT FIRED, 3 bp away; 5.02 intraday at 12:18 ET 12/21 (vendor, not a close; HENRY grades tonight's par); cause of the 12/17 rise not established (BOND 12/17: 18/35, FLAT). Funding quiet: SOFR99−IORB +9 bp [12/17] against +30.",
  "Treasury par 12/21: 2Y 4.86, 10Y 5.02, 30Y 5.41 (4.81, 4.98, 5.37 on 12/18); HENRY's 10Y red (over 5.0) FIRED by 2 bp [graded 12/22]: the first close over 5.0 since 12/08, the seventh cross of 2026; what drove the 4 bp is unknown. HENRY's odds to 12/31 (discretionary, unscored): a second close over 5.0 on 12/22 about 57%, a 5.10 close about 35%; the routes up are a weak 20-year sale 12/22 (BOND grades) or core PCE over 0.3 on 12/23. Cause of the 12/17 rise not established (BOND 12/17: 18/35, FLAT). Funding quiet: SOFR99−IORB +9 bp [12/18, LIQUID] against +30.",
  "HENRY's 12/22 memo (table line 3; § What the red line means) and HENRY STATUS line 14 for the 2Y and 30Y; LIQUID part 2 of 12/21 (079 +9 bp [12/18]).")

# ---------- 3 credit ----------
e("K1", "SUP", "3. Credit, LIQUID's grade",
  "LIQUID's junk test NOT MET on the 12/17 cell, and LIQUID has not yet graded the 12/18 cell.",
  "LIQUID graded the 12/18 cells on 12/21: GATE-HY-REKILL NOT FIRED, 0 of 2; no gate changed state. The 12/21 cell was not posted at 08:18 ET 12/22.",
  "LIQUID part 2 of 12/21 (RESULT); HENRY 12/22 (table line 5).")
e("K2", "SUP", "3. Credit, insurers and BROCK",
  "cold §55.A2. BROCK: last read 12/21",
  "cold §55.A2. SHADE 12/22: Lincoln's Barbados reinsurance credit ($18,220.2M) is 111.1% covered by trusts and withheld funds; no score moved. OTTO [12/22]: 0 of 32 Carvana-linked auto trusts have filed a November report (the two it follows filed on time 71 of 71); not late in law until about 12/28 and 12/30; cause unknown, no evidence of missed payments; OTTO about 85% nothing unusual (unscored). BROCK: last read 12/21",
  "SHADE's 12/22 memo (item 1); OTTO's 12/22 memo (§ 2).")

# ---------- 5 equity-vol ----------
e("Q1", "SUP", "5. Equity-vol, S&P",
  "S&P 500 7,301.33 [12/18, FRED, official], +1.46%: no band of HENRY's is in force, 264.29 over red (7,037.04). Not an all-clear: it is under its 50-day and 200-day averages, and a close under red by 12/31 is about 20% (HENRY, unscored). QQQ $677.90 [12/18, one vendor].",
  "S&P 500 7,349.16 [12/21, one vendor, PROVISIONAL], +0.66%: no band of HENRY's is in force, 312.12 over red (7,037.04). Not an all-clear [HENRY 12/18; its averages not re-read]; a close under red by 12/31 is about 15% (HENRY 12/22, unscored). QQQ $677.99 [12/21, one vendor; ex-dividend $1.18121].",
  "HENRY's 12/22 memo (table line 2; odds list); QUBE after-close 12/21. 7,349.16 minus 7,037.04 = 312.12.")
e("Q2", "SUP", "5. Equity-vol, QUBE",
  "a close at or under 608.45 by then 25%, a 1/15 close at 650 or higher 80%; both moved on price and volatility alone. Its repair test is 2 of 3 by its last grade: QUBE's third leg is complete at high yield of 364 bp or lower, and the 12/18 cell printed 365 [HENRY's read]; the grade is QUBE's, at its 12/21 close routine. QUB-04 HIT. VIX 17.39 [12/18, Cboe's history file, official; VIOLET 12/19], from 25.40 [12/15];",
  "a close at or under 608.45 by then 20%, a 1/15 close at 650 or higher 80%. Its repair test is NOT MET, 2 of 3 [QUBE 12/21]: the third leg needs high yield under 365 bp and the 12/18 cell is exactly 365. QUB-04 HIT. VIX 17.00 [12/21, one vendor, PROVISIONAL]: HENRY's line (a close under 17) NOT FIRED, and 16.99 would fire, so the official cell decides; 17.39 [12/18, Cboe's history file, official; VIOLET 12/19], from 25.40 [12/15];",
  "QUBE after-close 12/21 (RESULT); HENRY 12/22 (table line 4).")

# ---------- 7 banks ----------
e("B1", "SUP", "7. Banks, KRE",
  "KRE $61.19 [12/18, vendor and Nasdaq historical]; $60.71 at 12:18 ET 12/21, ex-dividend, intraday, not a close (HENRY); REG-T-01 NOT FIRED by $1.19, HENRY's red too; its orange stands.",
  "KRE $60.70 [12/21, vendor and Nasdaq], ex-dividend $0.471904 (State Street, REGINALD's read): $61.17 with it against $61.19 on 12/18, so the day's fall is the dividend; REG-T-01 NOT FIRED by $0.70, HENRY's red too; its orange stands.",
  "HENRY 12/22 (table line 1) and STATUS line 3; REGINALD and KREW after-close 12/21.")
e("B2", "SUP", "7. Banks, the dividend day",
  "**Mon 12/21:** the dividend (about $0.41, undeclared) could alone take KRE under $60; all three desks grade the unadjusted close and label that case dividend-only.",
  "All three desks grade the unadjusted close and label a cross the dividend alone explains dividend-only.",
  "The dividend day has passed; the amount is now read ($0.471904).")
e("B3", "ROT", "7. Banks, United Fidelity",
  "REGINALD ended United Fidelity's event on 12/20 on the FDIC's statement that no one lost money on deposits, read in an Internet Archive copy of 12/09 (the FDIC's site refused its one request at 17:07 ET 12/20; last read there 12/18): an assurance to all depositors, not proof that brokered holders have cash; its search for contrary evidence was limited; 12/02 as the payment date is REGINALD's inference.",
  "REGINALD ended United Fidelity's event on 12/20 (its basis and limits: Kill-on-sight below; cold §55.A3).",
  "Moved verbatim for space; the limits stay hot in Kill-on-sight.")
e("B4", "SUP", "7. Banks, KREW's odds",
  "KREW's odds are OFF until the Mon 12/21 settled close and return then only if KREW's checks at REGINALD's and LIQUID's files hold that day, on a LIQUID assessment dated 12/21 (row 950).",
  "KREW's odds are back ON from the 12/21 close: its checks at REGINALD's 16:21 ET row and LIQUID's line dated 12/21 both hold (row 950); at or under $60.00 by 12/31 55%, back at $68.32 2%, with cautions (its LIQUID check read titles only). REGINALD [12/21]: no serious event open, nothing bank-wide.",
  "KREW after-close 12/21 (RESULT, GAPS); REGINALD after-close 12/21 (RESULT).")
e("B5", "SUP", "7. Banks, CYPHER and GIBBS",
  "CYPHER 27/40 [12/17]; AEOLUS 13/30 [12/21]; GIBBS: last read 12/14.",
  "CYPHER [12/22, no score moved]: eDOC, a vendor that says it serves 900+ credit unions, was breached; four credit unions on one banking host have had the mobile app down since 12/18 (the provider is CYPHER's inference; no intrusion or loss stated). AEOLUS 13/30 [12/21]. GIBBS [12/22]: the weakness is regional-led, not industry-wide (12/02 to 12/21 medians: super-regionals −8.83%, money centers −4.03%, KRE −10.63%); the label clears its line by 0.80 point; cause not established.",
  "CYPHER's 12/22 memo (Lead); GIBBS's 12/22 memo (§ 1).")

# ---------- missing links ----------
e("M1", "SUP", "Missing links, equity rally to credit",
  "| QUBE's grade of the 12/18 cell at its 12/21 close routine (complete at 364 or lower); then the 12/21 cell (Tue 12/22) |",
  "| QUBE graded the 12/18 cell NOT MET (exactly 365; it needs under 365); next the 12/21 cell (not posted at 08:18 ET 12/22) |\n| Yields → stocks | The 10-year closed over 5.0 on 12/21 with stocks up; after a 2026 close over 5.0 the S&P's next session averaged −0.27% (n=35) against +0.09%: suggestive, not established (HENRY) | The 12/22 par close (a second close over 5.0); the 20-year sale 12/22 (BOND); core PCE 12/23 |\n| Ship attacks → oil supply | Eleven ship events since 12/18, none lost; no operator states a stop (FALCON) | Official word on Basra crude loading (BRENT) |",
  "QUBE 12/21; HENRY 12/22; FALCON 12/22.")

# ---------- thresholds ----------
e("T1", "FIG", "Thresholds, credit",
  "GATE-LIQ-079 NOT ARMED (+9 bp [12/17];",
  "GATE-LIQ-079 NOT ARMED (+9 bp [12/18];",
  "LIQUID part 2 of 12/21.")
e("T2", "FIG", "Thresholds, REG-39",
  "REG-39 window 5 +0.99%, not TRUE, to 12/31;",
  "REG-39 window 6 +0.84% [12/21; nothing fired, REGINALD];",
  "REGINALD after-close 12/21.")
e("T3", "SUP", "Thresholds, equity-vol and rates",
  "- **Equity-vol and rates:** QUB-03,",
  "- **Equity-vol and rates:** HENRY's 10Y red FIRED on the 12/21 close (its signal went to WALTER and a packet to TERRY: no directional edge in duration from this cross alone, HENRY); QUB-03,",
  "HENRY's 12/22 memo, § Sent.")
e("T4", "SUP", "Thresholds, energy and theaters",
  "GATE-FALCON-001 leg 2 unread for 12/16 and 12/17, review 12/22; HAW-22 12/22; GATE-OSPREY-001 nothing new, next 1/18; OSPREY's refinery test earliest 12/31.",
  "GATE-FALCON-001 leg 2 NOT MET through 12/21 (the 12/16 and 12/17 gap filled), review 12/29; HAW-22 NO-VERDICT [12/22]; HAW-23 to HAW-26 each need a dated search ON 12/31; GATE-OSPREY-001 nothing new, next 1/18; OSPREY's refinery test earliest 1/2/2027 (anchor: Ilsky, 12/19).",
  "FALCON, HAWK and OSPREY memos of 12/22.")
e("T5", "ROT", "Thresholds, open decisions",
  "- **Open decisions (midday 12/21; live list: `PROME/WILL_QUEUE.md` § OPEN):** one decision OPEN with Will: 951 (RED's calm-market VIX trigger RED-FT-06: retire or replace, by 12/31); hands: 941 (PJM key), 728, 858. Every decision row the 12/20 list showed open is ruled, row 950 too; hands 907 and 929 are closed (the old list: cold §55.A2).",
  "- **Open decisions (morning 12/22; live list: `PROME/WILL_QUEUE.md` § OPEN):** six OPEN with Will: 952 (how to read the dated-search rule for forecasts graded on a non-event, by 12/28), 951 (RED's calm-market VIX trigger RED-FT-06: retire or replace, by 12/31), 955 (OSPREY: does a refinery hit count when nobody official or independent names the plant, by 1/4/2027), 953 (two grants into PROME's charter), 954 (WALTER's headline-skim record), 956 (SHADE's thesis test that can no longer fire); hands: 941 (PJM key), 728, 858.",
  "PROME/WILL_QUEUE.md § OPEN at this cut. The 12/20 closing sentence moves to cold verbatim.")
e("T6", "SUP", "Thresholds, near-term calendar",
  "Mon 12/21: KRE ex-dividend (QQQ's estimated); the Nasdaq-100 changes take effect. Tue 12/22: 20-year auction; KB Home; PJM auction results after 16:00 ET. Wed 12/23: Vanke's vote; 5-year TIPS. Thu 12/24: claims, with LABOR's Kill B rule as ruled in row 945 (B, bounded edits; DOCKET line 1723); dealer positions; the first ceasefire window. Tue 12/29: LIQUID's gates (GATE-LIQ-076 under row 942 A).",
  "Tue 12/22: 20-year auction 13:00 ET (DOCKET line 1740); KB Home (line 1726); PJM auction results after 16:00 ET (line 1747); the 12/22 par close and FRED's 12/21 cells (line 1806). Wed 12/23: core PCE; Vanke's vote; 5-year TIPS. Thu 12/24: claims (CYPHER: Maryland, Kansas and Connecticut were not taking new claims, Texas restoration not found), with LABOR's Kill B rule as ruled in row 945 (line 1723); dealer positions; the first ceasefire window. Mon 12/28: about when the Carvana trusts' reports fall due (OTTO); row 952 needed. Tue 12/29: LIQUID's gates (GATE-LIQ-076 under row 942 A); FALCON's gate (line 1809).",
  "DOCKET lines named; DAEDALUS S5 (b) asked for row numbers on this line.")

# ---------- kernel, pointers, skip ----------
e("P1", "PTR", "Kernel pointer",
  "§K / §K.1; DOCKET L247.",
  "§K / §K.1 (no open DOCKET row; line 247 is RESOLVED).",
  "DAEDALUS S5 (a): the pointer named a resolved line.")
e("P2", "PTR", "Pointers",
  "§55.A2 holds the text rotated out at amendment 2.",
  "§55.A2 and §55.A3 hold the text rotated out at amendments 2 and 3.",
  "Names the new cold section.")
e("S1", "ROT", "Skip",
  "Unposted or pending at amendment 2 (midday Mon 12/21): every 12/21 close and grade; FRED's 10-year for 12/18 (Treasury's par 4.98 stands); LIQUID's read of the 12/18 high-yield cell and DTCC file; KRE's dividend amount; Japan's finance-ministry remarks of 12/18; India's urea result (not re-read since 12/16). FRED's chart-download page refused this box at 10:20 ET 12/19 (cause not established; not contacted 12/21); its keyed service answered at 12:19 ET 12/21. PROVISIONAL, relayed or single-sourced: every 12/21 intraday figure, QQQ's 12/18 close, the two 5-year swaps, Brent's settlement and proxy, the Basra statement and pause, the insurance quote, the LILAC, the index-exit sizes (a model), Micron's call, MOVE, the Monarch report, Fitch's rate, Car-Mart's dates. No return since 12/16 or earlier: ZHAO, NEXUS, YURI, FERT (12/16); GIBBS (12/14).",
  "Unposted or pending at amendment 3 (morning Tue 12/22): every 12/22 close and grade; FRED's 12/21 cells for the S&P 500, VIX and high yield (not posted at 08:18 ET 12/22); a Brent settlement for 12/21 (window proxy only); official word on Basra crude loading; what drove the 10-year; the cause of the Carvana trusts' silence; Japan's finance-ministry remarks of 12/18; India's urea result (not re-read since 12/16). **Kill-on-sight is NOT edited at amendment 3.** Two KREW clauses in it are stale since KREW's odds returned at the 12/21 close (KREW's 45% or 56% as SUSPENDED; KREW's odds as back before the 12/21 close): they forbid a claim and assert none, and stay until the next base. FRED's chart-download page refused this box at 10:20 ET 12/19 (cause not established; not contacted since); its keyed service answered at 08:18 ET 12/22 (HENRY). PROVISIONAL, relayed or single-sourced: every 12/22 intraday figure, the 12/21 S&P 500, VIX and QQQ closes, the two 5-year swaps, Brent's 12/18 settlement and proxies, the Basra statement, pause and suspension, the ship names off Khor Fakkan and Sohar, the credit-union provider, the insurance quote, the index-exit sizes (a model), Micron's call, MOVE, the Monarch report, Fitch's rate, Car-Mart's dates. No return since 12/16 or earlier: ZHAO, YURI, FERT, NEXUS (12/16; NEXUS in session 12/22).",
  "The pending list is re-cut for the morning of 12/22; the amendment-2 list moves to cold verbatim.")
if book:
    e("BK", "FIG", "Book state",
      "Book $45,055.92 · cash 73.80% · broker export received 2026-12-02 · marks as-of 2026-12-02 intraday · 19d since receipt — not live, re-check before any fill",
      book, "Regenerated by will_brief.py --book-line.")

# overrides and extra rotations for size (inserted before the apply loop)
NEW = {
"C2": "**Mon 12/21 close:** KRE $60.70, its whole fall the dividend ($61.17 with it; nothing fired); S&P 500 7,349.16 and VIX 17.00 (one vendor, PROVISIONAL). **Tue 12/22 morning:** ship attacks have spread and Brent is about $94 intraday (channel 1). HENRY's red is the only line that fired; no score or gate moved, and no card follows.",
"E1": "90.5963 in BRENT's 14:28 to 14:30 ET window [12/21; not a settlement]; about $94.17 intraday, up 3.9% [08:20 ET 12/22, FALCON's vendor quote, delayed]. FALCON infers from timing that the ship attacks drive today's rise; no source states the cause.",
"E2": "BG-02 NOT MET. **FALCON 12/22:** eleven ship events since 12/18, now off Khor Fakkan and Sohar (outside the Strait) and in Iraq's transfer area; none lost (losses stay 7), no authority names an attacker, the ship names rest on one security firm. Basra ship-to-ship transfers are reported suspended today by unnamed security sources; NO official word on whether crude is loading (BRENT asked). The Jazan berth hit [12/20] is confirmed by the Saudi Energy Ministry (one killed, operations not affected). Marks HELD (B 1 / C 14 / D 85); GATE-FALCON-001 leg 2 NOT MET (110.8% of the prior week on 12/21 against 65% or less); casualty indicator RED (8 killed in 30 days against 3), no mark moves. The LILAC: Kill-on-sight; cold §55.A3.",
"E3": "HAWK [12/22]: HAW-22 NO-VERDICT, not scored (the search its letter required inside 12/15 to 12/21 was not made); no mark moved; FININFRA-01 ORANGE (row 930). OSPREY [12/22]: the Ilsky refinery was hit 12/18 to 12/19, so its refinery score (5) cannot step down before 1/2/2027. YURI: last read 12/16.",
"R1": "Treasury par 12/21: 2Y 4.86, 10Y 5.02, 30Y 5.41 (4.81, 4.98, 5.37 on 12/18); HENRY's 10Y red (over 5.0) FIRED by 2 bp [graded 12/22]; what drove the 4 bp is unknown. HENRY to 12/31 (discretionary, unscored): a second close over 5.0 on 12/22 about 57%, a 5.10 close about 35%, by a weak 20-year sale 12/22 (BOND grades) or core PCE over 0.3 on 12/23. Cause of the 12/17 rise not established (BOND 12/17: 18/35, FLAT). Funding quiet: SOFR99−IORB +9 bp [12/18, LIQUID] against +30.",
"K1": "LIQUID graded the 12/18 cells on 12/21: no gate changed state. The 12/21 cell was not posted at 08:18 ET 12/22.",
"K2": "cold §55.A2. SHADE 12/22: Lincoln's Barbados reinsurance is 111.1% covered; no score moved. OTTO [12/22]: 0 of 32 Carvana-linked auto trusts have filed a November report (the two it follows filed on time 71 of 71); not late in law until about 12/28 and 12/30; cause unknown; OTTO about 85% nothing unusual (unscored). BROCK: last read 12/21",
"B4": "KREW's odds are back ON from the 12/21 close, its checks at REGINALD's and LIQUID's files holding (row 950): at or under $60.00 by 12/31 55%, back at $68.32 2%, with cautions (its LIQUID check read titles only). REGINALD [12/21]: no serious event open, nothing bank-wide.",
"B5": "CYPHER [12/22, no score moved]: a vendor to 900+ credit unions (eDOC) was breached; four credit unions on one host have had the mobile app down since 12/18 (provider inferred; no loss stated). AEOLUS 13/30 [12/21]. GIBBS [12/22]: the weakness is regional-led, not industry-wide (12/02 to 12/21: super-regionals −8.83%, money centers −4.03%, KRE −10.63%), by 0.80 point over its line; cause not established.",
"M1": "| QUBE graded the 12/18 cell NOT MET (exactly 365; it needs under 365); next the 12/21 cell (not posted at 08:18 ET 12/22) |\n| Yields → stocks | The 10-year closed over 5.0 on 12/21 with stocks up; after such a close in 2026 the S&P's next session averaged −0.27% (n=35) against +0.09%: suggestive, not established (HENRY) | The 12/22 par close; the 20-year sale 12/22 (BOND); core PCE 12/23 |",
"T3": "- **Equity-vol and rates:** HENRY's 10Y red FIRED on the 12/21 close (to WALTER and TERRY; HENRY: no directional edge in duration from this cross alone); QUB-03,",
"T4": "GATE-FALCON-001 leg 2 NOT MET through 12/21, review 12/29; HAW-22 NO-VERDICT [12/22]; HAW-23 to HAW-26 each need a dated search ON 12/31; GATE-OSPREY-001 nothing new, next 1/18; OSPREY's refinery test earliest 1/2/2027.",
"T5": "- **Open decisions (morning 12/22; live list: `PROME/WILL_QUEUE.md` § OPEN):** six OPEN with Will: 952 (the dated-search rule, by 12/28), 951 (RED-FT-06: retire or replace, by 12/31), 955 (OSPREY's refinery identity test, by 1/4/2027), 953, 954, 956; hands: 941 (PJM key), 728, 858.",
"T6": "Tue 12/22: 20-year auction 13:00 ET (DOCKET line 1740); KB Home (line 1726); PJM auction results after 16:00 ET (line 1747); the 12/22 par close (line 1806). Wed 12/23: core PCE; Vanke's vote; 5-year TIPS. Thu 12/24: claims (state filing systems impaired, CYPHER), with LABOR's Kill B rule as ruled in row 945 (line 1723); dealer positions; the first ceasefire window. Mon 12/28: Carvana trusts' reports due about now (OTTO); row 952. Tue 12/29: LIQUID's gates (GATE-LIQ-076 under row 942 A); FALCON's gate (line 1809).",
"S1": "Unposted or pending at amendment 3 (morning Tue 12/22): every 12/22 close and grade; FRED's 12/21 cells for the S&P 500, VIX and high yield (not posted at 08:18 ET); a Brent settlement for 12/21; official word on Basra crude loading; what drove the 10-year; why the Carvana trusts are silent; India's urea result (not re-read since 12/16). **Kill-on-sight is NOT edited at amendment 3:** two KREW clauses in it are stale since KREW's odds returned at the 12/21 close (the 45% or 56% as SUSPENDED; its odds as back before that close); they forbid a claim and assert none, and stay until the next base. FRED's chart-download page refused this box 12/19 (not contacted since); its keyed service answered 08:18 ET 12/22 (HENRY). PROVISIONAL, relayed or single-sourced: every 12/22 intraday figure, the 12/21 S&P 500, VIX and QQQ closes, the two 5-year swaps, Brent's 12/18 settlement and proxies, every Basra report, the ship names, the credit-union provider, the insurance quote, the index-exit sizes (a model), Micron's call, MOVE, the Monarch report, Fitch's rate, Car-Mart's dates. No return since 12/16 or earlier: ZHAO, YURI, FERT, NEXUS (12/16; NEXUS in session 12/22).",
}
E[:] = [(i, c, w, o, NEW.get(i, n), y) for (i, c, w, o, n, y) in E]
e("X1", "ROT", "1. Energy, Ghawar detail",
  "Ghawar: the episode ENDED by BRENT's rule on night 22 [12/19]: 11/28 to 12/16, 18 elevated nights in 21 read, last elevated 12/16; nights 21 and 22 NOT ELEVATED, night 20 NO READING. Repair or shut-in is not established; OPEC's report about 1/14 is the first test of output.",
  "Ghawar: the episode ENDED 12/19 (Missing links below).",
  "Moved verbatim for space; the Missing-links row and Kill-on-sight carry it hot.")
e("X2", "ROT", "7. Banks, CF Bankshares, Census and OZK",
  "CF Bankshares is a linked lesser creditor or investment loss, currently insufficient to establish a second serious bank event or bank-wide stress. Bank-wide",
  "Bank-wide",
  "Moved verbatim for space (REGINALD's 12/20 judgment; unchanged).")
e("X3", "ROT", "7. Banks, Census and OZK",
  " Census Vintage 2026 [MARCO 12/21]: Florida's net domestic migration +63,565 (from +29,444), net international +19,914 (from +179,586); MAR-31 MISS. OZK took 808 Windsor on 9/29 (the Q3 foreclosure it reported in October): CONFIRMED 12/21 at the assessor's record (deed unread; an assessed value is not a market value); the separate Aperture claim UNVERIFIED.",
  " Census Vintage 2026 and OZK's 808 Windsor [12/21]: cold §55.A3.",
  "Moved verbatim for space; both are dated 12/21 and unchanged.")
e("X4", "ROT", "8. Metals / housing / food, CREED",
  " CREED [12/21, SEC loan tapes]: 81.2% of 2026 apartment conduit loans written at negative leverage; underwritten coverage at origination median 1.30x, none under 1.00x; CREED puts the risk in value and refinancing; 30/45.",
  " CREED 30/45 [12/21; its apartment-loan read: cold §55.A3]. CRUISE [12/22]: Disney's 12/21 offer list crossed none of its three signs; offers rose on the week.",
  "CREED's passage moved verbatim; CRUISE's 12/22 memo (Answer).")
e("X5", "ROT", "4. Japan, the 12/17 yen jump",
  " On 12/17 the yen jumped 0.69 per dollar in 15 minutes: no rate check or operation was reported, cause not established; the ministry's total about 12/30 settles whether it was an operation.",
  " The 12/17 yen jump (cause not established; the ministry's total about 12/30 settles it): cold §55.A3.",
  "Moved verbatim for space; unchanged since 12/18.")
e("X6", "ROT", "8. Metals, gold trust and MIDAS-22",
  " The gold trust took in 14.24 t on 12/18, one day, no score moves. MIDAS-22 MISS: LME copper stocks 345,150 t [12/18, a mirror] against 350,000.",
  " MIDAS-22 MISS [12/18; cold §55.A3].",
  "Moved verbatim for space.")
e("X7", "ROT", "6. AI capex, PJM load plan",
  " PJM now plans 37.7 GW of data-center load in 2030 (about 1 less) and 57.4 in 2035 (about 12 less), preliminary: vetting, not falling demand (WATT).",
  " PJM's trimmed data-center load plan (vetting, not falling demand, WATT): cold §55.A3.",
  "Moved verbatim for space; WATT grades the PJM auction tonight.")

def sub(i, a, b):
    for k,(ii,c,w,o,n,y) in enumerate(E):
        if ii==i:
            assert n.count(a)==1, (i,a)
            E[k]=(ii,c,w,o,n.replace(a,b),y); return
    raise SystemExit('no edit '+i)
sub("C1", ", by HENRY a cross and not a regime, and by itself not a sell signal for stocks.", ", by HENRY a cross and not a regime.")
sub("E2", " The LILAC: Kill-on-sight; cold §55.A3.", "")
sub("R1", "Cause of the 12/17 rise not established (BOND 12/17: 18/35, FLAT).", "BOND 18/35, FLAT [12/17].")
sub("T6", "LIQUID's gates (GATE-LIQ-076 under row 942 A); FALCON's gate", "LIQUID's gates; FALCON's gate")
sub("K2", " (the two it follows filed on time 71 of 71)", "")
sub("E3", "(the search its letter required inside 12/15 to 12/21 was not made)", "(its required search was not made inside its window)")
sub("X4", "CRUISE [12/22]: Disney's 12/21 offer list crossed none of its three signs; offers rose on the week.", "CRUISE [12/22]: Disney's 12/21 offer list crossed no sign.")
sub("T3", "(to WALTER and TERRY; HENRY: no directional edge", "(HENRY: no directional edge")
sub("X5", " The 12/17 yen jump (cause not established; the ministry's total about 12/30 settles it): cold §55.A3.", " The 12/17 yen jump (cause not established): cold §55.A3.")
sub("S1", " FRED's chart-download page refused this box 12/19 (not contacted since); its keyed service answered 08:18 ET 12/22 (HENRY).", "")
e("X8", "ROT", "2. Rates, Governor Cook",
  " Trump says he would like to remove Governor Cook; a White House report is still to come, no decision or date [WALTER's card 20261220-001].",
  " Governor Cook: no decision or date [12/20; cold §55.A3].",
  "Moved verbatim for space; nothing new since 12/20.")
e("X9", "ROT", "6. AI capex, Nscale",
  "A partial steel-frame collapse at Nscale's Monarch data-center site is reported by the FT only. Nscale's filing keys no termination right to financing, but a financing delay that delays delivery reaches Anthropic's late-delivery termination right; the financing window is undisclosed (VULCAN, RED 12/21).",
  "Nscale's Monarch site (a collapse reported by the FT only; the financing and late-delivery clause, VULCAN 12/21): cold §55.A3.",
  "Moved verbatim for space; unchanged since 12/21.")
e("X10", "ROT", "8. Carnival",
  " Carnival beat: deposits +5.59%, 2027 net yield guided about +2.8% but Q1 about −0.9%; CRU-12, -14 CONFIRMED (CRUISE).",
  "",
  "Moved verbatim for space; unchanged.")
e("X11", "ROT", "7. Banks, KREW's old view",
  " KREW's old view ENDED; the new one has no direction (cold §55.A2).",
  "",
  "Moved verbatim; superseded by KREW's odds returning at the 12/21 close; the Kill-on-sight entry on it stays.")
e("X12", "ROT", "Thresholds, Ghawar clock",
  "Ghawar: no night count owed (episode ended 12/19), OPEC's report about 1/14; GATE-BRENT-COT-35B",
  "GATE-BRENT-COT-35B",
  "Moved verbatim for space; the Missing-links row carries the OPEC date.")

sub("K1", " The 12/21 cell was not posted at 08:18 ET 12/22.", "")
sub("M1", "(not posted at 08:18 ET 12/22)", "(unposted 12/22)")
sub("R1", "(discretionary, unscored)", "(unscored)")

sub("T6", "Mon 12/28: Carvana trusts' reports due about now (OTTO); row 952.", "Mon 12/28: the Carvana trusts' November reports fall due about then (OTTO); row 952.")
sub("S1", "ZHAO, YURI, FERT, NEXUS (12/16; NEXUS in session 12/22).", "ZHAO, YURI, FERT (12/16).")

# ---- fixes for the five ❌ of the result read (ledger 2026-12-22 08:36 ET), then space cuts ----
sub("C1", "kept rising: the 10-year closed at 5.02 on 12/21 [Treasury par], over HENRY's 5.0 line:", "have stayed up (10-year 4.99, 4.98, then 5.02 on 12/21 [Treasury par]), now over HENRY's 5.0 line:")
sub("C2", "no score or gate moved, and no card follows.", "no score or gate moved, and TERRY has not yet answered the 12/22 packets.")
sub("K2", "SHADE 12/22: Lincoln's Barbados reinsurance is 111.1% covered; no score moved.", "SHADE 12/22: at 12/31/2025 Lincoln's Barbados reinsurance was 111.1% covered (101.9% without one annuity balance, an illustration); no score moved.")
sub("Q1", "Not an all-clear [HENRY 12/18; its averages not re-read];", "Not an all-clear: still under its 50-day (7,430) and 200-day (7,382) averages [HENRY 12/22];")
e("C4", "SUP", "Central judgment, QUBE's credit vote (result read, OWN-1)",
  "QUBE's rule still votes credit down.",
  "QUBE's rule moved credit from down to neutral [12/21]; its repair test is not met.",
  "QUBE after-close 12/21 § 5 (Credit left DOWN) and QUBE STATUS line 81 (Credit NEUTRAL, from DOWN).")
sub("X9", "Nscale's Monarch site (a collapse reported by the FT only; the financing and late-delivery clause, VULCAN 12/21): cold §55.A3.", "Nscale's Monarch site (collapse report FT-only; VULCAN 12/21): cold §55.A3.")
sub("X7", " PJM's trimmed data-center load plan (vetting, not falling demand, WATT): cold §55.A3.", " PJM's trimmed load plan (WATT): cold §55.A3.")
sub("H2", "MORNING Tue 12/22: the 12/21 closes as the desks graded them; no 12/22 close", "MORNING Tue 12/22: 12/21 closes as graded; no 12/22 close")
sub("X4", "CREED 30/45 [12/21; its apartment-loan read: cold §55.A3].", "CREED 30/45 [12/21; cold §55.A3].")

sub("X7", " PJM's trimmed load plan (WATT): cold §55.A3.", " PJM's load plan: cold §55.A3.")
sub("M1", "(unposted 12/22)", "(unposted)")

txt = src; rot = []; log = []
for i, cls, where, old, new, why in E:
    n = txt.count(old)
    if n != 1:
        sys.exit("EDIT %s: old string occurs %d times" % (i, n))
    txt = txt.replace(old, new)
    log.append((i, cls, where, old, new, why))
    if cls == "ROT": rot.append((i, where, old))
out.mkdir(parents=True, exist_ok=True)
(out / "HEARTBEAT.candidate.md").write_text(txt, encoding="utf-8")
cold = ["## §55.A3 — text ROTATED OUT of the fifty-fifth base's hot page VERBATIM at amendment 3, " + stamp[:10] + " (moved for space or superseded by the 12/21 closes and the 12/22 morning returns; where the hot page states a newer value, the hot page governs; Kill-on-sight was not edited at amendment 3)", ""]
for i, where, old in rot:
    cold += ["**%s — %s:**" % (i, where), "", "> " + old, ""]
(out / "COLD.append.md").write_text("\n".join(cold), encoding="utf-8")
ed = ["# HEARTBEAT fifty-fifth base, amendment 3: every edit (old, new, source)", ""]
for i, cls, where, old, new, why in log:
    ed += ["## %s · %s · %s" % (i, cls, where), "", "**Old:** " + old, "", "**New:** " + new, "", "**Source:** " + why, ""]
(out / "EDITS.md").write_text("\n".join(ed), encoding="utf-8")
print("edits", len(E), "| src bytes", len(src.encode()), "| candidate bytes", len(txt.encode()), "| ceiling 22785 | over by", len(txt.encode()) - 22785)
