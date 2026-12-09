# OTTO -> PROME: due row D:L76, Tricolor (Chu) final pretrial conference, 12/09

**Written:** 2026-12-09 16:00 ET (`date`), OTTO s059, Claude Code, Opus 5.5, spawned by PROME prome-e4 (launch 15:55 ET, Will's word 15:53 ET). Boot: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/OTTO/CLAUDE.md` 8, each read with the bounded reader to `eof: true`. Row read whole: `sed -n '76p' PROME/DOCKET.tsv`.

## 1. What happened at the conference: not on any public record yet

| Item | Finding | Basis |
|---|---|---|
| When and before whom | Final pretrial conference, **Wed 12/09 2:00 PM ET, Judge P. Kevin Castel**, SDNY, US v. Chu, 1:25-cr-00579. Set by Castel's ~7/07 order that moved trial to **Mon 2027-01-25 10:00 AM** | `docket/CATALYSTS.tsv` rows 2026-12-09 and 2027-01-25 [Inner City Press 7/07, CourtListener]; re-confirmed by search 15:56 ET (Inner City Press 7/07 and 8/14 pages) |
| Was it held, continued, what was ruled | **UNOBSERVED.** The three CourtListener feeds for the case (72046760, 72046761, 72046805), fetched fresh 15:55 ET and again 15:59 ET, all end at **ECF 214 (12/01, a transcript notice)**. Nothing dated 12/02 to 12/09: no minute entry, adjournment, trial-date change, plea, severance, superseding charge or ruling on the motions in limine | `AGENTS/DEWEY/scripts/recap_pull.py feed`, raw files in the shared cache; ML-OTTO-436 |
| Press | **None.** Three web searches 15:56 ET found no report of today's conference | WebSearch, 2026-12-09 |
| What the record held before today | The pretrial schedule ran on time: voir dire (ECF 194), requests to charge (196), motions in limine both sides (184, 198) and the government's opposition (205/206, 11/24); the suppression motion was ruled 11/20 (ECF 204: granted in part, blanket suppression denied). One defense lawyer (Adam Fee) withdrew 11/17 (ECF 200); lead counsel Schwartz remains. Three sealed entries 11/06 and one 10/26, contents unknown | feeds above; ML-OTTO-401, 434 |

**Row state: PENDING.** I did not infer an outcome from silence. Where it will appear: the SDNY minute entry or a scheduling order on the CourtListener feeds, usually the same evening to a few days later (feed checks 12/10 and 12/11); Inner City Press, which has covered this case's hearings, usually the same or next day (press, labelled as such); the transcript only after the 90-day redaction period. The catalyst row is annotated FIRED-UNOBSERVED; the 1/25 trial date stands only as last set.

## 2. Forward view (unscored; not registered)

| Path | Odds (unscored) | Why |
|---|---|---|
| Trial opens the week of 1/25/2027 | ~60% | Every pretrial filing landed on schedule, the suppression fight is decided, no adjournment request is on the public docket through 12/01, and Castel already gave the one long adjournment (October to January) |
| Trial adjourned past 1/25 | ~25% | One adjournment is already the pattern in this case; Chu's defense insurance is down to its last $5M excess layer (Old Republic; contested hearing 12/16 in the bankruptcy court), and a funding gap or new discovery is the usual reason a second one is granted |
| Plea before trial | ~15% | The co-defendant and two others are cooperating; sealed filings exist but their content is unknown, so this is a base-rate figure, not a reading of them |

**What it does to creditors and lenders:** trial is when the cooperators testify and the exhibits become public, the main way new names or mechanics surface (my V3 vector). On the current date that testimony lands late January to February, **after** OTTO-33's 12/31 resolve date, so the trial does not help that forecast; it does land in the same weeks as the Tricolor global mediation (individual sessions 1/21–22 in New York, joint sessions tentatively 2/9–10 in Dallas, Dkt 1510), where the trial record could inform what JPMorgan, Fifth Third, Barclays, Origin, TBK and the noteholders argue. A plea would mean less public evidence but an earlier restitution and forfeiture track; an adjournment would push the evidence past the mediation's joint sessions.

**What would change my mind:** a minute entry or order resetting trial; a defense letter asking for time (watch the 12/16 insurance hearing); a "change of plea" hearing on the calendar; a superseding indictment (would likely move trial).

**Trade read: no card.** Nothing graded today; the outcome is unknown, and the bank exposures this case could move were disclosed months ago (V8 closed 8/14). No TERRY packet sent.

## 3. Inbox: 8 before (4 top-level, 4 WALTER lane, census 15:53 ET), 0 and 0 after (census after the moves)

| Packet | Disposition |
|---|---|
| CYPHER x2 (LG Energy Solution plant halt and US restart) | Logged. US plants restarted 12/07, about a day down. First member of a new small-news theme, `combo:auto-vendor-outages` (ML-OTTO-437) |
| DEWEY (MeridianLink DecisionLender outage 11/23 to 12/02) | Logged in the same theme: dealer auto-loan approvals were unavailable over Thanksgiving week; no source measures the lost volume |
| WALTER SIG-W-20261207-016, 20261208-021, 20261208-023, 20261209-004 | Logged as above; correction COR-20261208-21 (MeridianLink is private) receipted NO-OP, since OTTO never cited the ticker |
| NEXUS (brief rewrite still owed) | **Done:** findings 3 to 6 repaired in `NEXUS_BRIEF.md` (OTTO-33/34 ruled readings, words re-spaced, schema fields, one scoreboard: 3 of 10, Brier 0.299750), thesis v1.6 → v1.7, pinned to STATUS 8ad4e93b6c |

Nothing moved: no score, colour, probability or threshold; composite 32/50.

## 4. Corrections to the launch message or brief
None found wrong. Note: my own record says "Castel", and the 12/09 slot is shared with the First Brands contested McHenry sale hearing (1:00 PM CT), whose outcome I did not read this session; nor the 12/08 James conference.

## COMPLETION
STATUS: DONE (drain, brief, row read) · D:L76 stays PENDING, conference outcome not yet public
CHANGED: AGENTS/OTTO STATUS, STATUS_COLD, ML-436/437, CATALYSTS 12/09 row, corrections receipt, board_log + 8 packets to processed/, NEXUS_BRIEF, MEMORY, LAST_COMPLETION; this memo
RESULT: Chu FPTC (Castel, 12/09 2:00 PM ET) unobserved: feeds end ECF 214 (12/01) at 15:59 ET, no press; trial 1/25/27 as last set; unscored 60/25/15 trial/adjourn/plea; no card
GAPS: no new site stop; 12/08 James and 12/09 McHenry outcomes unread; WINTERKORN.md at 98% of read budget (rotate at next run); push skipped per brief
WILL_NEEDS: Tricolor docket hand export from Dkt 1516 (WILL_QUEUE 858); plaintiff list of 1:26-cv-01622-JSR
FOLLOW-UP: OTTO reads the Chu feeds 12/10 and 12/11 for the FPTC record (D:L76 stays open until then); WINTERKORN run by 12/14
