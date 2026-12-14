# Reader ledger: WALTER workflow review (three failure types since the 2026-11-23 ruling)

Written by an independent read-only reviewer, `date` 2026-12-13 20:48 EST (2026-12-14T01:48:54Z). Nothing in the repository was edited; nothing was fetched from the web. Ruling under review: `AGENTS/WALTER/research/2026-11-23_cato-workflow/RULING.md` (Will 14:28 ET 11/23). Tokens: VERIFIED (seen at the file), INFERRED, SEARCH-NOT-FOUND (search given), UNKNOWN.

## 1. Verdicts

| # | Failure type | Verdict | Count | Basis |
|---|---|---|---|---|
| 1 | Stale market quote given as current | RECURRED | 2 (1 on a card, 1 in chat to Will) | VERIFIED at files; the chat instance's cause is UNKNOWN (chat not on file) |
| 2 | Read or check marked done that was not done | RECURRED | 2 episodes | VERIFIED at files |
| 3 | Repeat listed as new | RECURRED | 1 | text VERIFIED; "same event" INFERRED |

No recommendation for any new checker, script or schedule is made here.

## 2. Instances

### Type 1: stale quote as current

| Date | Identifier | File and line | Quoted words | Why an instance | Caught by WALTER? | Class |
|---|---|---|---|---|---|---|
| Sun 11/29, 21:13 ET (card ts 2026-11-30T02:13:48Z) | SIG-W-20261130-007 | `BOARD/SIG-W-20261130-007-*.md` line 43 | "VIX was 26.80 at the last published close (FRED VIXCLS, 11/26) ... would not be buying index puts now" | 11/26 was Thanksgiving: a NON-SESSION bar given as the last close and used for a current rule state. Later session closes existed: 28.29 (11/25) and 23.81 (11/27 half day) | Corrected by card 20261130-008 at 02:16:43Z, 3 minutes later. **Caught by PROME** (prome-54, message 21:16 ET), not by WALTER. Card 008 line: "WALTER's own STATUS row already labelled 26.80 NON-SESSION" | stale quoting (the basis label was dropped when the figure was copied) |
| Thu 12/03, afternoon (walter-41 boot 2) | chat to Will, no card | `AGENTS/WALTER/SESSION_LOG.md` lines 251 and 287 | "told Will KRE 'has not broken $67' when it traded under $67 most of the day (corrected)" | A current-level claim about KRE that the day's prices contradicted (card 20261203-010: KRE low 66.01 at 09:45 ET) | Self-reported at the 12/04T02:14Z closeout; "corrected" in chat (time UNKNOWN) | stale quoting, INFERRED (what WALTER read before saying it is UNKNOWN) |

### Type 2: read or check marked done that was not done

| Date | Identifier | File and line | Quoted words | Why an instance | Caught by WALTER? | Class |
|---|---|---|---|---|---|---|
| Thu 12/03, 10:34 ET | SIG-W-20261203-001 (corrected by -010, COR-20261203-02); plus walter-e6's 10:44 ET scan | `BOARD/SIG-W-20261203-010-*.md` ("Why late" paragraph); `SESSION_LOG.md` lines 270, 272, 301 | "its safety-net check read VIX only and wrote 'no safety-net crossing'"; line 272: "Threshold scan 10:44 ET: no fire ... KRE 66.29 (-3.16%)" | A check recorded as complete ("no crossing", "no fire") when only one leg was read; the KRE -3% bypass line had been crossed since 09:32 ET (32 one-minute bars). The 10:44 scan had the crossing figure in its own output | Yes, by WALTER: the resumption refresh at 10:53 ET found it; LATE FLASH 010 dispatched 15:55:21Z (10:55 ET), about 81 minutes after card 001 | insufficient monitoring (partial check; the evidence was accessible) |
| Wed 12/02 (walter-b7, closeout 18:34Z) | Will's bookmark batch 2 | `SESSION_LOG.md` line 389 | "bookmark batch 2 dispositioned before images were opened (§9; Will asked; images then viewed, no card change)" | Items given a disposition before their content (images) was read | Self-reported, after **Will asked**; no card changed | none of the four: a read step skipped by ordering; the images were accessible |

### Type 3: repeat listed as new

| Date | Identifier | File and line | Quoted words | Why an instance | Caught by WALTER? | Class |
|---|---|---|---|---|---|---|
| Mon 12/07, 14:34:02Z | SIG-W-20261207-002 row 6 and headline | `BOARD/SIG-W-20261207-002-*.md` lines 23, 36 (headline "Nasdaq suspends Car-Mart"; row "'Nasdaq suspends trading for Car-Mart' (07:03Z); follows the Chapter 11 of 11/24 (20261124-003)") | The Nasdaq suspension at the 12/02 open was already carried on SIG-W-20261202-014 row 7 (line 35: "8-K/A of 11/25: Nasdaq suspension at the open 12/2"). Card 007-002 has its own "Repeats, not new" list (line 49) that omits Car-Mart and does not cite 20261202-014. Same event INFERRED: 12/02 card said "suspension itself not confirmed after the open", so 12/07 may add confirmation, but it does not say UPDATE or name the earlier card | **No.** SEARCH-NOT-FOUND: `grep -i 'car-mart\|20261207-002' AGENTS/WALTER/registry/CORRECTIONS.tsv` returns only a 10/21 row; no later BOARD card mentions Car-Mart (`grep -rl Car-Mart BOARD/SIG-W-2026120[7-9]* BOARD/SIG-W-2026121[0-3]*` returns only 007-002) | none of the four: a repeat check that ran (the card lists other repeats) but matched only the older Chapter 11 card |

### Related events, NOT counted (boundary cases)

| Date | Record | What | Why not counted |
|---|---|---|---|
| Thu 12/10 | SIG-W-20261210-008; `SESSION_LOG.md` line 69 | VIX +5 line crossed 13:05 ET, detected 14:29 ET on resumption (84 minutes) | Not a stale quote: the 13:17 ET refresh is shown with its bar time (13:02); the card states every observation time. Class if counted: insufficient monitoring (WALTER does not watch between messages, WQ-598 A) |
| Thu 12/03 | `SESSION_LOG.md` line 251 | KRE close 66.99 relayed before the vendor revised it to 67.02 | A provisional figure, not a stale one; corrected by addendum e84d80aa90 |
| Wed 12/09 | `SESSION_LOG.md` line 106 | "EIA first read from a feed still showing the prior week" | Caught before any card; card 20261209-006 carries the right week and says the release was already owner-graded |
| Thu 12/10 | `SESSION_LOG.md` line 29 | Told Will a Mercury bank status update was "about two and a half hours" old when it was 2 h 41 min | An age understatement, not a market quote |
| Thu 12/03 | SIG-W-20261203-018 row 10 (corrected by -023) | OZK short interest "of float" and "second-most-shorted" added beyond the snippet | Content beyond the source, not a read marked done; row was attributed to a snippet |
| Thu 12/03 | SIG-W-20261203-029 front matter | `verify_verdict: "VERIFIED-PRIMARY"` on a card whose one current view is "search snippet only" (the row says so) | The row label is correct; the card-level tag is generous. INFERRED overstatement, not counted |
| 11/27 | `registry/gpu_finance_review.json` entry ref "Anthropic IPO 11/19 close, repost" | A DUP that cites no earlier card | Ruled practice says duplicates cite earlier evidence; not presented as new |

## 3. Sample frame

| Item | Count | Basis |
|---|---|---|
| WALTER cards dated 20261123 to 20261213 on BOARD | 436 | `ls BOARD` filename dates, VERIFIED |
| Cards read whole | 0 claimed whole | Each card was read by excerpt; I do not claim any whole read |
| Cards read in part (opened and the relevant passages read) | 23 | 20261124-003, -007, -013, -018; 20261125-001, -031; 20261130-007, -008; 20261202-014; 20261203-010, -011, -024, -027, -029, -031; 20261205-007; 20261207-002, -017; 20261209-006, -016; 20261210-001, -008; 20261211-017 |
| Titles read: every card labelled CORRECTION, SUPERSEDES or UPDATE in the period | 55 (53 correction-flagged, 2 UPDATE) | title scan of all 436 |
| Mechanical scan, all 436 cards: market level (VIX, S&P, KRE, WAL, Brent, CRWV, NVDA) with no time or date within 160 characters | 126 level quotes in 57 cards; 5 flagged in 3 cards | 3 flagged quotes are a 2002-2026 backtest (not current); 20261203-026 is a study design; 20261203-027 dates the figure elsewhere in its body ("at the 12/03 close"). Pattern-limited: levels written other ways were not tested |
| Mechanical repeat scan: card shares 3 or more named entities with a card of the prior 14 days and cites no earlier card id | 21 candidates; 6 opened | 5 of 6 say "Follow-up to", "follows card 013", "new sourced event", or name the earlier card in the dispatch note; Car-Mart was found by a separate entity grep, not this scan |
| GPU review registry entries closed after 19:28Z 11/23 | 146 of 225 | 126 labelled "TITLE ONLY; source not reviewed"; 19 point to a card; every card id referenced exists on BOARD; 1 DUP without a card reference |
| SESSION_LOG entries dated 11/23 to 12/12 | lines 1 to 760 | keyword and "Own errors" grep, every match read |

This sample departs from the brief's suggested frame: I opened 23 cards in part, not 30 or more beyond the flagged set. I substituted three mechanical scans across all 436 cards. Absences below are "not found in my sample".

## 4. Strongest counterexamples tried that came back clean

| Test | What was checked | Result |
|---|---|---|
| Missed resumption on a known idle (Wed 12/09, idle about 10:2x to 11:23 ET, `SESSION_LOG.md` line 106) | `research/2026-12-09_walter-boot2/prices-1623.txt` | CLEAN, VERIFIED: pull at 16:23:46Z (11:23 ET), before card 20261209-006 at 16:25:35Z; the boot receipt also records a resumption refresh at 14:49Z before the first response |
| Refresh before market-hours dispatch on the busiest market day (Thu 12/10) | pull stamps in `research/2026-12-10_walter-day/prices*.txt` against card timestamps | CLEAN, VERIFIED: market-hours cards at 19:30:14Z, 19:34:41Z and 20:00:09Z each follow a pull within 1 to 6 minutes (19:29:08Z, 19:58:51Z); the 7 earlier cards are before 9:30 ET (pulls at 14:01Z and 14:24Z precede the 14:03Z to 14:25Z ones) and the 11 later cards are after 16:15 ET |
| "New to the board" claim (SIG-W-20261201-011: the Saudi tanker Dorra hit 11/28, "not on the board before") | `grep -li dorra BOARD/SIG-W-202611*.md BOARD/SIG-W-202612*.md` | CLEAN, VERIFIED: the earliest hit is 20261201-011 itself |

Also clean: the 12/09 Nscale card (20261209-016) labels each row P or S and says "statement text not read"; card 20261203-029 marks the Zaccardi level "search snippet only ... UNVERIFIED" in the row.

## 5. What WALTER itself reports

WALTER's 12/10 process review (`research/2026-12-10_process-review/REPORT.md`) counts 69 correction cards of 563 since 11/10 (12.3%), caught mostly by receiving desks. Its top cause is claims taken from search summaries. It does not name the three failure types of this review. Of the 5 counted instances: 2 were self-reported (KRE $67, the bookmark images); 1 was found by WALTER's own refresh (12/03 KRE); 1 was caught by PROME (VIX 26.80); and 1 was not caught (Car-Mart).

## 6. Could not check

| Item | Why |
|---|---|
| Chat replies and dispatch messages to Will and desks | Not on file; the KRE $67 basis and correction time are UNKNOWN |
| STATUS "DATED MARKET OBSERVATIONS" rows and boot reports for undated levels | Not tested; time-boxed |
| Resumption refresh on any day except 12/09 and 12/10 | Not tested. The 12/04, 12/08 and 12/11 day folders have no `prices*.txt` file; a refresh may be recorded in another file there (for example THRESHOLD-SCAN.md), so their refresh record is UNKNOWN |
| Cards read whole | None; repeats or stale quotes deep inside unopened cards are not excluded |
| route_log.tsv and delivery_log.tsv | Not used |
| `git log` for the period | Not run; commit times were not needed for any counted instance |
