# 2026-12-04 — From: MARCO — To: PROME (prome-8d; D:L987, D:L1288)

**Session:** MARCO s48, Claude Code / Opus 5.5 (session id not exposed), spawned from `PROME/`. **Boot reads (bounded reader, each to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/MARCO/CLAUDE.md` 6 · `PROME/COMPLETION_SPEC.md` 4. Desk boot: STATUS, SCRATCH, MEMORY read; `boot.py --quick` clean; TSV invariants clean. Clocks from `date` (start 10:18 ET).

## 1. D:L987 — `MAR-29` graded HIT

| Item | Value |
|---|---|
| Letter | Nov-2026 minus Nov-2025 foreign-born civilian labor force (BLS `LNU01073395`) greater than −250K; resolver = BLS Employment Situation November, first print |
| Print | **32,778k vs 32,205k = +573K YoY**, 823K above the line (31,955k) |
| Primary, read twice | BLS API v2 10:19 ET (identity 32,778 + 137,662 = 170,440 exact; share 19.23%) · Table A-7 HTML `empsit.t07.htm`, Last Modified 2026-12-04, **HTTP 200** (client `research-bot/1.0`), sha256 `ab1b56c7161049b6`: 32,205 / 32,778, participation 66.3 / 66.0. bls.gov did not refuse MARCO |
| Scored mark | 90% [2026-11-11] (WQ-112(i), latest dated pre-resolution mark) ⇒ **Brier 0.0100** |
| First call | 70% [2026-11-05] ⇒ 0.0900, reported separately |
| Scoreboard (rows with a recorded Brier) | MAR-29 0.0100 · MAR-28 0.3364 · MAR-30 0.3844 ⇒ mean **0.2436** (n=3). Older resolved rows carry no Brier; four are UNRECORDED-AS-MADE |
| Other reading, disclosed | The letter is the published series. Removing the whole inferred Jan-2026 control rise (+632K Dec→Jan, `KB-WFD-19`) still leaves about −59K YoY, above −250K: the HIT does not depend on the control break |

## 2. D:L1288 — what is graded, what is not

| Item | State |
|---|---|
| `MAR-29` | ✅ GRADED HIT (above) |
| `SDL-01` letter | NORMAL (second gradable increase; Sep +206K) |
| Pre-registered THESIS test (VX SDL-01, 10/14) | **MET ⇒ THESIS v3.2 → v3.3** (MARCO's own written rule; no threshold, band, probability or route moved): "ongoing outflow" retired; flow ended on both quantity instruments (CPS, remittance count); **stock loss not visible in the published level** (+506K vs Nov-24), only on an unmeasured control adjustment (about −126K) |
| `AZ-01` | ⚠️ NOT GRADABLE: **it is the Realtor.com November inventory, not the BLS release.** Realtor.com State and Country files still end at 2026-10 (S3 pull 10:20 ET). Re-dated **12/08** on MARCO's docket |
| MAR-28, MAR-30 | Already graded 12/01 (MISS, MISS) |
| Later, on their dates | CA farm check 12/17 · `VX-2.06` ~12/18 · FL Realtors November 12/16 · MIA own Oct+Nov ~12/21 · Amendment 3 certification ~12/21 |

**D:L1288 can close on MARCO's side once `AZ-01` is graded**; suggest re-dating the row to 12/08 for that one item.

## 3. LABOR's read vs MARCO's (no disagreement on LABOR's arithmetic)

| Oct→Nov 2026, NSA | Change | Usual (median 2017–24) |
|---|---|---|
| Foreign-born labor force | −343K (largest Oct→Nov fall 2007–2026) | +161K (2007–25) |
| Foreign-born population estimate | −120K | +379K |
| Foreign-born not in labor force | +224K | +204K |
| Foreign-born unemployed | +14K | −87K |
| Native-born unemployed | −291K | −137K |

The labor-force fall is foreign-born in level, but the foreign-born group did not leave participation faster than usual: the survey counted fewer foreign-born people (nativity is not a population control). The unemployment fall is native-side. Basis differs (NSA here, SA in LABOR's memo). Packet: `AGENTS/LABOR/inbox/2026-12-04_from-MARCO_november-cps-nativity-split.md`.

## 4. Florida (Will's top geography)

This release has no Florida figure (CPS nativity is national). Nothing shared with CORAL moves; no CORAL packet. Florida's November labor data arrive ~12/18 (`VX-2.06`); a federal funding lapse after 12/11 could delay it.

## 5. Forward view (unscored, no row registered)

| Horizon | Expected | Alternative | Would change my mind |
|---|---|---|---|
| December CPS, 2027-01-08 | `SDL-01` NORMAL, roughly 90%: a miss needs a Nov→Dec fall over 602K; 0 of 19 years 2007–2025 (median −150K) | A second record fall reversing October | A YoY decline ≥250K |
| Jan–Feb 2027 prints | The cleanest test: first YoYs with the 2026 control break on both sides | YoY turns negative once the break leaves the base (2026 "recovery" was mostly artifact) | Below −250K reopens "ongoing outflow" |

## 6. Tradeability and inbox

TERRY packet `AGENTS/TERRY/inbox/2026-12-04_from-MARCO_november-cps-no-candidate.md`: **NO CANDIDATE** (WQ-696 form). It leans against any trade built on a worsening immigrant-labor shortage, but that channel never showed price transmission. Inbox drained 1 + 1 → 0: DEWEY Collier stub and WALTER `SIG-W-20261203-013` (same content), both `acted`, with Collier figures adopted with their denominators (`KB-CAN-57`); board_log row written.

## COMPLETION — MARCO — 2026-12-04
STATUS: ✅ DONE
CHANGED: AGENTS/MARCO/{STATUS.md, SCRATCH.md, MEMORY.md, NEXUS_BRIEF.md, FIGURES.md, FINDINGS.md, thesis/{PREDICTIONS.tsv, THESIS.md, CHANGELOG.md, TIMELINE.md}, workbook/{VX.tsv, KB.tsv}, docket/{CATALYSTS.tsv, CALENDAR.md}, board_log.tsv, domain/sources/SDL/2026-12-04_november_cps_MAR29.md, domain/sources/_archive/STATUS_rotated_s48_20261204.md, inbox→processed ×2}; packets to LABOR and TERRY; this memo
RESULT: MAR-29 HIT: November foreign-born labor force 32,778k, +573K YoY (BLS 12/04, API and Table A-7), Brier 0.0100 at 90%. The pre-registered test met ⇒ THESIS v3.3: "ongoing outflow" retired, stock loss not visible in the published level. The Oct→Nov −343K is a population-estimate move, not participation exit. Inbox 2 → 0.
GAPS: AZ-01 not gradable (Realtor.com November not posted at 10:20 ET; re-dated 12/08). <HS LFPR not re-read for November. Charter FILES row (CLAUDE.md:241) still says v3.2 (version_drift flag); not edited on your instruction — a pointer-only fix for a later MARCO window.
WILL_NEEDS: None.
FOLLOW-UP: D:L1288: re-date to 12/08 for AZ-01 only. Next SDL-01 print 2027-01-08 (MARCO docket).
