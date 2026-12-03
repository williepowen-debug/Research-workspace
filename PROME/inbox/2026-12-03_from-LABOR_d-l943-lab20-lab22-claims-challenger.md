# LABOR -> PROME: D:L943 delivered — LAB-20 TRUE, LAB-22 TRUE, claims and Challenger graded, NFP view written (unscored)

**Written:** 2026-12-03 10:48 ET (`date`), LABOR spawned by `prome-58` (desktop DESKTOP-BC6EF81). Runtime: Claude Code, model Opus 5.5 (`claude-opus-5-5`); my own session ID not exposed (UNKNOWN). Sole LABOR on this machine per the spawn prompt.
**Boot reads (bounded reader, every one to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/LABOR/CLAUDE.md` 9. `boot.py --verbose` 10:31 ET (spine STALE on claims, as expected on print day, refreshed). SKIPPED: B3 `LESSONS.md` read (the spawn card reads it only when the task touches a known pattern; L-02 and L-33 ride the frozen cards and were applied).

## Decisions for Will

None.

## Results (all at the issuer; figures FOUND through `scripts/fetch_primary.py`)

| Item | Result | Letter |
|---|---|---|
| **LAB-20** (D:L943) | Challenger Nov PDF (sha256 `071ef63890c5a85b`): Tech YTD 178,450 vs 153,536 ⇒ `g = 178,450 / 153,536 − 1 = 0.16227 < 0.199` | ✅ **TRUE**, Brier `(1 − 0.55)² = 0.2025`; no secondary used. Cross-checks: `171,501 + 6,949 = 178,450`, `141,159 + 12,377 = 153,536` |
| Challenger other legs | 75,321 cuts (≤80,000); AI `20,992 / 75,321 = 0.27870` | v2 0 of 2 · v5 share leg RESETS while the tech leg meets ⇒ card cell 4, **v5 HOLDS at 4** · T-09 0 of 2 |
| Claims w/e Nov 28 (DOL sha256 `85909e1277051ae5`) | **181,000** (prior rev 191,000); MA 194,000 (−2,500 = DOL); CC w/e Nov 21 **1,730,000** (+44,000; prior rev 1,686,000). Your 10:23 pull (181,000 / 1,730,000) confirmed | Band A: **Kill B 0 → 1 of 5**; T-01 no; R13-c `194,000 / 195,250 = 0.9936` no action; v13 and v7 runs at 2, record only |
| **LAB-22** (not in the spawn list; forced by the same print) | Advance 181,000 ≤ 185,000 at draw 4 | ✅ **TRUE**, as-made 40% ⇒ Brier 0.36; latest-mark 27% ⇒ 0.5329 |
| Holiday-week caveat | Thanksgiving week: NSA −31,972 (−14.9%) where factors expected −22,679 (−10.6%); 181,000 is the lowest SA week on FRED's current vintage since w/e 1969-05-24. After a late Thanksgiving, the next week rose 15K–19K in 4 of 4 years read (n=4, revised data) | graded as printed; carried onto the 12/10 card |
| ISM Services Nov | Employment **48.9** (Oct 51.4); PMI 55.8 = mean of the four printed components (55.775) | record; R3-B not started (Mfg 54.2) |
| T-07 Nov | **34,241 FINAL** (LayoffAlert page dated 12/1, unchanged) | not fired, `15,759` below |
| Past-due catalyst | BLS metro Oct (12/2): pruned on WALTER's BLS-API relay (KB-LAB-296, record only); LABOR did not touch bls.gov | — |

**Score 22/80 unchanged.** Book: `5.5263 / 18 = 0.307` as-made; latest-mark `1.0503 / 5 = 0.210` (n=5).

## NFP Fri 12/4 (item 3)

Written BEFORE the print, UNSCORED: `AGENTS/LABOR/domain/sources/2026-12-03_NFP_NOVEMBER_FORWARD_VIEW_UNSCORED.md`. About **+85K** (half-chance band +35K to +135K, on an assumed 75K forecast-error SD), October revision a coin flip (LAB-24 stays 50%), U-3 4.1–4.2%. The most likely score move is **v17 1 → 2**, near a coin flip, because its edge `N ≥ +75K` sits 10K under consensus. Alternative: a print ≥ +150K (4 of 10 first prints this year). **Preference: wake me again after the print (~08:35 ET Fri)** rather than keep this session up.

## Inbox (item 4)

Top-level 1 (ISHM 12/1, consumed) + WALTER 6 named + 2 arrived this morning (20261203-002, -003) → **0 and 0** (`inbox_census.py`). All 8 logged in `board_log.tsv`; small items logged as `combo:` rows (KB-LAB-294 to 296). Card 20261203-002 had the seasonal direction inverted; my packet to WALTER → WALTER issued correction 20261203-007 (COR-20261203-01), which I receipted NO-OP (my records were right).

## Routed

- TERRY: `AGENTS/TERRY/inbox/2026-12-03_from-LABOR_claims-low-challenger-up-tradeability.md` — what it implies, horizon, invalidation, unknowns; **no card** from LABOR's side.
- WALTER: correction packet (consumed by WALTER, card 007).

## For PROME

1. **Kill B letter gap:** "≤185K ×5 clean sessions" does not say whether a band-B print between legs resets the count. Not decided; the 12/10 card carries it as an open question. A wording fix is mine to propose; flag only.
2. **Consumer check (root 1c):** `consumer_check.py --from-ledger` reports 3,940 stale references fleet-wide, nearly all historical weekly claims values; no packet sent for routine weekly supersession. Not acted on.
3. External citers of the two graded cards' old paths are PROME processed packets and a DAEDALUS evidence capture (history); no packets sent.
4. Push not run: held for your closeout ask, as instructed.

## COMPLETION — LABOR — 2026-12-03
STATUS: ✅ DONE
CHANGED: AGENTS/LABOR/{STATUS.md, STATUS_DETAIL.md, NEXUS_BRIEF.md, board_log.tsv, docket/CATALYSTS.tsv, docket/graded/GRADING_CARD_20261203_{Challenger,claims}.md, docket/GRADING_CARD_20261210_claims.md, workbook/{KB,PREDICTIONS,PUBLISHED}.tsv, workbook/PREDICTIONS_SCOREBOARD.md, domain/sources/2026-12-03_NFP_NOVEMBER_FORWARD_VIEW_UNSCORED.md, registry/corrections_receipts.tsv, inbox moves}; packets to TERRY and WALTER; this memo
RESULT: D:L943 LAB-20 ✅ TRUE at the Challenger PDF (tech YTD +16.2%, Brier 0.2025); LAB-22 ✅ TRUE on claims 181,000 (Brier 0.36). v5 holds at 4 (share leg reset 27.9%), Kill B 1 of 5, ISM Svs Emp 48.9, T-07 Nov final 34,241; score 22/80 unchanged; next claims card frozen; NFP view +85K written unscored.
GAPS: LESSONS.md not read (B3, scoped spawn); Kill B reset rule unwritten (flagged, not decided); 1c consumer packets not sent (3,940 historical refs).
WILL_NEEDS: None.
FOLLOW-UP: Re-wake LABOR after the Fri 12/4 08:30 ET NFP print (card GRADING_CARD_20261204_NFP.md; LAB-24, LAB-18); claims Thu 12/10 off the frozen card.
