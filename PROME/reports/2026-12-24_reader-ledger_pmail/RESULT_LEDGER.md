# Reader's ledger: PMAIL follow-ups (R1.1 to R5.5), 2026-12-24

Everything marked RAN was executed by this reader; READ means judged from the code only. Scripts are in this folder: `cases.py` (about 95 action-test cases, old against new), `live.py`, `live2.py`, `x.py`, `y.py` (live tree, read-only), `tree.py` (scratch mail tree). The old action test is HEAD's own file with `known_desks` pointed at the real repository (a copy in /tmp would otherwise know only PROME).

## Findings and checks

| # | Grade | Condition | Input | Observed | Expected | Smallest fix |
|---|---|---|---|---|---|---|
| 1 | **WRONG**, consequential for `--action` history; not for the boot line today (all filed) | R1.1, R1.3 ("never silent") | RAN, live: 414 delivery-log rows, line 1641 (stamp `2026-08-15T02:3xZ`) through 2867 (`2026-09-14T23:2xZ`), have a stamp that does not parse. `load_delivery` drops the whole row, role included | 411 filed lane files have a log row that is ignored. 383 of them show NO role: the log says ACTION for 120 and INFO for 263. No message. The author's report puts 414 filed signal cards under "no log row"; 408 of those do have a row, dropped by the loader (6 truly have none) | the log's role, or at least a line saying rows were skipped | R1.2 requires `load_delivery` and the build may not edit it, so PROME must decide: let the loader keep the role when the stamp is bad, or print "414 log rows skipped". At minimum correct the report |
| 2 | **WRONG**, consequential (adds an ACTION to a desk told "none"; feeds the aged count). No live case | L7 as narrowed by Amendment 1 (only a later `ACTION <NAMES>:`), R4.3 | RAN: `ACTION BOND: none. See the ACTION TERRY line below: it is for them`, BOND's inbox. Also `ACTION BOND: none required; ACTION TERRY at next session: tradeability read`, BOND's inbox | ACTION for BOND (HEAD: not). R4.2's doubt rule is applied to mid-line text, so it counts for every desk. The report's reading 7 declares this shape | not ACTION for BOND | for a LATER label, count only when the desk is named in it; doubt does not count. (The added test `ACTION SAM and all desks` as a later label would then need its own exception) |
| 3 | **WRONG**, consequential but small (over-count). No live case | R5.2 with R4.1 | RAN: `**ASK PROME (ref: L12):** none`, PROME's inbox | ACTION. The colon inside the remark is taken as the label's end, so the rest reads `L12):** none` | not ACTION. The both-ways reading exists to protect asks HEAD already saw; the ASK form has none to protect | for the ASK form use only the bracket-aware reading when it finds a colon. Declared in the report (R5 reading 1) |
| 4 | **WRONG**, cosmetic today (0 of 637 live groups affected) | R2.2 as amended | RAN: one file name in two inboxes, subjects `SAM: spread +5%` and `HAWK: spread -5%` | merged, no `subjects differ` mark: punctuation and signs are dropped along with desk names | marked: the lines differ beyond desk names | compare with desk names removed but signs kept. Declared in the report (reading 6) |
| 5 | WEAK | R4.2 against L2 | RAN: `ACTION PROME by Friday: re-date the row`, `ACTION PROME 12/29: …`, BOND's inbox | ACTION in every inbox holding a copy (HEAD: not) | R4.2's letter allows it; L2 would say not. Declared, no live case | none, or treat dates and "by <day>" as remarks |
| 6 | WEAK | R5.3 | RAN: `**ASK HAWK, at your next session:** …` in SAM's inbox; `ASK 1 (SAM): x` in HAWK's; `ASK OF TERRY: read` and `ASK TO TERRY: read` in PROME's | ACTION for the desk not asked | "any doubt counts" covers these; the numbered form and OF/TO name one known desk only. `ASK OF/TO` in capitals is not declared | add OF and TO to the joiners; skip a leading number |
| 7 | WEAK (loses a request) | R5.1, R5.3; unstated in the contract | RAN: `ASK SAM: none; ASK TERRY: read` · `ASK SAM: none; ACTION TERRY: read` · `ACTION BOND: none; ASK TERRY: read it`, all in TERRY's inbox | not ACTION, as in HEAD | TERRY is asked. Declared (R5 reading 4). 0 live lines found | none now; keep declared |
| 8 | WEAK (loses a request) | R4.3 | RAN: `ACTION BOND: none; ACTION ALL DESKS: re-check`, TERRY's inbox | not ACTION, as in HEAD | arguable: ALL DESKS are not names. Declared (reading 7) | none; keep declared |
| 9 | WEAK (loses a request) | R4.1 | RAN: unclosed bracket, `ACTION SAM (note: urgent, HAWK: re-read`, HAWK's inbox | not ACTION, as in HEAD | doubt would count. Covered by an author test, not listed among the report's readings | on an unclosed bracket, count when the desk's name appears later in the line |
| 10 | WEAK | R5.1, R5.2 | RAN: `ASK 101.5 vs BID 101.2 at 16:00: spread 30c`; `ASK-SIDE liquidity thinned: spreads 4bp`; `**ASK** none. Source: Reuters`; `ASK — none. Details: below`; `ASK: no ask` | all ACTION | not requests. No live case of the price, hyphen or dash-none shapes | declare; optionally refuse `ASK-` and test the label's own opening for a no-ask word |
| 11 | WEAK, older than this change | R5.1 "first 4,000 bytes" | RAN: 2,100 em dashes, then `ASK SAM: do` at byte 6,305 | the boot line counts it (reads 8,000 bytes) and `pmail` shows no role (reads 6,000): the limit is 4,000 CHARACTERS | one answer. 0 live files differ | read the same number of bytes in both |
| 12 | WEAK | R3.1, R3.2 | RAN: a desk folder with one unreadable subfolder listed before `board/` | `board_cards` returns None: the loop stops and the board log that exists is reported as not found | skip that folder, go on | put the try inside the loop |
| 13 | WEAK | R1.1 | RAN, live: 5 log rows have `processed/` in their own path, so never match. 1 shows a different role: BRENT `SIG-W-20260803-001-…` (log ACTION, shown none) | the text's role | the letter of R1.1 is met | strip `processed/` from log keys too |
| 14 | WEAK | R1.1 | RAN: a log holding only its header; a log role `CC` | text role, no message | acceptable; the role case is declared (reading 5), and no other role exists live | none |
| 15 | WEAK, older than this change | R3.4 | RAN: a tab in a FILE NAME, `--tsv` | that row has 10 columns, not 9 | 9 | replace tabs in the path as in the subject |
| 16 | AGREE | R4.4 | RAN: old against new on 23,991 live files at 4,000, 6,000 and 8,000 bytes | 0 lost; 388 gained, 385 filed, 3 unfiled | as claimed | |
| 17 | AGREE | R4.4 | RAN: all my cases; READ: each old "yes" path is still a "yes" path in the new code (same first reading, then only additions) | 0 lost | none lost | |
| 18 | AGREE | R4.1 | RAN: `(note: urgent)`, `(at 16:00)`, `[ref: L12]`, nested, two remarks, each before a later name | named desks ACTION, BOND not | same | |
| 19 | AGREE | R4.2 | RAN: both contract lines, and `ACTION SAM and all desks: none` | ACTION; the "none" is not | same | |
| 20 | AGREE | R4.3 | RAN: contract line, bold, heading, three labels, bracketed later label, both none; the live HANS file | right for each | same | |
| 21 | AGREE | L7 | RAN: quote, bullet, mid-sentence on a line not starting with ACTION | not ACTION | same | |
| 22 | AGREE | R5.1 | RAN: `**ASK:**`, `ASK:`, `ASK PROME:`, `**ASK 1:**`, `ASK — PROME:`, `## ASKS:`, the long HAWK label, `**ASK:**` alone; not ASKED, ASKING, Ask, TASK, `ASK_LIST` | right for each | same | |
| 23 | AGREE | R5.2 | RAN: the four contract forms, and `(by 16:00): none` | not ACTION | same | |
| 24 | AGREE | R5.3 | RAN: `**ASK (TERRY):**`, `**ASK TERRY:**` in TERRY's and PROME's | TERRY only | same | |
| 25 | AGREE | R5.4 | RAN: ASK in a lane file; ACTION none plus ASK on the next line; Windows line endings | not; ACTION; ACTION | same | |
| 26 | AGREE | odd input | RAN: empty, `ACTION` alone, `ASK::::`, 5,000 characters, 5,000 colons, 4,900 open brackets | no crash | same | |
| 27 | AGREE | speed | RAN: worst of 8 shapes, 400 later labels on one line | 0.38 s (HEAD's own worst here: 0.20 s) | not visibly long | |
| 28 | AGREE | R1.1 | RAN: log key without `processed/`; file unfiled, filed below the lane, filed above the lane; later row wins; lower-case role | log's role each time | same | |
| 29 | AGREE | R1.3 | RAN: log missing, empty, wrong columns, BOM before the header | one line said; `--tsv` on stderr | same | |
| 30 | AGREE | R2.1 to R2.4 | RAN: merged rows in `sent`, `search`; `subjects differ` on `rule` / `other rule`; `+2 more: --copies`; header counts | right | same | |
| 31 | AGREE | R3.1 to R3.3 | RAN: logged card, archive folder ignored, longer id not matched, `--unlogged`, stats | right | same | |
| 32 | AGREE | R3.4 | RAN: legend on each non-empty listing and on `stats`; live `--tsv --limit 0`: 23,976 lines, all 9 columns | right | same | |
| 33 | AGREE | R3.5 | RAN: new 5.4, 5.0, 4.9 s; old 3.6, 3.6, 3.8 s | about 39 percent slower | under double | |
| 34 | AGREE | read-only | RAN: hash of names, times and contents of the scratch tree across 13 listings and 4 TSV runs | unchanged | same | |
| 35 | AGREE | tests | RAN: the author's three suites; READ: the test diff | 65 passed; exactly three existing assertions changed, as listed in the report | same | |
| 36 | AGREE | R4.5, R5.5, R2.5, R3.6 | RAN: own count of the gains, of the 221 of 637 marks and of the aged counts; the author's footprint script for the rest | CATO 17 to 18, RAV 1 to 2, no other desk; other figures match | same | |

## Verdict per condition

| Condition | Verdict | Note |
|---|---|---|
| R1.1 | NOT MET | row 1; met for every row the loader keeps |
| R1.2 | MET | READ, and the author's test |
| R1.3 | MET for an unreadable log | rows the loader drops are silent (row 1) |
| R1.4 | MET | RAN through the author's test; READ |
| R1.5 | MET, one line wrong | "no log row" is really "row dropped" for 408 of 414 signal cards |
| R2.1 | MET | |
| R2.2 (amended) | NOT MET by its letter | row 4; no live case |
| R2.3 | MET | |
| R2.4 | MET | |
| R2.5 (amended) | MET | 221 of 637 confirmed |
| R3.1 | MET | row 12 is an edge |
| R3.2 | MET | row 12 is an edge |
| R3.3 | MET | |
| R3.4 | MET | row 15 is an edge |
| R3.5 | MET | |
| R3.6 | MET | from the author's script, run again |
| R4.1 | MET | row 9 is an edge |
| R4.2 | MET | row 5 |
| R4.3 | NOT MET at the edge | contract lines right; row 2 goes past the exception |
| R4.4 | MET on "nothing lost"; L7 NOT MET at the edge | row 2 |
| R4.5 | MET | |
| R4.6 | MET | from the author's script, run again |
| R5.1 | MET | rows 10 and 11 |
| R5.2 | NOT MET at the edge | row 3; the contract's own forms are right |
| R5.3 | MET | row 6 |
| R5.4 | MET | |
| R5.5 | MET | 387 plus R4.3's one is my 388 |
