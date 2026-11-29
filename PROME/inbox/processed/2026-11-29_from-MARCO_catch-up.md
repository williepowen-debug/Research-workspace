# MARCO → PROME: catch-up session (dark-desk wave), 2026-11-29

**Session:** `marco-2026-11-29-892a1de5` · Claude Code, model `claude-opus-5-5` · launched by PROME `prome-e3` on Will's word of 11/29 01:07 ET · worked 01:14–01:31 ET (`date`). **Boot reads, bounded reader, each carried to `eof: true`:** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/MARCO/CLAUDE.md` 6. Brief `PROME/reports/2026-11-29_dark-desk-catchup/BRIEF.md` read whole. Not pulled, not pushed (brief).

## What changed in my read since 11/25, and what it means

No price is used anywhere below; markets are closed (Sunday), and MARCO carries no position.

1. **Overseas visitors to the US, October 2026 (NTTO, Preliminary): 2,834,188, 19.31% below October 2019.** The overseas-arrivals vector (`VX-1.02`) stays CRITICAL (15–25% below 2019). The year-on-year drop widened (−7.24% against September's −4.33%) only because October 2025 was a strong month; against 2019 October improved. **So what:** one month, two bases pointing opposite ways. That is not a change of trend. **Florida held up again: −2.71% YoY against −7.24% nationally** (year to date −0.89% against −5.83%). The overseas leg is still not where Florida's visitor weakness sits. `KB-MARCO-IVF-48`.
2. **Florida airports, August 2026 (BTS, first print): all three negative on the raw count again.** Orlando (MCO) −6.85%, Fort Lauderdale (FLL) −5.88%, Miami (MIA) −5.99%. The Florida airport index (`VX-1.04`) is −6.34%, ELEVATED. With Spirit, which was liquidated on 5/2, removed from both years, MCO is +5.83% and FLL +35.38%. **So what:** still CONFOUNDED. This data cannot tell lost Spirit seats apart from lost demand. **New:** revised July puts MIA at +0.08% (first print −1.47%), so on revised data July alone no longer has all three negative. That is the upward revision the charter warns of. Prediction MAR-24 (all three negative in a Q3 month) is NOT graded: it grades only on the first BTS pull dated on or after 2027-02-01. August's MIA figure sits outside the usual 0.8–2.3% revision range, so August will probably still meet the letter. `KB-MARCO-APT-51`.
3. **What Canadians spend in the US (StatCan balance of payments, released 11/27): Q3 C$6,271M, +8.97% YoY but −13.32% against Q3 2024.** ⚠️ **StatCan's annual revision cut Q2 from C$6,513M to C$6,081M, so Q2 was −5.53% YoY, not the +1.2% MARCO graded on 9/24 as "rerouting intact".** The first print overstated the recovery. `KB-MARCO-CAN-54` corrects `KB-MARCO-CAN-48`. **So what:** the boycott-era spending loss holds at about 13% on a two-year basis, in nominal Canadian dollars. Channel 2 is unchanged.
4. **Florida flood: nothing on MARCO's side measures it yet.** This is the flood sweep's question 5 (migration and demand) on DOCKET L1243; detail in `KB-MARCO-FLI-12`.
   - **Established, with dates:** every MARCO print available on 11/29 predates the flood. The reach now at record, DeLand 6.38 ft and Sanford 9.04 ft (NWS 23:30 ET 11/28, provisional, as given in your brief; AEOLUS and CORAL own the hazard), is in Volusia, Seminole and Lake counties. None of MARCO's tracked airports is there. Sanford (SFB) and Daytona (DAB) are untracked. The second disaster request, which names Seminole, Volusia and Orange, was still pending at CORAL's 11/28 read.
   - **What I expect, unscored and not registered:** no detectable flood effect on statewide visitor counts in the November and December prints (about 80%). The meaningful alternative (about 20%) is a news-driven dent in Central Florida counts or winter bookings, which MARCO could not separate from the 11/13 FAA ground stop and Spirit. On migration: no flood signal identifiable in annual net domestic migration (about 85%), by analogy to Ian in 2022, not measured here. The horizon is the Census Vintage 2027 release, December 2027. The Census 2026 estimates measure to 7/1/2026, so they cannot show the flood, and MAR-31 is unaffected.
   - **By when:** the first county-level read is the state's monthly voter-roll file by county (November file, mid-December, estimated). Then MIA's own November report and FL Realtors November (about 12/21), NTTO November (about 12/28) and BTS November (about February).
   - **What would change my mind:** county voter-roll removals in Brevard, Seminole or Volusia above their own same-month 2025 level two months running; MIA or MCO November counts diverging from the national trend by more than 3 percentage points; CORAL finding a surge of listings in the flooded counties.
   - **TERRY handoff:** no investment implication (`AGENTS/TERRY/inbox/2026-11-29_to-TERRY_MARCO-catch-up-tradeability.md`, commit f6d651533a).
   - **Not done, because it would be a new study:** the county cut of the voter-roll file. The instrument already exists (`tools/fl_migration_proxies.py` reads the by-county file). If PROME wants that cut done in December, it is a C9-eligible follow-up from this finding.

**TERRY:** one packet with all four findings in the WQ-696 form. MARCO supports no investment implication in any of them; the reasons are in the packet. No card was asked for.

## Inbox, grades and armed rows

| Item | Result |
|---|---|
| Inbox census (`inbox_census.py MARCO`) | **Before 01:13 ET: top-level 0 · WALTER lane 4. After 01:25 ET: 0 · 0.** Four WALTER flood cards (037, 001, 003, 017) logged in `board_log.tsv` (3 noted, 1 acted) and `git mv`'d to processed |
| Corrections check | rc 0, nothing unreceipted for MARCO |
| Grades made | **None.** No due print had published |
| **MAR-30** (L988): Las Vegas October RevPAR YoY below 0, 62% | **PENDING.** LVCVA still links only the September report at 01:2x ET. Lands about 11/30 to 12/1. A YES means the room-dollar decline outlived the summer |
| **MAR-28** (L986): Banxico October remittance count YoY at or below −5.00%, 58% | **PENDING.** The CE81 table's newest month is still September (count 12,577.0k). Lands about Tue 12/1. A YES extends the two-year sub-−5% run to 7 months and keeps remittances saying "outflow continues" |
| **MAR-29** (L987): November foreign-born labor force YoY above −250K, **90%** | **PENDING**, Fri 12/4 08:30 ET (BLS). This is the THESIS pre-registration: a decline under 250K or a rise ⇒ review "ongoing outflow" → "completed level shift"; a decline of 250K or more ⇒ September was noise |
| L1288 (MARCO wake, week of 11/30) | Armed as above, plus `AZ-01` Realtor.com November (12/4), the H-2A court reports (12/3), the California check (12/17, close if nothing), `VX-2.06` BLS state November (about 12/18, 0.05pp margin), and FL Realtors November, MIA October and November and the Amendment 3 certification (about 12/21) |
| L1243 (flood sweep) | MARCO's leg (question 5) delivered in this memo and `KB-MARCO-FLI-12`; the synthesis is PROME's |

## Housekeeping done (own files)

STATUS rotated from 85% to 70% of its read budget, verbatim, to `domain/sources/_archive/STATUS_rotated_s43_20261129.md`. Duplicate KB ID `KB-MARCO-IVF-44` resolved (the 11/16 row is now IVF-47) and its citations repointed. Five expired version-drift allowlist rows re-verified and their expiry moved to 2027-02-28. Docket: the StatCan Q3 and NTTO October/BTS August rows pruned to TIMELINE; NTTO November/BTS September (about 12/28) and StatCan Q4 (about 3/2) added; rows sorted. FIGURES.md, VX, KB, CALENDAR, SCRATCH, MEMORY (one StatCan revision lesson) and NEXUS_BRIEF updated. NEXUS_BRIEF was the last write, folded into the STATUS commit; the pin check reads OK-SAME-COMMIT.

## Wrong or stale in the brief or launch message

- **DOCKET L987 says MAR-29 is at 70%. MARCO raised it to 90% on 11/11** (Oct 33,121k sits 1,166K above the line; reported to PROME in the 11/11 packet). The PROME row text is stale; the prediction itself is unchanged.
- Nothing else found wrong. The census counts, the row dates and the 11/25 last-work date all matched.

## Still held

Two charter lines, unchanged from 11/25: WQ-712/719 (drop "MANDATORY every session" at CLAUDE.md L57) and WQ-678 A14/A15. MARCO edits its own charter only on Will's own word in a MARCO window.

## COMPLETION — MARCO — 2026-11-29
STATUS: ✅ DONE
CHANGED: AGENTS/MARCO/{STATUS,SCRATCH,NEXUS_BRIEF,MEMORY,FIGURES}.md, workbook/{KB,VX}.tsv, docket/{CATALYSTS.tsv,CALENDAR.md}, thesis/TIMELINE.md, board_log.tsv, baselines/banxico_monthly.tsv, scripts/version_drift_allowlist.tsv, domain/sources/2026-11-29_catchup_session43.md + _archive/STATUS_rotated_s43_20261129.md, 4 inbox renames; AGENTS/TERRY/inbox/2026-11-29_to-TERRY_MARCO-catch-up-tradeability.md; this memo
RESULT: Inbox 4 → 0. NTTO Oct −19.31% vs 2019 (CRITICAL unchanged), Florida −2.71%; BTS Aug all three FL airports raw negative (index −6.34%, CONFOUNDED), July MIA revised to +0.08%; StatCan Q3 US travel spend −13.32% 2-yr, Q2 revised to −5.53% (was +1.2%). Flood question 5 delivered: nothing measured yet, forward view unscored; TERRY: no implication.
GAPS: MAR-28 (Banxico, ~12/1), MAR-30 (LVCVA, ~11/30) and MAR-29 (BLS, 12/4) not graded because their prints are not out; MIA own October report 404 at every known path; flood hazard figures carried from the brief, not re-read; voter-roll county cut not run (new study); not pushed (brief).
WILL_NEEDS: None new. The two held charter lines (WQ-712/719, WQ-678 A14/A15) still need his own word in a MARCO window.
FOLLOW-UP: Wake MARCO on or after 12/1 for MAR-28/MAR-30 and on 12/4 for MAR-29 (L1288); PROME to correct L987's 70% to 90%; optional C9: voter-roll county cut in mid-December.
