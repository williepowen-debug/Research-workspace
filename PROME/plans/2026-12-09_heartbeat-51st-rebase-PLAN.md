# HEARTBEAT fifty-first base: plan and source record

**Candidate:** `PROME/plans/2026-12-09_heartbeat-51st-rebase-CANDIDATE.md`. Demoted kill lines: `PROME/plans/2026-12-09_heartbeat-51st-KOS17-DEMOTED.md` (to be appended to `PROME/HEARTBEAT_COLD.md` by PROME at the swap).
**Writer:** staff writer for PROME session prome-e4 (context ce2b7eb0, desktop), launched about 17:36 ET 12/09 on DOCKET line 1567; stopped by a usage limit 17:37 ET, resumed 19:01 ET on PROME's message. Written 2026-12-09 19:12 EST (`date`), HEAD a3b8d3a12d.
**Constraints honoured:** nothing staged, committed, pulled, pushed, stashed or reset; `HEARTBEAT.md` and `PROME/HEARTBEAT_COLD.md` untouched (`git status --short` on both prints nothing); DOCKET, GATES, WILL_QUEUE and desk files not edited; no web fetch, market-data pull or SEC read; every stamp from `date`; files written by Python, scripts in quoted heredocs. No position of Will's beyond the book-line tool's line (TERRY's mention of Will's 12/10 QQQ puts and REGINALD's of his regional-bank puts are left out). The snapshot `PROME/archive/HEARTBEAT_PREREBASE_SNAPSHOT_2026-12-09.md` is cited and was NOT created (PROME creates it at the swap).
**Assembly:** scratch scripts at `/tmp/claude-1000/s/220267823458/scratchpad/hb51/`: `split_kos.py` (splits the 50th kill paragraph at top-level semicolons into 82 entries), `kos_classes.py` (the classification), `audit_kos.py` (conservation proof), `assemble51.py` (runs `will_brief.py --book-line` and asserts one line; slices Kernel, Pointers and Cadence from the live file, each heading asserted unique; changes §KOS.16 to §KOS.17 once in Pointers; asserts each copied section occurs once and the heading list equals the live file's; scans for 45-character glued tokens, none), `write_demoted.py`, `figcheck.py` and `figcheck2.py` (figure-to-source).

## Invariants (the forty-ninth base's eleven)

| # | Invariant | How met |
|---|---|---|
| 1 | Every level is dated, with its basis | Each level carries [date] and basis (FRED, Treasury par, vendor, settled, DTCC PROVISIONAL, intraday, after-hours); the dashboard has a Basis column |
| 2 | FRED, vendor and DTCC never mixed | Base line names the three kinds; the 10Y shows Treasury par 4.92 [Dec 9] beside FRED 5.01 [Dec 8]; VIX shows both vendor reads and says FRED settles it |
| 3 | No regrade; PROME synthesis labelled | Grades cited to owner and date; PROME's own words only under "Central judgment — PROME synthesis"; the three probability sets the 50th left unlabelled carry "unscored" or "registered" where tonight's memos say which |
| 4 | Channels not refreshed say so | LABOR (since 12/05); CYPHER and CORAL (since 12/08); CARL, MIDAS and CREED (since 12/08 or earlier) |
| 5 | Sourcing weakness survives | UNVERIFIED (Jask), NOT ESTABLISHED (Saree, Temryuk), INFERRED (Athene's sum, GIBBS's sector move, SHADE's two vehicles), a Reuters wire / press relays (bank fees), one write-up (capital rules, Northern Trust), PROVISIONAL (5-year), yfinance only (MOVE), unscored odds |
| 6 | No kill line dropped silently | Script audit below; retirements and rewordings named in cold §KOS.17-H and pointed to from the hot list |
| 7 | Card states from owner records only; no prompts | QQQ, CoreWeave and Fed card states from TERRY's two 12/09 memos, GATES and WILL_QUEUE rows 865, 869, 870; no expiry, sell or roll prompt |
| 8 | Book line pasted whole | Assembler inserts the tool's line unedited (unchanged from the 50th); the caveat paragraph is the 50th's, unchanged (no fact in it changed) |
| 9 | Three sections byte for byte, same headings | Kernel and Cadence verbatim; Pointers verbatim except §KOS.16 → §KOS.17 as the brief directs; heading list asserted equal |
| 10 | Corrections to the prior base named in the text | Channel 2 and channel 7 each open a "Correction to the 50th base:" (below) |
| 11 | No self-described byte count | The candidate carries no figure about its own size |

## Sources and read depth

| Source | Depth |
|---|---|
| `HEARTBEAT.md` (50th base, amendments 1 and 2) | WHOLE |
| `PROME/plans/2026-12-08_heartbeat-50th-rebase-PLAN.md` | WHOLE (template and residue) |
| `PROME/inbox/processed/2026-12-09_*` (54 files: BOND ×4, BRENT, BROCK, DEWEY, FALCON, FERT, GIBBS ×2, HAWK, HENRY ×3, HOMER, KREW ×11, LIQUID ×4, ORACLE ×2, OSPREY, OTTO, QUBE ×8, REGINALD, SAM, SHADE, TERRY ×2, VIOLET ×2, VULCAN, WALTER ×2, WATT) | WHOLE, except the overnight KREW K1 to K9 memos, the QUBE R1/R2 memos and the BOND runner memos (PART: first lines; process items, no figure used except KREW's refill read). Four filed after 19:01 ET (QUBE odds v2 and closeout, KREW closeout, VIOLET page refresh) read WHOLE at 19:10 ET |
| `AGENTS/HAWK/inbox/WALTER/processed/SIG-W-20261209-011.md` (Jask claim, Brent range) | WHOLE |
| `PROME/WILL_QUEUE.md` | PART: OPEN rows 728, 695, 858; RECENTLY DONE 861 to 875 |
| `PROME/GATES.tsv` | PART: LIVE rows and state cells of the gates cited |
| `PROME/DOCKET.tsv` | PART: lines 76, 247, 322, 1063, 1075, 1282, 1444, 1446, 1455, 1497, 1498, 1500, 1501, 1507, 1519, 1522, 1547, 1549, 1551, 1555, 1560, 1564 to 1574 |
| `PROME/state/CALENDAR.md` | PART: 12/09 to 12/30 |
| `FORGE/STATUS.md` | PART: header (export vintage unchanged) |
| `AGENTS/SAM/STATUS.md` | PART: grep for 7/30 only (to test a claim; it was removed) |

**PROME's 19:07 ET reversal message:** HAWK's House vote is labelled press-sourced (Al Jazeera and GovExec in HAWK's memo; HAWK read the bill text); QUBE's five odds, the ±1.82% band (641.80 to 665.58), KREW v8 80 / 16 / 30 and VIOLET's unscored 35% beside the registered 40% are carried in channels 5 and 7.

**Pointed to and not read:** desk STATUS files behind each channel's → pointer (owner memos of 12/09 are the evidence; the STATUS files are the owners' current pages); BOND's checkpoint commit f545663621 (desk surfaces, after the memos; no new memo to PROME); `PROME/HEARTBEAT_COLD.md` (not needed: §KOS.17 is appended by PROME, earlier sections unchanged).

## Corrections to the fiftieth base (named in the candidate)

| Where | Old text (50th) | New text | Source |
|---|---|---|---|
| Channel 2 | Fed card void "on HENRY's kill (firming language with a 2027 dot above 4.125, AND core CPI 0.4% or more)"; HENRY's 12/08 memo carried 4.375 | One figure, a 2027 median dot above 4.125 (4.375 a slip), graded MET; the wording leg did not occur; the rework keys leg (a) on core CPI 0.4% or more | `2026-12-09_from-HENRY_fomc-read-and-reads-declaration.md`; `2026-12-09_from-TERRY_after-close-12-09.md`; D:L1063, L1560 |
| Channel 7 | "GIBBS: Citi's 12/08 fall was its own guide" | WITHDRAWN by GIBBS: Bank of America's guide about −10%, industry −12 to −13% (Reuters wire; no transcript or filing); JPMorgan on relays | `2026-12-09_from-GIBBS_after-close-12-09.md` |

## Items replaced without a correction label (overtaken by events, not errors)

HENRY's "a 12/09 hike about 90%" and the branch odds (the decision came); "Nvidia's 10-Q not filed at 09:48:16 ET" (filed 16:41:29 ET); Applied Digital's notes "about 12/11" (priced 12/09, VULCAN); the 50th's futures "about 68" and venues 53.5 to 56 (tonight's reads); KREW THESIS v6/v7 (v8); QUBE's odds (v2 on the 12/09 close); the 12/08 levels in the dashboard (12/08 FRED cells and 12/09 owner reads); the QQQ trigger "not yet" (T1 MET 12/09); HEN-63 "scored 0.70" (RESOLVED-HIT, Brier 0.09); GATE-ORC-12 (RETIRED); Ghawar "night 12 counted tonight" (not counted; D:L1446 re-dated 12/10 at 19:08 ET). At PROME's 19:07 ET message the candidate says "night 12 not yet counted (next boot)" and promises no time; the calendar no longer lists the count under Thu 12/10.

## Residue carried from the 50th plan

| 50th residue item | State in the 51st |
|---|---|
| Futures about 68 beside the venues (result read) | Resolved: venues and futures shown by name and read time; the kill list bans "above 65" without venue |
| "HEN-63 scored 0.70" reads as graded | Resolved: HEN-63 RESOLVED-HIT, Brier 0.09 |
| D:L1446 titled "NIGHTS 7 AND 8" | STILL OPEN (DOCKET is PROME's; not edited here) |
| `0772611286` not marked as a commit | STILL OPEN (caveat paragraph carried unchanged by the brief) |
| Two clocks for the 1,211 print | Partly: the hot kill line keeps "15:06 ET 12/04"; channel 3 gives [12/04] only |
| The Amendment 3 line | Gone with the 50th text (demoted list keeps it verbatim) |
| Channel 7's CORAL omission | STILL OPEN: CORAL not refreshed since 12/08; the household-aid line is in cold §KOS.17 |
| "earliest settle 12/11 07:00 ET is the check-by" (amendment 2) | Resolved: no check-by is stated; night 12 "not yet counted (next boot)" |
| KREW THESIS v6 against v7 | Resolved: THESIS v8 cited from KREW's 12/09 memos |
| Channel paragraphs over 600 B | STILL OPEN (see Declared residue) |
| REG-38, REG-T-0x and VX-BND-02 are desk-ledger ids, not GATES rows | STILL OPEN; VX-BND-02 "at 4" is carried from the 50th, not re-read tonight |

## Kill-on-sight changes

Script `audit_kos.py` (asserts every old entry has exactly one class): **the fiftieth list had 82 entries = KEEP HOT 12 + DEMOTE 63 + RETIRED BY EVENTS 2 + REWORDED SAME FORCE 5; sum 82. NEW: 13.** `write_demoted.py` then checks that every demoted entry is verbatim in the DEMOTED file and absent from the candidate, and that every kept, reworded and new entry is in the candidate: all pass. Retired: [30] the 4.375 conflict (HENRY reconciled 12/09) and [44] PROME's Oracle arithmetic (BOND's split 12/09). Reworded: [29] QQQ (the "triggered" part retired by the 12/09 trigger close; "ordered" and "filled" stay), [34] and [39] Nvidia (filed and missed retired by the 10-Q; the investigations are Nvidia's own disclosure; charges, a Wells notice and a DOJ target stay banned), [48] guarantees as loans, paid, collateralized or covering BDC or insurer paper, [70] the lapse ("halting the FOMC" retired; the House stopgap as law added). Old and new text for each are in §KOS.17-H. The fiftieth base's own tail (its retirements and rewordings of the 49th list) is carried verbatim into the DEMOTED file as record. The DEMOTED file opens with the heading line the brief gave.

## Conflicts

| Conflict | How worded |
|---|---|
| VIX 12/09 close: 20.73 (HENRY 17:05 ET, LIQUID, WALTER's scan) against 21.08 (VIOLET's tick) | Both shown; FRED settles it 12/10; under 23 either way; the kill list bans either as THE settled close |
| January odds: Kalshi 69 above 65; Polymarket 64.5 not above; futures about 78 (ORACLE) against about 60 net (HENRY's inference); HENRY's discretionary 0.55 against scored 0.40 | Each by venue, owner and time, in Central judgment and channel 2 |
| QUBE's Nvidia leg ADVERSE (by its definition, pre-tape) against after-hours 123.00 to 135.67 around a $132.82 close | Both shown; direction graded at the 12/10 close |
| GIBBS morning "Citi alone" against GIBBS evening withdrawal | Correction label in channel 7 and a kill entry |
| SHADE's "one GPU-systems vehicle and one power vehicle" (INFERRED) for the $9.5B; BROCK's reading does not split it | Labelled "SHADE's reading of the wording" |
| WATT: PORTS first phase "originally" FY2029 (the current date not stated) | Left out of the text; channel 6 states only connection timing and no transmission rights |
| TERRY: the Fed card is "not placeable as things stand" (no confirmed venue; Robinhood unchecked); the brief says "not placeable" | Candidate: "not placeable by him as built" and "void as built on TERRY's fail-safe reading" |
| Whether the higher path was priced: VIOLET "not priced"; QUBE "hike as priced" (BOND's phrase, about the hike) | Treated as two claims about different things; VIOLET's in the central judgment, QUBE's grade in channel 5 |

## What could not be established

FRED's 12/09 cells (VIX, HY, BB, CCC, SOFR, 10Y): post 12/10. Ghawar night 12: not counted. The Senate's vote: none by 22:27Z. The Fed chair's press-conference words on the reported email: NOT ESTABLISHED (HENRY). The cause of Northern Trust's fall. Final capital-rule date. Whether SPR 267.072M is a series low (BRENT to verify, D:L1565). PJM prices (row 695). MOVE beyond yfinance. A figure for Nvidia after hours at the cut that is a close (none exists).

## Lines left out

By size, not doubt: BRENT's EIA flags (SPR, Cushing, utilization; on D:L1565); OSPREY's 55% / 25% refinery-strike split; FALCON-001 detail beyond leg 2; LIQUID's real-yield split and STRC; BOND's long-end and 30-year auction odds (I′ 63.89%, clean about 70%, unscored); VIOLET's VIX9D and VIX3M; TERRY's NVDA, SMH and peer closes; VULCAN's VULCAN-18 detail, $11B ecosystem equity, MoU wording, Broadcom figures and Lynn v. NVIDIA; SAM's "close back under 160" 30% and the switch to the March contract; HOMER's MBA figure; FERT's MAP week; DEWEY's MeridianLink and AHS lines; OTTO's 60/25/15; BROCK's DOL rule, Fermi odds and Cable One odds; SHADE's Corebridge total and Moody's $85.2B; REGINALD's United Fidelity 80%, REG-T-01 and the H.4.1 reference figure; the new site stops (kalshi.com, www.bls.gov, investing.com, forbes.com, reinsurancene.ws, gulfbusiness.com, CENTCOM: owners' records hold them); HAWK's 15% compound odds; the dashboard's SOFR−IORB 0.01 / CP−TBill −0.02 [Dec 7] row (CP−TBill had no owner read tonight; dropped, not restamped); claims 181,000 / 1,730,000 (no owner read tonight; dropped).

## Declared residue

- 2026-12-09: channel paragraphs and the Central judgment exceed the Cadence target of 600 B, as in the 49th and 50th; Cadence is copied verbatim and the content is decision-bearing.
- 2026-12-09: the candidate has had no blind read; plan read and result read per `PROME/CLAUDE.md` § Review budget are PROME's.
- 2026-12-09: the snapshot path is cited and does not exist until the swap.
- 2026-12-09: VX-BND-02 "at 4", REG-T-04 "exit run 0" and REG-T-02 "run 0 of 3" in Thresholds are carried from the 50th (REGINALD's 12/09 memo confirms WAL run 0 only).
- 2026-12-09: the figure-to-source scripts match strings; `¥14,507` matched by hand (bold in SAM's memo); the match proves a source carries the figure, not that the sentence around it is right.
- 2026-12-09: the brief's 870 ruling time (11:09 ET) is DOCKET L1560's record of Will's word; WILL_QUEUE row 870 shows 11:11 ET. The candidate uses 11:09 ET.

## Measured size

PROME/plans/2026-12-09_heartbeat-51st-rebase-CANDIDATE.md  22634 B (wc -c)  81 lines (wc -l)  crc32 1796345865  crc32-no-final-nl 1982565756: measured by measure.py at 19:12 EST (`date`), before this record was written.

## Plan read, 1 of 1: result and disposition (2026-12-09 19:17 ET, `date`)

**The read.** A blind reader on Sonnet (`hb51-plan-reader-e4`), launched about 19:13 ET after the writer's last write (19:12:38 ET), given the candidate, the demoted file, this record and the owner sources; its ledger was written to the session scratchpad (`hb51/PLAN_READ_LEDGER.md`, not kept in the repository) and read whole by PROME. Counts: 1 error (action class), 0 errors of basis class, 8 cautions, about 40 claims confirmed at their sources. Its own conservation check, by its own script: the fiftieth list splits into 82 entries, 0 missing (12 kept hot, 63 demoted verbatim, 2 retired, 5 reworded).

**Fixed before installation (IMPLEMENTED by PROME; the result read checks it):** the Cards bullet said "Will trades on no venue (row 869), so not placeable by him as built". That re-asserts an overstatement already corrected on WILL_QUEUE row 869 and DOCKET line 1560 (the state is no confirmed venue; whether his Robinhood account lists the contract is unchecked). Now: "no confirmed venue (row 869: he monitors prediction markets and trades none; whether his Robinhood account lists it is unchecked), so placeability is UNKNOWN". The hot kill-on-sight clause now forbids asserting the card "as placeable or as not placeable by Will", and §KOS.17-H entry [29] carries the same two wordings.

**Declared residue, eight cautions not fixed (WQ-178; none judged able to change a decision):** (1) channel 6 gives BOND's Oracle split in "points" without saying percentage points of yield, and §KOS.17-H [44] says "coupon" where BOND measured yield; (2) the Kernel section's "DOCKET L247" pointer is inherited from the fiftieth base and the reader finds the Gate C chain at line 228 (the Kernel section was carried verbatim by rule; a pointer repair is its own edit); (3) "HEN-63 RESOLVED-HIT, Brier 0.09": the reader did not find the Brier figure in HENRY's 12/09 memos (the writer's figure check found the string in a source; the owner's own row is D:L1063 and HENRY's file); (4) the channel 2 correction says the fiftieth base "carried two kill figures", where its text named 4.125 as the card's figure and 4.375 as a mis-statement to avoid; (5) retiring kill entry [30] (the 4.375 figure) drops a prohibition that is still true; channel 2 states the one figure, which covers it; (6) "4.125 in September" was not re-read at the Fed's pages by the reader (PROME read it there on 12/09); (7) the dashboard's "SOFR minus IORB +1 bp" (REGINALD) sits beside channel 2's "SOFR99 minus IORB +9 bp" (LIQUID): two measures, both attributed, and the reader did not find the 3.91 SOFR level in the 12/09 memos; (8) "last triggering close 12/10" for the CoreWeave card follows TERRY, while the GATES row words the window as entry through 12/11: an ambiguity in the owner rule, not in this page.

**One slip in the reader's own ledger:** the byte count and crc it quotes for the candidate match no version of the file. `python3 PROME/tools/measure.py` is the receipt; this record quotes none for the installed page.


## Result read, 1 of 1: result and disposition (2026-12-09 19:17 ET, `date`)

**The installation (about 19:16 ET 12/09).** `HEARTBEAT.md` replaced by the candidate; the fiftieth base saved byte for byte as `PROME/archive/HEARTBEAT_PREREBASE_SNAPSHOT_2026-12-09.md`; the demoted file appended to the end of `PROME/HEARTBEAT_COLD.md` as §KOS.17 and §KOS.17-H.

**The read.** A second blind reader on Sonnet (`hb51-result-reader-e4`), bounded to the installation and the one fix; ledger at the session scratchpad (`hb51/RESULT_READ_LEDGER.md`), read whole by PROME. Counts: 0 errors, 1 caution. Confirmed by its own commands: the installed page is identical to the candidate; the snapshot's sha256 equals the committed old page's; the committed cold file is an exact byte prefix of the new one and the bytes after it are the demoted file; the three fixed clauses say what WILL_QUEUE row 869's correction and TERRY's memo support, with no "cannot be placed" left anywhere in the page or the appended block; no stale §KOS.16 pointer; every path the page cites exists; the heading set is unchanged. Its four stranger's questions (the QQQ order, the Fed card, a demoted kill line followed into the cold file, the CoreWeave lapse date at D:L1282) were answered correctly from the page.

**One word added after this read (IMPLEMENTED, NOT independently verified):** the Open-decisions line read "869 (answered: no venue)", the same overstatement in short form; it now reads "869 (answered: no confirmed venue)". The candidate file carries the same word so the two stay identical.

**Declared residue from this read:** a stranger must follow the pointer to cold §KOS.17 to learn that a demoted line still binds (the page names none of the 63); the page says "no trade approval" for the Fed card without the plain words "may not be traded now"; DOCKET line 1560's task text still carries the earlier phrase "he trades on no venue" beside its own correction (an owner row, not edited here).

**Reads used on this base: 2 (one plan, one result). Any further correction to the fifty-first base takes an independent read.**
