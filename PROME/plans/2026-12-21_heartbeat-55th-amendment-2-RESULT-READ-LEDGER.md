# RESULT READ LEDGER — HEARTBEAT.md amendment 2 (independent reader, 2026-12-21)

**Measure:** `python3 PROME/tools/measure.py HEARTBEAT.md` = 22,740 B; limit under 22,785 B. PASS, 45 B to spare (VERIFIED). Any fix that adds text needs an offsetting cut.

## Findings (claim | artifact:line | check | observed | proposed change)

### ❌ F1
- **Claim:** "five more ship hits (Iraq's approaches, Hormuz, one off Sohar, the first outside the Strait in this run), ships unnamed"
- **Artifact:** HEARTBEAT.md §1 Energy, "Weekend [BRENT 12/21]".
- **Check:** BRENT 12/21 memo table §4; WALTER card SIG-W-20261220-020; BRENT note research/2026-12-21_pin-liquidity-weekend; AGENTS/HAWK/STATUS.md:16.
- **Observed (VERIFIED):** one of the five is named: the tanker **SHT2** (funnel hit, Basra ship-to-ship area 12/20; debris on OPHELIA1). BRENT says "no name" only of the Hormuz/Sohar (UKMTO 256-258) and Al Faw hulls. The WALTER card also says SHT2 is "not shown to be the UKMTO 255-26 tanker", so the two Iraq items are not established as two separate ships either way (INFERRED: "five" may double-count).
- **Change:** "ships unnamed except SHT2 (funnel hit off Basra, no material damage)"; optionally "up to five".

### ❌ F2
- **Claim:** "REGINALD ended United Fidelity's event on 12/20 on the FDIC's statement ... read in an Internet Archive copy of 12/09 (...): an assurance to all depositors, not proof that brokered holders have cash; 12/02 as the payment date is REGINALD's inference."
- **Artifact:** HEARTBEAT.md §7 Banks (and the Kill-on-sight United Fidelity entry).
- **Check:** PROME/proposals/2026-12-20_wq950-RULED.md, Will's point 5 (line ~41) and table row 5 (line 65).
- **Observed (VERIFIED):** the ruling says these are "Kept in every active description": source dates, archived-copy qualification, **the limited search for contrary evidence**, all-depositor assurance vs cash, inferred date. The page carries all but the limited search. (The BEFORE page lacked it too; this amendment rewrote the sentence under row 950 and left it out.)
- **Change:** add "; REGINALD's search for contrary evidence was limited".

### ⚠️ F3
- **Claim:** "## Stress dashboard — The 12/18 pull's table: cold §55.A2"
- **Artifact:** HEARTBEAT.md "Stress dashboard"; PROME/tools/fleet_dashboard.py:322-325, render_ticker ~1190.
- **Check:** ran the tool's own regex on both page versions.
- **Observed (VERIFIED for the regex):** BEFORE returns the Brent table row; installed returns nothing, so the dashboard ticker will print "no ticker parsed — read HEARTBEAT.md stress dashboard" and point Will at a section with no table. scripts/claim_check.py:516 also refers to that dashboard (not tested). UNKNOWN: whether the dashboard is still rendered for anyone.
- **Change:** keep one short "Brent ... · ..." line within 8 lines of the heading, or accept and record it. Byte room is 45 B.

### ⚠️ F4
- **Claim:** "Seventeen entries it demoted verbatim that STILL BIND, in cold §KOS.21-A2"
- **Artifact:** HEARTBEAT.md Kill-on-sight; PROME/HEARTBEAT_COLD.md §KOS.21-A2.
- **Check:** script plus read: all 17 are substrings of the old paragraph.
- **Observed (VERIFIED):** nothing is lost, but a desk reading only the page no longer sees the guards on CoreWeave 5-year vintage, live cards/orders, GATE-LIQ-069 leg 1, claims "clean", $85/settle-window, Tokyo intervention, Cable One default, the ceasefire dates, PJM, copper (including the only statement of the **$5.288** new-selling level, now off the page altogether). Page §1, §3, §4, §8 still partly carry several.
- **Change:** none required; if room is found, restore the orders/cards and copper-level entries first.

### ⚠️ F5
- **Claim:** "one off Sohar, the first outside the Strait in this run"
- **Observed (VERIFIED wording is BRENT's; INFERRED defect):** the same sentence lists Iraq's approaches and a Jazan hit, and the LILAC was hit off Djibouti: all outside the Strait. BRENT means the Gulf of Oman side where the bypass ports load.
- **Change:** "the first on the Gulf of Oman side".

### ⚠️ F6
- **Claim:** "OZK took 808 Windsor on 9/29 ...: CONFIRMED 12/21 at the assessor's record (deed unread; ...)"
- **Check:** OZK 12/21 memo §(1); AGENTS/OZK/STATUS.md:3,53; REGINALD memo.
- **Observed (VERIFIED):** the assessor names BOTO Strategic Properties XII LLC, not OZK; OZK's memo grades "the grantee is OZK" as **INFERRED, strong**. Also the channel's pointer list (REGINALD, KREW, CYPHER, MARCO) omits OZK and AEOLUS.
- **Change:** "the assessor shows the 9/29 transfer to a BOTO entity, inferred OZK's; deed unread".

### ⚠️ F7
- **Claim:** "81.2% of 2026 apartment conduit loans written at negative leverage"
- **Check:** CREED memo §(1).
- **Observed (VERIFIED):** it is 81.2% by count of 240 loans in 37 SEC-registered trusts (82.0% by balance), not all apartment conduit loans.
- **Change:** "of 240 apartment loans in 37 registered 2026 trusts".

### ⚠️ F8
- **Claim:** "MAR-31 MISS"; "VULCAN-195 registered 0.35 (frozen)"
- **Observed (VERIFIED):** neither says what the forecast was. MAR-31 = "Florida domestic migration below zero" (MISS is the benign outcome); VULCAN-195 = binding Monarch financing on a primary by 3/31/2027.
- **Change:** add the few words of each question.

### ⚠️ F9 (not a change from BEFORE)
- **Observed (VERIFIED at TERRY 12/21 memo):** TERRY reports Will's four WAL $65 puts expired $2.63 in the money; if held, the account may now be short 400 WAL; disposition UNKNOWN. The page says nothing (Book state marks are 12/02). PROME owns whether it belongs on the page; the no-expiry-nagging rule bars a prompt, not a position-truth note.

## (a) "Do not assert" accounting — VERIFIED
Every old entry is (i) unchanged on the page (Vanke, KRE under $60, KREW odds-as-live, Iraqi loading, the all-clear clause), (ii) one of 17 demoted, verbatim in §KOS.21-A2, or (iii) named there with old/new/reason ([KA]-[KC], [KE]-[KK]). No unaccounted entry. The retirements by event (S&P official, VIX official, night-21 clauses) are supported by HENRY/BRENT files.

## (b) Removed text — VERIFIED (script on sentence units, then read)
Every removed sentence or row is verbatim in §55.A2 or replaced by newer owner text. I found no lost material fact. Dashboard table, two Missing-links rows and the calendar tail are in cold.

## Spot checks that held (VERIFIED at the owner file)
HY 365/BB 217/B 409/CCC 1,349 and S&P, VIX, KRE (HENRY); KRE 60.71, 10Y 5.02 at 12:18; HEN-66 0.75 / 0.40 / 17:58; Cook card; Brent 90.75 09:53; Jazan wording; QUBE 364-or-lower; BROCK 5.8%, Car-Mart 12/29 and 1/7, Cable One; VULCAN filing terms and 0.28; RED sentence; MIDAS-22, GLD, 14.24 t; MARCO Census figures; CREED 1.30x, 30/45; open rows 951/941/728/858 and 907/929 closed; DOCKET 1723; in-place edit times against git log.

## Counterexamples tried
1. A desk asks "were any weekend ships named?" and the page says no: HOLDS (F1).
2. Dashboard tool reading the new page: HOLDS (F3).
3. "First outside the Strait" against the page's own Iraq/Jazan hits: HOLDS weakly (F5).
4. Row 950's kept-everywhere list against the United Fidelity sentence: HOLDS (F2).
5. NEXUS booted 12/21 but is listed "no return since 12/16": does NOT hold as a finding (its boot sent PROME no return; "return" means memo).
6. 10Y 5.02 intraday against "have not come back (10Y 4.98 [12/18])": does not hold (dated).

## Answers
1. Every changed statement supported by its owner: **NOT CONFIRMED** (F1 wrong; F2 omits a ruled qualifier; F6, F7 weaker than owner).
2. Nothing binding or material lost: **CONFIRMED** for text movement (all accounted, verbatim or reworded with reason). Page-only readers see fewer guards (F4) and the dashboard parser loses its line (F3).
2(c): a page-only desk is newly misled only by F1; less guarded per F4.

## Not read / not checked
FALCON, KREW, LABOR, SHADE, QUBE source memos beyond status lines/greps; unchanged figures carried from the base (SAM, ZHAO, WATT, CRUISE, VIOLET, ORACLE) not re-verified; the GATES letters for GATE-LIQ-079, REKILL, FERT; CREED/HANS/FLG/AEOLUS memos only in part; the author's plan and notes not opened (only the script name seen in cold). claim_check.py not run; fleet_dashboard.py not executed, only its regex. No web access used.
