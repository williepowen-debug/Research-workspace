<!-- scanner output, captured 2026-12-21 13:34 EST at HEAD ce6c69ddaf; python3 AGENTS/DAEDALUS/scripts/falsification_scan.py, rc 1 (flags present); scanner last changed b90eafb315 2026-12-02 (the label-set fix, runs/2026-12-02_SCANNER_LABEL_FIX.md), so this is its first sweep run after that fix -->
# Falsification Freshness Sweep — detection layer · run 2026-12-21 · in-content stamps only

**Searched:** 41 falsification surfaces across 29 agents (of 48 in FLEET_DIRECTORY) · threshold 21d behind live STATUS/thesis ref

| Verdict | N |
|---|---:|
| STALE-FLAGGED | 8 |
| CURRENT | 25 |
| FROZEN-OK | 6 |
| EVENT-LOG | 1 |
| DORMANT-SKIP | 1 |

| Agent | Surface | Class | Verdict | Stamp | Ref | Age | Cited/Live | Why |
|---|---|---|---|---|---|---:|---|---|
| CYPHER | `workbook/EXIT_PROTOCOL.md` | thesis/validation | **STALE-FLAGGED** | 2026-10-22 | 2026-12-21 | 60 | -/- | stamp 2026-10-22 is 60d behind live ref 2026-12-21 (threshold 21d) — ⚠ header also carries 2026-12-17, 56d newer than its own stamp: check which one describes the surface |
| FLG | `workbook/EXIT_PROTOCOL.md` | thesis/validation | **STALE-FLAGGED** | 2026-11-07 | 2026-12-21 | 44 | v1.0/v1.0 | stamp 2026-11-07 is 44d behind live ref 2026-12-21 (threshold 21d) |
| GIBBS | `workbook/EXIT_PROTOCOL.md` | thesis/validation | **STALE-FLAGGED** | 2026-11-19 | 2026-12-18 | 29 | -/- | stamp 2026-11-19 is 29d behind live ref 2026-12-18 (threshold 21d) |
| HOMER | `thesis/THESIS.md` | kill rail (in-thesis) | **STALE-FLAGGED** | 2026-11-20 | 2026-12-17 | 27 | -/- | stamp 2026-11-20 is 27d behind live ref 2026-12-17 (threshold 21d) — ⚠ header also carries 2026-12-16, 26d newer than its own stamp: check which one describes the surface |
| LIQUID | `thesis/CHANGELOG.md` | changelog/pivot log | **STALE-FLAGGED** | 2026-08-28 | 2026-12-21 | 115 | v2.0/thesis-BANNERED | stamp 2026-08-28 is 115d behind live ref 2026-12-21 (threshold 21d) — vintage = NEWEST ENTRY (append-only surface) — ⚠ header also carries 2026-12-02, 96d newer than its own stamp: check which one describes the surface |
| LIQUID | `workbook/KILL_MEMO_HY_OAS_260.md` | kill tree/memo | **STALE-FLAGGED** | 2026-10-19 | 2026-12-21 | 63 | -/thesis-BANNERED | stamp 2026-10-19 is 63d behind live ref 2026-12-21 (threshold 21d) — ⚠ header also carries 2026-12-16, 58d newer than its own stamp: check which one describes the surface |
| REGINALD | `STATUS.md:101` | kill rail (in-STATUS) | **STALE-FLAGGED** | 2026-10-22 | 2026-12-21 | 60 | -/thesis-BANNERED | rail stamp 2026-10-22 is 60d behind its own STATUS 2026-12-21 (threshold 21d) |
| WATT | `KILL_MEMO.md` | kill tree/memo | **STALE-FLAGGED** | 2026-09-25 | 2026-12-18 | 84 | -/- | stamp 2026-09-25 is 84d behind live ref 2026-12-18 (threshold 21d) — ⚠ header also carries 2026-11-05, 41d newer than its own stamp: check which one describes the surface |

**⚠ HAS A THESIS, NO SEPARATE FALSIFICATION SURFACE (4):** AEOLUS, KREW, OSPREY, QUBE. **These are candidate findings, not clean rows.** The agent carries a live thesis but no kill tree / exit protocol / validation doc this pattern set can find — so its falsification rail is either embedded in STATUS/TRADE prose (unenforceable by any surface-level check) or absent. Judgment read required per agent.

🔴 **MARKET AGENT, NO THESIS-CLASS FILE AND NO SURFACE THIS SCAN CAN SEE (6) — THESE ARE FINDINGS, NOT A CLEAN BILL:** BROCK, CRUISE, LABOR, SHADE, YURI, ZHAO. Market is the ONE class whose L3 ladder leg REQUIRES a dated falsification surface, so 'not applicable' is never the right reading here. Their rails typically live INSIDE `STATUS.md` (## EXIT RULES / Thesis Kill / tripwires), which this pattern set cannot find. **Hand-verify each: a real rail = extract-and-stamp; no rail = a real L3 gap.** Measured 2026-08-23 across the 7 then in this bucket: 4 real rails, 3 real gaps, 0 not-applicable.

**No thesis-class file, non-Market — falsification not applicable (8):** BARON, CATO, DAEDALUS, DEWEY, NEXUS, ORACLE, RAV, TERRY. Expected for utility/meta agents. ⚠️ This bucket is scoped by CLASS as of 2026-08-23 — it previously swallowed Market agents and printed this same reassuring sentence over them (PAT-078 n+1).

**Thesis file is itself dead-bannered (3):** HAWK, LIQUID, REGINALD — STATUS.md is canonical for these, so their child surfaces are graded on the STATUS clock and NO live thesis version is asserted. A version comparison against a retired parent would read as conformance.

**No live reference clock:** BARON, CATO, DEWEY, RAV — no parseable date in STATUS.md or thesis header, so age comparisons are unavailable for them.
