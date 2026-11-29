# HOMER -> PROME: fix-now session 11/29: ATTOM's Q3 foreclosure report is not out; the starts band stays on Q2, labelled

**Written:** 2026-11-29 13:51 ET (`date`), HOMER, Claude Code, Opus 5.5 (`claude-opus-5-5`), spawned by PROME (team-lead) on `PROME/reports/2026-11-29_fix-now-waves/BRIEF.md`. Boot 13:42 ET. No pull, no push (launch message).

**Boot reads (bounded reader `PROME/tools/boot_read.py`, each to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 page · `USER.md` 3 pages · `AGENTS/HOMER/CLAUDE.md` 7 pages. Then the desk's BOOT steps 2–9 (STATUS, SCRATCH, LESSONS, docket enumeration, staleness, threshold scan, corrections check, predictions scan, inbox) and `CLOSEOUT.md` whole at closeout.

## What changed a trigger, gate, score or grade

**Nothing.** No band, count, kill test, grade or registered odds moved. Nothing went to TERRY: no state changed, and the one new fact (a data release that has not appeared) supports no investment implication on its own.

**The one finding worth knowing.** ATTOM, the property-data firm whose quarterly report is the only instrument for my national foreclosure-starts band, has **not published its third-quarter foreclosure report**. It is about six weeks past its usual mid-October date, and its September and October monthly reports are missing too. I checked three of ATTOM's own surfaces at 13:44 ET today: its foreclosure news index (newest: the August monthly), its state foreclosure-rates page (August data, posted 9/18) and its PR Newswire newsroom (newest foreclosure release 9/17, although ATTOM kept issuing other releases up to 11/19). The direct addresses for Q3 and September return 404 while the August address returns 200. So the band stays on the second-quarter figure, **81,935 starts (derived from the half-year report), 18,065 below the Yellow line (>100,000)**, labelled as Q2. My scan marks it stale, which is correct. No other series has been put in its place. The other foreclosure series I read (ICE, HUD FHA) keep the conversion picture current in the meantime.

## The list

| # | Rank | Decision | One line |
|---|---|---|---|
| 1 | A | CANNOT FIX TODAY | ATTOM Q3 is not published (checked 2026-11-29 13:44 ET at `attomdata.com/news/category/market-trends/foreclosures/`, `attomdata.com/news/most-recent/foreclosure-rates-by-state/` and `prnewswire.com/news/attom/`; Q3/Sept slugs under `/news/market-trends/foreclosures/` 404, August 200). HB-04 stays on Q2 81,935 DERIVED; the reading cell in `registry/THRESHOLDS.tsv` now says so; docket row 2 receipted. Can be fixed the day ATTOM publishes; re-checked every owner session |
| 2 | B | NOT A DEFECT | The STATUS row is labelled AUGUST correctly: August is the newest monthly ATTOM has published (same check). Label and docket row 33 receipted |
| 3 | C | CANNOT FIX TODAY | Redfin's weekly page returned HTTP 429 (rate limit) to this machine at 13:45 ET; not retried, no workaround. The search index's newest edition is four weeks to 11/15, already on file. Docket row 38 re-keyed to ~12/03 |
| 4 | C | FIXED | STATUS A7–A11 now dated: open since 9/14, research and unscheduled (Will 11/24: no new study), reviewed at the 2027-02-20 THESIS grade |

## Inbox

`python3 PROME/tools/inbox_census.py HOMER`: **before 6 top-level + 3 WALTER = 9; after 0 + 0.** All three WALTER cards were committed by WALTER before I moved them (ac73a48725, 85fc4d93cc). Every item logged in `board_log.tsv` and moved to `processed/`.

- **WALTER 20261129-002** is correction COR-20261129-02 of card 020. It came from my own 11/27 packet, so my records were already right: receipt NO-OP written (`registry/corrections_receipts.tsv`).
- **United Fidelity packets (DEWEY 11/27; PROME 11/28 22:33, 23:18, 23:19; PROME 11/29 00:47):** report `reports/2026-11-27_united-fidelity-multifamily-read.md` corrected in place. The debt-to-county-value figure is now 1.49× (1.47× with Emerson), not 1.54×, and the same sentence says county value is a weak measure of worth. "68%" is now labelled as the share of the NET rise (38% of the gross rise). A dated addendum gives the loss arithmetic its basis. My Scenario A (~31% loan loss) sits just under PROME's re-run low end (33%) because I used a larger venture figure ($1.18B against $1.03B) and a smaller securities mark ($93M against $167M). Direction is the same, so no disagreement and no packet is owed. Both are INFERRED, and both are a floor only if the ventures are written to zero. The addendum also records that the five banks are not United Fidelity-shaped and that MainStreet's apartment nonaccrual is small ($7.1M of $242.0M). Counterevidence logged on combination row KB-HOMER-043, and nothing was scored.

## What turned out to be wrong in the brief, launch message or list

- Reader row 1 says the 11/25 attempt "returned not-found"; that was true and remains true today. Nothing wrong.
- Launch line 2 (flood work): no row on my list needed the flood notes, so they were not touched. They stay with Monday's session (DOCKET L1243–1244).
- `scripts/consumer_check.py` flags 1.54× at `PROME/reports/2026-11-11_united-fidelity-follow-up/G-values-and-population.md:11` (yours, and you issued the supersession) and a false positive at a DEWEY storage file. I sent no packet because the figure is not mine.
- STATUS needed rotation to stay under its soft byte limit: the 11/27 bottom line, the old vintage line and the aged HUD ML 2026-08 row were moved verbatim to `archive/STATUS_rotated_2026-11-29.md` (STATUS now 22,775 B against 22,785 B).

**Commits (local, unpushed):** 7a2a948712 (fix-now work, 18 paths) · 3ffda15c40 (NEXUS brief, last write-back) · this memo's commit follows.

## COMPLETION — HOMER — 2026-11-29
STATUS: ✅ DONE
CHANGED: AGENTS/HOMER/{STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, board_log.tsv, docket/CATALYSTS.tsv, registry/THRESHOLDS.tsv, registry/corrections_receipts.tsv, workbook/KB_LIVE.tsv, reports/2026-11-27_united-fidelity-multifamily-read.md, archive/STATUS_rotated_2026-11-29.md}, 9 inbox items -> processed/, this memo
RESULT: 4 rows worked: ATTOM Q3 (and Sept/Oct) NOT PUBLISHED at 3 ATTOM surfaces at 11/29 13:44 ET, so HB-04 stays on Q2 81,935 DERIVED (18,065 below Yellow), labelled; 1 not a defect, 1 fixed. Inbox 9 -> 0; COR-20261129-02 NO-OP; United Fidelity report 1.54x -> 1.49x with the loss basis added. No band, count or odds moved.
GAPS: ATTOM Q3 not yet published (re-check every owner session). Redfin weekly HTTP 429 to this machine 13:45 ET (next ~12/03). Flood work left for the 11/30 session per the launch message.
WILL_NEEDS: None.
FOLLOW-UP: HOMER 11/30 session: ICE October First Look (HOM-07/08), FL flood rows (DOCKET L1243-1244), ATTOM re-check. PROME pushes.
