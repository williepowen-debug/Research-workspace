#!/usr/bin/env python3
"""HEARTBEAT fifty-fifth base, amendment 4 (evening Tue 12/22): build the candidate from exact replacements.
Usage: build.py <repo_root> <out_dir> [--stamp "YYYY-MM-DD HH:MM ET"] [--book "<book line>"]
Every old string must occur exactly once in the text as it stands when its edit is applied.
class: FIG figure/date refresh · SUP superseded by an owner return · ROT rotated out verbatim (old text kept in cold §55.A4) · PTR pointer
Sources are the owners' memos of 12/22 in PROME/inbox/processed/ (named per edit by desk and file stem)."""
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
  "FRED cells with observation dates (through 12/18, read Mon 12/21), with Treasury's own par yields for 12/18 and 12/21; vendor prints for the 12/18 and 12/21 closes as the named desks read them;",
  "FRED cells with observation dates (through 12/21, read Tue 12/22), with Treasury's own par yields for 12/18, 12/21 and 12/22; vendor prints for the 12/18 to 12/22 closes as the named desks read them;",
  "Amendment 4 adds the 12/22 closes; FRED's 12/21 cells were read 12/22 by HENRY, BOND, QUBE and REGINALD.")
e("H2", "ROT", "Base line, amendment chain",
  "**3 (2026-12-22 08:37 ET, `date`, PROME prome-fc5, context fc50c11d, laptop; MORNING Tue 12/22: 12/21 closes as graded; no 12/22 close is here, every 12/22 price is intraday and labelled):** HENRY's 10-year red; the returns of 12/21 evening and 12/22 morning where they supersede a line; open decisions; the calendar; a rotation (cold §55.A3); Kill-on-sight NOT edited (see Skip); DOCKET line 1760.",
  "**4 (" + stamp + ", `date`, PROME prome-fc5, context 2a912470, laptop; EVENING Tue 12/22: the 12/22 closes as graded):** the after-close returns where they supersede a line; TERRY's two cards, NOT fired; open decisions; the calendar; a rotation (cold §55.A4); Kill-on-sight NOT edited (see Skip); DOCKET line 1760.",
  "The chain names amendment 4; amendment 3's own list moves to cold verbatim.")

# ---------- central judgment ----------
e("C0", "ROT", "Central judgment, the 12/18 figures",
  " QQQ closed at $677.90, up 1.57% (one vendor); the S&P 500 closed at 7,301.33, up 1.46%, over every line HENRY keeps (FRED, official, read 12/21). KRE fell 0.23% to $61.19. High yield is 365 bp [12/18, FRED], from 391 [12/15];",
  " High yield is 357 bp [12/21, FRED], from 391 [12/15];",
  "The 12/18 closes are four sessions old and move to cold verbatim; HY 357 [12/21]: HENRY, BOND, QUBE and REGINALD memos of 12/22.")
e("C1", "SUP", "Central judgment, yields",
  "have stayed up (10-year 4.99, 4.98, then 5.02 on 12/21 [Treasury par]), now over HENRY's 5.0 line: RED FIRED by 2 bp, by HENRY a cross and not a regime. No cause is established for the rally, the banks' lag, the rise in yields or Brent's rise.",
  "have stayed up (10-year 4.99, 4.98, then 5.02 on 12/21 and 12/22 [Treasury par]), over HENRY's 5.0 line on two closes: RED STANDS by 2 bp, by HENRY holding there, not breaking higher. No cause is established for the rally, the banks' lag, the rise in yields, Brent's rise or the 12/22 chip fall.",
  "HENRY 12-22-closes-graded (table, and its lead sentence); BOND par-curve-12-22-delivered; QUBE after-close § 2 (cause not established).")
e("C2", "ROT", "Central judgment, Mon 12/21 close and Tue 12/22 morning",
  "**Mon 12/21 close:** KRE $60.70, its whole fall the dividend ($61.17 with it; nothing fired); S&P 500 7,349.16 and VIX 17.00 (one vendor, PROVISIONAL). **Tue 12/22 morning:** ship attacks have spread and Brent is about $94 intraday (channel 1). HENRY's red is the only line that fired; no score or gate moved, and TERRY has not yet answered the 12/22 packets.",
  "**Tue 12/22 close:** QQQ fell 1.30% to $669.19, nearly all of it chips (SMH −4.74%; the export bill is a candidate cause, not an established one); S&P 500 7,318.07, −0.42%, and VIX 17.35 (one vendor, PROVISIONAL); KRE $60.61, nothing fired. Brent rose about $3.30 on ship attacks with no barrel shown lost (channel 1). KB Home's orders fell 24.3% (channel 8) and PJM's capacity auction cleared at its cap, 16,313 MW short (channel 6). No score or gate moved. TERRY: two follow-through cards, NOT fired and NOT approved (rows 958, 959), and no card elsewhere.",
  "QUBE after-close § 2; HENRY 12-22-closes-graded § 1; REGINALD after-close § 1; BRENT window-and-basra; HOMER kb-home-results § 1; WATT pjm-auction-results § 2; TERRY after-close-row-1805.")
e("C3", "SUP", "Central judgment, where the desks differ",
  "KRE under $60 by 12/31 is about 55% at REGINALD [12/21, was 60%], about 55% at HENRY [12/22] and 55% at KREW (at or under $60.00; its odds are back ON from the 12/21 close, with cautions): one price history, not three votes.",
  "KRE under $60 by 12/31 is about 55% at REGINALD, about 54% at HENRY and 55% at KREW (at or under $60.00; odds ON, with cautions) [all 12/22]: one price history, not three votes.",
  "REGINALD after-close § 2 forward view (a first close under $60 about 55%); HENRY 12-22-closes-graded § 2 (54% by 12/31); KREW after-close § 3 (55%).")
e("C4", "SUP", "Central judgment, QUBE's test",
  "QUBE's rule moved credit from down to neutral [12/21]; its repair test is not met.",
  "QUBE's repair test is COMPLETE on the 357 print [12/22]: a WEAK repair lean to 2/25, its odds moved on price alone, and the test has no chip leg.",
  "QUBE after-close § 1 and § 2.")

# ---------- 1 energy ----------
e("E1", "SUP", "Energy, Brent levels",
  "90.5963 in BRENT's 14:28 to 14:30 ET window [12/21; not a settlement]; about $94.17 intraday, up 3.9% [08:20 ET 12/22, FALCON's vendor quote, delayed]. FALCON infers from timing that the ship attacks drive today's rise;",
  "93.8988 in BRENT's 14:28 to 14:30 ET window [12/22, +3.30; a vendor's one-minute average, not a settlement; 90.5963 on 12/21]. FALCON infers from timing that the ship attacks drive the rise;",
  "BRENT window-and-basra § 1.")
e("E2", "SUP", "Energy, Basra",
  "No barrel is reported lost and no terminal has stopped; one state oil marketer official calls Basra loading normal (undated).",
  "No barrel is reported lost. Basra Oil Company denied a halt on 12/20 (its statement read at two relays, BRENT); whether the crude terminals loaded on 12/22 is UNKNOWN (a search found nothing: not evidence of no halt).",
  "BRENT window-and-basra § 2, including BRENT's correction of its own 12/21 line. This also answers amendment 3's residue items 1 and 2.")
e("E3", "SUP", "Energy, FALCON's Basra sentence",
  "Basra ship-to-ship transfers are reported suspended today by unnamed security sources; NO official word on whether crude is loading (BRENT asked).",
  "Basra's ship-to-ship area is reported suspended [12/22] by unnamed security sources.",
  "The official-word half is now stated once, in E2, from BRENT's 12/22 memo.")

# ---------- 2 rates ----------
e("R1", "SUP", "Rates, par curve and HENRY's odds",
  "Treasury par 12/21: 2Y 4.86, 10Y 5.02, 30Y 5.41 (4.81, 4.98, 5.37 on 12/18); HENRY's 10Y red (over 5.0) FIRED by 2 bp [graded 12/22]; what drove the 4 bp is unknown. HENRY to 12/31 (unscored): a second close over 5.0 on 12/22 about 57%, a 5.10 close about 35%, by a weak 20-year sale 12/22 (BOND grades) or core PCE over 0.3 on 12/23.",
  "Treasury par 12/22: 2Y 4.85, 10Y 5.02, 30Y 5.41 (4.86, 5.02, 5.41 on 12/21); HENRY's 10Y red (over 5.0) STANDS on a second close [graded 12/22]; what drove the rise is unknown. The 20-year sale [12/22] was CLEAN by BOND's frozen bars (5.440%, cover 2.80, indirect 61.55%); indirect bidders took less than their median, so good demand, not proof foreign demand is back. HENRY (unscored): over 5.0 on 12/23 about 58%, on 12/31 about 55%; a 5.10 close by 12/31 about 32%, on a hot core PCE (12/23; its line fires at a monthly 0.4 or higher).",
  "BOND par-curve-12-22-delivered; BOND 20Y-clean-buyback-hy-count (table and Caveats for Will); HENRY 12-22-closes-graded § 2.")

# ---------- 3 credit ----------
e("K1", "SUP", "Credit, the cells",
  "HY 365 bp, BB 217, B 409, CCC 1,349 [12/18, FRED, HENRY's read 12/21], narrower again (371 on 12/17); LIQUID graded the 12/18 cells on 12/21: no gate changed state.",
  "HY 357 bp, CCC 1,342 [12/21, FRED; HENRY, REGINALD], from 365 [12/18]. CCC over HY 3.76, the third reading over 3.6: REGINALD's ratio line is met and logged benign by its rule (high yield led the move). LIQUID has not graded the 12/21 cells (12/18: no gate changed state). Two closes at or under 350 step BOND's credit score 4 to 3; the earliest pair is 12/22 and 12/23.",
  "REGINALD after-close § 1 (1,342 / 357 = 3.76, third reading, high-yield-led, benign); HENRY 12-22-closes-graded § 1; BOND 20Y-clean-buyback-hy-count § Worth knowing.")
e("K3", "ROT", "Credit, five-year swaps",
  " Five-year swaps [12/17, DTCC, PROVISIONAL]: CoreWeave 1,104 to 1,135 clean, Oracle 367 then 353.",
  "",
  "A 12/17 reading with no return since; moved verbatim for space.")

# ---------- 4 Japan ----------
e("J1", "SUP", "Japan, intervention odds and funding",
  "Intervention watch LIVE, not FIRED; an operation by 1/4 about 20%, a 160 to 163 range into year-end about 70% (SAM, unscored).",
  "Intervention watch LIVE, not FIRED; an operation by 12/31 about 15%, by 1/4 about 20%; the year's last close inside 160 to 163 about 70% (SAM 12/22, unscored; 161.68 live at 16:10 ET). SAM corrected itself [12/22]: Japan paid for its 2024 and 2026 operations from securities, not deposits (which securities is unknown), so an operation should show in the Fed's custody holdings. The ministry's total: 12/30 05:00 ET.",
  "SAM funding-question-answered-usdjpy-view-to-1231 (whole memo).")

# ---------- 5 equity-vol ----------
e("Q1", "SUP", "Equity-vol, S&P",
  "S&P 500 7,349.16 [12/21, one vendor, PROVISIONAL], +0.66%: no band of HENRY's is in force, 312.12 over red (7,037.04).",
  "S&P 500 7,318.07 [12/22, one vendor, PROVISIONAL], −0.42% (7,349.16 on 12/21, FRED): no band of HENRY's is in force, 281.03 over red (7,037.04).",
  "HENRY 12-22-closes-graded § 1 (7,318.07; the 12/21 cell on FRED equals the vendor). 7,318.07 less 7,037.04 is 281.03 (PROME's subtraction).")
e("Q2", "SUP", "Equity-vol, QQQ and QUBE",
  "QQQ $677.99 [12/21, one vendor; ex-dividend $1.18121]. QUBE: no directional edge to 2/25; a close at or under 608.45 by then 20%, a 1/15 close at 650 or higher 80%. Its repair test is NOT MET, 2 of 3 [QUBE 12/21]: the third leg needs high yield under 365 bp and the 12/18 cell is exactly 365. QUB-04 HIT.",
  "QQQ $669.19 [12/22, two sources], −1.30%: a chip fall (49 of 101 members rose), cause not established. QUBE [12/22]: its repair test is COMPLETE (high yield 357 bp [12/21], under its 365 line), so its call is a WEAK repair lean to 2/25; the test was never tested as a predictor and has no chip leg; the lean ends on two closes under 657, VIX3M/VIX under 1.00 at a close, or two high-yield cells in a row at 365 or higher. A close at or under 608.45 by 2/25 25%, a 1/15 close at 650 or higher 75%. QUB-04 HIT.",
  "QUBE after-close § 1 and § 2.")
e("Q3", "SUP", "Equity-vol, VIX",
  "VIX 17.00 [12/21, one vendor, PROVISIONAL]: HENRY's line (a close under 17) NOT FIRED, and 16.99 would fire, so the official cell decides; 17.39 [12/18, Cboe's history file, official; VIOLET 12/19], from 25.40 [12/15];",
  "VIX 17.35 [12/22, one vendor, PROVISIONAL]; 17.00 [12/21, Cboe's file and FRED, official]: HENRY's line (a close under 17) NOT FIRED on either; from 25.40 [12/15];",
  "HENRY 12-22-closes-graded § 1; VIOLET 12-21-leg-done-and-tape item 3.")

# ---------- 6 AI capex ----------
e("A1", "SUP", "AI capex, PJM and the export bill",
  " PJM's load plan: cold §55.A3. Grid prices since 12/15 16:05 are UNKNOWN (key refused, row 941).",
  " PJM's 2029/30 capacity auction [12/22] cleared at its cap ($337.83 per MW-day) and 16,313 MW short of the reliability requirement (6,831 last time); WATT-14 and WATT-15 HIT; no score moved (14/20); WATT's spent thesis-kill is replaced by the letter Will approved (row 957 A). The chip export bill passed the House 331 to 0 on 12/21 and is not reported signed (WALTER); VULCAN's read of it is owed. Grid prices since 12/15 16:05 are UNKNOWN (key refused, row 941).",
  "WATT pjm-auction-results § 2; PROME/proposals/2026-12-22_wq957-RULED.md; VULCAN export-bill-read § a and § c. The load-plan pointer is dropped: that text stays in cold §55.A3.")

# ---------- 7 banks ----------
e("B1", "ROT", "Banks, KRE's close",
  "KRE $60.70 [12/21, vendor and Nasdaq], ex-dividend $0.471904 (State Street, REGINALD's read): $61.17 with it against $61.19 on 12/18, so the day's fall is the dividend; REG-T-01 NOT FIRED by $0.70, HENRY's red too; its orange stands.",
  "KRE $60.61 [12/22, vendor and Nasdaq, unadjusted; no dividend that day], −0.15%: REG-T-01 NOT FIRED by $0.61, HENRY's red too; its orange stands.",
  "REGINALD after-close § 1; HENRY 12-22-closes-graded § 1. The 12/21 ex-dividend close moves to cold verbatim.")
e("B2", "SUP", "Banks, KREW's odds and REGINALD's read",
  "KREW's odds are back ON from the 12/21 close, its checks at REGINALD's and LIQUID's files holding (row 950): at or under $60.00 by 12/31 55%, back at $68.32 2%, with cautions (its LIQUID check read titles only). REGINALD [12/21]: no serious event open, nothing bank-wide.",
  "KREW's odds stay ON [12/22] under row 950 (REGINALD's file dated 12/22; LIQUID's latest line is dated 12/21): at or under $60.00 by 12/31 55%, back at $68.32 1%, with cautions (LIQUID's 12/21 check read titles only). The fund's share count fell 7.15 million to 68.65 million [12/21], the first redemption since 12/14; KREW's exit test is NOT MET and who redeemed is unknown. REGINALD [12/22]: no serious event open, nothing bank-wide; KRE's missed rebound since 12/15 is mostly market beta, the gap was made in the fall and its cause is unconfirmed.",
  "KREW after-close § 2 and § 3; REGINALD after-close § 2 and KREW's quote of REGINALD's STATUS row dated 12/22 16:19 ET.")

# ---------- 8 housing ----------
e("M1", "SUP", "Housing, HOMER",
  "HOMER: last read 12/17 (Lennar: cold §55.A2); KB Home 12/22 is the next test.",
  "HOMER [12/22]: KB Home's net orders fell 24.3% (1,827 homes against 2,414), past HOMER's 15% mark: weak ordering is the builder group; cancellations 25% (18% a year ago); next quarter's gross margin guide 11.2% to 12.8%, which proves wrong HOMER's 12/17 line that others would stay nowhere near Lennar's 11%. HOM-13: November new-home sales under 650,000 [12/23], 60%. Florida flood areas [November]: pending sales in Cocoa and west DeLand broke from their counties, five areas did not (small counts).",
  "HOMER kb-home-results § 1, § 3 and § 5.")

# ---------- dashboard ----------
e("D1", "FIG", "Stress dashboard, the cells in no channel",
  "In no channel: SOFR 4.17, SOFR−IORB +2 bp [12/17, FRED]; MOVE 87.04 [12/18, one vendor, uncorroborated].",
  "In no channel: SOFR 4.17, SOFR−IORB +2 bp [12/21, REGINALD]; MOVE 86.89 [12/22, one vendor, uncorroborated].",
  "REGINALD after-close § 1 (4.17 − 4.15 = +2 bp [12/21]); PROME's dashboard pull 16:09 ET 12/22 (MOVE 86.89, one vendor).")

# ---------- missing links ----------
e("L1", "SUP", "Missing links, bank funding",
  "The next H.8 (about 12/24 to 12/28, REGINALD's estimate, no basis given): the first to cover 12/10 to 12/15",
  "The H.8 and H.4.1 expected Mon 12/28 about 16:15 ET (REGINALD's inference from 2020 and 2025; the Fed has not confirmed): the first to cover 12/10 to 12/15",
  "REGINALD after-close § 4 and its date-basis note.")
e("L2", "SUP", "Missing links, equity to credit",
  "| HY 365 [12/18], narrower with stocks | QUBE graded the 12/18 cell NOT MET (exactly 365; it needs under 365); next the 12/21 cell (unposted) |",
  "| HY 357 [12/21], narrower with stocks; chips fell 4.7% on 12/22 with credit little changed (HYG −0.05%) | The 12/22 cell, about midday 12/23 (QUBE expects 355 to 363; 365 or higher is a warning) |",
  "QUBE after-close § 2 (tape) and § 4.")
e("L3", "SUP", "Missing links, yields to stocks",
  "| The 10-year closed over 5.0 on 12/21 with stocks up; after such a close in 2026 the S&P's next session averaged −0.27% (n=35) against +0.09%: suggestive, not established (HENRY) | The 12/22 par close; the 20-year sale 12/22 (BOND); core PCE 12/23 |",
  "| The 10-year closed over 5.0 on 12/21 and 12/22; the S&P fell 0.42% on 12/22, from chips by HENRY's read; after such a close in 2026 the S&P's next session averaged −0.27% (n=35) against +0.09%: suggestive, not established (HENRY). NEXUS's one-day check ran AGAINST oil driving yields [12/22] | Core PCE 12/23; the 12/23 par close (HENRY: two more closes over 5.0 with the S&P down end its 'no edge in the 10-year'; 12/22 was the first) |",
  "HENRY 12-22-closes-graded § 1 and § 2 (A marker to count); NEXUS oil-yields-check-ran-against.")

# ---------- thresholds ----------
e("T1", "FIG", "Thresholds, REG-39",
  "REG-39 window 6 +0.84% [12/21; nothing fired, REGINALD];",
  "REG-39 window 7 +0.52% [12/22; nothing fired, REGINALD];",
  "REGINALD after-close § 1.")
e("T2", "SUP", "Thresholds, cards",
  "TERRY: no card from the twelve packets of 12/18 or from its 12/21 answers; Oracle stays WAIT.",
  "TERRY [12/22]: two follow-through cards, both NOT-FIRED and NOT approved, TERRY's own recommendation WAIT on each and no claimed edge on either: D.R. Horton Feb-19 125/110 put spread (row 958) and SMH Jan-15 420/400 put spread, gated on VULCAN's read of the export bill (row 959); no card elsewhere; Oracle stays WAIT.",
  "TERRY after-close-row-1805 and smh-card-now-pass; both cards read whole by PROME; VULCAN export-bill-read § c; PROME/WILL_QUEUE.md rows 958 and 959.")
e("T3", "SUP", "Thresholds, HENRY's red",
  "HENRY's 10Y red FIRED on the 12/21 close (HENRY: no directional edge in duration from this cross alone);",
  "HENRY's 10Y red FIRED on the 12/21 close and STANDS on 12/22 (HENRY: no directional edge in duration from this cross alone; two more closes over 5.0 with the S&P down end that, and 12/22 was the first);",
  "HENRY 12-22-closes-graded § 2, A marker to count.")
e("T4", "SUP", "Thresholds, PJM",
  "PJM auction 12/22 (WATT-14, -15);",
  "PJM's 2027 load forecast by 1/15 (WATT, line 1826);",
  "WATT pjm-auction-results FOLLOW-UP; DOCKET line 1826.")
e("T5", "SUP", "Thresholds, open decisions",
  "- **Open decisions (morning 12/22; live list: `PROME/WILL_QUEUE.md` § OPEN):** six OPEN with Will: 952 (the dated-search rule, by 12/28), 951 (RED-FT-06: retire or replace, by 12/31), 955 (OSPREY's refinery identity test, by 1/4/2027), 953, 954, 956; hands: 941 (PJM key), 728, 858.",
  "- **Open decisions (evening 12/22; live list: `PROME/WILL_QUEUE.md` § OPEN):** five OPEN with Will: 958 and 959 (TERRY's two cards), 951 (RED-FT-06: retire or replace, by 12/31), 955 (OSPREY's refinery identity test, by 1/4/2027), 956 (SHADE's test leg); hands: 941 (PJM key), 728, 858. Ruled 12/22: 952 A, 953 A, 954 B, 957 A.",
  "PROME/WILL_QUEUE.md § OPEN and § RECENTLY DONE at the stamp.")
e("T6", "SUP", "Thresholds, near-term calendar",
  "Tue 12/22: 20-year auction 13:00 ET (DOCKET line 1740); KB Home (line 1726); PJM auction results after 16:00 ET (line 1747); the 12/22 par close (line 1806). Wed 12/23: core PCE; Vanke's vote; 5-year TIPS. Thu 12/24: claims (state filing systems impaired, CYPHER), with LABOR's Kill B rule as ruled in row 945 (line 1723); dealer positions; the first ceasefire window. Mon 12/28: the Carvana trusts' November reports fall due about then (OTTO); row 952.",
  "Wed 12/23: core PCE 08:30 ET (HENRY, line 1830); new-home sales 10:00 ET (HOMER, line 1828); Vanke's vote; 5-year TIPS 13:00 ET; the after-close rows (lines 1623, 1667, 1668, 1831). Thu 12/24: stocks close 13:00 ET (KREW and QUBE wake 16:30 ET all the same); claims (state filing systems impaired, CYPHER), with LABOR's Kill B rule as ruled in row 945 (line 1723); dealer positions; the first ceasefire window. Mon 12/28: the H.8 and H.4.1 (REGINALD first, then KREW); the Carvana trusts' November reports fall due about then (OTTO).",
  "DOCKET lines named; KREW after-close § 4; QUBE after-close § 4; REGINALD after-close § 4.")

# ---------- skip ----------
e("S1", "SUP", "Skip, unposted or pending",
  "Unposted or pending at amendment 3 (morning Tue 12/22): every 12/22 close and grade; FRED's 12/21 cells for the S&P 500, VIX and high yield (not posted at 08:18 ET); a Brent settlement for 12/21; official word on Basra crude loading; what drove the 10-year; why the Carvana trusts are silent; India's urea result (not re-read since 12/16). **Kill-on-sight is NOT edited at amendment 3:** two KREW clauses in it are stale since KREW's odds returned at the 12/21 close (the 45% or 56% as SUSPENDED; its odds as back before that close); they forbid a claim and assert none, and stay until the next base. PROVISIONAL, relayed or single-sourced: every 12/22 intraday figure, the 12/21 S&P 500, VIX and QQQ closes, the two 5-year swaps,",
  "Unposted or pending at amendment 4 (evening Tue 12/22): FRED's 12/22 cells for the S&P 500, VIX and high yield; LIQUID's grade of the 12/21 cells; a Brent settlement for 12/22; official word on Basra crude loading; what drove the 10-year and the chip fall; VULCAN's read of the export bill; KB Home's call (not heard); the junk-bond issuance count (BOND, line 1766); why the Carvana trusts are silent; India's urea result (not re-read since 12/16). **Kill-on-sight is NOT edited at amendment 4:** three clauses in it are stale (KREW's 45% or 56% as SUSPENDED; its odds as back before the 12/21 close; REGINALD's about 60%, now about 55%); they stay until the next base. PROVISIONAL, relayed or single-sourced: the 12/22 S&P 500 and VIX closes, Brent's 12/22 window,",
  "The pending list re-cut from tonight's memos' GAPS lines; the third stale clause was declared at amendment 3 (its record, residue 10). The 12/21 closes are now official or two-source (HENRY, QUBE).")

def sub(i, a, b):
    for k, (ii, c, w, o, n, y) in enumerate(E):
        if ii == i:
            assert n.count(a) == 1, (i, a)
            E[k] = (ii, c, w, o, n.replace(a, b), y); return
    raise SystemExit('no edit ' + i)

# ---- space cuts and fixes are appended below this line, each as a sub() ----

# ---- rotations for space (old text verbatim in cold §55.A4) ----
e("X1", "ROT", "Base line, amendments 1 and 2 in the chain",
  "1 (12/19 10:38 ET, prome-a33; its list: cold §55.A2); in-place edits of 12/19 21:34 ET and 12/20 16:46, 16:57, 17:18 and 17:20 ET, all folded at 2. 2 (12/21 12:42 ET, prome-4f8, midday; its list: cold §55.A3).",
  "1 to 3 (12/19 to the morning of 12/22): cold §55.A4.",
  "Moved verbatim for space; the lists themselves are in cold §55.A2 to §55.A4.")
e("X2", "ROT", "Credit, insurers",
  " **Insurers [12/19, SHADE]:** AM Best cut the Group 1001 insurers to B++ from A- on 12/18, the third agency this month; no score moves (20/30); SHADE expects a slow squeeze to mid-2027, not a run (unscored); cold §55.A2. SHADE 12/22: at 12/31/2025 Lincoln's Barbados reinsurance was 111.1% covered (101.9% without one annuity balance, an illustration); no score moved.",
  " SHADE 20/30 [12/22; the insurer downgrades and Lincoln's reinsurance: cold §55.A4].",
  "Moved verbatim for space; no SHADE return since the morning.")
e("X3", "ROT", "Credit, BROCK",
  "BROCK: last read 12/21 (default gauge ORANGE held; Fitch's rate 5.8% for November, secondary; Cable One: no filing since 12/11, noteholders' receipt unconfirmed).",
  "BROCK: last read 12/21 (default gauge ORANGE held; cold §55.A4).",
  "Moved verbatim for space.")
e("X4", "ROT", "Energy, insurance cost",
  " The cost shows in insurance (about 7% of hull value to cross Hormuz, one broker, FALCON).",
  "",
  "Moved verbatim for space.")
e("X5", "ROT", "Banks, CYPHER and GIBBS",
  "CYPHER [12/22, no score moved]: a vendor to 900+ credit unions (eDOC) was breached; four credit unions on one host have had the mobile app down since 12/18 (provider inferred; no loss stated). AEOLUS 13/30 [12/21]. GIBBS [12/22]: the weakness is regional-led, not industry-wide (12/02 to 12/21: super-regionals −8.83%, money centers −4.03%, KRE −10.63%), by 0.80 point over its line; cause not established.",
  "CYPHER [12/22]: two credit-union vendor troubles, no score moved; REGINALD reads no credit consequence (cold §55.A4). AEOLUS 13/30 [12/21]. GIBBS [12/22]: the weakness is regional-led, not industry-wide; cause not established (cold §55.A4).",
  "Moved verbatim for space; REGINALD after-close § 3 (CYPHER: no credit consequence and no named event).")
e("X6", "ROT", "Thresholds, retired cards",
  "QQQ bounce-put (`GATE-TERRY-QQQ-BOUNCEPUT-01`): VOID before a fill, DEAD, RETIRED 12/18 (QQQ $5.74 over the 672.16 void line); Will's 12/08 approval ended with it; no successor. KRE 62/58: DEAD, RETIRED.",
  "QQQ bounce-put and KRE 62/58: DEAD, RETIRED (cold §55.A4).",
  "Moved verbatim for space.")
e("X7", "ROT", "Rates, HENRY's hike view detail",
  "HENRY's own view 0.75, discretionary [re-marked from 0.42 at 17:58 ET 12/19; HEN-66 scored at 0.40, unchanged];",
  "HENRY's own view 0.75, discretionary [HEN-66 scored at 0.40];",
  "Moved verbatim for space.")
e("X8", "ROT", "Thresholds, GATE-LIQ-076 detail",
  "GATE-LIQ-076 INDETERMINATE, 1 leg met, no write-up owed [LIQUID 12/19; row 942 RULED A: both twice-weekly CFTC reports are graded, the cover test against the report seven days earlier].",
  "GATE-LIQ-076 INDETERMINATE, 1 leg met [LIQUID 12/19; row 942 A].",
  "Moved verbatim for space.")
e("X9", "ROT", "AI capex, Micron's call",
  " No data-center order cut is named, though its CEO said some neocloud demand was hit and larger buyers more than offset it.",
  "",
  "Moved verbatim for space; a 12/17 reading.")
e("X10", "ROT", "Missing links, Ghawar row",
  "| Ghawar → Saudi output | Episode ENDED on night 22 (12/19): 18 elevated nights in 21 read, last 12/16; no measured loss; repair or shut-in not established (BRENT) | OPEC's report about 1/14 |\n",
  "",
  "Moved verbatim for space; channel 1 keeps the end date and the OPEC date.")
e("X11", "PTR", "Energy, Ghawar pointer",
  "Ghawar: the episode ENDED 12/19 (Missing links below).",
  "Ghawar: the episode ENDED 12/19, no loss measured, repair or shut-in not established; OPEC's report about 1/14 (cold §55.A4).",
  "The Missing-links row moved to cold; its content is restated here in short.")
e("X12", "ROT", "Energy, HAWK detail",
  "HAW-22 NO-VERDICT, not scored (its required search was not made inside its window); no mark moved;",
  "HAW-22 NO-VERDICT, not scored; no mark moved;",
  "Moved verbatim for space.")
e("X13", "SUP", "Skip, the single-sourced list",
  "every Basra report, the ship names, the credit-union provider, the insurance quote, the index-exit sizes (a model), Micron's call, MOVE, the Monarch report, Fitch's rate, Car-Mart's dates.",
  "every Basra report, the ship names, the index-exit sizes (a model), MOVE, the Monarch report, Car-Mart's dates, TERRY's option quotes (a vendor screen after the close).",
  "Four items left the page at X3, X4, X5 and X9; TERRY's quotes are new at T2.")

# ---- trims of amendment 4's own new text ----
sub("C2", "**Tue 12/22 close:** QQQ fell 1.30% to $669.19, nearly all of it chips (SMH −4.74%; the export bill is a candidate cause, not an established one); S&P 500 7,318.07, −0.42%, and VIX 17.35 (one vendor, PROVISIONAL); KRE $60.61, nothing fired. Brent rose about $3.30 on ship attacks with no barrel shown lost (channel 1). KB Home's orders fell 24.3% (channel 8) and PJM's capacity auction cleared at its cap, 16,313 MW short (channel 6). No score or gate moved. TERRY: two follow-through cards, NOT fired and NOT approved (rows 958, 959), and no card elsewhere.",
    "**Tue 12/22 close:** QQQ fell 1.30% to $669.19, nearly all of it chips (SMH −4.74%; cause not established); S&P 500 7,318.07, −0.42%, and VIX 17.35 (one vendor, PROVISIONAL); KRE $60.61, nothing fired. Brent rose about $3.30 on ship attacks, no barrel shown lost. KB Home's orders fell 24.3%; PJM's capacity auction cleared at its cap, 16,313 MW short. No score or gate moved. TERRY: two cards, NOT fired, NOT approved (rows 958, 959); no card elsewhere.")
sub("C4", "a WEAK repair lean to 2/25, its odds moved on price alone, and the test has no chip leg.", "a WEAK repair lean (channel 5).")
sub("K1", "REGINALD's ratio line is met and logged benign by its rule (high yield led the move). LIQUID has not graded the 12/21 cells (12/18: no gate changed state).", "logged benign by REGINALD's rule (high yield led the move). LIQUID has not graded the 12/21 cells.")
sub("B2", "(REGINALD's file dated 12/22; LIQUID's latest line is dated 12/21)", "(LIQUID's latest line is dated 12/21)")
sub("B2", "the gap was made in the fall and its cause is unconfirmed.", "the gap was made in the fall, cause unconfirmed.")
sub("M1", ", which proves wrong HOMER's 12/17 line that others would stay nowhere near Lennar's 11%.", " (HOMER's 12/17 'nowhere near Lennar's 11%' is withdrawn).")
sub("M1", " (18% a year ago)", "")
sub("A1", " (6,831 last time)", "")
sub("A1", "WATT's spent thesis-kill is replaced by the letter Will approved (row 957 A).", "row 957 A replaces WATT's spent thesis-kill.")
sub("Q2", " (49 of 101 members rose)", "")
sub("Q1", " (7,349.16 on 12/21, FRED)", "")
sub("J1", "(SAM 12/22, unscored; 161.68 live at 16:10 ET)", "(SAM 12/22, unscored)")
sub("T3", "(HENRY: no directional edge in duration from this cross alone; two more closes over 5.0 with the S&P down end that, and 12/22 was the first);", "(HENRY: no directional edge in duration from this cross alone; its marker: Missing links);")

# ---- second space pass ----
e("X14", "ROT", "Banks, the bank-event wording pointer",
  " The bank-event wording is ADOPTED and encoded [row 943, RULED 12/20; its four homes: cold §55.A2].",
  "",
  "Moved verbatim for space; Kill-on-sight still cites row 943.")
e("X15", "ROT", "Central judgment, LIQUID's 12/18 change",
  "; LIQUID dropped its view that junk was starting to break by itself [12/18].",
  ".",
  "Moved verbatim for space; 'LIQUID reads credit as healed with stocks' stays in the same paragraph.")
e("X16", "ROT", "Japan, the 12/17 yen jump pointer",
  " The 12/17 yen jump (cause not established): cold §55.A3.",
  "",
  "Pointer moved for space; the passage itself stays in cold §55.A3.")
e("X17", "ROT", "AI capex, Monarch and VULCAN-195",
  " Nscale's Monarch site (collapse report FT-only; VULCAN 12/21): cold §55.A3. VULCAN-195 registered 0.35 (frozen); VULCAN's unscored view about 0.28.",
  " VULCAN-195 (Monarch financing) registered 0.35; cold §55.A4.",
  "Moved verbatim for space.")
e("X18", "ROT", "Rates, CARL's pointer",
  "CARL 52/70 (its deposit figure: cold §55.A2).",
  "CARL 52/70.",
  "Pointer moved for space.")
e("X19", "ROT", "Banks, Census and OZK pointer",
  " Census Vintage 2026 and OZK's 808 Windsor [12/21]: cold §55.A3.",
  "",
  "Pointer moved for space; the passage itself stays in cold §55.A3.")
sub("K1", " Two closes at or under 350 step BOND's credit score 4 to 3; the earliest pair is 12/22 and 12/23.", " Two closes at or under 350 step BOND's credit score 4 to 3.")
sub("T2", "TERRY [12/22]: two follow-through cards, both NOT-FIRED and NOT approved, TERRY's own recommendation WAIT on each and no claimed edge on either: D.R. Horton Feb-19 125/110 put spread (row 958) and SMH Jan-15 420/400 put spread, gated on VULCAN's read of the export bill (row 959); no card elsewhere; Oracle stays WAIT.",
    "TERRY [12/22]: two cards, NOT-FIRED and NOT approved, TERRY itself recommending WAIT and claiming no edge: a D.R. Horton put spread (row 958) and an SMH put spread gated on VULCAN's read of the export bill (row 959); no card elsewhere; Oracle stays WAIT.")
sub("Q3", " from 25.40 [12/15];", "")
sub("L1", "(REGINALD's inference from 2020 and 2025; the Fed has not confirmed)", "(REGINALD's inference; unconfirmed)")
sub("T6", "(KREW and QUBE wake 16:30 ET all the same)", "(KREW, QUBE: wake 16:30 ET)")

sub("M1", " (1,827 homes against 2,414)", "")
sub("J1", " The ministry's total: 12/30 05:00 ET.", "")
sub("E1", "; 90.5963 on 12/21]", "]")
sub("Q2", "VIX3M/VIX under 1.00 at a close,", "VIX3M/VIX under 1.00,")

e("C5", "SUP", "Central judgment, first sentence",
  "Stocks rose again on 12/18 and junk credit has eased with them; regional banks have not followed.",
  "Stocks rose from 12/16 through 12/21 and slipped on 12/22, led by chips; junk credit has eased; regional banks have not followed.",
  "HENRY 12-22-closes-graded § 1 (S&P 7,349.16 on 12/21, 7,318.07 on 12/22); QUBE after-close § 2.")
sub("T6", " (KREW, QUBE: wake 16:30 ET)", "")
sub("C2", "TERRY: two cards, NOT fired, NOT approved (rows 958, 959); no card elsewhere.", "TERRY: two cards, NOT fired, NOT approved (rows 958, 959).")

# ---- VULCAN's return of 16:49 ET (memo export-bill-read) ----
sub("A1", "The chip export bill passed the House 331 to 0 on 12/21 and is not reported signed (WALTER); VULCAN's read of it is owed.",
    "The chip export bill (S. 6088) passed both chambers and is not signed [VULCAN 12/22]: Nvidia's hit is immaterial on its filed figures; the four chip-tool makers (16.5% of SMH) are in scope and unsized, so VULCAN CANNOT SAY YET whether the hit is material; law by 1/15 at 0.85 (VULCAN-196).")
sub("T2", "an SMH put spread gated on VULCAN's read of the export bill (row 959)", "an SMH put spread whose first condition, VULCAN naming a material hit from the export bill, is NOT MET (row 959)")
sub("S1", "VULCAN's read of the export bill;", "the export bill's signature and any tool maker's own number;")

# ---- third space pass (after VULCAN's return) ----
e("X20", "ROT", "AI capex, the promised rules",
  " The promised data-center and chip-location rules are not out (VULCAN by 1/15: 55% and 40%, unscored).",
  "",
  "Moved verbatim for space; a 12/17-vintage reading, and the export bill now carries the chip-location rule's timetable.")
e("X21", "ROT", "Rates, ECB and Bank of England",
  " ECB 2.75%, Bank of England held 4.00% [12/17, HANS].",
  "",
  "Moved verbatim for space.")
e("X22", "ROT", "Metals, MIDAS-22",
  " MIDAS-22 MISS [12/18; cold §55.A3].",
  "",
  "Pointer moved for space; the passage itself stays in cold §55.A3.")
e("X23", "ROT", "Housing, CRUISE",
  " CRUISE [12/22]: Disney's 12/21 offer list crossed no sign.",
  "",
  "Moved verbatim for space.")
sub("A1", "are in scope and unsized,", "are unsized,")

# ---- TERRY's memo of 16:51 ET (smh-card-now-pass): its SMH recommendation is PASS ----
sub("T2", "TERRY [12/22]: two cards, NOT-FIRED and NOT approved, TERRY itself recommending WAIT and claiming no edge: a D.R. Horton put spread (row 958) and an SMH put spread whose first condition, VULCAN naming a material hit from the export bill, is NOT MET (row 959); no card elsewhere; Oracle stays WAIT.",
    "TERRY [12/22]: two cards, NOT-FIRED and NOT approved, TERRY claiming no edge on either: a D.R. Horton put spread (row 958; TERRY: WAIT) and an SMH put spread whose first condition, VULCAN naming a material hit from the export bill, is NOT MET (row 959; TERRY: PASS, was WAIT); no card elsewhere; Oracle stays WAIT.")

# ---- the four WRONG findings of the result read, fixed AFTER the read (unreviewed; see the RECORD) ----
e("C6", "SUP", "Central judgment, HENRY's 'normal for so large an up day' (reader: C0 WRONG, the up day lost its date)",
  "HENRY calls the move normal for so large an up day,",
  "HENRY calls the 12/18 move normal for so large an up day (S&P +1.46%),",
  "The reader's C0: the 12/18 figures left the paragraph and the clause lost its referent. The date and +1.46% are the rotated sentence's own (cold §55.A4, C0).")
sub("C2", "Brent rose about $3.30 on ship attacks, no barrel shown lost.", "Brent rose about $3.30 as ship attacks spread (cause not established); no barrel shown lost.")
sub("K1", "Two closes at or under 350 step BOND's credit score 4 to 3.", "Two closes in a row at or under 350 step BOND's credit score 4 to 3.")
sub("Q2", "the lean ends on two closes under 657, VIX3M/VIX under 1.00, or two high-yield cells in a row at 365 or higher.", "the lean ends on two closes in a row under 657, VIX3M/VIX under 1.00 at a close, or two high-yield cells in a row at 365 or higher (from the 1/04 cell, LIQUID's 8 to 19 bp index-exit effect is added back first).")

if book is not None:
    import re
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
cold = ["## §55.A4 — text ROTATED OUT of the fifty-fifth base's hot page VERBATIM at amendment 4, " + stamp[:10] + " (moved for space or superseded by the 12/22 closes and the 12/22 after-close returns; where the hot page states a newer value, the hot page governs; Kill-on-sight was not edited at amendment 4)", ""]
for i, where, old in rot:
    cold += ["**%s — %s:**" % (i, where), "", "> " + old.strip(), ""]
(out / "COLD.append.md").write_text("\n".join(cold), encoding="utf-8")
ed = ["# HEARTBEAT fifty-fifth base, amendment 4: every edit (old, new, source)", ""]
for i, cls, where, old, new, why in log:
    ed += ["## %s · %s · %s" % (i, cls, where), "", "**Old:** " + old, "", "**New:** " + (new if new else "(nothing: removed from the hot page)"), "", "**Source:** " + why, ""]
(out / "EDITS.md").write_text("\n".join(ed), encoding="utf-8")
b = len(txt.encode())
print("edits", len(E), "| src bytes", len(src.encode()), "| candidate bytes", b, "| 70% line 22785 | over by", b - 22785, "| 75% line 24412")
