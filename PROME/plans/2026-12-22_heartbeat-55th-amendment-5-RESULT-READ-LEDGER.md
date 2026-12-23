# HEARTBEAT amendment 5 - result read ledger (2026-12-22, independent reader, read-only)
Counts: 0 wrong / 5 weak / 18 agree.
Line numbers: "HB Ln" = line of `fold -w 170 -s HEARTBEAT.md`; the file itself has 66 lines.
Sources: NOTE = AGENTS/LIQUID/research/2026-12-22_follow-up/NOTE.md; PKT = PROME/inbox/processed/2026-12-22_from-LIQUID_follow-up-corrections-year-end-coverage.md; WQ = PROME/WILL_QUEUE.md; REC = PROME/plans/2026-12-22_heartbeat-55th-amendment-5-RECORD.md.

## Changed claims
| # | New text (HB) | Source text | Grade |
|---|---|---|---|
| 1 | L51 "LIQUID graded the 12/21 cells [12/22 evening]: no gate changed state." | PKT item 1 "the 12/21 cells are graded (HY 357, no gate changed state)"; commit 708a619926; LIQUID STATUS l.2 "no gate changed state" (20:56 ET) | agree |
| 2 | L51-52 "HY at 400 or wider by the 12/30 cell: about 5%" | NOTE s1 "My stated odds / about 12% / about 5%"; PKT item 1 | agree |
| 3 | L52 "a rough judgment, plausibly 2% to 8%" | NOTE s1 "Read 5% as a rough judgment, plausibly 2% to 8%." | agree |
| 4 | L52 "(LIQUID 12/22 evening, unscored; was about 12% on 12/18" | NOTE table header "12/18 forecast: from 371 [12/17]"; stamp 21:42 ET 12/22 | agree |
| 5 | L52-53 "its registered LIQ-08 stays at 10%" | NOTE s1 "LIQ-08 stays as registered (10%)"; HB L103 "LIQ-08 needs HY 400 by 12/30" | agree |
| 6 | L53-54 "By LIQUID's model ... about 8 to 19 bp and CCC about 60 to 230 bp ... an illustrative range from assumed spread caps, not bounds" | NOTE s2 "outputs of assumed spread caps on SPHY holdings of 12/17 ... They are not bounds and not ICE's option-adjusted spread." | agree (see W2) |
| 7 | L54 "(the index provider's treatment is unknown)" | NOTE s2 "ICE's treatment of defaulted bonds, other entrants and rating moves, and 12/31 prices are unknown." | weak, W2 |
| 8 | L121 "a D.R. Horton put spread, NOT approved (row 958, open; TERRY: WAIT)" | WQ OPEN l.60 row 958 "NOT fired and NO ORDER EXISTS"; "TERRY ... recommends WAIT" | agree |
| 9 | L121-122 "SMH put spread, REJECTED by Will (row 959 RULED B, 12/22; no order existed" | WQ l.73 "RULED B, THE CARD IS REJECTED (Will ... 12/22 ...)"; "NOT fired and NO ORDER EXISTED" | agree |
| 10 | L122 "first condition ... was NOT MET; TERRY: PASS, was WAIT" | WQ l.73 "first condition NOT MET"; "TERRY's own change from WAIT to PASS at 16:51 ET" | agree |
| 11 | L130 "four OPEN with Will: 958 ..., 951 ... by 12/31, 955 ... by 1/4/2027, 956" | WQ § OPEN rows 951, 955, 956, 958 | agree |
| 12 | L131 "hands: 941 (PJM key), 728, 858" | WQ § OPEN rows 941, 728, 858 (type HANDS) | agree |
| 13 | L131-132 "Ruled 12/22: 952 A, 953 A, 954 B, 957 A, 959 B, 960 A (in VIOLET's window), 961 B." | WQ § RECENTLY DONE: 952 A, 953 A, 954 B, 957 A, 959 B, 960 "RULED A ... in VIOLET's window", 961 "RULED B". No other 12/22 row found | agree |
| 14 | L182 Skip: "LIQUID's grade of the 12/21 cells" removed | as claim 1 | agree (see W3) |
| 15 | L9 "5 (2026-12-22 22:06 ET, `date` ... a BOUNDED CORRECTION" | `date` during read: Tue Dec 22 22:06:53 EST 2026 | agree |
| 16 | L10 "per LIQUID's 21:42 ET note (the 12/21 cells graded, the odds of 400, the January range)" | NOTE stamp 21:42; NOTE s1, s2. The grading statement is in PKT item 1 (also 21:42), not in the NOTE | weak, W4 |
| 17 | L11 "per rulings 959 B, 960 A and 961 B" | WQ rows 959, 960, 961 | agree |
| 18 | L11 record pointer | file exists (untracked at read time, so it must be in the same commit) | agree |

## Own checks
| Check | Result | Grade |
|---|---|---|
| Scope: line diff before/after, `git diff --stat` | 5 lines changed (amendment chain, Credit, Cards, Open decisions, Skip); Kill-on-sight untouched; nothing else dropped | agree |
| Read cap: measure.py | 23,596 B, under 32,550 | agree |
| Open/ruled counts rebuilt from WQ, not from the record | match (claims 11-13) | (counted above) |
| Page search for 12%, 959, "two cards", "NOT approved", cheap-tail / VIOLET alert, LIQUID grade state | no surviving "12%" for 400; no surviving "five OPEN"; no VIOLET-alert sentence colliding; one item at HB L23 (W1) | see W1 |
| Page search for other uses of the changed January figure | HB L69 (W5) | see W5 |
| LIQUID STATUS against other LIQUID statements on the page | HB L84 (W5 note) | - |

## Weak findings
W1. Summary still groups the rejected card with the open one. HB L23: "TERRY: two cards, NOT fired, NOT approved (rows 958, 959)." against HB L121-122: "an SMH put spread, REJECTED by Will (row 959 RULED B, 12/22...". Not literally false, but a reader of the top summary would take 959 as still awaiting a decision. One-line fix: "(958 open; 959 rejected)".

W2. January caveat is slightly trimmed. New (L53-54): "illustrative range from assumed spread caps, not bounds (the index provider's treatment is unknown)". Source NOTE s2 also says "not ICE's option-adjusted spread", that the basis is SPHY holdings of 12/17, and that 12/31 prices are unknown. "Treatment" of what is not said. One-line fix: "(not ICE's spread calculation; its treatment of defaulted bonds and 12/31 prices unknown)".

W3. The Skip list is headed "Unposted or pending at amendment 4 (evening Tue 12/22)" (L182). LIQUID's grade was pending at amendment 4, so deleting it edits a dated snapshot under its old label; the same sentence still lists other items as of amendment 4, not re-read at 5.

W4. Attribution: the chain credits "the 12/21 cells graded" to LIQUID's "note"; the NOTE file does not say it, the 21:42 packet (and commit 708a619926) does. REC row 1 cites the right place.

W5. Pre-existing, outside the edit, for information. HB L69 "from the 1/04 cell, LIQUID's 8 to 19 bp index-exit effect is added back first" now sits beside "illustrative range ... not bounds" and gives no value within the range to add back. Also HB L84 "LIQUID's latest line is dated 12/21" whereas LIQUID STATUS l.2/l.18 and commit 708a619926 show its funding line re-dated 12/22 (not re-read under this bounded correction; different subject from the changed sentence).
