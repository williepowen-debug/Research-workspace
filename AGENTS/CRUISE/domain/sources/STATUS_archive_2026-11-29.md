# CRUISE STATUS archive — rotated 2026-11-29

*Moved verbatim from `STATUS.md` on 2026-11-29 (read-cap rotation, READ_CAP rule 5). Sections: November 17, November 14, November 11, November 6, and six closed Key-gaps items. Current state is `STATUS.md`.*

## November 14 — CRU-11 graded, WQ-670 encoded

| Item | Result | Consequence / limit |
|---|---|---|
| **CRU-11 (L606) — FAILED** | 11/13 close (11/14 a Saturday): NCLH $15.14 → $17.96 **+18.63%**, RCL $277.74 → $323.27 **+16.39%** cumulative TR; spread **+2.23pp** vs ≤ −5pp needed. Pinned yfinance Adj Close and FORGE fetch.py identical (same vendor); no ex-dividend for either in window | NCLH outran RCL after its Q3 raise; no close in the window reached −5pp (widest −2.52pp, 10/27). Record now 6 CONFIRMED / 5 FAILED of 11. KB-CRU-253, `research/2026-11-14_cru11-grade/` |
| **WQ-670 A encoded** (Will 2026-11-11 10:25 ET, "670 A aoorived go with your rec") | GREEN cell now reads "a fall of less than 10% from $33.99: any close above $30.591; one close is enough". Other cells unchanged | Re-read: 11/9–11/11 GREEN(1); **11/12 $29.34 (−13.68%) and 11/13 $29.23 (−14.00%) YELLOW(2)**. State at latest close YELLOW(2), total stays 9/20. 11/12: all three names fell about 4% on an S&P −0.35% day, cause not checked. KB-CRU-254 |
| **L715 (11/17 springing test)** | Not gradeable on 11/14: the test is the 11/17 state | Graded 11/17, above. KB-CRU-255 |
| **WQ-678 lines** | Both Changelist A fixes and all six B trims applied in `CLAUDE.md`; none declined | Text removed or replaced only; no rule added. KB-CRU-256 |

## November 11 — catch-up to live data (no score moved)

| Item | Result | Consequence / limit |
|---|---|---|
| **CCL above the −10% line** | Closes 11/9 **$30.81 (−9.36%)**, 11/10 **$30.74 (−9.56%)** vs fixed $33.99; line $30.591 | `VX-CRU-01` **held YELLOW(2)**: GREEN cell is SF13-ambiguous, no worked GREEN trigger recorded; reading **asked of PROME**. If GREEN, desk 9/20 → 8/20. 11/9 mostly market (SPY +2.37%). KB-CRU-244 |
| **Rates and cruise credit** | Floating debt NCLH **12%** (+1pp SOFR = **$18.2M/yr**), RCL **6.17%**, CCL **15%** (10% euro). One 25bp hike ≈ $4.6M NCLH, ≈ $3M each RCL, CCL | Changes no letter: `VX-CRU-05` is net debt over EBITDA; 11/17 test counts cash and revolver. KB-CRU-247, 248, 250 |
| **Refinancing calendar** | NCLH: rest-2026 $238.6M · 2027 $1,105.7M · 2028 $1,346.1M · 2029 $1,370.0M · **2030 $4,134.3M**. Treasury 5Y 4.807 / 10Y 4.983 at 11/10, **still ~10bp below 10/15** when NCLH priced its 8.750% notes | Biggest rate step is the 2027 exchangeables coupon reset (~$12–15M/yr at 8.75%), not the Fed. High-yield spread not measured. KB-CRU-249 |
| **Filings** | EDGAR 11/6–11/11: no 8-K from any of the three. RCL founding holder A. Wilhelmsen AS Form 144 for 500,000 shares (~$170.5M); CCL CFO sold 26,681 at $31.26 | No business read; IR press pages unchecked, so "no news" is CONDITIONAL. KB-CRU-246 |
| **CRU-11 interim** | **−0.10pp at 11/10** (NCLH +22.26%, RCL +22.36%) | Grade at the 11/13 close (11/14 is a Saturday), L606. KB-CRU-245 |

Full read: `research/2026-11-11_catchup/RESULT.md`. Ladder memo archived (CADENCE row 10, KB-CRU-252).

## November 6 — WQ-628 A encoded, WQ-627 A and WQ-640 A written

| Item | Result | Consequence / limit |
|---|---|---|
| **WQ-628 A** (Will 11/6 about 14:05 ET) | `TRADE.md` row 1 conviction **3 → 2**, stays WATCH / NO CARD | Add-back caveat carried on the row: covenant passes only through the fixed add-back; 11/17 expected pass, uncertified. No position on this name. KB-CRU-238 |
| **WQ-627 A, WQ-640 A** (Will 11/6, 16:07 ET app, 16:15 ET chat) | New `VX-CRU-05` cells live on the 9/30/26 prints: leverage leg ≤4.9x / 5.0–5.4x / 5.5–5.9x / ≥6.0x; deposit gap ≥0.00 / to −3.00 / to −8.00 / ≤−8.01pp; row = average of legs, rounded up | **RED(4) → ORANGE(3)**, convergence 10/20 → 9/20. A rule outcome, not a calmer company. Five caveats on the VX row. KB-CRU-242, `research/2026-11-06_vx05-redraw/RESULT.md` |
| **Leverage ahead** | Trailing Adj EBITDA falls to about $2,550M at 12/31/26 on the company's guide. Leverage **5.82x** at unchanged Net Debt, about **6.14x** on my base case | ESTIMATE, not a company figure. Base case puts the row back at RED(4) at the Q4 print. KB-CRU-241 |
| **Deposit gap history** | −13.30pp (3/31/26), −13.64pp (6/30/26), **−5.59pp** (9/30/26) | Negative six quarter-ends running, but it narrowed sharply this quarter. KB-CRU-240 |
| **Close 11/6** | CCL $29.58 (−0.03%), RCL $327.16 (+1.37%), NCLH $17.92 (+0.90%); SPY $735.29 (+0.31%), XLY −0.05% | `VX-CRU-01` stays YELLOW(2) at −12.97%; CRU-11 interim +0.57pp, not a grade. EDGAR 11/3–11/6: no new 8-K from CCL, RCL or NCLH after the CCL 11/4 8-K already read; Form 4s and 144s unread. KB-CRU-243 |


## November 17 — Norwegian revolver test (L715) graded

| Item | Result | Consequence / limit |
|---|---|---|
| **L715 — NOT SPRUNG, provisional pass** | Contract re-read at the primary: Amendment 3 (10/15) keeps the 11/17 date and the $800M Free Liquidity line, tested per note (KB-CRU-257). The $216.2M 2027 exchangeables are treated as still out (10-Q 9/30; EDGAR shows no NCLH 8-K after 10/30, only a passive 13G on 11/16). Free Liquidity: issuer's 9/30 liquidity **~$1.4B** (cash $256.5M + ~$1.1B revolver room), ~$1.32B to ~$1.73B on my October estimates, vs $800M | Revolver keeps its 2030 maturity. ⚠️ **Not certified**: no issuer document reports the 11/17 state. Reversal only by an 8-K by **Mon 11/23**; the FY26 10-K certifies (inside L1074). NCLH press page not read, so "still out" is CONDITIONAL. KB-CRU-258, `research/2026-11-17_l715/RESULT.md` |
| **Trade read (WQ-696)** | No new investment implication: an expected pass removes an already-unlikely tail and says nothing new about ticket price, deposits or leverage | No TERRY packet; next test is the Q4 print |
| **Inbox** | PROME stale-row packet: **28 retired, 1 refreshed** (KB-CRU-175, the live $33.99 reference). WALTER: FAA ground stop 11/13 (KB-CRU-259, effect on embarkations unmeasured), New Orleans riverboat collision, not Big-3 (KB-CRU-260), Ameriprise 13G 5.5% of NCLH, passive (KB-CRU-261) | Nothing moves a score. KB-CRU-263 |
| **Tape 11/16 closes** | CCL $29.03 (−14.59% vs $33.99), RCL $317.82, NCLH $17.90 | `VX-CRU-01` YELLOW(2) unchanged. KB-CRU-262 |


## Key gaps closed (moved from STATUS § Key gaps / owed)

- ✅ **Scope residue closed 11/5:** WQ-504 RULED A (10/29); PROME carried the `_NETWORK.md` edit (FALCON → CRUISE info-only verified at line 154) and CRUISE corrected its charter (L874): line 4 plus the two sibling HAWK lines at the data-ownership rule and the do-not-own list. No route, threshold or trigger moved.
- ✅ **10/14 scope / catalyst proposal verified 10/25:** WQ-435 APPROVED and encoded; DOCKET L712 resolved, L713 dated 10/27, L714 re-dated 10/29, L715 dated 11/17; ROSTER refresh done. L714 description still says fallback/unannounced, but its disposition explicitly records the issuer-confirmed date (10/21). Remaining shared-topology work has its home at L815 / WQ-504.
- ✅ **PROME answered the six sweep residuals 10/28** (`inbox/processed/2026-10-28_from-PROME_six-open-items-answered.md`): ① FL-CRU-10 draft was already registered/graded as CRU-09/10 — my "unregistered" line was a stale self-claim; draft archived. ② `VX-CRU-02` fuel band = **Will's WQ-532** (due 11/6); row unchanged until his word arrives. ③a SF13 literal-inequality clarification owed **after NCLH** (C1 if no grade moves, else folds into WQ-532). ③b routing = WQ-504 (10/30), PROME's edit. ④ NCLH 2027 hedge coverage **answered 10/29: 42% at $559/mt** (KB-CRU-210); the Canada exposure leg is not in the release and waits for the 10-Q. ⑤ ports: stop; PortMiami re-check ~12/1. ⑥ ladder memo archive on/after 11/9.
- ✅ **`VX-CRU-02` re-spec DONE 10/29 — WQ-532 RULED A** (Will 10/28 23:55 ET, *"532 A approve"*): re-labelled an OBSERVATION line with no colour and no weight; the retired level band is kept in the row's Notes cell. No other vector moved under that ruling. PROME verifies the cells at the artifact (root rule #10).
- ✅ **WATCH maintenance completed 10/25:** `TRADE.md` now reconciles the refinancing and contract conditions; old text preserved in `domain/sources/TRADE_archive_2026-10-25.md`. NCLH remained WATCH 3 / no card at that date (2 since 11/6, WQ-628 A); CCL retired under WQ-427. Model refresh requires actual Q3 cash/debt/availability; no new endpoint estimate supplied.
- ✅ **PROME answered all three asks 10/14 ~20:5x ET, each verified at the artifact by CRUISE:** ① **DOCKET L452 RESOLVED** on KB-CRU-149 (`46569038c`), not re-dated. ② **WQ-427 RULED 2026-10-14 21:01 ET — Will verbatim *"Approve 426 and 427"*** (record `PROME/proposals/2026-10-14_wq426-427-RULED.md`, `7c761f28b`): `TRADE.md` row 2 (CCL WATCH, WQ-218 ②) **RETIRED → Rejected / Exited**; row 1 (NCLH) untouched; no position involved. **Recorded here and in `TRADE.md` (root rule #10).** ③ **`WATCH_FOR["CRUISE"]` LANDED** — the seven 10/2 phrases, identical in the live lane (`~/Research-Intake` `4a16fb0`) and the FORGE mirror (`4518cacc6`); both configs load and agree.

---

*Rotated verbatim from `STATUS.md` 2026-11-29 afternoon (fix-now session, read-cap rotate tier):*

## November 25 — aged-inbox drain (no score moved at the latest close)

| Item | Result | Consequence / limit |
|---|---|---|
| **Carnival band (`VX-CRU-01`)** | Raw closes vs $33.99: 11/19 $27.57 (−18.89%), **11/20 $26.59 (−21.77%) ORANGE(3)**, 11/23 $27.91 (−17.89%), 11/24 **$28.40 (−16.45%) YELLOW(2)** | ORANGE for one close, a market day (CCL −3.55%, S&P ETF −3.64%, equal-weight ETF −1.98%). State at latest close YELLOW(2), desk 9/20 (10/20 on 11/20 only). 11/24 close is 4.44% above the ORANGE line $27.192. KB-CRU-264 |
| **Norwegian revolver (L715)** | Reversal window closed Mon 11/23: EDGAR lists no NCLH 8-K 11/14–11/25 (only the 11/16 13G) | NOT SPRUNG stands, provisional until the FY26 10-K (L1074). Press pages not read, so CONDITIONAL. KB-CRU-265 |
| **Elliott in Norwegian** | 13F-HR (filed 11/16): **17,686,000 shares at 9/30**, up from 14,686,000 at 6/30 (+20.4%), $259.3M | About 3.9% of the class in common stock; the February "above 10%" press figure likely includes swaps a 13F does not show. Holder flow, no business read. KB-CRU-266 |
| **High-yield spread** | HY OAS 343 bp 11/17, B tier 368 bp (LIQUID's >320 rule MET) | Norwegian is a B-tier issuer; no Norwegian bond spread measured; moves no score. KB-CRU-267 |
| **Inbox and records** | 4 WALTER cards (KB-CRU-266..268, one not CRUISE's); COR-20261117-02 and COR-20261123-13 receipted NO-OP; WQ-670 A verified as encoded; 8 KB rows past Stale_By retired, 1 re-dated | KB-CRU-269, `inbox/RECEIPT.md`, `research/2026-11-25_drain/` |
| **Trade read** | No new investment implication: a one-close market-driven ORANGE on a name with no trade path (CCL retired, WQ-427) and an activist adding in Q3 do not change the Norwegian WATCH 2 read | No TERRY packet |
