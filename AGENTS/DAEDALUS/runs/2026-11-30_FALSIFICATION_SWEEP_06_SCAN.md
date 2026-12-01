# Falsification Freshness Sweep — detection layer · run 2026-11-30 · in-content stamps only

**Searched:** 41 falsification surfaces across 29 agents (of 46 in FLEET_DIRECTORY) · threshold 21d behind live STATUS/thesis ref

| Verdict | N |
|---|---:|
| STALE-FLAGGED | 15 |
| CURRENT | 18 |
| FROZEN-OK | 6 |
| EVENT-LOG | 1 |
| DORMANT-SKIP | 1 |

| Agent | Surface | Class | Verdict | Stamp | Ref | Age | Cited/Live | Why |
|---|---|---|---|---|---|---:|---|---|
| CYPHER | `workbook/EXIT_PROTOCOL.md` | thesis/validation | **STALE-FLAGGED** | 2026-10-22 | 2026-11-29 | 38 | -/- | stamp 2026-10-22 is 38d behind live ref 2026-11-29 (threshold 21d) — ⚠ header also carries 2026-11-18, 27d newer than its own stamp: check which one describes the surface |
| FLG | `workbook/EXIT_PROTOCOL.md` | thesis/validation | **STALE-FLAGGED** | 2026-11-07 | 2026-11-29 | 22 | v1.0/v1.0 | stamp 2026-11-07 is 22d behind live ref 2026-11-29 (threshold 21d) |
| GIBBS | `workbook/EXIT_PROTOCOL.md` | thesis/validation | **STALE-FLAGGED** | 2026-10-21 | 2026-11-29 | 39 | -/- | stamp 2026-10-21 is 39d behind live ref 2026-11-29 (threshold 21d) — ⚠ header also carries 2026-11-19, 29d newer than its own stamp: check which one describes the surface |
| HANS | `thesis/KILL_TREE.md` | kill tree/memo | **STALE-FLAGGED** | 2026-08-28 | 2026-11-30 | 94 | -/- | stamp 2026-08-28 is 94d behind live ref 2026-11-30 (threshold 21d) — ⚠ header also carries 2026-11-06, 70d newer than its own stamp: check which one describes the surface |
| HOMER | `thesis/THESIS.md` | kill rail (in-thesis) | **STALE-FLAGGED** | 2026-09-29 | 2026-11-29 | 61 | -/- | stamp 2026-09-29 is 61d behind live ref 2026-11-29 (threshold 21d) — ⚠ header also carries 2026-11-25, 57d newer than its own stamp: check which one describes the surface |
| ISHM | `workbook/EXIT_PROTOCOL.md` | thesis/validation | **STALE-FLAGGED** | 2026-11-06 | 2026-11-30 | 24 | -/- | stamp 2026-11-06 is 24d behind live ref 2026-11-30 (threshold 21d) |
| LIQUID | `workbook/KILL_MEMO_HY_OAS_260.md` | kill tree/memo | **STALE-FLAGGED** | 2026-05-18 | 2026-11-30 | 196 | -/v2.0 | stamp 2026-05-18 is 196d behind live ref 2026-11-30 (threshold 21d) — ⚠ header also carries 2026-10-19, 154d newer than its own stamp: check which one describes the surface |
| MARCO | `thesis/CHANGELOG.md` | changelog/pivot log | **STALE-FLAGGED** | 2026-11-05 | 2026-11-30 | 25 | -/v3.2 | stamp 2026-11-05 is 25d behind live ref 2026-11-30 (threshold 21d) — vintage = NEWEST ENTRY (append-only surface) |
| MIDAS | `STATUS.md:53` | kill rail (in-STATUS) | **STALE-FLAGGED** | 2026-08-07 | 2026-11-30 | 115 | -/- | rail stamp 2026-08-07 is 115d behind its own STATUS 2026-11-30 (threshold 21d) |
| REGINALD | `STATUS.md:103` | kill rail (in-STATUS) | **STALE-FLAGGED** | 2026-10-22 | 2026-11-30 | 39 | -/thesis-BANNERED | rail stamp 2026-10-22 is 39d behind its own STATUS 2026-11-30 (threshold 21d) |
| REGINALD | `thesis/CHANGELOG.md` | changelog/pivot log | **STALE-FLAGGED** | 2026-11-07 | 2026-11-30 | 23 | -/thesis-BANNERED | stamp 2026-11-07 is 23d behind live ref 2026-11-30 (threshold 21d) — vintage = NEWEST ENTRY (append-only surface) |
| VIOLET | `thesis/CHANGELOG.md` | changelog/pivot log | **STALE-FLAGGED** | 2026-09-17 | 2026-11-29 | 73 | v4.1/- | stamp 2026-09-17 is 73d behind live ref 2026-11-29 (threshold 21d) — vintage = NEWEST ENTRY (append-only surface) — ⚠ header also carries 2026-11-29, 73d newer than its own stamp: check which one describes the surface |
| VULCAN | `workbook/EXIT_PROTOCOL.md` | thesis/validation | **STALE-FLAGGED** | 2026-10-30 | 2026-11-30 | 31 | -/- | stamp 2026-10-30 is 31d behind live ref 2026-11-30 (threshold 21d) — ⚠ stamp INFERRED (no labelled freshness claim in header; may be an event date) |
| WAL | `STATUS.md:113` | kill rail (in-STATUS) | **STALE-FLAGGED** | 2026-10-22 | 2026-11-30 | 39 | -/v2.5 | rail stamp 2026-10-22 is 39d behind its own STATUS 2026-11-30 (threshold 21d) |
| WATT | `KILL_MEMO.md` | kill tree/memo | **STALE-FLAGGED** | 2026-09-17 | 2026-11-29 | 73 | -/- | stamp 2026-09-17 is 73d behind live ref 2026-11-29 (threshold 21d) — ⚠ header also carries 2026-11-05, 49d newer than its own stamp: check which one describes the surface |

**⚠ HAS A THESIS, NO SEPARATE FALSIFICATION SURFACE (2):** AEOLUS, OSPREY. **These are candidate findings, not clean rows.** The agent carries a live thesis but no kill tree / exit protocol / validation doc this pattern set can find — so its falsification rail is either embedded in STATUS/TRADE prose (unenforceable by any surface-level check) or absent. Judgment read required per agent.

🔴 **MARKET AGENT, NO THESIS-CLASS FILE AND NO SURFACE THIS SCAN CAN SEE (6) — THESE ARE FINDINGS, NOT A CLEAN BILL:** BROCK, CRUISE, LABOR, SHADE, YURI, ZHAO. Market is the ONE class whose L3 ladder leg REQUIRES a dated falsification surface, so 'not applicable' is never the right reading here. Their rails typically live INSIDE `STATUS.md` (## EXIT RULES / Thesis Kill / tripwires), which this pattern set cannot find. **Hand-verify each: a real rail = extract-and-stamp; no rail = a real L3 gap.** Measured 2026-08-23 across the 7 then in this bucket: 4 real rails, 3 real gaps, 0 not-applicable.

**No thesis-class file, non-Market — falsification not applicable (8):** BARON, CATO, DAEDALUS, DEWEY, NEXUS, ORACLE, RAV, TERRY. Expected for utility/meta agents. ⚠️ This bucket is scoped by CLASS as of 2026-08-23 — it previously swallowed Market agents and printed this same reassuring sentence over them (PAT-078 n+1).

**Thesis file is itself dead-bannered (2):** HAWK, REGINALD — STATUS.md is canonical for these, so their child surfaces are graded on the STATUS clock and NO live thesis version is asserted. A version comparison against a retired parent would read as conformance.

**No live reference clock:** BARON, CATO, DEWEY, RAV — no parseable date in STATUS.md or thesis header, so age comparisons are unavailable for them.
