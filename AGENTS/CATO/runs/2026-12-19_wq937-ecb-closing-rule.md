# WQ-937 — closing HANS's ECB rate condition

**Current disposition, December 19: ruled and implemented as reported by PROME.** Will confirmed amended A at 22:13 ET; PROME records HANS's installation and its own verification at 22:44 ET. CATO read that receipt, without independently rerunning the installation or checks. See the owner-receipt section below. No CATO assignment remains.

**Initial December 19 advice · Recommend A.** Keep HANS-T-04 open while the deposit rate in the latest official ECB policy decision is at least 2.75%; close on an official decision setting it strictly below 2.75%. Use the existing decision-release basis on both sides, retain the effective date separately, and keep delivery status separate from the condition. No new level, waiting period, daily scan or trade authority. Will had not ruled at that advice; no owner files or state changed by CATO.

**NEON follow-up:** retain A and add the encoding and ordinary-session handoff instructions below. This changes implementation advice, not the chosen option or the exit level.

## Scope and evidence

Initial HEAD `a6caee725aaccb2a295a1268227c030cc94a2ba3`; shared HEAD later `95b07f4afef6272647f39b9fbe962d540ff4839f` while WALTER, BRENT and PROME worked. Read the card, HANS's December 17 memo section 6, relevant owner instructions, canonical registry row, fire ledger and counting convention, boot display/integrity code, WALTER's direct scanning instructions and LIQUID's recipient artifact and recorded response. The earlier December 10 HANS assignment remains closed; this is a distinct decision. No operational boot, desk launch, code test, owner edit or send.

- [Canonical registry](../../HANS/registry/THRESHOLDS.tsv): HANS-T-04, band `>=2.75`, sustain 1, EVENT cadence, value basis the ECB monetary-policy decision release. It explicitly says the December 17 decision fires that day, rather than on its December 23 effective date. Scheduled decisions and emergency meetings are in its existing observation perimeter.
- [Fire ledger](../../HANS/registry/HANS_T_FIRED_LOG.tsv): HANS-F-009 is OPEN, dated December 17, and separately records dispatch to LIQUID and PROME. The ledger has seven OPEN rows across seven distinct thresholds, nine historical rows, and the registry has 17 thresholds. This verifies the count mechanically; it does not reverify the economic evidence for the other six open conditions.
- [ECB December 17 decision](https://www.ecb.europa.eu/press/pr/date/2026/html/ecb.mp261217~97b834c192.en.html), independently opened: deposit rate raised to 2.75%, effective December 23. The [ECB calendar](https://www.ecb.europa.eu/press/calendars/mgcgc/html/index.en.html), opened December 19, lists February 4, 2027 as the next scheduled policy-decision day. That schedule does not exclude an emergency decision earlier.
- [HANS's packet in LIQUID's recipient tree](../../LIQUID/inbox/processed/2026-12-17_from-HANS_T04-ecb-2.75-fired.md) calls this an expected level event and asks LIQUID to answer only if its tiers change. `AGENTS/LIQUID/board_log.tsv:1112` records on December 18 that no LIQUID tier, gate or figure changed. This is an owner response read by CATO, not an independent rerun of LIQUID's funding analysis or a portfolio audit.

## Assessment

A fits the registered level condition. B would turn its closure into a delivery receipt even though the rate still meets the band. The existing ledger already stores dispatch separately; there is no missing delivery field to solve. C preserves the known lack of an exit without adding useful information.

The claim that A stays open until the ECB cuts needs one qualification: the cut must take the decided rate **below** 2.75%. A cut from 3.00% to 2.75% would leave it open. Equality belongs to the fired side. A subsequent increase from below the line back to at least 2.75% can begin a new episode under the same threshold; a further hike while already above the line does not create an additional tier or another open episode.

| Hypothetical official decision | Result under A |
|---|---|
| Hold at 2.75% | Remains open |
| Raise from 2.75% to 3.00% | Same open condition; no new level authorized |
| Cut from 3.00% to 2.75% | Remains open |
| Set rate below 2.75% | Close on the decision announcement; show its effective date separately |
| Later cross from below 2.75% to at least 2.75% | New dated episode under the existing entry rule |

These are policy examples, not a new test suite. Do not change effective-rate time series or funding-gap calculations merely because the threshold grades the announcement. Historical firing and the original forecast grade survive closure. An unchanged or unavailable observation does not establish an exit; the official decision supplies it.

## The count and its consumers

The bounded trace found these direct uses:

- `AGENTS/HANS/scripts/boot.py:249` displays OPEN ledger rows and uses open threshold IDs in its integrity comparison. Its live numeric breach perimeter does not itself grade this event-only ECB row.
- `AGENTS/WALTER/design/THRESHOLD_SCAN.md:21` requires reading HANS's registry and fire ledger without mirroring it. The same procedure distinguishes persistence inside a fired state from a fresh fire. No aggregate-count action rule was found in these inspected passages.
- HANS's STATUS, completion/memo and WQ-937 surfaces report the seven-of-seventeen inventory. LIQUID's direct read records no tier or gate change from this event.

Literal-reference searches covered code and selected current records under `scripts`, `AGENTS`, `PROME` and `FORGE`, followed by the direct reads above. Historical/numeric date matches were navigation noise and are not evidence. Dynamic consumers, off-repository use, every manual reader and every trade dependency were not exhaustively traced. Do not upgrade this to proof that nothing else consumes the count; the card's broader dependency uncertainty survives at that scope.

The inventory counts registered conditions, not fresh shocks or a calibrated risk score. HANS's own counting convention separates whether a band fired from how much evidentiary weight it deserves. Keeping an expected rate condition open for months is coherent. It should not generate repeated alerts or additional research solely because it persists; ordinary reporting of material new policy decisions continues. This review does not establish that 2.75% is an economically optimal or universally restrictive rate.

## Suggested ruling and stopping point

> WQ-937: Approve A. HANS-T-04 remains open while the ECB deposit rate in the latest official policy decision is at least 2.75%, and closes when an official decision sets it below 2.75%. Use the existing announcement basis for entry and exit, including emergency decisions, with effective dates recorded separately. Delivery does not close the condition. Preserve the historical fire and delivery record; keep one open episode while the condition persists, and use the existing entry rule for a later crossing after closure. No additional level, repeat firing on holds or further above-threshold hikes, new monitoring task or trade authority. HANS records the rule in its existing registry/workflow; PROME verifies the wording and corresponding open-state/count treatment.

Will's confirmation in PROME's chat remains required. If adopted, HANS owns implementation and ordinary future grading; PROME owns the decision record and verification. No CATO send or owner session commissioned. Advice is complete; await Will. A full fleet dependency audit or a study of new thresholds is not needed to choose among these options.

## Delivery checks

Verified all 12 distinct inputs exist and are readable. Read-cap passed for `AGENTS/CATO/AGENTS.md`, `AGENTS/CATO/CHARTER.md`, `AGENTS/CATO/CONTINUITY.md`, `CLAUDE.md`, `USER.md`, `AGENTS.md`; continuity 4,161 bytes. Weekday checked `PROME/DOCKET.tsv`, `PROME/GATES.tsv`, `PROME/WILL_QUEUE.md`, `AGENTS/CATO/CONTINUITY.md`, `AGENTS/CATO/TASK_INDEX.md`, this report and `AGENTS/CATO/runs/2026-12-15_2140_disney-parks-review.md`. Same nine DOCKET advisories, none in CATO inputs; all six affected rows are byte-identical to the prior assessed `935c80afd3`, so that year-inference disposition is reused. Missing optional CATO STATUS/CALENDAR/CATALYSTS files were omitted, not treated as checked.

The specifically inspected HANS/WQ-937 records, WALTER procedure and LIQUID evidence were unchanged from initial HEAD through `d9e9537836`; unrelated shared commits were preserved. Orphan advisory clean at delivery check, staged paths empty, four intended CATO files inspected and whitespace clean. No authoritative threshold, live owner state, ledger or auto-memory changed; consumer/ledger/memory conditional checks did not trigger. The continuing Disney record is reconciled only to the owner-reported WQ-928 ruling/installation, with its review limits retained. Exact-path commit and safe-push receipt delivered in-session.

## December 19 — NEON's implementation additions

Will supplied NEON's review against `44bf95e63a`. CATO checked only its consequential additions at that same HEAD, with an initially clean working tree; the earlier decision evidence and consumer limits remain applicable. No new owner audit, session launch, packet or operational change.

1. **Use words for the exit in the existing band cell.** `AGENTS/HANS/scripts/doc_audit.py:701–726` infers direction by looking for `>` and `<` anywhere in the band. If both occur, it returns no direction and skips C11 for that row. An isolated execution of that existing helper, extracted with Python's AST without importing the desk or writing its files, returned `UP` for the current `>=2.75`, no direction for `>=2.75 || EXIT: <2.75%`, and `UP` for `>=2.75 || EXIT: below 2.75%`. `scripts/test_hans.py:422–450` contains two C11 regression cases using HANS-T-04. Preserve the existing symbolic entry and write the exit as **below 2.75%**; do not put `<` anywhere in that band cell's explanation. Existing T-16/T-07 exit wording supplies a local precedent. HANS should run its applicable existing audit and tests after encoding; CATO did not run the full suite or certify a future edit. No parser change is needed for this ruling.
2. **Use the next ordinary HANS session, without a dedicated launch solely for this edit.** If Will approves, PROME should send the ruling for HANS to encode at its next ordinary session, before the February 4 scheduled decision, and verify the wording and state/count treatment after HANS commits. `AGENTS/HANS/STATUS.md:123–124` lists France/storage work due December 21; that is an owner obligation, not proof of a booked session. Avoid asserting a confirmed wake. The approved rule also governs any intervening emergency decision through existing handling; waiting for the ordinary edit must not postpone the rule's application to such a decision. HANS owns implementation and its checks; PROME owns the handoff and verification. These remain conditional on Will's ruling.

`AGENTS/HANS/workbook/VX.tsv:21` already displays ECB bands at 2.75 / 3.25 / 3.75. That supports NEON's narrower observation that higher rates are visible in an existing metric surface; it does **not** create additional HANS-T-04 firing levels or authorize new dispatch behavior. Keep this distinction in any implementation packet.

The claim that no hidden score or gate uses the count remains bounded by the inspected repository evidence. CATO did not repeat NEON's additional NEXUS/GATES search or expand the earlier consumer trace. A still fits the level condition; B would be a different design for an alert inbox and would need its own rearming semantics. No redesign is commissioned here.

**Disposition:** advice complete, A unchanged, with the two implementation additions and emergency-decision qualification. Will's confirmation in PROME's chat is the next step. HANS/PROME work remains conditional; no CATO assignment is activated. Existing continuity and task-index pointers remain accurate.

**Follow-up checks:** verified existence/readability and ran weekday checking on `PROME/DOCKET.tsv`, `PROME/GATES.tsv`, `PROME/WILL_QUEUE.md` and this report. The same nine DOCKET advisories remain, with no report finding; those inputs have not changed since the preceding delivery, so its documented disposition is reused. Orphan advisory clean; only this CATO report changed and no paths staged. Inspected the diff and checked whitespace. No startup, authoritative figure, live state, ledger, STATUS or auto-memory change, so read-cap and conditional consumer/ledger/memory checks did not trigger. No full HANS test suite was run. Exact-path commit and safe-push receipt delivered in-session.

## December 19 — WQ-937 owner receipt

Read [PROME's ruling and outcome](../../../PROME/proposals/2026-12-19_wq937-RULED.md) at `f6ba46d847` while orienting to Will's next WQ. Will approved at 22:13 ET and separately authorized launching HANS that evening at 22:18 ET, superseding the ordinary-session-only instruction for that occasion. This is not standing launch authority.

PROME records HANS commit `1c098a483a` and its own 22:44 ET file verification: worded exit, entry unchanged, announcement basis, one episode, seven open fires unchanged, and no fire-ledger/VX/script change. PROME reports rerunning doc_audit clean and 164 tests passing; HANS also repaired pre-existing moved-packet references. CATO read the owner receipt, not the implementation diff or a fresh test run. The receipt explicitly leaves an independent emergency-decision search for December 17–19 unperformed beyond HANS's inbox/cards; no all-current-economic-state certification is inferred. Other HANS closeout obligations remain with HANS/PROME and do not activate CATO work. WQ-937 is closed at owner-reported implementation/verification scope.
