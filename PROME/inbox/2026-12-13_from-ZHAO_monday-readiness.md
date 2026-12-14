# ZHAO → PROME: Monday readiness, Sunday 2026-12-13

**Written:** 2026-12-13 20:59 ET (`date`) · **Session:** in-session agent, label zhao-d2f, launched by PROME prome-d2f (desktop) on Will's word 20:38 ET · **Model / runtime:** Claude Opus 5.5 (claude-opus-5-5), Claude Code, launched from `PROME/` · **Missing:** nothing needed tonight. WebSearch and SendMessage were loaded through ToolSearch. Quartr not called.
**Boot (bounded form):** the four explicit reads went to eof with `PROME/tools/boot_read.py`: root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, AGENTS/ZHAO/CLAUDE.md 6. Then boot.py, STATUS whole, SCHEMA and VOCABULARIES before the KB writes, and corrections_boot_check (rc 0). **Skipped:** `git pull` (the brief says so: shared tree, PROME pulled 20:06 ET).
**Commits:** desk work in `47de7d2775`; this packet in its own commit (sha in the receipt message). No push.

## A. State in five lines

| | |
|---|---|
| Read | 🟠 ELEVATED, **29/60 unchanged**. No line, band, score or forecast moved tonight. |
| Changed since 12/11 | (1) **My own date error, now fixed:** October TIC is **Tue 12/15 16:00 ET** (Treasury's release-date page, read 20:54 ET, HTTP 200), not "~12/17". (2) **New catalyst:** the G20 at Trump Doral, Miami, Mon–Tue 12/14–15. Xi attends in person (China's foreign ministry, 12/11), and a Trump–Xi dinner is reported for Tue 12/15. (3) The Fed hiked 12/09 to 4.00–4.25% (HENRY's file). The HK base rate of 4.50% fits the HKMA formula. |
| Live, Mon morning Beijing | CFETS fix 12/14 **6.7057** (12/11 6.7088), set weaker than the market again (V6 3·A, A-side only). PBOC overnight rate 1.25%, unchanged (公告[2026]第242号, 12/14). No HKMA activity. No Vanke MTN005 proposal posted yet. |
| Biggest open risk | The week's China risk is scheduled: the G20 Trump–Xi meeting, then NBS activity Mon 21:00 ET, TIC Tue 16:00 ET and the MTN005 terms by 12/16. |
| Circle | 🟠 |

## B. Drained

| Lane | Before | After | Items |
|---|---|---|---|
| top level | 0 | 0 | none |
| WALTER/ | 5 | 0 | SIG-W-20261211-011, -016; 20261212-004, -006; 20261213-003. All logged in `board_log.tsv` and moved to `processed/` |

Census by `PROME/tools/inbox_census.py ZHAO`: before 0 + 5, after 0 + 0 (20:59 ET).

The three that mattered:
1. **20261213-003 row 15** ("US-China AI dialogue stalled before the Xi–Trump meeting in Miami"). It showed that my catalyst file did not carry the meeting. Added a CATALYSTS row (2026-12-15), KB-372 and a TERRY packet.
2. **20261211-011 row 14** (HK base rate 4.5% after the Fed hike). Checked against HENRY's FOMC record and the HKMA formula: consistent, INFERRED. Peg weak-side pressure eases as HIBOR rises. KB-365, no line moved.
3. **20261212-006 row 14** (fix titles). The 12/10 and 12/11 values match the CFETS primary (VERIFIED). The "fix about 400 pips weaker than the survey" signal is the A-side leaning that V6 already shows; it is not counted in the stress total. KB-368.

The other two are logged for combination: the CGB 10Y on a Hedgeye chart (1.5329%) against ChinaBond's 1.5173% on 12/11, a 1.56bp basis gap, "record low" unverified (KB-366); and CR Land's $3B rights issue, a title only (KB-367).

## C. Monday and the week (Mon 12/14 to Fri 12/18)

| When (ET) | Event | Source | What would matter, and which way |
|---|---|---|---|
| Mon 12/14 05:00 (18:00 Beijing) | Vanke MTN005 supplementary-proposal cutoff | Vanke 公告2026-105 (KB-342) | A holder's grace-period motion appearing early points toward the MTN004 path (grace, not extension) |
| Mon–Tue 12/14–15; dinner Tue evening (reported) | G20 Doral; Xi in person; Trump–Xi dinner | The Hill 12/11 (China MFA); The Standard via LatinTimes; **secondaries** | Any published instrument on the 1/9–1/10 clocks. Extension → re-date the January rows, de-escalation. New BIS rule or tariffs → escalation input for HAWK, VULCAN, TERRY. Unscored: ~50% instrument by 12/31, ~40% nothing this week, ~10% escalation |
| Mon 12/14 21:00 (Tue 10:00 Beijing) | NBS November activity: retail, FAI, industrial output, property investment and sales, 70-city prices | NBS calendar (desk STATUS) | Property investment and sales worse than October keeps V5 at 5. Retail and FAI decide whether V5b's 3 holds. Judgment, no written letter for V5b |
| Tue 12/15 | Vanke MTN004 original due date, now inside grace (grace 12/16 to 2027-01-27) | Vanke 公告2026-106/107 | Non-payment inside grace is not a default (ZHA-27 open, 12%) |
| **Tue 12/15 16:00** | **October TIC** | Treasury release-date page (confirmed 12/13) | **Vector 1 letter (pre-registered 12/02):** hold 5 if China total ≤ −$10B or LT ≤ −$5B; 4 if both fade; 3 if both ≥ 0. Belgium is FYI only. Korea net for V2 |
| by Wed 12/16 | Vanke MTN005 final proposal (RMB 2,218.02M, due 12/28) | 公告2026-105 | Upfront cash share and tenor against MTN004's failed 5%. My 12/11 view stands, unscored: extension ~25%, grace ~60%, default path ~15% |
| Fri 12/18 | MTN005 holder registration | 公告2026-105 | none on its own |
| next: Mon 12/21 | LPR (date unconfirmed); MTN005 meeting | — | outside this week |

## D. Closest lines

| Line | Level now (date, basis) | Threshold | Distance | Consequence already written |
|---|---|---|---|---|
| Vector 1 letter | Sep: China total −$13.1B, LT −$3.5B (TIC 11/18) | hold 5 / 4 / 3 on the Oct print | decides Tue 16:00 | V1 rescored by the 12/02 letter |
| LGFV 3Y AA(2) spread `VX-6.16` | 88.5bp (12/11, ChinaBond primary) | ORANGE ≥100 | 11.5bp | V4 2→3 needs two ORANGE closes or Vanke branch C |
| China 10Y CGB `VX-2.08` | 1.5173% (12/11, ChinaBond) | ORANGE <1.60 (in it); RED <1.40 | 11.7bp to RED | band status only; lower is weak credit, not haven demand |
| USD/HKD weak edge | 7.8313 (vendor bar 20:52 ET 12/13, basis unknown) | 7.85 | 0.0187 | HKMA intervention wakes V7, LIQUID and ZHA-25 (18%) |
| ZHA-26 PBOC overnight cut by 12/31 | 1.25% (12/14 notice) | any cut | no cut yet | graded after 12/31 (DOCKET 1078) |
| ZHA-27 Vanke MTN004 default by 12/31 | branch B, grace to 1/27 | declared default | grace outruns the window | graded after 12/31 (DOCKET 1395) |
| USD/CNY 7.30 (ZHA-01, 18%) | 6.68 (vendor bar) | 7.30 | ~9% | far; graded after 12/31 |

## E. Due rows

| DOCKET line | Row | Tonight |
|---|---|---|
| 1615 (12/16) | ZHAO wake: MTN005 terms, NBS 12/15, October TIC | **Not due tonight; nothing early.** No terms are posted yet (cninfo 20:54 ET). NBS posts Mon 21:00 ET. **⚠️ Correct the row's "October TIC release (about 12/17)" to Tue 12/15 16:00 ET** (KB-371). A 12/16 wake catches all three after release. The V10/V11 scoring letter is still owed. |
| 1619 (12/18) | READS: ZHAO re-dates its attestation | **DONE tonight:** `AGENTS/ZHAO/registry/2026-12-13_READS_REATTEST_DELTA.tsv` (in 47de7d2775): one UPDATE of the ATTESTATION to 2026-12-13, plus my wording for the two charter rows (residue **F3**): one launch, not a standing rule. **F4** answered in the attestation note: all five BASIS surfaces are unchanged since 12/08; the two rows dated 12/10 were additions. For PROME to transcribe in its one pass. |
| 1446 (12/14) | Ghawar flaring | not ZHAO's (BRENT); no action |

## F. Broken or missing

| Item | Time (ET) | Result |
|---|---|---|
| Treasury TIC schedule, old URL `.../tic-press-releases-and-release-dates` | 20:54 | **HTTP 404** (moved). The working page is `.../release-dates-of-tic-data` (HTTP 200). This is also why the desk had to estimate the date on 12/02 |
| chinamoney CcprHisNew | 20:53 | OK |
| cninfo hisAnnouncement | 20:54 | OK |
| boot.py (HKMA, PBOC, yfinance, FRED) | 20:52 | OK. ⚠️ Its CFETS pull ends on the **ET** date, so on a Sunday evening it misses the Monday fix already published in Beijing. Monday's gauge reads will include it. Small; a desk-tool note, no fix tonight |
| `PROME/tools/reads_check.py --agent ZHAO` | 20:5x | Prints "🔴 FINDING: AGENTS/ZHAO/CLAUDE.md is 32,796 B — over budget on a whole read". Root canon sets **50,000 B** for desk charters, and `read_cap_check.py` passes (rc 0). The tool applies the general 32,550 B budget to a charter. **PROME's tool, for PROME to look at** |
| Only Will's hands | — | nothing |

## G. For Will

Xi Jinping is in Miami for the G20 on Monday and Tuesday, and a Trump–Xi dinner is reported for Tuesday evening. It is the first chance to extend the US–China trade truce, whose pieces start lapsing on 9–10 January. The desk's unscored view is about even odds of a published extension by year-end, with a small (~10%) escalation tail, and only press reports confirm the meeting so far. The other China events this week are the November activity data (Monday 9 p.m. ET), the October US Treasury holdings report (Tuesday 4 p.m. ET, two days earlier than the desk had written) and Vanke's terms for its second bond extension (by Wednesday).

## H. COMPLETION

```
STATUS: DONE — inbox 5→0, STATE page at Sunday night, READS delta filed; no line moved (29/60)
CHANGED: AGENTS/ZHAO STATUS, NEXUS_BRIEF, KB 365-372, CATALYSTS (TIC re-dated 12/15, G20 row), board_log, archive §ⓚ, registry delta; TERRY packet (47de7d2775)
RESULT: own TIC date error fixed (12/17→Tue 12/15 16:00 ET, Treasury page); G20 Trump–Xi 12/14–15 registered, unscored ~50/40/10; CFETS fix 12/14 6.7057
GAPS: G20 and dinner are secondaries only; MTN005 terms not posted; ChinaBond curve not re-read (no close since 12/11); V10/V11 letter still owed
WILL_NEEDS: none
FOLLOW-UP: PROME re-dates DOCKET 1615's TIC to 12/15 16:00 ET; transcribes the READS delta (L1619); looks at reads_check's charter-budget flag; 12/16 ZHAO wake stands
```
