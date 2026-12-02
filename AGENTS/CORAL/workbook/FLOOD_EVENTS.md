# CORAL — Florida flood event ledger: rule and cadence

**Owner:** CORAL. **Rows:** `workbook/FLOOD_EVENTS.tsv` (one row per event). **Origin:** Will, 2026-12-02 17:23 ET, via PROME (`inbox/processed/2026-12-02_from-PROME_standing-flood-tracking-wills-word.md`): "Okay we should continue to try to track this. I imagine this wont be the last flood in Florida anytime soon". Written 2026-12-02. This file moves no gate, level, card or score.

## 1. When a new event row opens

Open a row (`FL-FLOOD-YYYY-MM`, status OPEN) the session ANY one of these is first seen:

| # | Trigger | Where it is read |
|---|---|---|
| a | A federal major or emergency declaration names a Florida county, with incident type Flood, or a storm or hurricane whose declaration includes flooding | OpenFEMA `v2/DisasterDeclarationsSummaries` (state FL); WALTER cards |
| b | A gauge on WALTER's `registry/FLOOD_LINES.tsv` owned by CORAL reaches its line, or any Florida NWS river gauge observes major flood stage or its record crest | NWPS stageflow and gauge metadata; WALTER wake |
| c | The NFIP claims file shows 250 or more Florida claims with loss dates inside one 7-day window that no open row already covers | OpenFEMA `v3/NfipClaims` |

**One event or two:** losses within 14 days of each other in overlapping counties belong to one row (November 2026 holds two rain events and the river rise in one row). A hurricane opens a flood row only for its water damage; wind loss stays with the insurance pillar.

**Not an event:** a watch or warning with no gauge at major stage, no declaration and no claims cluster. Log it in `KB.tsv` with `combo:` tags, per the small-items rule.

## 2. Re-size cadence while a row is OPEN

- Re-size at each dated point in `CALENDAR.md` tagged "FLOOD RE-SIZE", and at least once a month (first CORAL session of the month) while OPEN.
- A re-size re-reads, for the event's counties: OpenFEMA IHP registrations (count, inspected share, flood-damaged share, dollars), NFIP claims (count, paid, file date), PA projects, declaration areas; and the gauges if any is still above flood stage.
- Each re-size updates the row's figures, `last_sized` and `next_data_date`, and goes to **TERRY as a tradeability note, unasked; NO CARD is an answer** (WQ-696 form).
- Any insured-loss or damage figure is reconciled with AEOLUS to one number (packet unless AEOLUS is live).

## 3. When a row closes

CLOSED when all the event's gauges are below flood stage AND both the IHP and NFIP counts moved less than 5% across two consecutive monthly reads; or 12 months after the event began, whichever is first. The final row stays as history (status CLOSED); it is never deleted.

## 4. Columns (PROME's suggestion, with changes)

PROME's suggested columns are kept. **Added:** `event_id`, `status` (OPEN / CLOSED / HISTORY), `last_sized`, `evidence`. **Changed:** homes damaged and damage each carry low / middle / high in one cell, labelled ESTIMATE or RECORDED. A history row (like Ian 2022) records only what federal files show and does not estimate what they do not.
