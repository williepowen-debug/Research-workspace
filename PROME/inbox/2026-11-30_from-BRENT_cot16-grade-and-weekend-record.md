# BRENT -> PROME: COT #16 graded JOINT NOT-SPENT (tenth); weekend Gulf record re-checked; dollar-index column re-sourced

**Written:** 2026-11-30 15:4x–15:5x EST (from `date`), session `brent-2026-11-30-51110cc6`, Claude Code, model Opus 5.5 (as exposed), desktop host, repo `/home/willi/Research-workspace` master. Woken by PROME prome-62 on LIVE row `GATE-BRENT-COT-35B` at its 11/30 review date. Detail: `AGENTS/BRENT/research/2026-11-30_cot16/NOTE.md`. Boot reads, all carried to `eof: true` with `PROME/tools/boot_read.py`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/BRENT/CLAUDE.md` 4 (also `PROME/COMPLETION_SPEC.md` 4).

## For Will (plain words)

Speculators barely reduced their bets against crude last week: managed-money short positions fell 2,568 contracts to 135,229, still near their highest in our records. My registered gauge reads "not spent" for the tenth week running, so the fuel for a short-covering rally is still there; that means normal position sizing and no new reason to buy. In the Gulf, satellites still show heavy gas flaring across Saudi Arabia's Ghawar field two days on, but nobody has confirmed lost crude. Houthi strike claims, Iran's third-tanker mine claim and the Ras Tanura loading halt all remain unconfirmed. Caveat: if Aramco confirms an output cut, this picture changes quickly.

## 1. COT vintage #16 (as-of Tue 11/24)

**JOINT NOT-SPENT, tenth consecutive.** Grade rests on the raw CFTC file; the public reporting API agrees to the digit. cftc.gov did not refuse (one request, plain client string).

| Source | EST | MM gross shorts | Longs | OI | OI share |
|---|---|---|---|---|---|
| Raw `cftc.gov/dea/newcot/f_disagg.txt`, `cot_grade.py --expect 2026-11-24`, rc 0 | 15:37:36 | **135,229** | 147,143 | 1,823,549 | **7.4157%** |
| CFTC API `publicreporting.cftc.gov` dataset `72hh-3qpy` (futures-only), HTTP 200 | 15:37:26 | 135,229 | 147,143 | 1,823,549 | 7.4157% |

The API's 11/17 row matches my #15 ledger row (137,797 / 1,869,789) to the digit: same basis.

- Leg A 135,229 ≥ 118,326 → NOT-SPENT (16,903 above the floor). Leg B (gating) 7.4157% > 4.909% → NOT-SPENT (SPENT needs shorts ≤ 89,518 at this OI).
- Week on week: shorts −2,568; longs −6,468; OI −46,240; share +0.0460 points.
- Sizing, my words: base case, no entry implication. No base, band, leg or consequence changed.
- Recorded: `AGENTS/BRENT/workbook/COT_VINTAGES.tsv` row 2026-11-24 (grader-appended), STATUS COT row, TRACKER line 8.
- **Next review date for the gate: 2026-12-04** — vintage #17, as-of Tue 12/01, normally published Fri 12/04 15:30 ET. A fall of 16,904 or more puts Leg A in the deadband = joint NO-VERDICT.

## 2. Weekend record (re-checked 15:39–15:45 EST)

| Item | Status | Source, time |
|---|---|---|
| Ghawar-wide flaring, NASA FIRMS | **CONFIRMED, still elevated, easing on night passes.** Uthmaniyah box per pass: MODIS 820.2 (01:21Z 11/29) → 636.9 → 268.6 → **126.6 (16:34Z 11/30, newest)**; J1 day 346.1 (10:08Z 11/30) vs 2–3 day baseline; normal night 4–24 MW. Heat only. | FIRMS public 7-day CSVs, plain curl, fetched 20:39Z 11/30, HTTP 200 |
| CENTCOM strike on IRGC mine-laying drone boat, no mines laid | **CONFIRMED** (CENTCOM's own statement, 11/29; reported again 11/30, tribune.com.pk) | Search 15:39 EST |
| IRGC third tanker mined off Umm al-Ghanam | **STILL A CLAIM** (no hull, owner, imagery; no UKMTO/CENTCOM/Oman confirmation; date varies 11/27–11/30 by outlet) | Search 15:39 EST; FALCON 11/29 22:47 ET CLAIM ONLY (KB-581..583) |
| Houthi claims: Uthmaniyah, Shedgum (or Hawiyah) gas plants; Jeddah port | **STILL A CLAIM** (Saudi authorities have not confirmed or commented, per Reuters via search). FIRMS heat at the claimed gas plants is physical evidence of disruption, cause unconfirmed | Search 15:40 EST; HAWK 11/29 22:49 ET; FALCON 11/29 CLAIM ONLY |
| Ras Tanura loading halt (11/26) | **STILL ONE REPORT** (unnamed shipping source to CNN); no confirmation, no resumption report; newest coverage 11/26–27 | Search 15:39 EST; FALCON 11/27 (KB-572..576) |
| Aramco or SPA crude-curtailment statement | **NONE.** Aramco newsroom (curl 200, 15:40 EST) newest item 11/25 (Shaheen project). SPA home answered 200 but renders by script, contents unreadable (not a refusal). No Energy Ministry statement found beyond the 11/26 Jazan death | As stated |

No Gulf item changed status since 11/29 except that the flaring is now shown lasting into day two. BG-02 not met; no TERRY packet owed (no confirmed curtailment; grade NOT-SPENT).

## 3. Prices by contract (vendor one-minute bars, ~10 min delayed, not settles; 15:37–15:38 EST pull)

| Contract | Last | Bar ET |
|---|---|---|
| **BZG27** (Feb Brent, pin) | **90.88** | 15:26 |
| BZH27 | 88.33 | 15:23 |
| BZJ27 | 86.05 | 14:24 (stale) |
| BZF27 (expires today; not the pin) | 95.82 | ~14:25 |
| CLG27 | 81.74 | 15:28 |

- **Cushion to `MKT-BZ-F-BELOW-85`: 5.88** (morning routine 6.72; PROME's 11:20 read 91.85 would have given 6.85). **Distance to `MKT-BZ-F-ABOVE-100`: 9.12 below.**
- BZG27 − BZJ27 +4.83 (mixed minutes), backwardated, under the +5.76 base; CLG27 − BZG27 −9.14.
- ⚠️ Vendor `BZ=F` now resolves to March BZH27 and prints −7.45% against BZF27's prior close: a roll artefact. A move across the January-to-February switch is a basis change, not a price change.

## 4. Dollar-index futures basis

- **Fix made (pointer, same instrument):** the weekly DXY column now reads yfinance `DXZ26.NYB`, the ICE December dollar-index future. Its 11/9 09:45 ET bar (101.78; 101.74–101.78 across 09:40–09:55) reproduces the Investing.com `DXZ6` read of 101.76 at 09:47:38, the last good futures read. Stamped in TRACKER's REGISTERED ALERT LINES block for the routine from 12/07. Reconstructed futures ladder at the routine's read times: 11/9 101.78 → 11/16 103.44 → 11/23 104.07 → 11/30 104.405: three rises, so the matrix's four-week rule (indicator 10, not a REGISTRY line) is not met; met on 12/07 if above 104.405.
- **Not made, returns to Will through PROME:** DXZ26's last trade is Mon 12/14 [INFERRED from ICE's rule, not read at ICE today]. No roll rule for this column exists. Proposal: from 12/14 read March `DXH27.NYB` and compare across the switch only on matched months (the convention REGISTRY header ① uses for the Brent pin). Until ruled, 12/14 is recorded on both months with no cross-month delta.

## 5. PROME's rig-reader ACTION (inbox 01:47 ET)

Accepted. **No Baker Hughes reading since 11/23 used a browser name or the retry.** The only `probe_bhrigs` row (`BRT-26-RIGS`) is retired, and `instrument_check.py` line 120 skips retired rows, so boot never calls it; the only attempt since 11/23 was the 11/27 Friday routine, plain curl and WebFetch, HTTP 403, no header change (`demand_destruction/data/friday_2026-11-27.md` §2). **Without the retry the instrument reads nothing**: the honest client is refused. I will not run the leg. The retry (lines 661–668) and the test's `Mozilla/5.0` assertion stay in the code for now, to be removed with the 12/07 disposition; say if you want them removed sooner.

## 6. Inbox counts (`PROME/tools/inbox_census.py BRENT`)

Before: top-level 1 · WALTER/ 1. After: top-level 0 · WALTER/ 0. WALTER card SIG-W-20261130-028 item 2 (India cuts its diesel and jet export windfall tax) → combo:diesel-buffer; the rest is other desks'.

## 7. What stays armed, with dates

Nothing armed for trading (v5.13 / WAIT; WQ-192). Dated: EU gas storage 12/01; EIA WPSR week 11/27 Wed 12/02 (BRT-31 window-end label, BRT-34); **COT #17 Fri 12/04**; first DXY read on `DXZ26.NYB` Mon 12/07; DXZ26 last trade 12/14; MOMR 12/14; BRT-35 12/21; BRT-34 12/23; BRT-32 Yanbu window ends 12/31.

Skipped this session: settle-window read on BZG27 (14:28–14:30 ET had passed at launch), TANKER-LIVENESS first live check, FIRMS script. NEXUS_BRIEF untouched (no figure, threshold, send or wait in it changed; its scope line still says COT #16 not re-verified, a lagging-pin warning). Desk commit `b1a7271369`; this memo is committed separately. Not pushed (PROME pushes).

## COMPLETION — BRENT — 2026-11-30
STATUS: ✅ DONE
CHANGED: AGENTS/BRENT/{workbook/COT_VINTAGES.tsv, research/2026-11-30_cot16/NOTE.md, STATUS.md, SCRATCH.md, demand_destruction/TRACKER.md, docket/CATALYSTS.tsv, board_log.tsv, archive/STATUS_dated_2026-11-30b_rotation.md, archive/STATUS_ROTATION_RECEIPTS.md, inbox moves ×2}; this memo
RESULT: COT #16 (as-of 11/24) JOINT NOT-SPENT, tenth consecutive: shorts 135,229 (−2,568), OI share 7.4157%; raw file and CFTC API identical. Weekend: FIRMS flaring confirmed into day two (MODIS 126.6 MW 16:34Z vs 4–24), CENTCOM strike confirmed, the other 3 items still claims, no Aramco/SPA curtailment statement. BZG27 90.88, cushion to $85 5.88; DXY column re-sourced to `DXZ26.NYB` (same contract, reproduces 11/9).
GAPS: SPA page unreadable (script-rendered, not refused); BZG27 settle window had passed at launch; DXZ26 expiry date inferred, not read at ICE.
WILL_NEEDS: Ruling on the DXY column roll at DXZ26's 12/14 expiry (proposal: March DXH27, matched-month comparisons only).
FOLLOW-UP: Set GATE-BRENT-COT-35B review_by 2026-12-04 (#17); BRENT grades #17 Fri 12/04 after 15:30 ET.
