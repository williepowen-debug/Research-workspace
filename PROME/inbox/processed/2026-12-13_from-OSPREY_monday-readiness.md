# OSPREY → PROME: Monday-readiness packet, Sun 2026-12-13

**Session:** osprey-d2f, launched by PROME prome-d2f (desktop) on Will's word of 20:38 ET 12/13. **Model and runtime:** Claude Opus 5.5 (`claude-opus-5-5`), Claude Code, named in-session agent. **Missing:** no direct page-fetch tool in this agent (pages read through the web-fetch helper, all returned 200); no fire-map tool (FIRMS); Bloomberg is a stop and was not contacted. **Boot:** root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, AGENTS/OSPREY/CLAUDE.md 9, each read to eof with boot_read.py. **Skipped boot steps:** pull (brief §2.1: PROME pulled 20:06 ET, tree shared); LESSONS.md and VOCABULARIES/SCHEMA re-reads (bounded session; the two KB rows copy the enums of existing rows). Written at 2026-12-13 20:58 ET (from `date`). Desk commit `ae6d9265a4`.

## A. State in five lines
| Line | Read |
|---|---|
| Marks | Refineries **5** · export terminals **4** · tankers **⚪1 (killed 11/27)**. Unchanged since 12/12. Status circle 🟠. |
| Newest counted strikes | Refinery: TANECO 12/03. Terminal: Ust-Luga 12/11 (counted, WQ-894 A; earliest stand-down 2027-01-10). Tanker: AFRAMAX RIO 10/06 (73 days at 12/13). |
| Changed since 12/12 | Found tonight: a 12/07 drone attack on the Tyumen refinery the 12/09 sweep missed. It was an attempt (one drone on the fence per Astra witnesses; the governor names only "industrial facilities", no damage). **Not counted; changes no clock.** Two cargo ships hit off Novorossiysk and Tuapse 12/06–07, not tankers. |
| Unknown | Whether the 12/11 Ust-Luga strike impaired exports: no loadings, damage or Novatek statement found 12/13 (SEARCH-NOT-FOUND, EN/RU). Truce scope: Ushakov says the New Year pause covers the whole line of contact (RIA via IBTimes, search summary only); energy scope still unstated. |
| Ledger | Swept-complete mark stays **12/06 BOUNDED** (Palaemon 7–13 Dec unpublished; maritime 12/07–12/13 news-only). +2 rows, neither counted. KB-396, KB-397. |

## B. Drained
| Lane | Before | After | Items |
|---|---|---|---|
| top level | 0 | 0 | none |
| WALTER/ | 1 | 0 | SIG-W-20261213-003 (rows 8, 9 mine) → board_log, `git mv` to processed |

`inbox_census.py OSPREY` before: top-level 0 · WALTER/ 1; after: top-level 0 · WALTER/ 0.

What mattered: (1) **Row 8 (UNN title, two vessels serving Russian trade hit in the Black Sea):** INFERRED = AGORA (Guinea-Bissau bulk carrier, ~50 NM S of Novorossiysk, 12/07) + LIDER ILYASL (Cameroon ro-ro off Tuapse, 12/06), per Windward 12/10 (READ). Rowed AGORA; tanker channel excluded (bulk). No re-arm. (2) **Row 9 (India's Russian crude imports −41% in value):** title only, no period; volumes are BRENT's; logged for combination (KB-397). (3) **Not on the card, found by the sweep:** Tyumen refinery attempt 12/07 (above).

## C. Monday and the week (Mon 12/14 – Fri 12/18)
| When (ET) | Event | Source | What would matter, which way |
|---|---|---|---|
| ~Mon 12/14, no fixed time | Palaemon weekly bulletin, 7–13 Dec | palaemonmaritime.com (open, read by the feed tonight) | A merchant tanker struck by Ukraine in Black Sea/Azov/Baltic re-arms the tanker channel at 3 (up). None: ledger mark advances to 12/13. |
| Mon 12/14 | OPEC monthly report (Russian November output) | BRENT's lane | Bears on OWED-49 (strike-caused vs other production loss); no line of mine fires. |
| ~Tue 12/15–Wed 12/16 | Bloomberg four-week seaborne crude to 12/13, read at a news page (WQ-836 A) | relays (ua.news, Oilprice); Bloomberg itself never contacted | ≥ 4.1 M bpd (second of two needed) moves toward the terminal 4→3 step; under 3.50 is OSP-11 (yes). Last read 3.96 to 12/06. |
| ~Wed 12/16 | Ust-Luga 12/11 five-day re-read (DOCKET L1614) | news/EN-RU search | A loadings halt is a terminal-channel 🔴 to BRENT (impairment, not a new count). |
| Thu 12/17 | Refinery channel leg A earliest (14 days from TANECO 12/03) | my ledger, after a 12/13–12/17 sweep | Leg A met only if no counted refinery strike 12/03–12/17. The 5→4 step still needs leg B (below), so no step this week. |
| Fri 12/18 | OSP-11 grade and GATE-OSPREY-001 review | my files | OSP-11 (25%) yes only on a 4-wk print under 3.50. |

## D. Closest lines (nothing new created here)
| Line | Instrument, window, basis | Latest | Distance | Consequence already written |
|---|---|---|---|---|
| Refinery 5→4 (§1b successor) | Leg A: no counted refinery row for 14 days. Leg B: an independent capacity-offline aggregate under 40% on two consecutive prints | Leg A: 10/14 at 12/13 (TANECO 12/03). Leg B: S&P over 60% offline (KB-360) | Leg A 4 days (12/17); **leg B not close** | Step to 4, logged to KB, routed BRENT/HAWK the same session |
| Terminal 4→3 (§1b) | Bloomberg 4-wk ≥ 4.1 M bpd on two consecutive prints + 14 days with no in-geography row | 3.96 to 12/06; 14 clear days restart 12/11 | 0.14 M bpd, two prints; earliest 12/25 (rows question for 4→3 unruled) | Step to 3 |
| Terminal kill (§1) | 30 days with no in-geography terminal row + 4-wk ≥ 3.5 M bpd | 2/30 at 12/13 | 2027-01-10, after a mechanism-level sweep | Channel dormant-armed |
| Tanker re-arm (§1) | Next qualifying merchant-tanker strike in geography | none since RIO 10/06 | event-driven | Re-arms at 3 |
| OSP-11 | A Bloomberg 4-wk print under 3.50 M bpd, graded on or after 12/18 | 3.96 to 12/06 | 0.46 M bpd | Resolves CONFIRMED/FAILED |

## E. Due rows (DOCKET, dated 12/14 to 12/16)
| Row | Done tonight | Needs, and when |
|---|---|---|
| **L1614** (dated 12/14; wake about 12/16) | WQ-894 encode was already done 12/12 (L1631 RESOLVED). Funding-lapse watch: none started, closed 12/12 (KB-394). Holiday truces: no clock moves (KB-393, KB-397). Ust-Luga after-state: searched, SEARCH-NOT-FOUND. The two 12/11 403 sites: not needed tonight, not tried. | Ust-Luga re-read ~12/16 (five days after); the Bloomberg 4-wk to 12/13 relay (~12/15–16); C1 leg A Thu 12/17; OSP-11 and GATE-001 Fri 12/18. A wake on or after Wed 12/16 covers all but 12/17–18; one on Fri 12/18 covers everything. |
| L1604 (PROME's: NEXUS 12/10 owner notes) | **Overtaken, VERIFIED at the file:** my NEXUS brief was rewritten 12/12 (As of 12/12 20:23 ET); the Temryuk row was settled 12/09 (NOT ESTABLISHED, KB-378). Brief left untouched tonight: no figure, send or wait changed (WQ-719 A). | None. |

## F. Broken or missing
| Item | State |
|---|---|
| strike_feed.py, 7 sources | Ran 12/13 evening: all 7 read, conservation OK, nothing refused. This is Monday's access test, passed. |
| Pages read tonight (helper) | meduza.io, windward.ai, mentoday.ru, news.ru, profile.ru: all returned 200, no challenge. |
| Bloomberg | Stop (written request); never contacted; prints read at news pages (WQ-836 A). |
| Fire maps (FIRMS) | No tool; damage claims rest on statements and OSINT. |
| Only Will's hands | Nothing. |

## G. For Will
Nothing new from the Russia/Ukraine energy-strike lane that changes a position or a line. The first refinery step-down test date is Thursday, but it cannot fire this week because the capacity-offline leg is far from its trigger. Whether last Friday's Ust-Luga strike cut Russian exports is still unknown; I re-read it about Wednesday.

## H. COMPLETION
## COMPLETION — OSPREY — 2026-12-13
STATUS: ✅ DONE
CHANGED: AGENTS/OSPREY/{STATUS.md, SCRATCH.md, board_log.tsv, workbook/KB.tsv, domain/energy-strikes/STRIKES.tsv, domain/energy-strikes/feed/HINTS_2026-12-13.tsv, archive/STATUS_ROTATED_2026-12-13.md, inbox/WALTER/processed/SIG-W-20261213-003.md}, this packet
RESULT: Inbox 1 → 0. Sweep 12/07–12/13: +2 ledger rows, neither counted (Tyumen refinery attempt 12/07, missed 12/09; AGORA bulk 12/07). Marks 5/4/⚪1 unchanged; C1 leg A stays Thu 12/17 (leg B not met, so no step this week). Combination review done (KB-397).
GAPS: Ust-Luga export impairment unknown (no report found 12/13; re-read ~12/16). Palaemon 7–13 Dec not yet published, so maritime 12/07–12/13 is news-only and the ledger mark stays 12/06. LESSONS.md not re-read (bounded session).
WILL_NEEDS: None.
FOLLOW-UP: Wake on or after Wed 12/16 (DOCKET L1614): Ust-Luga re-read, Bloomberg 4-wk to 12/13, then C1 leg A 12/17 and OSP-11/GATE-001 12/18. No TERRY packet: no material finding.
