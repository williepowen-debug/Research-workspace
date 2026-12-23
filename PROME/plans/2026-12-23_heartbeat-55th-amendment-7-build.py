#!/usr/bin/env python3
"""HEARTBEAT fifty-fifth base, amendment 7 (evening Wed 12/23): build the candidate from exact replacements.
Usage: build.py <repo_root> <out_dir> [--stamp "YYYY-MM-DD HH:MM ET"] [--book "<book line>"]
Every old string must occur exactly once in the text as it stands when its edit is applied. An old string given as
seg(start, end) is cut from the installed page itself (start unique; end the first occurrence after it), never retyped.
class: FIG figure/date refresh · SUP superseded by an owner return · ROT rotated out verbatim (old text kept in cold §55.A7)
Sources are the owners' memos of 12/23 in PROME/inbox/processed/ (named per edit by desk and file stem; all carry the prefix 2026-12-23_from-)."""
import sys, pathlib, re
root = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2])
stamp = "STAMP-AT-INSTALL"
if "--stamp" in sys.argv: stamp = sys.argv[sys.argv.index("--stamp") + 1]
book = None
if "--book" in sys.argv: book = sys.argv[sys.argv.index("--book") + 1]
src = (root / "HEARTBEAT.md").read_text(encoding="utf-8")
M = "\u2212"  # the page's minus sign
E = []
def e(i, cls, where, old, new, why): E.append((i, cls, where, old, new, why))
def seg(start, end):
    if src.count(start) != 1: sys.exit("seg start occurs %d times: %s" % (src.count(start), start[:60]))
    a = src.index(start); b = src.find(end, a + len(start))
    if b < 0: sys.exit("seg end not found after start: %s" % end[:60])
    return src[a:b + len(end)]

# ---------- header ----------
e("H1", "FIG", "Base line, kinds of level",
  "FRED cells with observation dates (through 12/21, read Tue 12/22), with Treasury's own par yields for 12/18, 12/21 and 12/22; vendor prints for the 12/18 to 12/22 closes as the named desks read them;",
  "FRED cells with observation dates (through 12/22, read Wed 12/23), with Treasury's own par yields for 12/18 and 12/21 to 12/23; vendor prints for the 12/18 to 12/23 closes as the named desks read them;",
  "Amendment 7 adds the 12/23 closes; FRED's 12/22 cells were read 12/23 by HENRY, QUBE and REGINALD (their after-close memos).")
e("H2", "ROT", "Base line, amendment chain items 4 to 6",
  seg("**4 (2026-12-22 16:52 ET", "The refresh after the 12/23 closes is amendment 7 (DOCKET line 1760)."),
  "**4 to 6 (evening 12/22 to morning 12/23):** cold §55.A7. **7 (" + stamp + ", `date`, PROME prome-ffc, context ffc895d1, laptop; EVENING Wed 12/23: the 12/23 closes as graded):** the 12/23 returns where they supersede a line; TERRY: no card; open decisions; the calendar; a rotation (cold §55.A7); Kill-on-sight NOT edited (see Skip); DOCKET line 1760.",
  "The chain names amendment 7; the lists of amendments 4 to 6 move to cold verbatim.")

# ---------- central judgment ----------
e("C1", "SUP", "Central judgment, opening",
  "Stocks rose from 12/16 through 12/21 and slipped on 12/22, led by chips; junk credit has eased; regional banks have not followed. High yield is 357 bp [12/21, FRED], from 391 [12/15].",
  "Stocks rose from 12/16 through 12/21, slipped on 12/22 on chips and rose again on 12/23; junk credit has eased; regional banks have not followed. High yield is 358 bp [12/22, FRED], from 391 [12/15].",
  "HENRY_after-close § 1 (S&P +0.82%; FRED 12/22 cells, high yield 358); QUBE_after-close § 1.")
e("C2", "SUP", "Central judgment, yields",
  "(10-year 4.99, 4.98, then 5.02 on 12/21 and 12/22 [Treasury par]), over HENRY's 5.0 line on two closes: RED STANDS by 2 bp, by HENRY holding there, not breaking higher. No cause is established for the rally, the banks' lag, the rise in yields, Brent's rise or the 12/22 chip fall.",
  "(10-year 5.02 on 12/21 and 12/22, 5.03 on 12/23 [Treasury par]), over HENRY's 5.0 line on three closes: RED STANDS by 3 bp, and stocks rose with it there on 12/23. No cause is established for the rally, the banks' lag, the rise in yields, Brent's moves, the 12/22 chip fall or the 12/23 rebound.",
  "HENRY_after-close § 1 (5.03, Treasury par, read 16:34 ET; RED STANDS, third close) and its lead sentence; QUBE_after-close § 1 (cause not established).")
e("C3", "ROT", "Central judgment, the Tue 12/22 close",
  seg("**Tue 12/22 close:**", "NOT approved (rows 958, 959)."),
  "**Wed 12/23 close:** QQQ +1.21% to $677.26 (cause not established); S&P 500 7,378.44, +0.82%, and VIX 15.68 (one vendor, PROVISIONAL); KRE $61.01, nothing fired. Core PCE +0.2% [November]: HENRY's 0.4 line NOT FIRED, earlier months revised up (channel 2). New-home sales 562,000 (HOM-13 HIT). Brent's window fell $3.25; three more tankers were hit off Basra, a stoppage officially denied. No gate changed state in the returns PROME read. TERRY: no card; Will REJECTED both 12/22 cards (rows 958, 959).",
  "QUBE_after-close § 1; HENRY_after-close § 1; REGINALD_after-close § 1; HOMER_new-home-sales-november § 1; AGENTS/BRENT/STATUS.md line 9 (the 12/23 window, read 14:42 EST) and line 10 (Basra); FALCON_basra-266; TERRY_after-close § 1 and § 2; WILL_QUEUE rows 958 and 959.")
e("C4", "SUP", "Central judgment, where the desks differ",
  "KRE under $60 by 12/31 is about 55% at REGINALD, about 54% at HENRY and 55% at KREW (at or under $60.00; odds ON, with cautions) [all 12/22]: one price history, not three votes.",
  "KRE under $60 by 12/31 is about 40% at REGINALD, at HENRY and at KREW (at or under $60.00; odds ON, with cautions) [all 12/23; about 55% on 12/22; the fall is distance and time, not new bank evidence]: one price history, not three votes (TERRY's own model: 34% to 48%).",
  "REGINALD_after-close § 3; HENRY_after-close § 2; KREW_after-close lead and § 2; TERRY_after-close § 2 (first table row).")
e("C5", "SUP", "Central judgment, QUBE's lean",
  "QUBE's repair test is COMPLETE on the 357 print [12/22]: a WEAK repair lean (channel 5).",
  "QUBE holds a WEAK repair lean (channel 5).",
  "QUBE_after-close, result; the detail is in channel 5.")

# ---------- 1 energy ----------
e("E0", "ROT", "Energy, FALCON's inference on the rise",
  "FALCON infers from timing that the ship attacks drive the rise; no source states the cause. ",
  "",
  "Moved for space; the Central judgment keeps 'no cause is established' for Brent's moves.")
e("E1", "SUP", "Energy, BRENT's window",
  "93.8988 in BRENT's 14:28 to 14:30 ET window [12/22, +3.30; a vendor's one-minute average, not a settlement].",
  "BRENT's 14:28 to 14:30 ET window read 93.8988 [12/22] and 90.6488 [12/23, " + M + "3.25]: a vendor's one-minute average, not a settlement; no settlement was read for 12/21 to 12/23.",
  "AGENTS/BRENT/STATUS.md line 9 (BRENT's 12/23 work reached GitHub as WALTER's commit 519c360bfd; BRENT wrote no memo; WALTER did not check the figures: WALTER_BRENT-work-committed-on-Wills-word-no-memo).")
e("E2", "ROT", "Energy, Basra",
  "Basra Oil Company denied a halt on 12/20 (its statement read at two relays, BRENT); whether the crude terminals loaded on 12/22 is UNKNOWN (a search found nothing: not evidence of no halt).",
  "Basra [12/23]: three more tankers were hit (FALCON); Iraq's Oil Ministry denied any stoppage on record, one unnamed security source said exports stopped that day (Al Jazeera); barrels loaded in December are UNKNOWN (BRENT).",
  "FALCON_basra-266 § 1 and its addendum; AGENTS/BRENT/STATUS.md line 10.")
e("E3", "ROT", "Energy, FALCON's 12/22 detail",
  "Basra's ship-to-ship area is reported suspended [12/22] by unnamed security sources. The Jazan berth hit [12/20] is confirmed by the Saudi Energy Ministry (one killed, operations not affected).",
  "Nakilat's LNG carrier Al Shamal was damaged in the Gulf on 12/22 (probably UKMTO 265, not established); FALCON found no pause of Qatari gas shipments [12/23].",
  "FALCON_al-shamal-census, answer and § 1.")
e("E4", "ROT", "Energy, FALCON's marks and gate detail",
  seg("Marks HELD (B 1 / C 14 / D 85);", "no mark moves."),
  "Marks HELD (B 1 / C 14 / D 85) [12/23: no mark, loss count or gate moved]; GATE-FALCON-001 leg 2 NOT MET; casualty indicator RED.",
  "FALCON_basra-266, answer; FALCON_al-shamal-census, answer. The 12/21 figures move to cold.")
e("E5", "ROT", "Energy, Ghawar, HAWK and OSPREY",
  seg("Ghawar: the episode ENDED 12/19", "cannot step down before 1/2/2027."),
  "Ghawar ENDED 12/19; HAWK and OSPREY [12/22]: Energy line below and cold §55.A7.",
  "Moved for space; nothing new from BRENT (Ghawar), HAWK or OSPREY on 12/23; their gate states stay on the Energy / theaters line.")
e("E6", "SUP", "Energy, YURI",
  "YURI: last read 12/16.",
  "YURI: caught up 12/23 (the ceasefire window: calendar line).",
  "YURI_catch-up (used at amendment 6).")

# ---------- 2 rates ----------
e("R1", "SUP", "Rates, par yields and core PCE",
  "Treasury par 12/22: 2Y 4.85, 10Y 5.02, 30Y 5.41 (4.86, 5.02, 5.41 on 12/21); HENRY's 10Y red (over 5.0) STANDS on a second close [graded 12/22]; what drove the rise is unknown.",
  "Treasury par 10Y 5.03 [12/23], a third close over 5.0: HENRY's red STANDS (it clears at 5.00 or lower); 2Y 4.85, 30Y 5.41 [12/22]; what drove the rise is unknown. Core PCE [November, out 12/23]: +0.2% on the month (0.246% unrounded), 3.4% on the year: HENRY's 0.4 line NOT FIRED. ⚠️ September, revised to +0.353%, would now round to 0.4; the line grades the first print and has no revision clause (HENRY).",
  "HENRY_after-close § 1 and 'Under the soft month'.")
e("R2", "ROT", "Rates, the 20-year sale",
  "The 20-year sale [12/22] was CLEAN by BOND's frozen bars (5.440%, cover 2.80, indirect 61.55%); indirect bidders took less than their median, so good demand, not proof foreign demand is back.",
  "The 5-year TIPS sale [12/23] was CLEAN by BOND's frozen bars (cover 2.62, indirect 72.31%); it says little about next week's ordinary note sales (BOND).",
  "BOND_5y-tips-graded, answer and table.")
e("R3", "SUP", "Rates, HENRY's forward view",
  "HENRY (unscored): over 5.0 on 12/23 about 58%, on 12/31 about 55%; a 5.10 close by 12/31 about 32%, on a hot core PCE (12/23; its line fires at a monthly 0.4 or higher).",
  "HENRY (unscored, 12/23): by 12/31, a close at 5.00 or lower at least once about 60%, a close at 5.10 or higher about 30%.",
  "HENRY_after-close § 2.")
e("R4", "SUP", "Rates, claims (amendment 6's residue, items 2 to 4)",
  "Claims 181,000 [w/e 12/12] with Texas filings short.",
  "Claims 181,000 for the weeks ended 12/12 and 12/19, both read low on state filing outages (12/19 by about 6,300 to 7,600: LABOR's sizing, not measured claims). Kill B is installed (row 945): 0 of 5, earliest firing 2/4/2027, or 1/28 if the 12/19 week is revised to 174,000 or less (LABOR).",
  "LABOR_claims-graded-kill-b-installed (table lines for Dec 12 and Dec 19; RESULT line); the amendment-6 record's residue.")
e("R5", "SUP", "Rates, CARL and ISHM",
  "CARL 52/70.",
  "CARL 52/70 [12/23]: saving rate 4.2% in November; the household cushion stopped shrinking. ISHM [12/23]: core capital-goods orders " + M + "1.5% in November: cooling, not a turn.",
  "CARL_due-row-12-23 § 1 and 'Score unchanged: 52/70'; ISHM_factory-reads, lead.")

# ---------- 3 credit ----------
e("K1", "SUP", "Credit, the cells",
  "HY 357 bp, CCC 1,342 [12/21, FRED; HENRY, REGINALD], from 365 [12/18]. CCC over HY 3.76, the third reading over 3.6: logged benign by REGINALD's rule (high yield led the move).",
  "HY 358 bp [12/22, FRED; HENRY, QUBE, REGINALD], from 357 [12/21] and 365 [12/18]. CCC over HY 3.75, the fourth reading over 3.6: no escalation by REGINALD's rule (high yield led the move).",
  "HENRY_after-close § 1; REGINALD_after-close § 1.")
e("K2", "SUP", "Credit, BOND's bank comparison",
  "SHADE 20/30 [12/22; the insurer downgrades and Lincoln's reinsurance: cold §55.A4].",
  "SHADE 20/30 [12/22; cold §55.A4]. BOND's bank-against-securitized property test [12/23] reads LOCAL TROUBLE in Texas apartments on one bank (Frost, 79% of the rise) and does not decide (BOND): 'regional banks are coping' keeps its warning label; no reason for or against the regional-bank puts.",
  "BOND_comparison-joined, answer; REGINALD_bank-cells; CREED_securitized-cells.")

# ---------- 4 Japan / China ----------
e("J0", "ROT", "Japan, SAM's funding correction",
  seg("SAM corrected itself [12/22]:", "should show in the Fed's custody holdings."),
  "SAM's 12/22 funding correction: cold §55.A7.",
  "Moved for space; nothing new from SAM on 12/23.")
e("J1", "ROT", "China",
  "China, last read 12/16 (ZHAO 29/60): local-government spread 97.4 bp, 2.6 under its orange line; Vanke's vote 12/23.",
  "China [ZHAO 12/23, 29/60]: the weak local-government spread closed at 115.1 bp, over its 100 line since 12/17; a close over 100 on 12/24, the first date its rule allows, lifts that score 2 to 3 and the total to 30/60 (ZHAO reads its rule as 'closes'; as 'reads' the earliest date is 12/30). Vanke's vote result on its second note was not published by 16:08 ET 12/23; no cross-default clause found (not a clean no). ZHAO (unscored): extension about 12%, grace only about 68%, neither about 20%.",
  "ZHAO_vanke-result-not-found-spread-orange, items 2 and 4, forward view, 'One wording point' and RESULT (read whole by PROME at its return).")

# ---------- 5 equity-vol ----------
e("V1", "ROT", "Equity-vol, S&P 500",
  seg("S&P 500 7,318.07 [12/22, one vendor, PROVISIONAL]", "(HENRY 12/22, unscored)."),
  "S&P 500 7,378.44 [12/23, one vendor, PROVISIONAL], +0.82%: no band of HENRY's is in force, 341.40 over red (7,037.04); a close under red by 12/31 about 6% (HENRY 12/23, unscored). Not an all-clear (HENRY's also needs VIX under 15 and high yield under 260).",
  "HENRY_after-close § 1 ('What a VIX step would mean') and § 2.")
e("V2a", "ROT", "Equity-vol, QQQ and QUBE's lean",
  seg("QQQ $669.19 [12/22, two sources]", "so its call is a WEAK repair lean to 2/25;"),
  "QQQ $677.26 [12/23, two sources], +1.21%; cause not established. QUBE [12/23]: still a WEAK repair lean to 2/25, no exit met (high yield 358 bp [12/22], under its 365 line);",
  "QUBE_after-close, result and § 1.")
e("V2b", "SUP", "Equity-vol, QUBE's odds",
  "A close at or under 608.45 by 2/25 25%, a 1/15 close at 650 or higher 75%.",
  "A close at or under 608.45 by 2/25 19% (was 25), a 1/15 close at 650 or higher 80%; QUBE calls its QUB-06 (45%, a 1/12 close below 632.60) stale and left it.",
  "QUBE_after-close, result and the odds table (lines 34 to 39).")
e("V3", "ROT", "Equity-vol, VIX",
  seg("VIX 17.35 [12/22, one vendor, PROVISIONAL]; 17.00", "(registered; VIOLET chose its comparison after seeing 12/18)."),
  "VIX 15.68 [12/23, one vendor, PROVISIONAL]; 17.35 [12/22, official]. HENRY's two easing steps (official closes of 16.99, then 15.99, or lower) are PENDING Cboe's 12/23 file; about one point of the fall is the holiday calendar (VIOLET's estimate). VIO-PRED-14: a VIX close at 20 or higher by 1/15, 55% (registered; VIOLET chose its comparison after seeing 12/18); VIOLET's view now 40% (unscored).",
  "HENRY_after-close § 1; VIOLET_after-close items 1, 2 and 6.")

# ---------- 6 AI capex ----------
e("A0", "ROT", "AI capex, the PJM auction",
  seg("PJM's 2029/30 capacity auction [12/22] cleared", "row 957 A replaces WATT's spent thesis-kill."),
  "PJM's 2029/30 capacity auction [12/22] cleared at its cap, 16,313 MW short; WATT-14 and WATT-15 HIT; no score moved (14/20).",
  "Moved for space; nothing new from WATT on 12/23.")
e("A1", "SUP", "AI capex, the export bill and Nvidia's rating",
  "law by 1/15 at 0.85 (VULCAN-196).",
  "law by 1/15 at 0.85 (VULCAN-196); unsigned [12/23]. S&P cut Nvidia to AA" + M + ", outlook negative [relays]: VULCAN found no filed term it triggers (not found is not none).",
  "VULCAN_nvidia-rating-cut, title and § 1.")

# ---------- 7 banks ----------
e("B1", "SUP", "Banks, KRE's close",
  seg("KRE $60.61 [12/22, vendor and Nasdaq", "its orange stands."),
  "KRE $61.01 [12/23, vendor and Nasdaq, unadjusted], +0.66%: REG-T-01 NOT FIRED by $1.01, HENRY's red too.",
  "REGINALD_after-close § 1; HENRY_after-close § 1; KREW_after-close. HENRY's orange is not restated: its memo of 12/23 does not grade it.")
e("B0", "ROT", "Banks, the dividend rule, United Fidelity and row 950",
  seg("All three desks grade the unadjusted close", "its limits are in Kill-on-sight below."),
  "United Fidelity, the dividend rule and bank-wide (row 950): Kill-on-sight below.",
  "Moved for space; each limit still stands in Kill-on-sight on this page.")
e("B2", "ROT", "Banks, KREW's odds, the share count and REGINALD",
  seg("KREW's odds stay ON [12/22] under row 950", "the gap was made in the fall, cause unconfirmed."),
  "KREW's odds stay ON [12/23] under row 950: at or under $60.00 by 12/31 40% (was 55%), back at $68.32 1%, with cautions (Huntington a candidate; CF Bankshares; LIQUID's 12/22 check read titles only). The fund's share count fell 3.20 million to 65.45 million [12/22], a second redemption; KREW's exit test is NOT MET (the count is 13.38 million over its line) and who redeemed is unknown. REGINALD [12/23]: no serious event, nothing bank-wide. ⚠️ Yahoo dropped its 12/22 daily bars [seen 12/23]: if they are not restored, REG-39's Mon 12/28 window is UNCOUNTABLE on its letter (REGINALD; another source would be Will's call).",
  "KREW_after-close lead, § 2 cautions and § 3; REGINALD_after-close § 1 to § 3.")
e("B3", "ROT", "Banks, CYPHER",
  seg("CYPHER [12/22]: two credit-union", "(cold §55.A4)."),
  "CYPHER and GIBBS [12/22]: cold §55.A7.",
  "Moved for space; nothing new from CYPHER or GIBBS on 12/23.")
e("B4", "ROT", "Banks, GIBBS; CORAL added",
  seg("GIBBS [12/22]: the weakness", "(cold §55.A4)."),
  "CORAL [12/23]: its seller gauge failed its re-fire again (1 of 5 Florida metros above 6.00).",
  "CORAL_msi-reading-20, bottom line.")

# ---------- 8 metals / housing / food ----------
e("M1", "ROT", "Housing, KB Home and new-home sales",
  seg("HOMER [12/22]: KB Home's net orders fell 24.3%", "[12/23], 60%."),
  "HOMER [12/23]: November new-home sales 562,000 [Census], " + M + "25.8% on the year, October cut to 632,000, supply 10.1 months: HOM-13 HIT; KB Home's orders fell 24.3% [12/22; cold §55.A7].",
  "HOMER_new-home-sales-november, title and § 1.")
e("M2", "SUP", "Food, FERT",
  "FERT: last read 12/16.",
  "FERT [12/23]: USDA's 2027 grocery forecast 2.3% (from 1.9%); FERT-15 MISSED (India's urea offers near $360); no gate changed grade.",
  "FERT_ers-outlook-g3-g5, title and dispositions.")

# ---------- dashboard ----------
e("D1", "FIG", "Stress dashboard, items in no channel",
  seg("In no channel: SOFR 4.17", "[12/21, REGINALD]"),
  "In no channel: SOFR" + M + "IORB +2 bp [12/22, REGINALD]",
  "REGINALD_after-close § 1 (SOFR less IORB +2 bp [12/22]); the SOFR level for 12/22 is not in that memo and is dropped.")

# ---------- missing links ----------
e("L2", "SUP", "Missing links, equity rally to credit",
  seg("| Equity rally → credit |", "365 or higher is a warning) |"),
  "| Equity rally → credit | HY 358 [12/22], +1 on the day chips fell 4.7%; HYG +0.11% on 12/23 as stocks rose | The 12/23 cell, about midday 12/24 (365 or higher is QUBE's warning) |",
  "QUBE_after-close § 1; HENRY_after-close § 1.")
e("L3", "ROT", "Missing links, yields to stocks",
  seg("| Yields → stocks |", "12/22 was the first) |"),
  "| Yields → stocks | The 10-year closed over 5.0 on 12/21 to 12/23; the S&P fell 0.42% on 12/22 and rose 0.82% on 12/23; after such a close in 2026 the S&P's next session averaged " + M + "0.27% (n=35) against +0.09%: suggestive, not established (HENRY 12/22) | The 12/24 par close (bonds close 14:00 ET): one more close over 5.0 with the S&P down ends HENRY's 'no edge in the 10-year' (1 of 2 so far) |",
  "HENRY_after-close § 1 (still 1 of 2).")

# ---------- thresholds ----------
e("T1", "FIG", "Thresholds, credit, REG-39",
  "REG-39 window 7 +0.52% [12/22; nothing fired, REGINALD]",
  "REG-39 window 8 " + M + "0.03% [12/23; not TRUE, REGINALD]",
  "REGINALD_after-close § 1.")
e("T2", "ROT", "Thresholds, cards",
  seg("- **Cards (approval is not a fill):** none live.", "TERRY cannot see the broker."),
  "- **Cards (approval is not a fill):** none live. Will REJECTED both of TERRY's 12/22 cards (D.R. Horton: row 958 RULED B, 12/23; SMH: row 959 RULED B, 12/22); no order existed. TERRY [12/23]: no card; one listed idea, WAIT, not a card: an FXI put (about $42 at most; about fair, no edge claimed; ZHAO proposes no trade and calls the link to US-listed funds untested). Vistra, FSK and Disney stay WAIT. TERRY cannot see the broker.",
  "TERRY_after-close § 1 to § 3; WILL_QUEUE rows 958 and 959.")
e("T3", "FIG", "Thresholds, HENRY's 10-year red",
  "HENRY's 10Y red FIRED on the 12/21 close and STANDS on 12/22 (HENRY:",
  "HENRY's 10Y red FIRED on the 12/21 close and STANDS on 12/23, a third close (HENRY:",
  "HENRY_after-close § 1.")
e("T4", "FIG", "Thresholds, FERT's gates",
  "GATE-FERT-G5 above its line and G3 NOT FIRED [12/16], next 12/23;",
  "GATE-FERT-G5 above its line (no new state posted) and G3 NOT FIRED [12/23];",
  "FERT_ers-outlook-g3-g5, dispositions.")
e("T5", "FIG", "Thresholds, BRENT's positioning gate",
  "GATE-BRENT-COT-35B NOT-SPENT, next 12/23;",
  "GATE-BRENT-COT-35B NOT-SPENT on print 21 [as-of 12/21; BRENT 12/23];",
  "AGENTS/BRENT/STATUS.md line 38.")
e("T6", "ROT", "Thresholds, open decisions (amendment 6's residue, item 1)",
  seg("- **Open decisions (morning 12/23;", "961 B, 962 A, 963 A."),
  "- **Open decisions (evening 12/23; live list: `PROME/WILL_QUEUE.md` § OPEN):** three OPEN with Will: 951 (RED-FT-06: retire or replace, by 12/31), 956 (SHADE's test leg), 967 (WALTER and desk-folder mail); hands: 941 (PJM key), 966, 728, 858. Ruled 12/23: 958 B; process rows 965 C, 968, 969 A, 970, 971. Ruled 12/22 night: 964 (HAWK's Cuba row).",
  "PROME/WILL_QUEUE.md § OPEN and the Last-reconciled line of 16:16 ET 12/23; its RECENTLY DONE rows 958, 964, 965, 968 to 971.")
e("T7", "ROT", "Thresholds, near-term calendar",
  seg("- **Near-term calendar:** Wed 12/23:", "FALCON's gate (line 1809). → `PROME/state/CALENDAR.md`."),
  "- **Near-term calendar:** Thu 12/24: stocks close 13:00 ET, bonds 14:00 ET; Vanke's vote notice (ZHAO); gold's test (MIDAS); the first Russian ceasefire window runs to 16:01 ET Fri 12/25 (YURI's conversion; a conditional order naming no energy site). Fri 12/25: markets closed. Mon 12/28: the H.8 and H.4.1 (REGINALD, then KREW); Vanke's payment date; QUBE's 50-day test; the Carvana trusts' reports fall due about then (OTTO). Tue 12/29: LIQUID's gates; FALCON's gate. Wed 12/30: FOMC minutes; year-end funding reads 12/30, 12/31, 1/04 (lines 1840 to 1842). → `PROME/state/CALENDAR.md`.",
  "DOCKET lines 1514, 1623, 1667, 1668, 1758, 1803, 1809, 1840 to 1842, 1860; TERRY_after-close § 3 (Vanke's payment Mon 12/28); QUBE_after-close § 4 (CM-QUB-026).")

# ---------- skip ----------
e("S1", "ROT", "Skip",
  seg("Unposted or pending at amendment 4", "No return since 12/16 or earlier: ZHAO, YURI, FERT (12/16)."),
  "Unposted or pending at amendment 7 (evening Wed 12/23): the official 12/23 cells (S&P 500, VIX, high yield); a Brent settlement for 12/21 to 12/23; Basra's December barrels; causes (the 10-year, the 12/22 chip fall, the 12/23 rebound); the export bill's signature; Vanke's vote result; the Carvana trusts' silence. **Kill-on-sight is NOT edited at amendment 7:** at least three clauses in it are stale (KREW's 45% or 56% as SUSPENDED; its odds as back before the 12/21 close; REGINALD's about 60% and HENRY's about 55%, both now about 40%); they stay until the next base. PROVISIONAL, relayed or single-sourced: the 12/23 S&P 500 and VIX closes, Brent's windows, every Basra report, ship names, Nvidia's cut, the index-exit sizes (a model), MOVE, the Monarch report, Car-Mart's dates, TERRY's quotes. ⚠️ Yahoo's daily history lacked 12/22 on 12/23: one-day changes here are the desks' own, from Nasdaq's history or their own files. Lines dated 12/22 or earlier stand as dated, not re-read.",
  "The 12/23 memos named above; REGINALD_after-close § 2 (the Yahoo fault; QUBE, VIOLET, KREW and HENRY confirm it).")

# ---------- further rotation for space ----------
e("X1", "ROT", "Energy, the 12/18 settlement's detail",
  "Brent February settled near $90.01 [12/18, by relay; BRENT's window proxy 90.0094], up over 6% on the week (Reuters, by WALTER's relay);",
  "Brent February settled near $90.01 [12/18, by relay];",
  "Moved for space.")
e("X2", "ROT", "Energy, FALCON's 12/22 census",
  seg("**FALCON 12/22:** eleven ship events since 12/18", "the ship names rest on one security firm."),
  "**FALCON 12/22:** eleven ship events since 12/18 (cold §55.A7); none lost (losses stay 7), no authority names an attacker.",
  "Moved for space; FALCON's 12/23 memos move no loss count.")
e("X3", "ROT", "Credit, LIQUID's odds of 400",
  seg("HY at 400 or wider by the 12/30 cell: about 5%", "its registered LIQ-08 stays at 10%)."),
  "HY at 400 or wider by the 12/30 cell: about 5% (LIQUID 12/22, unscored, plausibly 2% to 8%; LIQ-08 registered at 10%).",
  "Moved for space; nothing new from LIQUID on 12/23.")
e("X4", "ROT", "AI capex, VULCAN-195",
  "VULCAN-195 (Monarch financing) registered 0.35; cold §55.A4. ",
  "",
  "Moved for space.")
e("X5", "ROT", "Metals, copper",
  seg("Copper $5.47 [12/18, vendor last trade]", "no fresh alarm (MIDAS)."),
  "Copper red, score 3 [12/18; cold §55.A7].",
  "Moved for space; MIDAS wakes 12/24.")
e("X6", "FIG", "Pointers, the rotation sections",
  "§55.A2 and §55.A3 hold the text rotated out at amendments 2 and 3.",
  "§55.A2 to §55.A4 and §55.A7 hold the text rotated out at amendments 2 to 4 and 7.",
  "Cold §55.A4 (amendment 4) and §55.A7 (this amendment).")

e("X7", "ROT", "Credit, OTTO",
  seg("OTTO [12/22]: 0 of 32 Carvana-linked auto trusts", "nothing unusual (unscored)."),
  "OTTO [12/22]: 0 of 32 Carvana-linked auto trusts have filed a November report; OTTO about 85% nothing unusual (cold §55.A7).",
  "Moved for space; the due dates stay on the calendar line.")
e("X8", "ROT", "Rates, Governor Cook",
  "; Governor Cook: no decision or date [12/20; cold §55.A3].",
  ".",
  "Moved for space.")
e("X9", "ROT", "Metals, gold",
  seg("Gold's three-week test NOT MET, by $0.41", "gold stays 2, metals 13/20."),
  "Gold's three-week test NOT MET [MIDAS 12/21]; gold stays 2, metals 13/20.",
  "Moved for space; MIDAS wakes 12/24.")

if book is not None:
    m = re.search(r"^Book \$.*$", src, flags=re.M)
    if m and m.group(0) != book:
        e("BK", "FIG", "Book state line", m.group(0), book, "python3 PROME/tools/will_brief.py --book-line at the stamp.")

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
cold = ["## §55.A7 — text ROTATED OUT of the fifty-fifth base's hot page VERBATIM at amendment 7, " + stamp[:10] + " (moved for space or superseded by the 12/23 closes and the 12/23 returns; where the hot page states a newer value, the hot page governs; Kill-on-sight was not edited at amendment 7)", ""]
for i, where, old in rot:
    cold += ["**%s — %s:**" % (i, where), "", "> " + old.strip(), ""]
(out / "COLD.append.md").write_text("\n".join(cold), encoding="utf-8")
ed = ["# HEARTBEAT fifty-fifth base, amendment 7: every edit (old, new, source)", ""]
for i, cls, where, old, new, why in log:
    ed += ["## %s · %s · %s" % (i, cls, where), "", "**Old:** " + old, "", "**New:** " + (new if new else "(nothing: removed from the hot page)"), "", "**Source:** " + why, ""]
(out / "EDITS.md").write_text("\n".join(ed), encoding="utf-8")
b = len(txt.encode())
print("edits", len(E), "| src bytes", len(src.encode()), "| candidate bytes", b, "| 70% line 22785 | over by", b - 22785, "| 75% line 24412")
