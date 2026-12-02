# OTTO — Forward To-Do (stale intel + fleet parity)

**Updated 2026-11-29 (s050, PROME reader-sweep rows: #13 parked, two stale waits closed, #2a mirror fixed); prior 2026-10-25 (s039, accepted broader stale-file reconciliation); rewritten 2026-10-14 (s029). One list.** It replaces the June–September punchlist (verbatim → `archive/STALE_PUNCHLIST_2026-06-02_to_2026-10-14.md`) and `PEER_PARITY_ROADMAP.md` (verbatim → `archive/PEER_PARITY_ROADMAP_2026-06-09.md`). Both had gone stale while policing staleness.

**Rules:** an item closes with a date and a commit hash, never by deletion; closed items move to § Closed at the next rewrite. Re-audit this list at any closeout that touches an item. Sources: the s028 file review (`research/2026-10-14_file_review/`, reviews A/B/C), DAEDALUS `FLEET_MAP.tsv` (OTTO row, scored 10/01) and the s029 matrix check.

## Open — ranked by what a stale read would make OTTO do wrong

| # | Item | Why it matters | Source | Needs |
|---|---|---|---|---|
| 2 | **DONE 2026-11-05 s041, `4e765ec13`:** THESIS v1.6 landed, six days late, with cold read and bounded diff read | Later cautions from that read remain below | `research/2026-11-05_catchup/READOUT.md` | Closed |
| OT1 | **Owner correction DONE 2026-11-05 s041, `4e765ec13`.** Borrower exit relabelled a hypothesis; positioning section reconciled. Closure is CATO's to record | Lower cold-read cautions left open: unsourced Tricolor cohort percentages are tagged, not sourced; 96% vote pair; BDC mark list at THESIS cross-agent links; "seven years" vs "5+ years" | Cold-read ledger summary in `LAST_COMPLETION.md` | CATO closure; OTTO next thesis touch |
| 2a | **DONE 2026-11-05 s041, `4e765ec13`:** V2 rung added at 15¢ and 35¢, reusing existing lines | Rung met by nothing today | THESIS § V2 recovery rung | Closed |
| 2b | **DONE10/19 s034:** 9/30 outcome-changing late rules/complete-period/source-URL rules folded into THESIS Predictions | Canonical failure rules now at their owner; historical archive remains evidence | THESIS Predictions; evidence`ea329d216` | State commit at finalNEXUSpin |
| 4 | **Source audit DONE10/19 s034; claim STUCK.** Candidate PointPredictive alert measure/consortium denominator and observation clock documented | Literal proven-prevalence source missing; latest2025 data cannot gradeH2-2026. Dead zone preserved, no post-hoc calibration credit; covering-source follow-up11/30/12/31 | forecast-repair/READOUT | OTTO,existing checks |
| 5 | **Refresh DONE10/19**; s034 warehouse judgment55→25%, original55% preserved | No exit found in scope; VRMUNKNOWN. CACC/CPS counterevidence; missing private coverage is uncertainty. Actual Ally/VRM follow-up completed late10/25; Trust V outcome UNKNOWN; secondary call read in s037, primary audio unverified; periodic filing date unverified | cebaa8c61; forecast-repair/READOUT;10/25catchup | OTTO,existing periodic read |
| 6 | **DONE10/19 s034:** four early hits audited through pre-migration Markdown | Exclude01 original-window mismatch/09 unqualified additional baseline; keep08 laterH2 BCRED and27 actualQ1. Strict original score3/8,0.276875 supersedes5/10,0.2400 | forecast-repair/READOUT,history.json,verification.json | `ea329d216` evidence; state at finalNEXUSpin |
| 13 | **PARKED, not owed (s050, 11/29).** `research/TIER2_FORENSIC_SCREEN_SPEC.md`: "build authorised" 7/25 was OTTO's own feasibility gate passing, not a commission from Will or PROME. The spec's own prerequisite, widening the 10-D panel per tier past n=3–4, is unmet (`PANEL_10D.tsv`: 9 deals, 3 tiers). A build is a new study and needs a commission (C9 or Will); no clock is owed until then | An idea, not a debt | Review C L9; spec line 52 | Commission, or nothing |
| 14 | **Archive sweep — remainder** (27 Feb–Mar files moved s029, `c7361651a`; its commit message says 26): `research/WAL/` **stays in place** (s046 11/11 retirement pass kept it because REGINALD, RED and OZK docs reference the path, `archive/research_retired_2026-11-11/README.md`; REGINALD holds a copy of one of the five files, the FHLB note, at `AGENTS/REGINALD/research/FHLB/copies/fleet/`; no hand-over owed, closed s050) · `workbook/STATUS_archive_2026{0325,0608,0725,0803,0814}.md` (links from STATUS_COLD would need re-pointing) · `research/outputs/` Feb packages stay (the research index points into them) | Root retirement rule | Review B L13–L17; review C | OTTO |
| 17 | `TRADE.md` FROZEN since 7/4 | No action unless a position opens | — | dormant |
| 24 | `docket/CATALYSTS.tsv` is 100,404 B (12/01), was 36,889 B on 10/28; long receipt notes in rows are the cause (WINTERKORN, 11/05 spec errata). No boot cap applies (`catalyst_countdown.py` reads it), but WINTERKORN reads it every run | A docket read that truncates misses rows | WINTERKORN_MEMORY_ARCHIVE § Moved 2026-12-01 (PENDING pass), 11-05 SPEC ERRATA | Decide a per-row notes limit or archive swept rows sooner; OTTO |
| 25 | **Boot known limit (PROME B2_READ § Final read G5, 12/01; residue, BLOCKING by the stated test, latent):** an OPEN prediction whose Resolve_Date does not parse is counted nowhere and boot says "0 overdue", OK rc 0 (visible only with `--verbose`); a calendar row whose date does not parse is dropped even from `--verbose`. Not on today's ledgers (both pass, L1). Minors also residue: L2 one stray tab FAILs the whole countdown (2 of 63 calendar versions); G2 trailing tab FAILs; G1 comment above header FAILs; G3 header-only PREDICTIONS reads OK; G8 `BAD_ROWS` never reset; X2 empty "Last output:" block | A hand-typed date like `2026-11-??` hides a due call from the scan that exists to catch it | `PROME/reports/2026-12-01_otto-tuneup/B2_READ.md` § Final read | **Decided s054: fix G5 (and G3, G8) at the next ordinary script touch, no later than 2027-01-31 with B1.** The fix is UNREVIEWED unless Will names a further read; say so in its commit and hand-off. Interim guard until then (corrected 12/01 23:36 after PROME: `--verbose` shows a bad prediction date but NOT a bad calendar date): after any hand edit of either ledger, run from the repo root `awk -F'\t' 'NR>1 && $1 !~ /^[0-9]{4}-[01][0-9]-[0-3][0-9]$/ {print FILENAME": line "NR": "$1}' AGENTS/OTTO/docket/CATALYSTS.tsv; awk -F'\t' 'NR>1 && toupper($6) ~ /OPEN/ && $5 !~ /^[0-9]{4}-[01][0-9]-[0-3][0-9]$/ {print FILENAME": line "NR": "$5}' AGENTS/OTTO/thesis/PREDICTIONS.tsv` (no output = clean; tested s054: silent on live ledgers, names both rows of a `2026-12-0?` calendar and `2026-11-??` OPEN mutation). It checks the shape only: an impossible date such as 2026-02-30 passes it |

## Dated work (lives in `docket/CATALYSTS.tsv`; boot step 5 shows it)

The October20/21 Ally, shelf and T-7 attempts were completed late on October25, recorded in `research/2026-10-25_catchup/READOUT.md` (`1b2d83bd5`); the bounded financing/secondary Ally transcript pass is complete at `research/2026-10-25_financing-terms/READOUT.md` (`e608beeb1`). This does not settle Trust V, primary audio or court outcomes. Existing First Brands/Tricolor next checks remain October27–28; Car-Mart is on its eighth bridge through November1, with BROCK's October30/November2 owner checks. Carvana October28, Exeter approximately October29 and full thesis v1.6/OT1 October30 remain prospective. Exact dates/classes and all remaining observations live in `docket/CATALYSTS.tsv` and STATUS's mirrored timeline.



## Waiting on others, or on Will

| Item | Who | Since | Where |
|---|---|---|---|
| WINTERKORN's 12/04 spawn brief must itself say: no request to veritaglobal.net; the Tricolor docket comes only from Will's hand exports in research/2026-12-01_sweep/manual/ (PROME DOCKET row, 12/01) | OTTO, at the spawn (on or after 12/04) | 2026-12-01 | `docket/WINTERKORN_MEMORY.md` top banner (fd9ebec8d3) |

## Closed

| Item | Closed | Commit |
|---|---|---|
| Charter batch, DAEDALUS 12/01 changelist items 7, 8, 9, 13-rest and 15, on Will's own "yes" (21:07 ET): history to MAINTENANCE, inbox rule, root Git cites, OUTBOX archived, re-spacing; charter v3.2, 43,759 B | 2026-12-01 s052 | `04f0367727`..`10ee1e09d9` |
| WINTERKORN_MEMORY PENDING disposition pass: all 29 blocks 8/14 to 11/27 dispositioned and moved verbatim with older CHANGES, the 11/19 LAST RUN and five superseded CALIBRATION entries; file 90,816 → 31,827 B (98%, rotate-tier, under cap). Dispositions: archive § Moved 2026-12-01 (PENDING disposition pass) | 2026-12-01 s052 | this commit |
| "Will (optional) veto of retiring the FLG 8-K forwarding duty" wait: closed without an ask. The duty was one OTTO wrote for itself on 8/27 and never ran; FLG's own desk reads FLG's filings, so retiring it was OTTO's call (s029, `ec06e74daf`). Never a Will ruling or queue row; PROME asked 12/01 and was told | 2026-12-01 s052 | this commit |
| L5 ruling wait (DAEDALUS): landed. OTTO packet consumed (`AGENTS/DAEDALUS/inbox/processed/2026-10-14_from-OTTO_L5-…`); FLEET_MAP rates OTTO **L5** since DAEDALUS `1e997b58b8` (10/20), last scored 11/18. Wait was stale 40 days | 2026-11-29 s050 (reader sweep row 5) | this commit |
| `research/WAL/` disposition wait (REGINALD / PROME, since 7/07): no hand-over owed; files stay in place as peers' referenced path (item #14) | 2026-11-29 s050 (reader sweep row 5) | this commit |
| #2a V2 rung mirror: STATUS matrix V2 downgrade cell still said "No case-level rung (owed)" 24 days after THESIS v1.6 added it; cell now carries the rung | 2026-11-29 s050 (reader sweep row 1) | this commit |
| #7 bounded bank-report/watchlist maintenance complete: mixed sum retired and five existing names dispositioned; historical-basis/current-rating gaps retained, no repeat source loop | 2026-10-25 s039 | `63cb6063e`; Phase2 READOUT/BANK_OBSERVATIONS |
| CATO OR1 reviewer closure: CLOSED within inspected owner copies at frontier990753244; closure consumed in this repair. OT1 remains separate/open | 2026-10-19 CATO follow-up; reconciled 2026-10-25 s038 | CATO `566c749dc`, `runs/2026-10-19_1322_otto-readiness-review.md` current assessment/OR1 CLOSED |
| #19: bounded historical report-timing study completed October19; October21 T-7 attempt completed late October25. No dependable cadence; October28 actual disclosure/report observation remains prospective | 2026-10-25 s038 reconciliation of existing completions | `cebaa8c61` historical timing; `1b2d83bd5` actual T-7 check |
| Ally comparison sheet: baseline done s032; s033 repairs missing July$8B amendment/cancellation clause, Q3 outcomes still future | 2026-10-19 s032/s033 | `cebaa8c61`, correction`cf2879751` |
| #15: stale memory/history pruned; duplicate lessons consolidated; old boot memory preserved | 2026-10-19 s031 | `3a68e48c1` (archive/lessons), `80aab5846` (memory state) |
| #18: LESSONS rebuilt and boot3a installed, CLAUDEv3.0 | 2026-10-19 s031 | `3a68e48c1` |
| September10-D and M&T10/16 reads; settled calendar residue retired; STATUS headroom restored | 2026-10-19 s031 | `3a68e48c1` evidence; `80aab5846` state |
| #8: CARL independently checked 16/16 EART cells and SDART pair; BLAST ruling (a) computed-basis schema applied. Legacy parser branches remain outside this verification | 2026-10-19 s030 | `a95429b7c` |
| L708 commission #3: bounded attribution returned NO_INSTRUMENT; conditional equities MIXED | 2026-10-19 s030 | `a95429b7c` |
| §2 universal 5-pt handle + Independence (DAEDALUS card priority 2; L5 gate leg) | 2026-10-14 s029 | MAINTENANCE (c) |
| WINTERKORN spec + memory refresh; docket archive split (review C H3/M3/M4/M5/M6/M8) | 2026-10-14 s029 | `8aff72737` |
| PREDICTIONS_ARCHIVE as-made scoreboard + OTTO-04 / OTTO-30 post-mortems (review A M10) | 2026-10-14 s029 | this commit |
| As-made markers on 7 ledger rows, each from git first appearance (OTTO-05 and OTTO-30 written at 60%) | 2026-10-14 s029 | closeout commit |
| OTTO-33 re-examined on its own overdue trigger: 68% → 60% (instrument silent 76 days; ECF 162 read) | 2026-10-14 s029 | closeout commit |
| `EDGAR_8K_MONITOR.md`: frozen bank-watchlist half archived verbatim; FLG cc duty (self-assigned 8/27, never run) retired with reason; method half kept, live users refreshed | 2026-10-14 s029 | this commit |
| `RESEARCH_STATUS.md`: index re-synced (RP-OTT-1.7, 2.5, 3.3, 5.1), queue rebuilt (2 resolved, 1 done, 1 retired, 2 added), Feb vector tables archived | 2026-10-14 s029 | this commit |
| Dead stub scripts archived (`abs_issuance_tracker.py`, `extension_proxy.py`) and `VX_HISTORY.tsv` FROZEN-bannered (items 9–10; closed late — done at `765ee7534`, the list kept them open for three hours) | 2026-10-14 s029 | `765ee7534` |
| Boot shows days since the last WINTERKORN run (🟠 DUE at ≥7; fails closed on an unreadable LAST RUN; 5-case guard test) | 2026-10-14 s029 | this commit |
| Charter version-stamp drift (DAEDALUS F-2) | 2026-09-12 s022 | — |
| Dead `AGENTS/SIGNALS.md` append instruction | 2026-09-02 | — |
