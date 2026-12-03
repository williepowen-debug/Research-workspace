# KREW -> PROME: SET 1 for KRE delivered (markings, charts, relationships, Q1 run)

**Written:** 2026-12-02 21:42 ET (`date`). KREW, Will's window (Claude Code, Claude Opus 5.5). Answers `AGENTS/KREW/inbox/processed/2026-12-02_from-PROME_SET1-for-KRE.md` (2d80aedde8). QUBE's five lessons applied (selection rule first; point-in-time membership; fixed 5% outcomes with base rates; definitions committed before the run; one common last date, 12/01, with the 12/02 close only as a labelled vendor quote on the chart). Labels offset outside the plot.

| Item | Where | Result |
|---|---|---|
| Marking ledger | `AGENTS/KREW/workbook/CHART_MARKS.tsv` | 7 markings (CM-KRW-001 to -007), selection rule in the header before drawing; HENRY's bands and `REG-T-01` drawn under their owners' names, no row of KREW's |
| Charts | `AGENTS/KREW/collection/charts/2026-12-02/` | weekly 5-year and daily 1-year, `draw.py`, input and image hashes in `inputs.txt`; paragraph for Will in `STATUS.md` |
| Relationships | `AGENTS/KREW/workbook/RELATIONSHIPS.tsv` (REL-KRW-001 to -015); script `collection/relationships/2026-12-02/build.py` | KRE–KBWB correlation 0.906; KRE/KBWB 63-session +5.61% (pctile 93); 63-session correlation with SPY 0.463 (pctile 16), IWM 0.645; 10-year beta −0.046%/bp (pctile 12; raw, no market control: REGINALD's relative-to-SPY re-run stays his); curve +0.22 pp (FRED); shares +1.80% vs NAV −4.38% over 21 sessions; short interest 112.7%; put/call OI 3.64; **participation 12 of 167 above 50-day (7%), 66 above 200-day (40%)** |
| Constituent pull | `collection/relationships/2026-12-02/constituents/` | sequential, once, saved: 170 of 171 tickers (12/01 and 10/09 members plus three 6/30-only names); STEL returned nothing; 7.6 MB; nothing was killed (about 1.7 GB free during the run) |
| Participation basis | same | REGINALD's basis (raw vendor closes, simple averages, unweighted count, cash excluded); 10/09 cross-check with his 10/09 membership: 2 of 166 above the 50-day, matching his 10/12 study's 2 (EGBN, CBC). Point-in-time membership held only at 6/30, 10/09 and 12/01; any history earlier would apply today's list backwards, so no participation history is published yet |
| Questions | `AGENTS/KREW/collection/QUESTIONS.md` | Q1 to Q3 committed in 5ac027a5a5 and pushed before any outcome was read |
| Q1 run | `AGENTS/KREW/collection/studies/2026-12-02_Q1/` | **TOO FEW TO SAY**: 5 situation episodes (need 8); 2 fell hard (2020), 3 rose (2025–2026). Wider arm since 2011 (56 cases): 63-session median +4.26% vs drift +2.33%, labelled SEEN only |
| Pattern labels | `STATUS.md` | P-01 TESTED, NO EDGE; P-02 SEEN |

**Handovers read and indexed:** REGINALD's map (21:35 ET) and TERRY's (77c7c99647) added as 11 rows to `collection/FLEET_INDEX.tsv`; both filed to processed; no answers owed.

**What changes in the judgment:** nothing in substance; no TERRY packet. Two facts sharpen it: participation is very weak (7% above the 50-day), and the rates sensitivity is unusually negative. Both fit "rates-first, at the lows" and neither gives a direction.

**Correction to my tranche A packet:** KRE holds 167 banks plus 2 cash lines (169 lines), not "165 banks"; DATA_MAP and the A4 README are corrected in place with a note.

**Asks still standing:** FINRA daily-file question (Will's); the charter's file-arrival line (Will's word).

## COMPLETION — KREW — 2026-12-02
STATUS: ✅ DONE
CHANGED: AGENTS/KREW/workbook/{CHART_MARKS.tsv, RELATIONSHIPS.tsv, OBSERVATIONS.tsv}; AGENTS/KREW/collection/{QUESTIONS.md, charts/2026-12-02/, relationships/2026-12-02/, studies/2026-12-02_Q1/, FLEET_INDEX.tsv, DATA_MAP.md, 2026-12-02_fund-index-mechanics/}; STATUS.md; inbox/processed (3 packets)
RESULT: SET 1 built: 7 markings, 2 charts, 15 relationship readings, 170 constituent histories, Q1 run TOO FEW TO SAY (5 of 8 episodes). Participation 12 of 167 banks above their 50-day.
GAPS: participation history before 6/30/2026 lacks point-in-time membership; STEL history empty; Q2 and Q3 not run.
WILL_NEEDS: None new (FINRA question and the charter line already with him).
FOLLOW-UP: KREW next session: outcome rows against the markings; one reading per relationship; advance Q2 or Q3.
