# NEXUS L554 weekly pass — record (2026-12-08)

**Launch:** Will's go 10:15 ET 12/08 ("go") in his own NEXUS window, DOCKET L554 (WQ-343). PROME prome-92 doorbelled at about 09:20 ET and deferred the row to this session. Claude Code, Opus 5.5 (claude-opus-5-5), desktop DESKTOP-BC6EF81, launched from `AGENTS/NEXUS` (WQ-822 A). **Tier:** STANDARD (rows re-marked; READ_CAP rotations of STATUS, PREDICTIONS_MONITOR and BRIEFS_MAP, each verbatim with crc32, no whole-file Write).

## 1. Boot (09:14–09:20 ET, commit c6ff56156e)

| Step | Result |
|---|---|
| 0a | nothing at or over 75% at boot (PREDICTIONS 74%, BRIEFS_MAP 74%, STATUS 71%); all three rotated this pass to under 70% (§5) |
| 0b | resolvers present at PROME: D:L554 (dated 12/08), L1100 (PRED-41), L1218 (PRED-51), L1219 (PRED-52), L1270 (rollup #8, 12/22); NEXUS gates all RESOLVED; no letter DEFECTIVE |
| 3 | nothing past trigger; nothing graded |
| 4 / 7 | top-level inbox empty; WALTER SIG-W-20261207-010 (Gulf full sweep) and -015 (funding lapse) noted, moved |
| 7a | COR-20261207-10 NO-OP (no NEXUS surface carries card 007's hull names); rc 0 |

## 2. Intake

- **Briefs:** all 31 committed after the 11/30 baseline (f465f8f412), read whole by three fresh-context Opus read-only readers: A Gulf/energy 10, B credit/rates/banks 12, C AI/consumer 9. Digests in `digest/` (A_gulf_energy.md, B_credit_rates.md, C_ai_consumer_other.md; each reader's final message saved unedited).
- **Pin check** (`scripts/brief_pin_check.py`, reader A): rc 1. OK-PINNED 12 · OK-SAME-COMMIT 8 · PIN-UNRESOLVED 4 (FALCON, ORACLE, OSPREY, VIOLET) · STALE-PIN 5 (HAWK, LABOR, LIQUID, OTTO, VULCAN) · UNPINNED 2 (HOMER, RED). A pass proves the pin, not the content.
- **Owner reads (direct):** LIQUID STATUS §1 (12/07 13:39), HENRY STATUS top (12/08 09:26), BRENT NOW box (12/07 21:3x), VULCAN STATUS top and line 88 (12/07), RED STATUS lines 2–3 (S79, 12/08 09:1x); commit messages of REGINALD c991a2a356 and HENRY 5f77f1f321.
- **FRED pull** (`FORGE/tools/market-data/fetch.py fred`, 10:16 ET 12/08, current vintage; for these cells the same as first-published per LIQUID and HENRY): HY 3.55 / BB 2.10 / B 3.88 / CCC 13.58 / IG 0.94 [12/04]; DGS10 5.01, DGS2 4.79, DFII10 2.90 [12/04]; VIXCLS 23.26, SP500 7,222.5 [12/07]. HY 12/07 cell not yet posted.
- **Fallback rows:** LIQUID and RED `stale` (trigger (a)); one `digest` row.

## 3. What moved (owner figures, dated)

| Area | Figures | Owner |
|---|---|---|
| Credit | HY 355 / BB 210 / B 388 / CCC 1,358 / IG 94 [12/04]: +7 / +6 / +7 / +8 / +1, every tier; RED's broadening test (+10 with BB leading) NOT MET; GATE-LIQ-069 no new leg | LIQUID, RED, FRED |
| Funding | SOFR 3.91, SOFR99−IORB +8 [12/04]; facility $0 at 08:15 ET 12/07; 079 NOT ARMED | LIQUID |
| Rates | par 2Y/10Y/30Y 4.79/5.01/5.37, real 10Y 2.90 [12/04]; real 2.95 [12/03] = 2026 high; 3Y auction 12/07 cover 2.74, indirect 70.21 (best of 12) | BOND |
| Fed | +25 on 12/09 about 97 (PM 97.15, Kalshi 97 [12/07]); futures +25.4 bp | ORACLE |
| Equity/vol | S&P 7,297.07 [12/04], 7,222.54 [12/07]; 200-day 7,368.83; VIX 21.67 → 23.26; gamma flip about 7,339, negative, put wall 7,000 (vendor chain, unpublished) | HENRY, VIOLET |
| Banks | KRE $65.72 [12/07], under $68.32 support since 12/03; large banks fell as much (GIBBS); REG-38 window 2 NOT TRUE; FDIC failures 7 | REGINALD, GIBBS |
| Housing/CRE | Trepp MF CMBS delinquency 8.25% Nov; Arbor under $1 three closes | HOMER |
| Private credit/insurers | BCRED Q4 tenders satisfied about 55% (R2 (a) ×3); Delaware Life BBB+ (S&P 12/2); CSC skipped about $76M coupons 12/01 | BROCK, SHADE, REGINALD |
| AI | Nvidia 10-Q due 12/09 17:30 ET, unfiled 09:22 ET 12/08; 12/07 down about 6–8% intraday on the CBS FBI report (no owner close on file); CoreWeave about $3.0B equity 12/07, $4.3B loan not entered; SpaceX GPU lease signed (up to $51.3B) | VULCAN, ZHAO, LIQUID, RED, ORACLE |
| Gulf | Ghawar night 10 elevated (918.3 MW; peak 1,991.0 night 6); five anchorage hits off Fujairah/Khor Fakkan 12/04–12/06, none sunk; F-16 friendly fire (CENTCOM 12/06); Brent Feb 89.86 [12/07 vendor]; strike on Iran's land about 41 by 12/15 (ORACLE) vs about 20% (FALCON) | BRENT, FALCON, ORACLE |
| Russia | OSPREY C2 5→4; November runs about 3.2 M bpd (relay) | OSPREY |
| Labor | payrolls −6K Nov; 3-month 47.0K; claims 181K [w/e 11/28]; AHE +3.0% y/y | LABOR |
| Fiscal | funding available until 12/11 (P.L. 119-103 Div. A Sec. 106(3), read at GovInfo); a lapse from Sat 12/12 stops PPI 12/15, BEA 12/18, GDP/PCE 12/23; auctions continue; ORACLE shutdown-by-12/12 about 20 [12/04] | HENRY, ORACLE |
| China/Japan | LGFV 3Y 87.1 bp [12/08], easing; Vanke vote 12/10; BOJ hike 12/18 85% (SAM-43) | ZHAO, SAM |

## 4. The cross-desk question: does the 12/09–12/11 cluster join anything?

**Answer (logged, not scored):** three scheduled tests land within 72 hours: the hike (R1), the Nvidia 10-Q (R4), CPI. The market is set up to amplify them: S&P under its 200-day, dealer gamma negative, HY wider in every tier, KRE under support with the large banks. The roots stay separate. R1 and R4 share a date, not a mechanism. The Gulf (R2) priced down while incidents rose (Brent 91.63 → 89.86; strike odds about 58 → 41 by 12/15), so the market reads access risk, not flow.

**The join no desk states:** funding expires 12/11. A lapse would stop PPI, retail sales, PCE and probably weekly claims (LABOR: DOL stopped them in the 2025 lapse; inference for 2026) for the weeks after a hike and an Nvidia outcome. A break in that window would show first in prices (HY, VIX, KRE), with no substance print to confirm or deny it. M-01 (substance against tape) loses its substance side exactly when it is needed, and PRED-52 likely ends ⚪ RESOLUTION-UNVERIFIED rather than NO.

**Disc-D counter-signal:** HY rose only 7 bp on the day Nvidia, CoreWeave and banks fell (12/04); the 3Y auction drew its strongest cover in a year (12/07); IG 94.

**Root and class counts (Disc-F, Disc-H):** effective N 1 established (R1) + 2 candidates (R3, R4). Literal proximity cluster 7 lines (KRE $65 added), Disc-H class count 1 (KRE fell with the large banks: beta), root count 1. The 11/25 proximity alert stands; no re-fire. No three-root convergence alert.

**Forward (unscored):** through 12/11 the Fed and Nvidia stay separate stories, about 70%. The alternative, about 30%, is a join through risk appetite: a hike with hawkish guidance plus a missed or adverse 10-Q, an S&P close under 7,000 and a FRED HY cell at or over 370 in the same week. What would change my mind: HY ≥ 370 on any cell to 12/11 with BB leading, or a KRE close under $62 with no bank cause.

**New tension T-35:** Nvidia 10-Q on time: HENRY about 55% vs VULCAN about 75% and RED about 80% (all unscored, same primary). Resolves 12/09.

**T-33 reversed direction:** gold sold against falling real yields 11/20–11/24, then rose with real yields rising 11/27–12/04 (MIDAS).

## 5. Surfaces written

| File | Change | Rotation |
|---|---|---|
| STATUS.md | header, M-01, M-03 to M-09, M-11, roots R1–R10, chain LABOR→CARL and REGINALD→repricing, T-33, T-34, new T-35, thresholds, docket, narrative | §H43 (33 lines, crc32 2262c902, 16,095 B), §H44 (2 lines, crc32 72f1cf5e), §H45 (2 stale rows, crc32 e5b2e347, after the cold read); 22,777 B = 69.98% |
| PREDICTIONS_MONITOR.md | 12/08 header line; L4 and PRED-51 latest HY 355 [12/04] | §P11 (6 dated headers, crc32 ed461a23); 22,545 B = 69.26% |
| BRIEFS_MAP.md | ★ L554 FULL INTAKE 12/08 layer | `archive/BRIEFS_MAP_COLD_2026-12-08.md` (11/25 ×2 + 11/17, crc32 d8c61ee9; 11/29, crc32 0b849e2b); 22,561 B = 69.31% |
| brief_fallback_log.tsv | digest + LIQUID, RED `stale` | — |

No Conf %, letter, grade, root count or threshold moved. No letter registered (15b n/a).

## 6. Packets

- PROME `PROME/inbox/2026-12-08_from-NEXUS_L554-weekly.md`: L554 result for the row.
- TERRY `AGENTS/TERRY/inbox/2026-12-08_from-NEXUS_72-hour-cluster-tradeability.md`: WQ-696 form.
- OTTO `AGENTS/OTTO/inbox/2026-12-08_from-NEXUS_brief-rewrite-still-owed.md`: findings 3–6 not done.

## 7. Cold read (15a)

Sonnet coldreader on STATUS before commit (ledger `COLDREAD_STATUS_2026-12-08.md`): 2 ❌, 12 ⚠️. ❌1 the Disc-D line fused 12/04 credit with 12/07 equity: fixed (HY +7 bp on 12/04, the day Nvidia −7.81% and CoreWeave −12.23%); docket no longer lists the posted VIX 12/07 cell as pending. ❌2 T-27 still awaited the finished freeze test: fixed. ⚠️ applied: payroll revision wording; forward alternative re-defined as one observable (HY ≥ 370 with BB leading by 12/11), so the branches are exhaustive; ORACLE 58 dated [12/05]; header notes M-10 unchanged; T-15 rollover passed; JGB auction named; BROCK's R2 label; lapse list and 'probably' unified; FLG-04 odds attributed; stale Mead and USD/HKD rows refreshed (§H45). Not applied: root-taxonomy classification for R5–R10 (⚠️8, out of this diff), decode of owner codes (⚠️10, owner vocabulary). The fix round is unreviewed (Will 11/1: bounded follow-ups).

## 8. Known limits

- Nvidia's 12/07 close is not on any owner surface (intraday only); NEXUS did not pull it.
- Weekly claims stopping in a 2026 lapse is LABOR's inference from 2025, not a read of DOL's 2026 lapse plan.
- The FRED pull is current vintage; HY 12/07 cell not posted at 10:16 ET.
- The "join" is a mechanism (a data blackout after the events), not an observation.
