# HEARTBEAT fifty-second re-base: plan and source record (D:L1616)

**Written:** 2026-12-11 17:45 EST (`date`), by the PROME staff writer for D:L1616 (session prome-5b, context 5e0aca56, desktop; runtime Claude Code, Opus 5.5). Brief: `/tmp/claude-1000/s/710531840602/scratchpad/hb52/WRITER_BRIEF.md`, read whole at 17:33:45 ET.
**State:** three files written under `PROME/plans/`; nothing else was edited; no git operation run (read-only `git log` / `git show` only). PROME installs, reads and commits.

| File | Role |
|---|---|
| `PROME/plans/2026-12-11_heartbeat-52nd-rebase-CANDIDATE.md` | Full replacement text of `HEARTBEAT.md` |
| `PROME/plans/2026-12-11_heartbeat-52nd-KOS18-DEMOTED.md` | Cold §KOS.18 (demoted entries verbatim) and §KOS.18-H, for `PROME/HEARTBEAT_COLD.md` |
| `PROME/plans/2026-12-11_heartbeat-52nd-rebase-PLAN.md` | This record |

Scratch scripts (not repository files): `split_kos.py`, `kos_classes.py`, `content52.py`, `content52b.py`, `henry_slot.py`, `assemble52.py`, `write_demoted.py`, `audit_kos.py`, `figcheck.py`, `write_plan.py` in `/tmp/claude-1000/s/710531840602/scratchpad/hb52/`.

## Invariants

| # | Invariant | How met |
|---|---|---|
| 1 | Every level dated, with its basis | Each level carries `[date]` and a basis word (FRED, Treasury par, vendor bar, vendor tick, settle-window proxy, DTCC PROVISIONAL, Cboe History) and the owner desk; the dashboard has a Basis column |
| 2 | FRED, vendor and DTCC never mixed; vendor futures bars not settlements; intraday and after-hours not closes | Base line states the three kinds; Brent 84.7712 is labelled a settle-window proxy; gold $3,754.20 a vendor last trade, not the settle; S&P 7,029.13 and Principal −3.74 labelled intraday; VIX 23.25 a vendor tick; ZQG27 futures-implied odds labelled vendor last trades |
| 3 | No regrade; grades cited to owner and date; synthesis only under Central judgment; odds registered or unscored as the owner says | Every grade names its desk (HENRY, REGINALD, VIOLET, TERRY, KREW, QUBE, BROCK, ZHAO, MIDAS, OSPREY); odds carry registered (REG-39, QUB-06, VULCAN-195) or unscored (LIQUID, REGINALD, BROCK, ZHAO, VIOLET, FALCON); KREW's 30% is marked as relayed by TERRY |
| 4 | A channel not refreshed since the last base says so, with the date | SAM (not refreshed since 12/09; USD/JPY not graded); CREED (since 12/08 or earlier); HAWK's shutdown figure dated 12/10 |
| 5 | Sourcing weakness survives | UNVERIFIED / NOT ESTABLISHED / INFERRED / PROVISIONAL / one outlet's page / search summary / vendor only / unscored kept in the text and listed in Skip |
| 6 | No kill line dropped silently; script proves conservation | `audit_kos.py` result below; §KOS.18 and §KOS.18-H in the DEMOTED file |
| 7 | Card states from owner records only; no expiry or sell-or-roll reminder | Card states from TERRY's 12/10 and 12/11 memos, `PROME/GATES.tsv`, `PROME/WILL_QUEUE.md`; Will's held options appear nowhere; TERRY's and REGINALD's mentions of them left out |
| 8 | Book line pasted whole from the tool by the assembler | `assemble52.py` runs `python3 PROME/tools/will_brief.py --book-line`, asserts exactly one non-empty line and inserts it unedited |
| 9 | Kernel, Pointers, Cadence byte for byte except §KOS.17 → §KOS.18; banner and Pointers say "§KOS through §KOS.18"; heading list unchanged | The assembler slices the three sections from the live file, makes the one replacement in Pointers and in the banner (each asserted to occur exactly once), asserts each section occurs once in the output and the heading list equals the live file's |
| 10 | Every correction to the 51st base named where it sits | Two, each opening "Correction to the 51st base:" (channel 2 and channel 7); listed below |
| 11 | No figure about the candidate's own size; no to-the-minute self-stamp | The candidate carries only the base line's date; sizes are in this record, from `measure.py` |

## Sources and read depth

All under `PROME/inbox/processed/` unless named otherwise. Times are ET 12/11.

| Source | Depth | Read at |
|---|---|---|
| 12/11 desk memos (28 files at 17:35): HENRY kre-yellow (11:2x), REGINALD after-close (16:46), LIQUID ×2 (11:27, 16:09), TERRY close-grades and wq898 (17:03), BRENT, VIOLET, MIDAS, FALCON, OZK, ORACLE, BOND, BROCK, OSPREY, ZHAO, HOMER, OTTO, AEOLUS, CYPHER, SHADE, QUBE (16:04) | WHOLE | 17:33 to 17:35 |
| DAEDALUS ×2, WALTER reattestation, TERRY wq896-fix-addendum, TERRY entry-proposal-v2, TERRY entry-rules-cost-audit | PART (head and COMPLETION) | 17:34 |
| HENRY post-close `2026-12-11_from-HENRY_post-close-kre-orange-spx-red.md` (file time 17:40; memo `date` 17:36 ET) | WHOLE | 17:41:15 |
| 12/10 desk memos (64 files): RESULT lines all; WHOLE for BRENT night 13, QUBE, KREW, HAWK ×2, VIOLET, TERRY close grades; GIBBS head; HENRY grep | PART / WHOLE as named | 17:34 to 17:35 |
| 12/09 BROCK and HENRY memos | grep for two figures (neocloud odds history; HEN-63 Brier 0.09) | 17:36 to 17:37 |
| ANVIL 12/10 Robinhood reconcile memo; `git log` of `FORGE/STATUS.md` (c3cf663f88, 0772611286) | head; log | 17:37 |
| WALTER BOARD cards SIG-W-20261211-005, 007, 009, 010, 013 | PART | 17:35 |
| `memory/2026-12-11.md` | WHOLE (written 17:10) | 17:35 |
| `memory/2026-12-10.md` | grep | 17:35 |
| PROME dashboard pull `PROME/plans/2026-12-11_heartbeat-52nd-dashboard-pull.txt` | WHOLE (pulled 17:31:36) | 17:35 |
| `python3 PROME/tools/will_brief.py --book-line` | run at 17:34:44 and again by the assembler | 17:44 |
| `FORGE/STATUS.md` | header | 17:35 |
| `PROME/WILL_QUEUE.md` (OPEN and RECENTLY DONE; "last reconciled 17:07 ET") | PART | 17:35 |
| `PROME/GATES.tsv` state cells for the rows named on the page | PART | 17:35 |
| `PROME/DOCKET.tsv` lines 228, 247, 1282, 1303, 1420, 1446, 1497, 1498, 1501, 1507, 1514, 1516, 1549, 1574, 1580, 1585, 1597, 1598, 1604, 1607, 1610, 1612 to 1625; grep for BND-36 and Hillcore | PART | 17:35 to 17:42 |
| `PROME/state/CALENDAR.md` 12/11 to 12/31 | PART (re-checked 17:42 for 12/14 to 12/18) | 17:35, 17:42 |
| `HEARTBEAT.md` (51st base plus amendment 1) | WHOLE | 17:33; re-measured 17:43, unchanged (crc32 2643961979) |
| 51st plan `PROME/plans/2026-12-09_heartbeat-51st-rebase-PLAN.md`; 51st KOS17 file | WHOLE; shape | 17:34 |
| `PROME/inbox/` (top level) | listing | 17:35:27 (empty); 17:38:46 (one new file: `2026-12-11_from-DAEDALUS_row900-card-design-notes.md`, read head, design notes on row 900 for PROME, no market content, not used); at finish, below |

**Files that changed under me:** HENRY's post-close memo arrived (17:40) after my first inbox check; it was read whole and used. The DAEDALUS row-900 notes arrived at the top-level inbox at 17:38. `AGENTS/WALTER/LAST_COMPLETION.md` showed modified in `git status` at 17:43 (WALTER's, not read, not used). `HEARTBEAT.md` did not change.

**Rewind check (PROME notice: tree rewound to about 14:46 ET between 17:40:43 and 17:40:48 ET, then restored):** re-listed at 17:45:56 ET. `PROME/inbox/processed/2026-12-11_*` now holds 30 files: the 28 worked from at 17:35, plus HENRY's post-close memo and the DAEDALUS row-900 notes (filed from the top-level inbox). `2026-12-10_*` holds 64, as worked from. Nothing is missing and nothing unexpected is present. Thirteen 12/11 memos carry a restored file time of 17:40:43 to 17:40:48. `git status` shows no difference from HEAD (db08e67000) for `PROME/inbox/`, `HEARTBEAT.md`, GATES, WILL_QUEUE, DOCKET, CALENDAR, `FORGE/STATUS.md` or `memory/2026-12-11.md`. `HEARTBEAT.md` is unchanged (crc32 2643961979). My only read inside that minute was a command at 17:40:42 that measured my own candidate and listed the top-level inbox, which showed it empty. No source memo was read in the window. HENRY's post-close memo was read at 17:41:15, after the restore; it matches its commit b8600c8a4c (clean status). After the restore, the figure check and the kill audit were re-run at 17:46 against the restored files with the same results: no figure missing, 0 failures. Nothing differed.

**Inbox at finish:** `PROME/inbox/` top level: (no files).

## Corrections to the fifty-first base

1. **Channel 2 and Central judgment:** the 51st carried "about 60 net (HENRY's inference)" for the January futures odds. HENRY's own 12/10 memo (item 4) corrects its 12/09 futures reading to about 69 and 78; HENRY now reads about 76%. Named in channel 2.
2. **Channel 7:** the 51st carried KREW THESIS v8 "under $60 16%". KREW's 12/10 memo (RC-10) says v8 broke its own match rule and by the rule was 13%. Named in channel 7.

## Items replaced without a correction label (overtaken by events, true when written)

- "No reserve-purchase restart" (LIQUID 12/09): the Desk announced purchases on 12/11 (LIQUID 16:09).
- VIX 12/09 at 20.73 or 21.08: settled 20.73 on Cboe History (VIOLET 12/10).
- Ghawar night-12 test: night 12 and night 13 read ELEVATED (BRENT 12/10).
- Senate "no vote" (22:27Z 12/09): cloture vote held 12/11 (WALTER card 013; HAWK 12/10).
- HAWK lapse odds 30% → about 20% (HAWK 12/10).
- Cable One silence: the 8-K of 12/11 (BROCK).
- Final capital-rule date: posted 12/10 (GIBBS).
- Northern Trust attribution: left on the cold list as written (demoted [24]), no new evidence.
- QUBE odds v2 → THESIS v3; HEN-66 0.55 → 0.42 (HENRY, scored 0.40); KRW-01 resolved HIT.
- CoreWeave card (LAPSED), QQQ card (NOT TRIGGERED 12/10, 12/11), Fed card (VOID, row 885).
- Book caveat "no newer export": the Robinhood section was reconciled to Will's 12/10 card (ANVIL, c3cf663f88); Fidelity is still 12/02. Reworded without naming any position.
- The 51st dashboard's 12/08 to 12/09 levels.

## Residue carried from the 51st plan

| Item (51st plan Declared residue, plan read, result read) | State at this cut |
|---|---|
| Channel paragraphs over the ≤600 B target | STILL OPEN: every channel paragraph still exceeds the target (checked by script; not reported as figures, since only `measure.py` gives byte receipts, and it measures files) |
| No blind read | STILL OPEN for this cut: PROME's plan read and result read are pending |
| Snapshot path cited before it exists | 12/09 snapshot now exists (`PROME/archive/HEARTBEAT_PREREBASE_SNAPSHOT_2026-12-09.md`): Resolved. The new base cites `..._2026-12-11.md`, which does not exist yet: STILL OPEN until PROME creates it at install |
| VX-BND-02 "at 4", REG-T-04 "exit run 0", REG-T-02 "run 0 of 3" carried from the 50th | Resolved: each re-read at its owner on 12/11 (BOND: stays 4; REGINALD: REG-T-04 FIRED exit run 0; REG-T-02 FIRED, run 0 of 3) |
| Figure scripts match strings only | STILL OPEN (same method this cut; see Declared residue) |
| Row 870 ruling time 11:09 (DOCKET) vs 11:11 (WILL_QUEUE) | STILL OPEN: not re-read; row 870 is not on this page |
| D:L1446 titled "NIGHTS 7 AND 8" | STILL OPEN: `PROME/state/CALENDAR.md` still shows that title on 12/11 (DOCKET is PROME's to retitle) |
| `0772611286` not marked as a commit | Resolved: the Book caveat now says "commit 0772611286" and names c3cf663f88 |
| Two clocks for the 1,211 print | Resolved by events: 1,211 is no longer the latest; the reworded entry [6] names 1,192 clean [12/10] |
| Channel 7's CORAL omission | STILL OPEN: CORAL's 12/10 note (flood about 6,400 homes, about $0.4B) is left out for size; AEOLUS carries the Florida line |
| REG-38, REG-T-0x, VX-BND-02 are desk-ledger ids, unexplained | STILL OPEN |
| Plan read 1: Oracle "points" / "coupon" split | Resolved by removal: no Oracle spread figure on this page |
| Plan read 2: Kernel "DOCKET L247" pointer (Gate C chain is at L228) | STILL OPEN: the Kernel section is carried byte for byte (invariant 9). L247 is the Kernel projection vocabulary row; L228 the Gate C C7 chain. A pointer change needs PROME's word outside this re-base |
| Plan read 3: "HEN-63 Brier 0.09" not found | Resolved: HENRY 12/09 memo, line 11, "RESOLVED-HIT, Brier 0.09" |
| Plan read 4: "carried two kill figures" wording | Resolved by removal: the wording is not in this base |
| Plan read 5: retiring [30] at 4.375 | Resolved: that was the 51st's own disposition, recorded in §KOS.17-H; not touched |
| Plan read 6: "4.125 in September" not re-read | Resolved by removal: not on this page |
| Plan read 7: dashboard SOFR−IORB +1 vs SOFR99−IORB +9; 3.91 not found | Resolved: the dashboard now shows SOFR−IORB 0 bp [12/10] (FRED via LIQUID, REGINALD and the pull); SOFR99−IORB +8 bp [12/10] appears only in the -079 line, labelled; 3.91 is not on the page |
| Plan read 8: CoreWeave "last triggering close 12/10" vs GATES "through 12/11" | Resolved by events: the card LAPSED at the 12/11 close |
| Result read: a stranger must follow the pointer to cold §KOS | STILL OPEN (same structure; pointer to §KOS.18) |
| Result read: "no trade approval" lacks "may not be traded now" | STILL OPEN: the page says rows 900 and 901 are "OPEN with Will, NOT approved"; it does not add a trading instruction, which is Will's and TERRY's |
| Result read: DOCKET 1560 still says "he trades on no venue" | STILL OPEN: DOCKET is not this writer's file |

## Kill-on-sight changes

Script audit (`audit_kos.py`, run at plan write): `old 31 = keep 3 + demote 15 + retired 4 + reworded 9; new hot 23 (keep 3 + reworded 9 + new 11); fails 0`

- **Old list:** 31 entries (split of the 51st hot paragraph; each old entry asserted present in the live paragraph).
- **KEEP HOT (3):** [5] CoreWeave loan terms; [15] Tokyo intervention or rate check; [16] Hegseth memo signed.
- **DEMOTE (15), verbatim into §KOS.18:** [2], [8], [9], [10], [11], [12], [13], [18], [20], [23], [24], [26], [27], [29], [30]. Each asserted present byte for byte in the DEMOTED file and absent from the candidate.
- **RETIRED BY EVENTS (4):** [4] CoreWeave card void (card LAPSED, TERRY 12/11, GATES); [21] VIX 12/09 20.73 or 21.08 (settled 20.73, Cboe History, VIOLET 12/10); [22] KRW-01 resolved (HIT on $63.75, KREW 12/10); [25] capital-rule date (posted 12/10, GIBBS). Event and source for each in §KOS.18-H.
- **REWORDED, SAME FORCE (9):** [0], [1], [3], [6], [7], [14], [17], [19], [28]. Old and new text with the reason in §KOS.18-H; each new text asserted present in the candidate and each old text absent.
- **NEW (11):** Principal outage length; the bank fall as a credit or funding event; the Desk restart as proof of shortage, or "no restart"; rows 900 and 901 as approved; Brent 84.7712 as a settlement, or the $85 lapse as a break; Vanke in default; the war-powers resolution as law; the Nasdaq-100 list or Anthropic's inclusion; a Russian or Ukrainian ceasefire confirmation; the 12/11 gold pass as releasing the $4,050 hold; the S&P red or KRE orange line as fired on 12/11.
- **Conservation:** 31 = 3 + 15 + 4 + 9. New hot list 23 = 3 kept + 9 reworded + 11 new.
- [13] ($118.0B guarantees) was first planned KEEP and moved to DEMOTE for size; channel 6 still states "guarantees $118.0B, none paid".

## Conflicts

| Between | What each says | How the page words it |
|---|---|---|
| VIOLET vs REGINALD | "Credit joined" (the HY index) vs "no bank-credit leg" (bank preferreds +0.20%) | Central: two different measures, as REGINALD itself notes |
| REGINALD vs KREW (KRE under $60 by 12/31) | REGINALD about 25% (unscored); KREW 20% (v9, 12/10), 30% (v10, as TERRY relays it 12/11; no KREW memo seen) | Central: REGINALD about 25% against KREW 30% (view v10, as TERRY relays it; unscored) |
| January hike odds | Kalshi 66, Polymarket 67.5 (10:15 ET); futures about 76% (vendor last trades); HENRY 0.42 discretionary | Central and channel 2, each labelled |
| Shutdown by 12/12 | Kalshi 8, Polymarket 6.1 (ORACLE) vs HAWK about 20% (12/10) | Channel 2, each dated |
| S&P 500 12/11 change | HENRY +0.28% (7,066.17) vs REGINALD +0.25% | Page uses HENRY (the index line's owner), vendor bar, PROVISIONAL until FRED |
| S&P 500 12/10 change | LIQUID −2.91% (7,258.07 to 7,046.57); HENRY −2.92% | Page uses −2.91%, which the two closes give |
| KRE 12/11 close | $62.54 vendor bar vs $62.52 Nasdaq official | Both shown; REG-T-01 distance $2.54 (REGINALD, vendor) and red 2.52 away (HENRY, Nasdaq), each with its owner |
| VIX 12/11 | 23.25 (VIOLET vendor tick; the pull) vs 23.51 (LIQUID at 16:05 ET, before the settle) | Page uses 23.25, labelled a vendor tick; 23.51 left out |
| Brent 12/11 | 84.7712 (BRENT settle-window proxy) vs $84.49 (the pull, vendor last) | Dashboard names both, BRENT's governs |
| Vanke MTN004 | ZHAO calls it branch B (delay, not default) and records doubt on a literal reading of branch C | Page states branch B as ZHAO's; the doubt is not on the page (left out for size) |

## What could not be established

- The funding outcome: final passage and signature (D:L1507). HENRY's one search at 17:3x ET found no report of final passage.
- Ghawar night 14 (counted after about 21:35 ET, D:L1446).
- Nasdaq's annual Nasdaq-100 list (QUBE's next look about 18:30 ET; no QUBE update at finish).
- FRED's 12/11 cells (HY, SOFR, 10Y, SP500, VIXCLS; post about 12/14); Cboe History's 12/11 VIX row.
- A Brent exchange settlement for 12/11; the CoreWeave 12/11 DTCC file (about 20:15 ET); the HY weekly issuance count (BOND pending).
- The Desk's per-operation dates; Principal's restore date; the Chu trial date (OTTO: "as last set").
- OZK's own grade of the 12/11 close ($43.86 per REGINALD and the pull, ungraded by OZK).
- SAM's read since 12/09: USD/JPY 161.37 is the dashboard pull only.
- ICE's October First Look; a Car-Mart 10-Q or NT filing.
- KREW's v10 memo itself: the 30% comes only through TERRY's 12/11 memo.
- A Cboe settle stamp for the 12/11 VIX (HENRY: unreadable).

## Lines left out

Left out for size or because they do not change the regime read; each stays at its owner's memo.

- BRENT: the 83.74 low at 10:05 ET; F-a +3.158 crossing (Monday confirms); unregistered 12/23 view; Brent−WTI; SPR low; COT and Baker Hughes (on origin only).
- FALCON: Senate adoption before 1/3 about 10%; Iran's Hormuz ban for ships calling at Israeli ports (search summaries); FAL-09 and FAL-10 views.
- OSPREY limb 2 met and the IEA Russian output figure; Trump's 3,404 prisoner exchange; the Kyiv car bomb.
- BOND: the 30-year reopening REGISTERED CLEAN; custody and FR2004; its 10Y range view.
- LIQUID: EFFR 4.14; "none since 8/14"; "12/15 effect about nil"; year-end facility odds; LIQ-12 fresh view 25%; RRP; GATE-LIQ-076 window detail beyond the threshold line.
- LABOR claims sentence (the figure stays in the dashboard); state UI portal outages (CYPHER).
- BROCK: managers vs lenders on 12/10; North Haven; Car-Mart 10-Q not filed. DEWEY: the nine landlord guaranties.
- REGINALD: the decomposition (about 2.2 of 9.9 points explained, a sketch); KBWB; discount-window figures; REG-T-08 odds.
- GIBBS: the −3.5% and −40 bp details. CORAL: the Florida flood figure.
- SAM's 12/09 odds (yen-buying, BOJ). ZHAO: Xinhua work conference; LGFV; score; its branch-C doubt.
- Nvidia 10-Q controls and investigations sentence (guarded by demoted [10]); RED CHG-057; Applied Digital's stock move.
- VIOLET: the +30% line NOT MET; VIX3M/VIX inversion; Dec VIX future settle; VVIX. ORACLE: AI-downturn market and colour. QUBE THESIS v3 odds.
- MIDAS: gold/silver ratio 85.73, COT, copper ORANGE, LME. HOMER: LVR. FERT: "second month". OTTO, SHADE restore odds, AEOLUS AEO-18, CYPHER KEV.
- TERRY: the full 12/11 PASS list (WAL, VIX fade, AI-bubble market, Cable One), card prices and odds (rows 900 and 901 are Will's to read on their cards). All mentions of Will's held positions (TERRY, REGINALD) left out per the brief.
- The DAEDALUS row-900 design notes (process, for PROME).

## Declared residue

- **Figure check is a string match.** `figcheck.py` result: `103 sources; 286 tokens; not found: []`. A match proves some source carries the figure; it does not prove the sentence around it is right, nor that the figure came from the source named beside it. Two-digit and date tokens are weak matches.
- **Channel paragraphs** remain over the ≤600 B target (carried).
- **HENRY's S&P 12/11 grade** is PROVISIONAL on one route until FRED posts about 12/14; the page says so.
- **KREW's 30%** is relayed by TERRY; no KREW 12/11 memo was seen.
- **Kernel pointer "DOCKET L247"** carried byte for byte by rule; plan-read caution 2 of the 51st still applies.
- **Snapshot path** `PROME/archive/HEARTBEAT_PREREBASE_SNAPSHOT_2026-12-11.md` is cited and does not exist yet; PROME creates it at install.
- **The Treasury 12/11 par curve** (4.74 / 4.88 / 5.26) is HENRY's reading; BOND's 12/11 memo gave only vendor figures near 11:13 ET.
- **The calendar line** carries 51st-base items (tax date, PPI, Micron, Fermi's Hillcore deadline) not re-verified against their primary sources this cut; Lennar moved to Thu 12/17 per CALENDAR (L1516).
- **No blind read** has been run on these three files.

## Measured size

- Candidate: `PROME/plans/2026-12-11_heartbeat-52nd-rebase-CANDIDATE.md  22598 B (wc -c)  82 lines (wc -l)  crc32 4020135549  crc32-no-final-nl 1142695791`
- DEMOTED file: `PROME/plans/2026-12-11_heartbeat-52nd-KOS18-DEMOTED.md  11583 B (wc -c)  44 lines (wc -l)  crc32 195791815  crc32-no-final-nl 2134808291`
- Live `HEARTBEAT.md` before the re-base: `HEARTBEAT.md  25255 B (wc -c)  83 lines (wc -l)  crc32 2643961979  crc32-no-final-nl 1253418153`
- The page's budget is 32,550 B; the brief's ceiling for the candidate is 22,700 B (under 70%).

## Plan read, 1 of 1: result and disposition (2026-12-11 17:52 ET, `date`)

**The read.** A blind reader on Sonnet (`hb52-plan-reader-5e`), launched about 17:46 ET 12/11 after the writer's last write, given the candidate, the demoted file, this record and the owner sources; its ledger was written to the session scratchpad (`hb52/PLAN_READ_LEDGER.md`, not kept in the repository) and read by PROME. Counts: 0 errors, 12 cautions, 46 claims sampled, 34 confirmed at their sources. Card and decision states matched `PROME/GATES.tsv`, `PROME/WILL_QUEUE.md` and TERRY's 12/11 memos. Its own conservation check, by its own script: the fifty-first list splits into 31 entries, 0 it could not place (3 kept, 15 demoted verbatim, 4 retired by events, 9 reworded). `## Kernel` and `## HEARTBEAT Cadence / Ownership` identical to the live page; `## Pointers and binding limits` differs only at §KOS.17 becoming §KOS.18; the heading list is equal.

**Fixed before installation:** nothing (no error was found).

**One fact added by PROME after this read (IMPLEMENTED; the result read checks it):** WILL_QUEUE row 903 was registered at 17:49 ET 12/11, after the candidate was written. The Open-decisions bullet now lists "903 (a paper entry per WAIT card)" among the rows open with Will. Row 900's cap and terms are unchanged on TERRY's card (addendum § 8c changes no term), so the Cards bullet stands as written.

**Declared residue, twelve cautions not fixed (WQ-178; none judged able to reverse an instruction on the page):** (1) Ghawar night 14 is "about 21:30 ET" in BRENT's memo, the page says about 21:35; and the calendar lists night 15 under Sun 12/13, which is its check-by day (the count runs Saturday night); (2) core CPI +0.245% is derived from the index levels (HENRY), and the page does not say so; (3) food at home +0.648% is likewise index-derived (FERT; the published one-decimal figure was not read); (4) ORACLE's sentence that futures give a size of move, not odds, is not beside the futures figure of about 76%; (5) the cloture vote opened at 11:41 ET by one outlet and 11:50 ET by the Senate floor log on the same WALTER card; the page gives the first; (6) the fifty-first amendment's note that CoreWeave's 1,192 is 8 under TERRY's 1,200 line and inside the tool's error band is not carried (the page keeps PROVISIONAL); (7) ZHAO's recorded doubt on its branch reading (KB-ZHAO-358) is not on the page; (8) KREW's 30% reaches the page through TERRY's relay, worded there as a close under $60; no KREW v10 memo was seen; (9) `PROME/GATES.tsv` still words GATE-LIQ-076's first window as pending where LIQUID's later memo grades it NOT MET; the page follows the memo (a ledger mirror owed by PROME, its own edit); (10) DOCKET line 1446 is still titled for nights 7 and 8, with later re-dates in its tail; (11) the two pointers that did not resolve at the read (the snapshot and cold §KOS.18) are created by the installation; (12) the PPI, tax-date and Micron calendar items were carried without a fresh check.


## Result read, 1 of 1: result and disposition (2026-12-11 17:53 ET, `date`)

**The installation (about 17:51 ET 12/11).** `HEARTBEAT.md` replaced by the candidate; the fifty-first base with its amendment saved byte for byte as `PROME/archive/HEARTBEAT_PREREBASE_SNAPSHOT_2026-12-11.md`; one blank line and then the demoted file appended to the end of `PROME/HEARTBEAT_COLD.md` as §KOS.18 and §KOS.18-H. Size: `python3 PROME/tools/measure.py HEARTBEAT.md` (under the 70% stop line at the installation, by `scripts/read_cap_check.py --agent PROME`).

**The read.** A second blind reader on Sonnet (`hb52-result-reader-5e`), bounded to the installation and the one added fact; ledger at the session scratchpad (`hb52/RESULT_READ_LEDGER.md`). Counts: 0 errors, 3 cautions. Confirmed by its own commands: the installed page is identical to the candidate; the snapshot is identical to the committed old page; the committed cold file is an exact byte prefix of the new one and the bytes after it are a blank line and the demoted file, with §KOS.18 and §KOS.18-H once each; row 903 is under `## OPEN` in `PROME/WILL_QUEUE.md`, type DECISION, not ruled, and the Open-decisions bullet matches that section exactly in both directions; no §KOS.17 remains; every cited path exists; fifteen DOCKET pointers sampled land on their subjects except the Kernel pointer below; the heading list equals the snapshot's; demoted lines are absent from the page and the page says the cold list binds. Its four stranger's questions (any order or approval on rows 900 and 901; whether the S&P red line fired and on what evidence; whether the stopgap is law; the latest CoreWeave 5-year level and its firmness) were answered correctly from the page and matched the owner sources.

**Declared residue from this read (not fixed):** (1) the Kernel section's "DOCKET L247" pointer lands on a resolved Kernel vocabulary row, where a stranger needs a Gate C activation row (the reader names lines 228 or 233); the section is carried byte for byte by rule and the pointer repair is its own edit, the same caution as at the fiftieth and fifty-first bases; (2) the central judgment says "the funding vote before midnight 12/11" without the words final passage; channel 2 names it; (3) the reader's note on the wording of its own brief (the appended bytes are the demoted file's content, as intended).

**Pending at this cut, each on its own row:** the funding outcome (D:L1507), Ghawar night 14 (D:L1446) and Nasdaq's annual list (D:L1420). Each amends this base when its owner grades it.

**Reads used on this base: 2 (one plan, one result). Any further correction to the fifty-second base takes an independent read; a dated amendment from an owner grade is not a correction.**
