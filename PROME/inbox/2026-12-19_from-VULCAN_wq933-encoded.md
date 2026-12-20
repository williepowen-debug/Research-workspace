# VULCAN -> PROME: WQ-933 RULED custom, encoded (S2 escalation unchanged, durable 3 to 2 recovery rule)

**Written:** 2026-12-19T23:59 ET (`date`), VULCAN spawn vulcan-wq933-4c9 (PROME prome-4c9, laptop), Claude Code, Opus 5.5 (claude-opus-5-5); session id UNKNOWN. The brief named the memo `2026-12-20_...`; `date` still gave 2026-12-19 at writing, so the file carries 12-19 as the brief instructed ("use the date `date` gives").
**Boot reads (bounded reader, each to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/VULCAN/CLAUDE.md` 6. Also read whole: SCRATCH, STATUS, the ruling packet, `PROME/proposals/2026-12-19_wq933-RULED.md`, the 12/16 draft, `MEMORY_CYCLE/README.md`, CATO's run from line 40 to the end (the "Consumers" and "December 19" sections).
**Commits:** `bc0cc830dc` (records), `08035fe877` (charter pointer, NEXUS_BRIEF, SCRATCH); this memo in its own commit. Push receipt goes in the SendMessage (it cannot be inside the file it pushes).

## Score state: no change

| | Before (STATUS at 34ea919747) | After (bc0cc830dc) |
|---|---|---|
| S2 | 3 | 3 |
| Composite | 16/25 (S1 3, S2 3, S3 3, S4 3, S5 4) | 16/25, unchanged |
| S2 contract-price band | NOT FIRED | NOT FIRED |
| Recovery rule | did not exist | exists, NOT APPLIED (no qualifying read since the ruling) |

**Stop check (brief item):** from records I already held, both conditions do NOT hold today, so I did not stop. The TrendForce condition fails on its face: the 4Q26 NAND range was lowered on 11/19 (+15–20% to +8–13%) and the 1Q27 NAND range is 0 to −5% (lower bound below zero) [KB-502]. This is not a graded test and was not run as one; no new research was done.

## Where the rule lives

**Live home: `AGENTS/VULCAN/STATUS.md`, EXIT triad table, new row "S2 — SCORE RULES"**, directly under the S2 row. Reason: the charter makes STATUS canonical for scores and keeps self-contained standing rules in that triad (the S1 sub-read precedent). Every other surface points to that row and does not restate it. Every quoted span in the row was checked by script against the ruling record: 11 quoted spans, 0 not word for word.

### The row (after; before: no such row existed)

> | **S2 — SCORE RULES** *(WQ-933 RULED custom by Will, 2026-12-19 23:48 ET, his chat; C on escalation plus a durable 3 → 2 recovery rule; record with his whole words `PROME/proposals/2026-12-19_wq933-RULED.md`. This row is the live home of both rules; quotes are his words. Durable: "no April 30 expiry and no replacement July review deadline. Use existing coverage; add no recurring monitor, checker or research program.")* | **ESCALATION, unchanged:** "Keep S2 = 4 governed by the existing industry contract-price rule. Do not add automatic escalation because Micron guides sequential revenue down or gives a price warning." (The existing rule is the S2 row above: contract −25% QoQ sustained.) "Material adverse company evidence still receives ordinary reporting. Bring any proposed new escalation rule to me separately. Existing authorized entry/re-escalation rules retain their scope; this ruling does not revive expired tests or alter another channel." (Entry rule kept: the 10/15 upgrade rule, THESIS S2.) **RECOVERY 3 → 2:** "At an existing earnings or TrendForce read, the TrendForce-led S2 elevation may return from 3 to 2 when BOTH conditions hold: • TrendForce: its latest applicable quarterly contract forecasts for conventional DRAM and overall NAND cover the same named near-term calendar quarter, both have lower bounds of at least zero, and neither endpoint was lowered from the preceding published range for that same quarter. Use the ordinary quarterly outlook consistently, not whichever quarter gives the desired result. A verified first forecast needs no predecessor. Republishing an already-cut range does not erase its downward revision. Record the forecast dates, target quarter and comparison. • Company evidence: the latest available Micron, SK hynix and Samsung earnings releases/prepared remarks, together with relevant authoritative updates encountered through existing coverage, contain no unresolved sequential DRAM/NAND price-decline or data-center/AI/cloud order-cut, push-out or inventory-digestion evidence for the relevant outlook." "Use each company’s latest available report, not only reports published “in the current quarter.” Carry unresolved evidence across calendar boundaries until superseded or resolved. Do not require three new reports to arrive simultaneously. Preserve resolved warnings as history." "An identifiable customer class can establish an order action without naming an individual buyer. Generic headwind language is not automatically an order cut." **DISTINCTIONS:** "Omitted company forward-price guidance is UNKNOWN and does not alone veto recovery: TrendForce supplies the affirmative price test." "Missing required documents, unread newly available reports or unavailable forecast ranges do not count as clean evidence. Leave the downgrade unassessed and retain the last supported score with its date." "This exit cannot override another still-current, independently sufficient reason for 3 under an existing authorized rule, such as a company-confirmed OEM order cut, or an active contract-price trigger. It is not a new 4 → 2 rule." "Do not retain A’s +2% Micron revenue-growth requirement or its blanket veto for general PC/phone unit weakness. Returning to 2 means “watch,” not an all-clear. Actual qualifying order cuts still matter. Do not carry A’s estimated 5% recovery probability onto this different rule." | **Not applied yet** (encoded 12/19 to 12/20; no existing earnings or TrendForce read since the ruling). Last supported score **3, 2026-12-04** [KB-536, KB-622]. Next existing read registered: TrendForce 1Q27 ranges, about 12/31 (CATALYSTS, estimated date). "Approval alone changes no score." On an actual change: STATUS, VX and composite from then-current scores, route HENRY and NEXUS. | **Recovery NOT APPLIED; S2 stays 3.** Score ≠ the contract-price FIRED flag (band NOT FIRED, S2 row above) |

The two bracketed glosses are mine and add nothing: "(The existing rule is the S2 row above: contract −25% QoQ sustained.)" and "(Entry rule kept: the 10/15 upgrade rule, THESIS S2.)".

## Mirrors changed (before → after)

| File · passage | Before | After |
|---|---|---|
| STATUS header | "...(2) **Micron unchanged:** AMBIGUOUS, QUBE grade MIXED, S2 stays 3 (WQ-933 still open, option C in force)..." (whole 12/18 header rotated verbatim to `archive/STATUS_EXCERPTS_2026-12-19.md`) | "WQ-933 RULED custom (Will 12/19 23:48 ET), encoded... **No score, band, letter or fired count moved; composite 16/25; S2 stays 3, band NOT FIRED.** (1) S2 score rules now live in the triad row "S2 — SCORE RULES": escalation unchanged (4 only by the existing contract-price rule; no automatic escalation on a Micron sequential revenue guide-down or price warning) and a durable 3 → 2 recovery rule (both conditions, no expiry). (2) The 12/16 Option A draft is SUPERSEDED; the 12/17 C grade stands." |
| STATUS matrix, S2 upgrade-trigger cell | "Contract **−25% QoQ sustained**" | "Contract **−25% QoQ sustained** (the only route to 4, WQ-933); down to 2 only by the triad's S2 recovery rule" |
| STATUS S2 live read | "⚠️ **No rule can lower this score:** the 12/16 draft was not installed (WQ-933, option C); the only live move is to 4 on contract −25% QoQ." (rotated verbatim) | "🆕 **12/19 WQ-933 RULED custom (Will 23:48 ET):** the 4 route is unchanged (contract −25% QoQ sustained) and a durable 3 → 2 recovery rule now exists (triad row "S2 — SCORE RULES"); not applied yet, no qualifying read since the ruling; approval moved no score." |
| STATUS bottom line | 12/18 bottom line (rotated verbatim) | "🆕 **12/19 (rule only):** Will ruled how the memory score may move: it still rises to 4 only on the existing contract-price rule (contract prices down 25% or more in a quarter, sustained), and it may now fall back to 2 only when both ruled conditions hold, an industry contract-price forecast test (TrendForce) and a clean read of the latest Micron, SK hynix and Samsung reports; the full wording is the S2 SCORE RULES row above, and a return to 2 means watch, not all-clear. Nothing was re-scored tonight..." plus the 12/18 view in two sentences |
| THESIS S2 line 40 | "No downgrade rule back to 2 exists yet, and..." · "so neither rule exists: S2 stays 3 and has no way down." | struck and dated: "~~No downgrade rule back to 2 exists yet,~~" · "neither rule ~~exists: S2 stays 3 and has no way down~~ existed then: S2 stayed 3." Added: "(2026-12-19T23:55) WQ-933 RULED custom... C on escalation (4 only by the existing contract-price rule, stage 3 above; no automatic escalation on a Micron sequential revenue guide-down or price warning) plus a durable 3 → 2 recovery rule with two conditions... the 12/16 draft is SUPERSEDED. The rule's live home, in Will's words, is the STATUS triad row 'S2 — SCORE RULES'. No score moved; the 10/15 upgrade rule above keeps its scope." |
| `workbook/VX.tsv` VX-VULCAN-S2 | state began "2026-12-18 [KB-612, 613, 621]: S2 3 HELD NOT FIRED..."; threshold "contract -25% QoQ = 4"; as_of 2026-12-18 | new state record prepended (prior kept as "PRIOR RECORD"): "2026-12-19 [KB-622]: S2 3 HELD NOT FIRED; rule change only, no new read. WQ-933 RULED custom...: escalation unchanged, 4 only by the contract-price rule; durable 3 -> 2 recovery rule (TrendForce condition and company-evidence condition, both required), not applied yet; live text STATUS triad row S2 SCORE RULES."; threshold "contract -25% QoQ sustained = 4 (the only route to 4, WQ-933); 3 -> 2 only by the WQ-933 recovery rule, STATUS triad row S2 SCORE RULES"; source prepended with the record; as_of 2026-12-19; score 3 unchanged. LF line endings kept (0 CR before and after). |
| `docket/CATALYSTS.tsv` 12/31 TrendForce row | "No rule can lower S2 (WQ-933 unanswered, option C)." | "S2 3 -> 2 only by the WQ-933 recovery rule (RULED 2026-12-19; STATUS triad row S2 SCORE RULES): this is an existing TrendForce read at which it may apply, both conditions required; 4 only by the contract-price rule." LF kept. |
| `MEMORY_CYCLE/README.md` | 12/17 grade paragraph ("option C; WQ-933 unanswered...") left as the dated record | dated addendum after it: rule only, points to the STATUS row, says the 12/17 grade stands, the draft is SUPERSEDED, the spent tests are not revived |
| `reports/2026-12-16_micron-s2-rule-DRAFT.md` | title "DRAFT, NOT INSTALLED" | banner at top: "SUPERSEDED 2026-12-19T23:55:57-05:00 by Will's WQ-933 RULED custom ruling... Neither Option A nor plain C below was adopted; Option A's route to 4, its +2% Micron revenue requirement, its PC/phone veto, its 2027-04-30 expiry and its 0.05 recovery odds are NOT in force... The text below is the pre-result record, unchanged." |
| `NEXUS_BRIEF.md` CROSS-DOMAIN 12/17 Micron row | "Will gave no word on the draft rule (WQ-933), so nothing can lower the score." | "...(WQ-933) ~~, so nothing can lower the score~~ by the print. 🆕 **12/19: WQ-933 RULED custom (Will 23:48 ET):** S2 reaches 4 only by the existing contract-price rule (no automatic escalation on a Micron guide-down or price warning), and a durable 3 → 2 recovery rule now exists, both conditions required...; full text STATUS triad row 'S2 — SCORE RULES'. No score moved." Next-decision sentence names the 12/31 TrendForce read; As-of and pin bc0cc830dc |
| `CLAUDE.md` (charter) THRESHOLDS | no S2 score-rule note | one pointer paragraph: S2 = 4 stays on the contract-price rule; recovery rule applies when BOTH conditions hold, no expiry; live text is the STATUS row, "do not restate it here". Needed because my closeout checker FAILs step 4b when a ruling reaches STATUS but not the charter; bands unchanged |
| `workbook/KB_GENERAL.tsv` | — | KB-VULCAN-622 (the ruling, its sources, what was preserved); `workbook/KB.tsv` and `MEMORY_CYCLE/S2_FACTS.tsv` regenerated |
| `LESSONS.md` | — | L-158 (ruling row) |

Preserved as instructed: the 12/17 C grade [KB-606, KB-607], every forecast and grade, other desks' classifications, the 10/15 entry rule's scope, the score versus FIRED distinction. No expired test revived (the 10/23 hynix/Samsung test, the 12/02 Micron test and the retired S2 leading indicator stay spent). No monitor, checker, research program, level or escalation rule added. The old 0.05 recovery odds are not carried; they appear only inside the superseded draft and in the banner that says they are not in force.

## Every file changed

`bc0cc830dc`: AGENTS/VULCAN/STATUS.md, THESIS.md, LESSONS.md, MEMORY_CYCLE/README.md, MEMORY_CYCLE/S2_FACTS.tsv (generated), board_log.tsv, docket/CATALYSTS.tsv, registry/corrections_receipts.tsv, reports/2026-12-16_micron-s2-rule-DRAFT.md, workbook/KB.tsv (generated), workbook/KB_GENERAL.tsv, workbook/VX.tsv, archive/STATUS_EXCERPTS_2026-12-19.md (new), and five inbox moves to processed/ (the PROME packet; WALTER 20261218-013, 20261219-004, -008, -009).
`08035fe877`: AGENTS/VULCAN/CLAUDE.md, NEXUS_BRIEF.md, SCRATCH.md, archive/SCRATCH_ARCHIVE_2026-12-19.md (new).
Rotations: ten STATUS passages moved verbatim (each checked present word for word in the prior STATUS by script) to make room for the rule row; one SCRATCH block moved verbatim.

## Checks (command · result)

| Command (from repo root unless stated) | Before edit | After edit |
|---|---|---|
| `python3 AGENTS/VULCAN/boot.py` (run ONCE, 23:51 ET, output kept) | rc 2. Legs 1 to 7 and 10 quiet. Leg 8: META 10-Q backtest FAIL and MU 10-Q backtest FAIL (window UNGRADEABLE; both pre-existing: META known for weeks, MU first recorded in my 12/18 SCRATCH block); CRWV, GOOGL, META 10-K UNGRADEABLE (n<4). Leg 9: COR-20261219-09 unreceipted. Leg 6 listed 12 neighbour-tagged rows (BROCK, ZHAO, ISHM), none new to the S2 rule | not re-run (brief: once). Leg 9 since receipted: `scripts/corrections_boot_check.py VULCAN --receipt COR-20261219-09 --action NO-OP --scope ...` → RECEIPT WRITTEN |
| `python3 AGENTS/VULCAN/scripts/validate_workbook.py` (the brief's `scripts/validate_workbook.py` is this desk script; there is none at repo root) | rc 0, all declared ledgers conform (notes: S2_SERIES 11 and GPU_SERIES 34 ERR sentinels, pre-existing) | rc 0, same notes; VX/STATUS/composite reconcile |
| `python3 AGENTS/VULCAN/scripts/kb_catalog.py --write` | — | "Generated workbook/KB.tsv: 622 rows; canonical sources unchanged" |
| `python3 AGENTS/VULCAN/MEMORY_CYCLE/build_views.py` | — | S2_FACTS 161 rows; S2_PREDICTIONS 6 rows |
| `python3 scripts/read_cap_check.py --agent VULCAN` | rc 0 (13 measured: the 5 inbox files counted) | rc 0 (8 measured, inbox now empty). STATUS 95% of budget, THESIS 86%, SCRATCH 81%, NEXUS_BRIEF 87% (NEXUS's read): rotate-tier, none over |
| `python3 AGENTS/VULCAN/tools/closeout_check.py` | FIRST run rc 1: step 1 and step 3 reconciliation missing, step 4 SCRATCH not dated today (expected before work), STATUS 90% LOOK | LAST run before push rc 1: only STATUS 95% LOOK and "root 2 pushed" FAIL (2 commits not yet on origin); everything else PASS or MANUAL. Step 4b FAILed once ("STATUS records a ruling; CLAUDE.md unchanged") and passed after the charter pointer |
| `bash scripts/orphan_check.sh VULCAN` | — | no likely-yours residue |
| Line endings: `grep -c $'\r'` on VX.tsv, CATALYSTS.tsv, KB_GENERAL.tsv, board_log.tsv | 0 each (LF) | 0 each (LF) |

Not run: `tools/test_edgar_watch.py`, `tools/test_boot_edgar.py`, `scripts/test_validate_workbook.py`, `scripts/test_kb_catalog.py` (no tool, validator or schema edited; the charter requires them only after such edits). Consumer check 1c: no figure superseded (composite unchanged); a grep for "nothing can lower / no way down / WQ-933" outside my desk found only records (WALTER session log, CATO run files, an OSPREY plan), no live claim to packet.

## Inbox (census before → after)

Before: top-level 1 + WALTER/ 4 (matches PROME's 23:50 census). After: 0 + 0 (`PROME/tools/inbox_census.py VULCAN`).

| Item | Judgment | Note |
|---|---|---|
| PROME WQ-933 ruling packet | acted | this encode; moved to inbox/processed/ |
| SIG-W-20261218-013 | info-only | row 2 is my own 12/18 Entity List read (KB-615) |
| SIG-W-20261219-004 | noted | row 6 insurers' AI-debt share (one X account, unverified, SHADE's); row 15 Huawei 2M AI chips (title only). No KB row tonight (scope) |
| SIG-W-20261219-008 | **deferred** | **row 1 TeraWulf $5.25B notes priced, 10.25% at 97.5 (RED read the 8-K Ex 99.1, accepted 12/16).** This is my owed S5 band read (final terms against launch talk). Not urgent by my charter: S5 is already 4 (n=2), and at most one more event could be added; I flag it so you can decide whether to wake me before the next registered session. Row 7 Jupiter pipeline delay: title only, noted |
| SIG-W-20261219-009 | noted | correction of card 004 row 14 (SpaceX); not routed to me, no record of mine cites it; COR-20261219-09 NO-OP |

## Encodability and conflicts

Every sentence of sections 1 to 3 and the duration sentence of section 4 is encoded word for word; **no sentence was refused and none conflicts with an existing authorized rule of mine.** Two readings to note, neither a conflict:
1. "an active contract-price trigger" (section 3) is his example of an independent reason for 3. My only contract-price rule is the S2 band (contract −25% QoQ sustained = the route to 4); I hold no separate contract-price rule that sets 3. I encoded his words as written and invented no term. If he meant a specific trigger, it does not exist in my files yet.
2. "the existing industry contract-price rule" is read as my STATUS S2 row "contract −25% QoQ sustained" (VX threshold said "contract −25% QoQ = 4"). The charter's THRESHOLDS table also carries yellow (flat) and orange (−10%) labels on the same metric; those are band labels, not score routes, and were not changed.

## Defects in the brief (for your record)

- `scripts/validate_workbook.py` does not exist at the repo root; the validator is `AGENTS/VULCAN/scripts/validate_workbook.py` (run, rc 0).
- The memo date: the brief's example filename said 2026-12-20, `date` gave 2026-12-19 at writing; I followed "use the date `date` gives".
- The brief named no charter edit; my own closeout checker (step 4b) requires the charter to carry a ruling recorded in STATUS, so the charter gained one pointer paragraph (no band, route or authority moved).

```
STATUS: ✅ DONE
CHANGED: AGENTS/VULCAN/{STATUS.md, THESIS.md, CLAUDE.md, NEXUS_BRIEF.md, SCRATCH.md, LESSONS.md, MEMORY_CYCLE/README.md, MEMORY_CYCLE/S2_FACTS.tsv, board_log.tsv, docket/CATALYSTS.tsv, registry/corrections_receipts.tsv, reports/2026-12-16_micron-s2-rule-DRAFT.md, workbook/KB.tsv, workbook/KB_GENERAL.tsv, workbook/VX.tsv, archive/STATUS_EXCERPTS_2026-12-19.md, archive/SCRATCH_ARCHIVE_2026-12-19.md}, 5 inbox moves; this memo
RESULT: WQ-933 encoded in Will's words at STATUS triad row "S2 — SCORE RULES" (escalation unchanged, 4 only by contract −25% QoQ sustained; durable 3 → 2 recovery rule, both conditions, every section 2 and 3 distinction, no expiry); mirrors point to it (matrix, S2 read, THESIS, VX, CATALYSTS, README, brief, charter); draft SUPERSEDED. S2 3, composite 16/25, band NOT FIRED before and after. Inbox 1+4 → 0+0. Commits bc0cc830dc, 08035fe877.
GAPS: No sentence refused, no conflict. boot.py rc 2 is pre-existing (META and MU 10-Q backtest FAILs); STATUS at 95% of its read budget (rotate next session).
WILL_NEEDS: None.
FOLLOW-UP: PROME verifies the encode (DOCKET 1775). TeraWulf S5 band read DEFERRED to my next session (your call whether sooner). Recovery rule first applies at the TrendForce 1Q27 read about 12/31.
```
