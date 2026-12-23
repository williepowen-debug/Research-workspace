# COLDREADER result read · HEARTBEAT.md uncommitted diff (amendment 6) · 2026-12-23
Scope: the 3 changed lines. Paths relative to /home/willi/Research-workspace. Fields: claim | artifact | command | observed | verdict (+ change).
Abbrev: HB=HEARTBEAT.md; WQ=PROME/WILL_QUEUE.md; L1=.../processed/2026-12-23_from-LABOR_claims-graded-kill-b-installed.md; L0=..._from-LABOR_kansas-claims-card.md; Y=..._from-YURI_catch-up.md; T=..._from-TERRY_958-horton-repriced.md

| # | Claim | Artifact | Command | Observed | Verdict / change |
|---|---|---|---|---|---|
|1|Amendment 6 stamp 10:53 ET 12/23, PROME prome-ebe, context ebeb97a0, desktop|DOCKET.tsv:1723|sed -n 1723p; date|same session stamps 10:53; clock 10:54|✅|
|2|Bounded correction, morning 12/23, nothing else re-read|HB diff|git diff -U0|3 lines changed|✅|
|3|Claims came out 12/23, not 12/24|L0 §1|cat|"released ... today, Wed 12/23, 08:30 ET"|✅|
|4|First window opens 16:01 ET 12/23; page had carried the Moscow date|Y §1|cat|"16:01 ET today ... That is the Moscow date"|✅|
|5|Open-decisions edit per 955 A, 962 A, 963 A night 12/22 and TERRY 12/23 re-price|WQ:71-73; T|grep|answered 22:13, 22:18 ET 12/22; re-price 10:43 12/23|✅|
|6|Post-close refresh is amendment 7 (DOCKET line 1760)|DOCKET.tsv:1760|sed -n 1760p \| grep -ci 'amendment 7' ; git diff --stat PROME/DOCKET.tsv|HB:3 "The refresh after the 12/23 closes is amendment 7 (DOCKET line 1760)" vs DOCKET:1760 "The refresh after the Wed 12/23 closes is now AMENDMENT 6"; 0 hits for amendment 7; DOCKET unchanged|❌ add a dated note to row 1760 (this bounded fix took number 6; the close refresh is 7) in the same commit|
|7|Three OPEN with Will: 958, 951, 956; hands 941, 728, 858|WQ:55-60|awk column 1 of § OPEN|951, 956, 958, 941, 728, 858|✅|
|8|958 card re-priced 12/23|T|cat|10:43 ET 12/23|✅|
|9|TERRY recommends approve as written at low conviction|T|cat|"A, approve the conditional order as written, at low conviction" (reads as recommendation, not approval)|✅|
|10|NOT fired, no order exists|T; WQ:57|cat|"NOT-FIRED. NO ORDER EXISTS."|✅|
|11|The new 958 state is the page's one state of TERRY's view|HB:43 (unchanged)|sed -n 43p|HB:45 "TERRY recommends approve as written at low conviction" vs HB:43 "NOT approved (row 958, open; TERRY: WAIT)"|❌ on HB:43 replace "TERRY: WAIT" with "TERRY 12/23: approve as written, low conviction, no edge claimed"|
|12|951: retire or replace RED-FT-06, by 12/31|WQ:55|grep|needed by 12/31|✅|
|13|956: SHADE's test leg|WQ:56|read|matches|✅|
|14|Hands 941 (PJM key), 728, 858|WQ:58-60|read|matches|✅|
|15|Ruled 12/22: 952 A, 953 A, 954 B, 955 A, 957 A, 959 B, 960 A (VIOLET), 961 B, 962 A, 963 A|WQ:70-80|grep|each letter and date agrees; but WQ:70 row 964 (Cuba row and levels) also ruled by Will 12/22 22:23/22:26 ET and is not listed|⚠️ add "964 approved (HAWK's window)"|
|16|Claims 08:30 ET 12/23, a day early|L0 §1, L1 §1|cat|agrees|✅|
|17|181,000 for week ended 12/19, unchanged|L1 §1-2|cat|181,000; w/e 12/12 181,000 not revised|✅|
|18|About 6,300 to 7,600 too LOW on Texas, Georgia, Mississippi outages|L0 §2, L1 §4|cat|agrees, three states|✅|
|19|LABOR's sizing, not measured missing claims|L1 §4|cat|"a sizing, not measured missing claims"|✅|
|20|"its read at the Labor Department"|L1 §1|cat|the release was retrieved at dol.gov; the sizing is LABOR's, not the Department's|⚠️ a stranger cannot parse it, and may think the Department made the sizing; write "LABOR read the release at dol.gov; FRED had not posted it"|
|21|LABOR installed Kill B as ruled in row 945|KILL_B_RULE.md:3; DOCKET:1723|cat|"Will, WQ-945 B with bounded edits"; installed|✅|
|22|Count 0 of 5|L1 §1|cat|0 of 5|✅|
|23|Earliest firing 2/4/2027|L1 §1|cat|"Thu 2027-02-04. Thu 2027-01-28 only if the week ended Dec 19 is revised low enough to count"|⚠️ condition dropped; add "(1/28 only if 12/19 is revised to 174,000 or less)"|
|24|(line 1723)|DOCKET.tsv:1723|sed -n 1723p|the LABOR row, RESOLVED 12/23|✅|
|25|First Russian ceasefire window runs 16:01 ET 12/23 to 16:01 ET 12/25 (YURI's conversion)|Y §1|cat|agrees|✅|
|26|12/24 and 12/25 are the Moscow dates|Y §1|cat|window reports are 12/24 and 12/25; Moscow dates|✅|
|27|Conditional order naming no energy site, refinery or port|Y §1; AGENTS/YURI/research/2026-12-23_catch-up-first-window-and-wq952.md:24|cat; grep|"takes effect if Ukraine keeps to it"; "Refineries, ports, power plants: still named by nobody on the pages read"|✅|
|28|Thu 12/24: stocks close 13:00 ET; dealer positions (claims and window removed)|HB diff|git diff|consistent with 3, 4. No other HB line still places claims or the window on 12/24 (grep -P)|✅|

## Own check: unchanged lines against the new text
| # | Claim | Artifact | Command | Observed | Verdict / change |
|---|---|---|---|---|---|
|29|Channel 2 claims line still current|HB:11|grep -noiP 'claims...' HEARTBEAT.md|HB:11 "Claims 181,000 [w/e 12/12] with Texas filings short" while HB:46 reports w/e 12/19; same figure, so a reader may take 12/12 as latest or confuse the two weeks. Dated, so not false|⚠️ point HB:11 to w/e 12/19, or "(12/19 week: calendar)"|

Not checked: anything outside the diff beyond the cross-reference grep. PROME/state/CALENDAR.md not audited.

COUNT: wrong 2 / weak 4 / agree 23
