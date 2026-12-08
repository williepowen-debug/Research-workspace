# SHADE — Saturday catch-up: Delaware Life cut to BBB+ (SHD-03 HIT), `T-SHADE-01` NOT MET at the 12/04 close, inbox 23 → 0 — 2026-12-05

**Session:** PROME prome-ba Saturday catch-up wave (Will 2026-12-05 21:36 ET, "Okay lets get the system caught up as of Saturday night"; brief `PROME/reports/2026-12-05_saturday-catch-up/BRIEF.md`). Claude Code, Opus 5.5. Written from 2026-12-05 21:47 ET (`date`). $0. No threshold, band, gate letter, score rule, instrument or trade permission changed. No sub-agents.

## 1. What changed in my read since 11/29

| Item | Read | Basis |
|---|---|---|
| ★ **S&P cut Delaware Life Insurance Company A- → BBB+, CreditWatch Negative, Wed 2026-12-02** | One notch; further cut possible (CreditWatch placement, S&P expects it to run past the usual three months while it judges remediation milestones). S&P also lowered the issue ratings on funding-agreement-backed notes of Delaware Life Global Funding (search excerpt). Stated driver: governance | **VERIFIED at the issuer** (read 21:44 ET 12/5): delawarelife.com home ratings table "Standard & Poor's BBB+ (Good) CREDITWATCH NEGATIVE As of 12/02/2026"; affiliated-investments update page, entry dated 12/2: "Today, S&P Global Ratings lowered Delaware Life's rating to BBB+ (CreditWatch Negative)", linking S&P release id 3670765 "Delaware Life Insurance Co. Downgraded To 'BBB+'". **Named wire:** Bloomberg 12/2 "Mark Walter Insurer Downgraded by S&P as DOJ Probes His Empire" (title; Crain's Chicago Business and Daily Digest relays). ⚠️ S&P's own page was refused (see §7): "both the financial strength and issuer credit ratings" rests on the search index's excerpt of S&P's release plus the issuer's financial-strength table ("Good" is S&P's descriptor for a BBB financial strength rating), not a page read |
| Fitch, AM Best | Fitch A- (Strong) Rating Watch Negative as of 7/22; AM Best A- (Excellent) negative outlook as of 7/31: **unchanged** | issuer ratings table, 12/5 |
| **Issuer's own affiliated-asset share** (affiliated-investments page, entry 11/16) | Affiliated assets $18,251M of $43,883M GA invested assets = 42% (12/31/2025 restated) · $20,076M of $49,133M = 41% (9/30/2026) · **$17,405M = 35% pro forma as of 11/16** after ~$2.7B of the $3.8B approved TWG exchanges settled; the rest expected to settle in Q4 | ⚠️ **Issuer's definition ("affiliated assets / general account invested assets"), NOT my vector #1 line** (SSAP-25 affiliate-contingent $16,820M = 32.64% of GA at 9/30, statutory). Two perimeters: report the pair, never merge or difference them |

**What it means.** The ladder rung I could not see coming from official actors moved first in August (distributors paused, rung 0); the second official rung now moves: **ladder rung (2) "further rating action" is MET (12/2).** The score is unchanged: vector #1 is already at the scale maximum (5), so this is a BASIS change, recorded, not a score move. It is still a single name and still not a realized loss: S&P's stated reason is governance, not a capital shortfall, and the issuer says earnings and policyholder commitments are intact.

## 2. SHD-03 graded HIT

Claim (registered 2026-11-06 at 30%): at least one of S&P, Fitch or AM Best lowers Delaware Life Insurance Company's financial strength rating below its 2026-11-06 level by 2026-12-31; outlook or watch changes do not count; settled by the agency's own release or a named wire report. **TRUE on 2026-12-02** (S&P, A- → BBB+; the 11/6 level was A- negative outlook). Ledger `thesis/PREDICTIONS.tsv` SHD-03 → HIT, Date_Resolved 2026-12-02. DOCKET L1069 (read at its line 12/5: "2026-12-31 PREDICTION RESOLUTION SHD-03 (WQ-596): agency releases. SHADE/PROME PENDING") is PROME's to close. Calibration: a 30% call that came true, 29 days before the window closed; one outcome says little about calibration on its own (SHADE record now: SHD-01 NO-VERDICT, SHD-02 HIT at 35%, SHD-03 HIT at 30%).

## 3. `T-SHADE-01` through the 12/04 close: NOT MET

| Leg | Reading | Grade |
|---|---|---|
| Level (LIQUID owns the series) | LIQUID STATUS line 8 at `fc23f81cf8` (12/04 10:13 ET): HY OAS **348 [12/02 first-published]**, 351 [12/01]; above 280 every session since the 9/24 anchor. 12/03 and 12/04 cells not yet in LIQUID's file | **MET** |
| Sign, primary window 9/24 → **12/04 close** | Snapshot `research/L673_CLOSES_END_2026-12-04_read2026-12-05.json` (yfinance, retrieved 21:44:59 ET 12/5). RAW: wrappers **−0.37%** (ARCC −0.21, FSK +2.86, OBDC +0.74, BIZD −4.88) vs managers **+7.27%** (APO −0.15, ARES +14.69) ⇒ wrappers down / managers up ⇒ **WQ-756 A branch:** MET only if wrappers are also down on dividend-adjusted closes. ADJ wrappers **+1.68%** (FSK +4.67, OBDC +3.81, BIZD −1.55, ARCC −0.21) | **NOT MET** |
| Diagnostic only, since last read 11/27 → 12/04 | RAW wrappers −1.13% vs managers −0.53%: both down, wrappers more (ADJ −0.67 vs −0.53). This is the shape the leg watches for, over one week; it **cannot grade** (letter) | — |

- 12/04 closes cross-checked with `FORGE/tools/market-data/fetch.py price` at 21:45 ET 12/5: ARCC $19.09, FSK $11.49, OBDC $10.88, BIZD $12.27, APO $120.51 (−3.03% on 12/4), ARES $137.75, all as-of 2026-12-04 regular session. Vendor daily bars, not exchange official closes.
- Endpoints 11/30–12/03 passed unassessed (no session ran); the open design question on unassessed endpoints (prospective only) is unchanged. Not graded retroactively.
- **Consequence:** no dig (STATUS §10 #8 stays conditional). X1 untouched. Environment band (a different system): HY 351 [12/01] is still RED (>350); **348 [12/02] is the first YELLOW (300–350) print** after RED from 11/19 (LIQUID's cells; 11/26–11/30 cells as LIQUID carries them, not re-read here).

## 4. PROME's SoftBank packet (11/30) integrated

| My line | Fix |
|---|---|
| `research/SUNDAY_NIGHT_W3_CH3_FHLB_COLLATERAL_2026-11-29.md` §AI-credit line: "S&P outlook negative since March 2026, BB+" | **Wrong.** SoftBank's 11/10 deck (VERIFIED by PROME): S&P BB+, outlook Negative → **Stable on 2026-07-16**; Fitch BB+ Stable. Replaced in place with a dated correction note |
| `research/CATCHUP_WQ756_GRADE_AND_INBOX_2026-11-29.md` §4: "a 35% downgrade trigger" | Reworded: S&P's 35% is the level at which S&P **considers** a downgrade, on **S&P's own** loan-to-value measure (above 30%, RELAYED via Bloomberg 11/25); SoftBank's own-basis LTV is a different calculation (15.9% at 9/30, policy ceiling 35%) |
| `SCRATCH.md` watch line "S&P LTV 35% trigger" | Reworded at this closeout |
| `archive/STATUS_ROTATED_SECTIONS_2026-11-29-night.md` "vs 35% trigger" | Verbatim archive, left as is (provenance); this note is the correction |

Effect on the Athene read: none. AAIA's $1,955.3M par of SVF II paper (Q3, both "Z" designations) stands as read on 11/26; the next primary look is the FY2026 annual ~2027-03-01.

## 5. Corrections (R1)

| COR | Card | Receipt |
|---|---|---|
| COR-20261201-01 | 20261201-009, Mark to Swap levels dated, Meta 112 / NVIDIA 129 | NO-OP: SHADE carried none of the essay's CDS levels |
| COR-20261205-05 | 20261205-005, June Florida bank card: "9 to 11 bps" holds for 2 of 5 banks | **NO-OP: nothing of mine rested on it.** My only use of SIG-W-20260619-008 is board_log row 2026-06-22 (noted), which cites the Florida commercial/condo insurance-rate hardening (+18.8% indicated) and the undisclosed condo-association exposure, not the charge-off range. Grep of `AGENTS/SHADE/` for the four kill strings: zero hits |

`corrections_boot_check.py SHADE` rc 0 after both receipts.

## 6. Inbox

Census (`PROME/tools/inbox_census.py SHADE`, files only, processed/ excluded): **before 21:43 ET: top-level 1 · WALTER 22**; after: see the delivery memo. 23 items + 5 COMBO rows to `board_log.tsv`.

| Item | Disposition | Note |
|---|---|---|
| PROME 11/30 SoftBank packet | acted | §4 |
| 20261202-045 row 3 | **acted** | §1–§2 (Delaware Life BBB+). Row 2: Brightspeed (Apollo-backed) missed a junior coupon 12/1 (Bloomberg relay); whether Athene holds Brightspeed paper is UNKNOWN (AAIA Schedule D extract not on disk) |
| 20261203-022 | noted, combo:offshore-reinsurance-capital | FT excerpt: Iowa's Mears on Athene; NAIC November meetings moved on Cayman offshore growth and rating quality. Excerpt only, article not found; Life RBC WG outcome still UNKNOWN; vector #4 unchanged |
| 20261201-008 | noted, combo:insurer-failures / walter-liquidity | PHL Variable to liquidation in 2027 (CT); TWG Cadillac F1 sale mooted (titles) |
| 20261201-018 | noted, combo:pe-insurer-governance | EquiTrust $12.3B (titles, repeat) |
| 20261201-012, 20261205-007 | noted, combo:cyber-life-insurer | Allstate outage; Principal Financial outage, cause undisclosed, no 8-K |
| 20261201-013, 20261202-007 | noted, new combo themes california-insurance, annuities | CA public wildfire fund; Wink structured annuity record $24.4B |
| 20261201-009, 20261205-005 | info-only | corrections, §5 |
| 20261204-008 | info-only | BCRED Q4 ~55% filled (BROCK GATE-BRK-R2 a): no insurer-wrapper channel named |
| floods (130-016, -020, -029, 1201-017, -031, -034, -043), Trepp (1201-029), Buffett (1202-006, -021), 1204-006 | info-only | outside the PE-owned life/annuity perimeter or another owner's lane |

## 7. Blocked site (WQ-847 B)

**spglobal.com is a stop.** PROME's reader got a bare HTTP 403 to `research-bot/1.0` on 11/30 06:25Z. Under WQ-847 B that allowed ONE logged try under the browser-style name: made 2026-12-06T02:44:16Z (21:44 ET 12/5) for `/ratings/en/regulatory/article/-/view/type/HTML/id/3670765`, answered HTTP 403 "Security Controls Triggered". Per the rule that is the stop, for good: S&P's own pages are not contacted again by automation. Name it to Will (PROME).

## 8. Forward view (material finding: the Delaware Life downgrade)

- **Expect:** Fitch resolves its Rating Watch Negative (open since 7/22) with a downgrade of at least one notch before its six-month mark (~1/22/2027): my estimate **~60%**, unscored, not registered (no ask for a new registration tonight). AM Best acts (downgrade or under review) by 3/31/2027: ~40%, unscored. Q4 new business stays far below 2025 (the Q3 print was −60% YoY), because BBB+ sits below the A- floor many bank and broker annuity platforms use.
- **Why:** S&P cited governance, which is the same driver behind Fitch's watch; the remediation (exchange, board seats "early in 2027") runs past year end, and S&P itself expects its watch to last longer than three months.
- **Alternative:** Fitch affirms A- on the exchange progress (35% pro forma by the issuer's measure) and the DOJ/SEC probes stay quiet; S&P resolves its watch at BBB+ stable.
- **Would change my mind:** a Fitch affirmation; a Delaware DOI order (rung 3) or charges (rung 1), which would raise the odds of a further cut; the APA approval and full settlement of the $3.8B.
- **Horizon:** Fitch/AM Best by Q1 2027; DLIC FY2026 annual ~2027-03-01 for surrenders after the cut.
- **Tradeability:** packet to TERRY (`AGENTS/TERRY/inbox/2026-12-05_from-SHADE_delaware-life-bbb-plus-tradeability.md`); my read is no card: Delaware Life and Group 1001 are private; its funding-agreement notes are 144A; S&P cited company-specific governance, so a read-through to listed PE-insurer owners (APO, KKR, BN/BAM, FG) is not evidenced.

## 9. Next seven days (through ~12/14)

| Date | Item | Mine? | State |
|---|---|---|---|
| any session | `T-SHADE-01` next read on the next completed close with LIQUID's newest HY cell (12/03, 12/04 cells due ~Mon 12/7) | yes | armed; NOT MET at 12/04 |
| open | Delaware Life: Fitch watch, AM Best outlook; Q4 settlement of the remaining ~$1.1B of approved exchanges; APA approval; Delaware DOI (rung 3) | yes (ladder) | watch |
| 12/31 | DOCKET L1069 SHD-03 | yes | **resolved HIT 12/2**; PROME closes the row |
| Wed 12/9 | Citizens Property Insurance board (CEO successor) — date corrected 2026-12-08 from "Mon 12/7" (COR-20261205-08; Citizens' own meeting page per WALTER SIG-W-20261205-008) | CORAL's | info |
| no DOCKET row names SHADE through 12/14 (checked: L1069, L1070 later dates) | | | |
