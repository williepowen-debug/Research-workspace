# LABOR -> PROME: Sunday-night session (inbox 2 to 0, WQ-764 A encoded, week's pre-reads)

**Written:** 2026-11-29 23:00 ET (`date` at each stamp below). LABOR, Claude Code, model Opus 5.5 (claude-opus-5-5), spawned by PROME prome-54 (laptop) on Will's word 22:37 ET. Brief: `PROME/reports/2026-11-29_sunday-night-drain/BRIEF.md`.

## For Will (plain words)

No US labor data has come out since the 11/25 jobless-claims report, so my read is unchanged: layoffs are low (claims 189,000, four-week average 196,000, DOL 11/25), and the hiring slowdown I was tracking has ended on its own rule. I wrote in your WQ-764 ruling: the layoff-notice rule now waits for a cohort of 20,000 or more notices in one week, so it is dormant and the score stays 22 of 80. Nothing prints Monday. Tuesday 10:00 ET brings job openings and the ISM factory jobs index, Thursday claims and Challenger, Friday payrolls. Caveat: federal funding ends Fri 12/11, and a lapse would stop these reports. This week's reports all come out before then.

## Boot (bounded reads, all to `eof: true`)

| File | Pages | sha256 (first 16) |
|---|---|---|
| `CLAUDE.md` (root) | 4 | ee0c41debcd0c98b |
| `AGENTS.md` | 1 | 873bf5665c6a7987 |
| `USER.md` | 3 | a5232e16fcb43ae0 |
| `AGENTS/LABOR/CLAUDE.md` | 9 | 7859c2c207d6d004 |

`boot.py --verbose` 22:54 ET: spine gate **FRESH** on all four spine series (claims obs 2026-11-21, CC obs 2026-11-14, JOLTS obs 2026-09-01, FL UR obs 2026-10-01). Initial claims 189K w/e 11/21 and continuing 1,697K w/e 11/14 match the launch message (different weeks, as it said). Required-card check: all four cards present, nothing owed. Corrections check rc 1 → receipted (below) → rc 0. B5b: four live cards, all dated after today, none owed.

## Inbox

`python3 PROME/tools/inbox_census.py LABOR`: **before top-level 1 · WALTER/ 1 → after top-level 0 · WALTER/ 0.**

| File | Disposition | Logged |
|---|---|---|
| `2026-11-29_from-PROME_WQ-764-RULED-A.md` | **acted**: encoded tonight (below) | `board_log.tsv` new row, source INBOX_PROME; `git mv` to `inbox/processed/` |
| `WALTER/SIG-W-20261129-001.md` (France not in technical recession, INSEE) | **info-only**, already logged 11/29 18:39Z; it could not move then because WALTER had not committed it. WALTER committed it in `ac73a48725`, so it moved tonight | `git mv` to `inbox/WALTER/processed/`; correction **COR-20261129-01 receipted NO-OP**: no LABOR surface carries a France GDP or recession claim (STATUS, NEXUS_BRIEF, TRADE, KB grep) |

## Finished tonight

1. **WQ-764 A encoded** on the STATUS v1 row (`AGENTS/LABOR/STATUS.md`, CONVERGENCE MATRIX row 1). The letter now reads, exactly as in reading (b): *"Drop to 2 if, for a WARN cohort ≥20,000 separations effective in one claims week (L-08 floor), the initial-claims 4-week MA stays <225K through the sixth week after that week (the framework's r=0.78 lag). A smaller cohort is a state-level read only and does not grade this letter."* Will's ruling, date and record path are on the row. The NEEDS-WILL note is removed. v1 stays **3** and the total stays **22/80**. The 7/2 wording is not graded late. No other level, operator, instrument or consequence changed. No other live surface carries the letter (grep of STATUS, NEXUS_BRIEF, TRADE, docket cards, CATALYSTS). The prior row text is kept verbatim in `STATUS_DETAIL.md` § `status-rotated-20261129c` L16. **PROME verifies at STATUS per DOCKET L1326 (dated 12/02). The encode came early, so the check can run any time.**
2. **D:L1323 item 2 / D:L1326: one line each, is it a decision for Will?**
   - **LAB-04 status token (`REHOMED→CORAL`, non-terminal):** **not a decision for Will.** He ruled the re-home on 7/9 and it is recorded. The open question is only which vocabulary token a row should carry once LABOR no longer grades it, and that moves no score, level or consequence. I recommend leaving it as is.
   - **WQ-678 optional K55, K58, K59 (routing and runtime wording):** **not a decision unless Will raises them.** PROME's note "leave unless raised" stands, and I do not ask for them.
3. **T-07 November: not gradable tonight under my own rule.** `tools/warn_monthly.py` run at about 22:57 ET: the LayoffAlert page is still dated **November 23**, and the last completed month it shows is **Oct '26 22,910** (`50,000 − 22,910 = 27,090` below the bar). November is not complete until 11/30. **It grades at the first session on or after 12/1, and only on a page updated after 11/30.** If the page has not been updated by then, the reading is UNKNOWN that session and is re-read at the next one.
4. **DOCKET L1167 (WQ-701 item 1, LABOR's charter):** `measure.py` reads `AGENTS/LABOR/CLAUDE.md` at **47,819 B** (2,181 B under 50,000). It was 47,450 B at the A2 trim commit `d56b476ddf`. The +369 B came from the Will-approved 11/26 file-sweep commits (`c7fbbd9a56`, `1b72f82703`), not from added history. PROME has the diff read.
5. **Reconcile:** STATUS header, pickup item 0 (re-armed with times), item 1, item 3 and the BOTTOM LINE are rewritten. The EXIT RULES vintage sweep re-ran at 22:57 ET: 4/4 rails stand on the 11/25 (DOL) and 11/6 (BLS) vintages. STATUS was over the rotate line (24,615 B, `rotation_due=1`), so I moved text verbatim to DETAIL § `status-rotated-20261129c`. It now reads **23,616 B**, `rotation_due=0`, under the 24,412 rotate line and still above the 22,785 stop line. **NEXUS_BRIEF is untouched (WQ-719 A):** no figure, threshold, send or wait in it changed, and it does not carry the v1 letter. The pin check reports STALE-PIN (advisory), to be re-pinned at the next rewrite. Ledgers: no PREDICTIONS, CATALYSTS, KB or WARN_COHORT change, because nothing printed.

## Grades made

**None.** No print since DOL 11/25, so every row stays PENDING.

## The week's pre-reads (my expectation · the meaningful alternative · what each means · when it lands)

Market consensus for these prints is **not in hand**. One web search returned only CME-hosted Econoday pages, and CME refuses this machine, so I did not open them. The expectations below are my own, from the frozen cards and base rates. They are not registered predictions unless an ID is named.

| When (ET) | Print | Expect | Alternative | What it would mean | Card / row |
|---|---|---|---|---|---|
| **Mon 11/30** | nothing of LABOR's | — | — | **No Monday session is needed. PROME need not wake me Monday.** | — |
| **Tue 12/1 10:00** | JOLTS Oct (Sep revised): **LAB-21**, Sep layoffs level as revised | Revises **up**, ≥1,646K ⇒ TRUE (registered **68%**, ALFRED first-to-second `30/44 = 68.2%` up) | ≤1,636K ⇒ FALSE; 1,637 to 1,645K ⇒ NO-VERDICT | A measurement call only. It moves no letter. Sep's 1,641K equalled Aug's first print to the unit, and Aug then revised +127K | `docket/GRADING_CARD_20261201_JOLTS.md` §3e · D:L944 |
| Tue 12/1 10:00 | JOLTS Oct layoffs **rate** (preliminary) | ≤1.1% ⇒ record only. October claims ran 189K to 203K weekly, nothing like a firing wave. Working estimate ≥1.2% about 10%, unregistered | **≥1.2%** ⇒ 🔴 same-day signal CARL + REGINALD via WALTER | The first sign that the firing side is waking. This is the one outcome this week that would route same day | card §3c |
| Tue 12/1 10:00 | JOLTS NET (hires − separations), Sep rev ∧ Oct P; hires level (T-10) | NET positive both months, record only (Sep P +83K). Hires stay well above 5.0M (Sep 5,402K) | Any NET ≤0 ⇒ a "not met" cell ⇒ **packet to PROME the same session**, because re-arming v4 or un-firing v2 is Will's call. Both hires <5.0M ⇒ T-10 🟠, very unlikely (needs `402K` fall) | **No cell moves a score**: v2 has no un-fire letter and v4 has no re-arm letter. A NET within ±50K of zero is noise by the card's own rule | card §3a, §3b, §3d |
| Tue 12/1 10:00 | ISM Manufacturing Nov, **Employment** index | Above 50 (Oct 52.4) | Below 50 starts R3-B's count, but only if ISM Services Employment (Thu 12/3 10:00) is also below 50 | Record only. v3 stays 1 either way. The earliest R3-B fire is the December prints, early January | CATALYSTS row; no card owed |
| Tue 12/1 (session) | **T-07 November** WARN, LayoffAlert `[2ND]` | Well under 50,000 (Oct 22,910; 2026 peak Apr 49,538) | >50,000 ⇒ T-07 fires → CARL, REGINALD | A fire would be the first notice-volume fire since T-07 was revived on 10/28 | `tools/warn_monthly.py`; page must post-date 11/30 |
| Wed 12/2 10:00 | BLS metro Oct (Florida metros) | Record only, `combo:florida` | — | No threshold | CATALYSTS |
| **Thu 12/3 05:30** | Challenger Nov: **LAB-20** (tech YTD growth <+20%, **55%**) and the **v5 demote** | Nov tech cuts `T < 12,742` (Jul to Oct ran 9,867 · 6,103 · 10,799 · 5,576, all under) and AI share <20% (Oct 2.88%) ⇒ **v5 demotes 4 → 2, total 22 → 20/80** | One large tech announcement month (≥12,742) ⇒ LAB-20 FALSE, v5 holds at 4. The SAP "≥10,000" headline is an unverified lead (SAP says undecided) and a non-US firm, so how much of it Challenger would count is UNKNOWN | **The only scheduled score move this week.** A demote means the AI-displacement vector, my one 🔴, cools on its own letter. Direct packet to CARL + HENRY per the card, and a TERRY read | `docket/GRADING_CARD_20261203_Challenger.md` §3d, §3e · D:L943 |
| Thu 12/3 08:30 | Initial claims w/e Nov 28 (Thanksgiving week), CC w/e Nov 21 | Band **B** (186K to 229K), no action. MA moves mechanically `(X − 191,000)/4` | ≤185K ⇒ Kill B leg 1 of 5 and LAB-22 draw 4 (row's ~6% per draw). ≥230K ⇒ v13 1 → 3. Holiday-week seasonal factors are noisy both ways | T-01 needs `X > 407,000` on the MA basis; T-02 needs >300K | `docket/GRADING_CARD_20261203_claims.md` |
| Thu 12/3 10:00 | ISM Services Nov, Employment | Above 50 (Oct 51.4) | Below 50 together with Mfg below 50 ⇒ R3-B leg 1 of 2 | Record only | CATALYSTS |
| **Fri 12/4 08:30** | NFP Nov + revisions: **LAB-24** (Oct ≤+149K as carried, **50%** by design), v8, v17, T-03/LAB-18, T-06 | No lean on LAB-24 (base rate). v17 holds 1 if `N ≥ 300 − (S'' + O')` (+75K on the 11/6 vintage). EPOP above 58.8 ⇒ LAB-18 FALSE (5%) | Net Sep+Oct revision ≥0 ⇒ **v8 2 → 3** (counter completes). N < +75K ⇒ v17 → 2. N <100K with U-3 ≥4.3 or EPOP ≤58.8 ⇒ T-06 | A LAB-24 TRUE means the v2 fire's +150K leg would not have held on the revised figure. It moves nothing (no un-fire letter) and travels to PROME and TERRY as a caveat | `docket/GRADING_CARD_20261204_NFP.md` · D:L1021 |
| Fri 12/11 | Funding (CR) expiry | — | A lapse stops BLS releases and the weekly claims report (UI benefits still paid; KB-LAB-283) | Re-dates every BLS row. Whether any FY27 act passed since 9/2 is NOT verified | re-read at the 12/10 claims grade |

**What a Tuesday 12/1 session owes:** grade JOLTS off its card (LAB-21, layoffs rate, NET record, T-10), write the ISM Mfg employment record, grade T-07 November if the page post-dates 11/30, resolve LAB-21 into PREDICTIONS + SCOREBOARD §A, and packet PROME on any "not met" NET cell. A Thursday session owes the Challenger and claims grades and the w/e Dec 5 claims card. A Friday session owes the NFP grade.

## TERRY

**No packet tonight.** Nothing printed, and the WQ-764 encode changes a dormant rule's wording with no score move, so there is no material finding to send. The one outcome this week that would warrant a TERRY read is the **Thu 12/3 v5 demote** (22 → 20/80). That session sends it.

## What in the brief or launch message turned out wrong

- The packet and D:L1326 say "LABOR encodes at its 12/01 session". The launch message moved it to tonight, and it is done. L1326's 12/02 date can stand or move up.
- Nothing else found wrong. The launch's claims base (189,000 w/e 11/21, continuing 1,697,000 w/e 11/14) matches FRED and STATUS.

## COMPLETION — LABOR — 2026-11-29
STATUS: ✅ DONE
CHANGED: AGENTS/LABOR/STATUS.md, STATUS_DETAIL.md, board_log.tsv, registry/corrections_receipts.tsv, inbox/ (2 files git-mv'd to processed/), PROME/inbox/2026-11-29_from-LABOR_sunday-night.md
RESULT: Inbox 1 + WALTER 1 → 0. WQ-764 A encoded on the v1 letter exactly as ruled (v1 stays 3, total 22/80); COR-20261129-01 receipted NO-OP. LAB-04 and K55/K58/K59 are not decisions for Will. No print since 11/25, no grade. Pre-reads written for 12/1 to 12/4; T-07 November waits for a LayoffAlert page dated after 11/30.
GAPS: No market consensus for this week's prints (CME-hosted pages refused to this machine, not opened). FY27 funding passage since 9/2 not verified. T-07 November not gradable until 12/1 or later.
WILL_NEEDS: None.
FOLLOW-UP: PROME verifies WQ-764 at STATUS (D:L1326, any time now). Wake LABOR Tue 12/1 after 10:00 ET (JOLTS, ISM Mfg, T-07), Thu 12/3 after 08:30 ET (Challenger, claims; v5 demote is live), Fri 12/4 after 08:30 ET (NFP). No Monday wake needed.
