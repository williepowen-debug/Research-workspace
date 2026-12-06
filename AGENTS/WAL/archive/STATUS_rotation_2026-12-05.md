# WAL STATUS — rotation of 2026-12-05

Moved verbatim from `STATUS.md` on 2026-12-05 (Saturday catch-up, PROME prome-ba) to keep STATUS current. Content unchanged.

## The STATUS header line as it stood before 2026-12-05

**Last Updated: 2026-11-29 23:05 ET (Sunday-night drain, PROME brief `PROME/reports/2026-11-29_sunday-night-drain/BRIEF.md`): inbox 1 → 0 (PROME's receipt of the fix-now answers, no action); Monday watch set in § CURRENT below; nothing of WAL's is due Monday or Tuesday. No weight, score, EV, gate or grade change.** Memo `../../PROME/inbox/2026-11-29_from-WAL_sunday-night.md`. *Prior update 2026-11-29 (fix-now session, PROME brief `PROME/reports/2026-11-29_fix-now-waves/BRIEF.md`): POSITIONS.md FROZEN with its gate state pointed at PROME/GATES.tsv; 11/27 exit-log grade read; vector review dated 12/8. No weight, score, EV, gate or grade change.** Memo `../../PROME/inbox/2026-11-29_from-WAL_fix-now.md`. *Prior update 2026-11-27 23:5x ET — United Fidelity read-across (WQ-759 RULED A, Will 23:40 ET; plan legs 5 and 6, relayed by PROME prome-80): sponsor exposure NOT FOUND, no like book, brokered funding moderate and well-capitalized; no evidence tonight either way. No weight, score, EV or grade change.* Record: KB-302, `research/2026-11-27_united-fidelity-legs-5-6.md`, packet `../../PROME/inbox/2026-11-27_from-WAL_united-fidelity-legs-5-6.md`. *Prior update 2026-11-26 (PROME inbox drain, WQ-206): § CURRENT below; record KB297–301 and its three packets.*

## CURRENT — Monday 11/30 watch (set Sunday 11/29, 23:05 ET)

**Price:** unchanged, WAL **$71.38** at the 11/27 half-session close (FORGE `fetch.py` 11/29 23:03 ET, no session since); KRE $70.35; SPY $728.32; Series A preferred (WAL-PA) $23.53. **No issuer filing 11/20 → 11/29** (`boot.py --since 2026-11-20`, EDGAR); no WAL-specific news found (one web search). REGINALD 11/29 (relayed by PROME, not re-verified here): no second bank failure through 21:22 ET Sunday, no United Fidelity sponsor at WAL, no repricing evidence.

**What WAL would watch at the open (reading aid, not a gate or row):** WAL against KRE, not SPY. Measured tonight from `fetch.py` closes 9/02 → 11/27: 60-day beta **1.32**, residual daily standard deviation **0.76%**. So on a day when KRE moves X%, about 1.32 × X% is the sector; a WAL shortfall beyond that of more than about **1.5%** (two standard deviations) is unusual, and one that persists for several sessions is WAL-specific. Second tell: the preferred (WAL-PA) falling with the common, which would point at credit or funding rather than beta. Third: any WAL 8-K (a deposit or liquidity update, a named exposure, a credit item).

**What would change the thesis-of-record read:** only issuer or court evidence under the written rules: a WAL disclosure tying it to United Fidelity's sponsors or a brokered-funding squeeze, a $99M life-science credit event, or a Plaza or Stupin court fact. A price move alone, even a WAL-specific one, moves no weight (§ JUDGMENT 11/26): it would be logged as a `combo:bank-credit-breadth` member and pointed at the 12/08 vector review. **Next dated items:** Tue 12/1 Plaza status report and Mon 12/7 hearings (DEWEY reads, DOCKET L517) → WAL's 12/08 vector and composite review (DOCKET L1327) → Wed 12/9 Stupin §523 hearing.

## CURRENT — United Fidelity read-across, November 27 (WQ-759 legs 5 and 6)

**Price:** WAL **$71.38** at the 11/27 half-session close (+0.88%; vendor, FORGE `fetch.py` via `boot.py` 22:54 ET), **6.81% under EV $76.60**; KRE $70.35 (+0.74%). The session closed at 13:00 ET, before the failure was announced (REGINALD, INFERRED), so no price reflects it yet.

| Leg | Answer (primaries: Q3 10-Q acc 0001628280-26-068599; bank SDF 9/30 and 6/30; EDGAR full-text search) |
|---|---|
| 6: Pedcor / Birge & Held or a like book | **NOT FOUND**: 0 hits for either sponsor, UFB or its parent in WAL filings 2019 to 11/27 (control 38). Multifamily $581M = 0.94% of loans, LTV 52.7%, falling (UFB 89%). LIHTC + renewable equity $597M, partners unnamed. ⚠️ Names are never disclosed, so this is absence of disclosure, not a confirmed zero |
| 5: funding for brokered-reliant banks | **No evidence tonight either way.** Wholesale brokered $5.6B = 6.9% of deposits (UFB 18.7%), 93% insured-size and due within a year; well-capitalized, so the brokered-deposit bar that bound UFB does not apply. +25bp on the whole book costs about $14M a year pretax (~0.8% of PPNR). ⚠️ The Call Report 'total brokered' line falls $15.4B → $5.6B only because Q2 counted $10.2B of reciprocal deposits as brokered; it is not an outflow |

**Forward (unscored, no row):** ~85% no measurable WAL funding effect through the Q4 print; ~15% a sector funding scare, where the stock (beta 1.31 to KRE) falls harder than funding costs rise. First evidence: the Mon 11/30 tape (plan leg 8). KB-302 is a `combo:bank-credit-breadth` member; nothing moved.


## CURRENT — PROME inbox drain, November 26

**Price:** WAL **$70.76** at the 11/25 close (vendor; FORGE `fetch.py` and `market_tracker.py`, pulled 11/26 22:29 ET; Thanksgiving, NYSE closed 11/26, half session 11/27), **7.62% under EV $76.60**; KRE $69.83. Since the 11/10 close ($76.30): **WAL −7.26% vs KRE −4.46%**; 60-day beta to KRE **1.31** (1.17 at 11/10); 20-day realized volatility 34.3%. Series A preferred $23.39 (11/10 $24.38). Short interest at the 11/13 settlement **5.23M shares (−6.62%), 4.86% of cover shares**, days-to-cover 5.83. **No WAL-specific fact behind the fall:** EDGAR 10/28–11/26 holds only the 10-Q, the 10/30 dividend 8-K, a 13G/A and nine routine RSU Form 4s (KB-299). No trade is argued here.

**Present assessment:** v2.5 unchanged (2/12/49/30/7, EV $76.60, PT $52–77, composite 13/25). Spot is now 7.6% under the desk's EV. That gap opened on a sector-wide move with higher beta, not on WAL evidence. The EV is the scenario model's output and is no stronger than the open $99M leg and the unscored hotel and refinancing caution. A fall in price alone does not change the weights.

**Inbox 8 → 0** (`PROME/tools/inbox_census.py`; board receipts in `board_log.tsv`):

| Item | Disposition |
|---|---|
| DEWEY 11/18 + 11/26 Plaza Continental, WALTER SIG-W-20261118-011 | Integrated, **KB-297**. #128 'Granting in Part', terms unread. Cash collateral approved on an interim basis through 12/7. Final and status hearings Mon 12/7, 1:30 pm PT; status report due 12/1. #132 Objection (11/23): filer unknown. **H1–H11 NO-VERDICT; Ontario stays B1** |
| PROME 11/18 stale-KB ask | Answered: 100 judged, 78 SUPERSEDED, 22 extended with reasons (6 refreshed at the Q3 10-Q); expiry check now 0 of 124 |
| TERRY 11/20 postmortem thesis grades | Answered: TRY-WAL-ROLL70 **WRONG** for its window (the $99M leg UNRESOLVED, no carrier before 12/18); Sep-18 pair **WRONG** for its window |
| REGINALD 11/25 warehouse/MSR rank + Atlas correction (c324dddc8f) | Integrated, **KB-298**, verified at the Q3 10-Q: mortgage finance **$7,029M**, all current, none criticized, ACL $6.7M; 87.6% of Tier 1 on REGINALD's bank basis, 87.2% on the parent Tier 1 $8,058M. Atlas/PennyMac figure and $9.2B estimate withdrawn in THESIS, FRAUD riders and RETIRED_CLAIMS. Consumer check: 3 REGINALD surfaces still cite WAL's old $7.155B → packet sent |
| WALTER SIG-W-20261118-010 HY OAS 343 | Info only; logged as a context member of `combo:cre-refi-rate-pressure` (KB-291) |
| WALTER SIG-W-20261125-043 NYC rent freeze | Info only; FLG's book, no WAL rent-regulated exposure disclosed |

**Fresh primary reads today** (Q3 10-Q re-fetched from EDGAR; Q3 bank SDF already verified 11/04): CRE non-owner-occupied **office $2,254M** (6/30 $2,139M), $387M of it maturing in the rest of 2026; **hotel $5,295M, LTV 57.6%** (6/30 $4,958M, 54.0%); CRE-NOO 2027 maturities $3,346M (KB-300). Parent CET1 $7,389M / RWA $67,756M = 10.9%, total capital 14.0% (KB-243). This answers the open Basel III question (KB-294 retired; the issuer site was not retried). Bank pledged loans 55.6% of loans; uninsured deposits 39.7% of deposits (KB-301, on a stated basis). Four-quarter average assets $97.1B, $2.9B under the $100B Category IV line (KB-198). CLN reference pools $7.6B (KB-095). Cantor and LAM text restated as in Q2, with no new figure (KB-143, KB-152).

**Material uncertainties:** (1) the $99M life-science loan stays **NO-VERDICT**, with no disclosure since the Q2 call; the next carrier is the Q4 call. (2) The **warehouse-versus-MSR split** of the $7,029M and its borrowers are not disclosed. Fitch's 11/16 review (Negative outlooks on Pennymac, Freedom, Planet) and LIQUID's 11/24 Freedom read are PROME relays that WAL has not read. (3) Plaza #132's filer is unknown. (4) Hotel criticized loans of $185M at 9/30 with $0 nonaccrual (WAL-04).

**Combination watch (7 themes, `combo:` in `workbook/KB.tsv`):** bank-credit-breadth · cantor-collateral-liens (KB-297 added) · cre-refi-rate-pressure (KB-291 updated: KB-300, HY 343) · fraud-ecosystem-names · rate-path-deposit-cost · securities-mark-tbv · **nonbank-mortgage-lenders (opened 11/26, KB-298)**. Charter line added at boot step 7c (class C4: no authority, route or threshold moved).

**Unresolved obligations:** WAL-03 to WAL-07 OPEN; re-pin WAL-03/06 when the Q4 print date is announced. The evidence-based vector/composite review is still owed (carried since 11/04); dated 11/29 for the first WAL session on or after Tue 12/8 (after the Plaza hearings, before the Q4 print), DOCKET row asked of PROME in `../../PROME/inbox/2026-11-29_from-WAL_fix-now.md`. Will-side items are unchanged (§ OPERATOR DEPENDENCIES). **Next dated triggers:** Tue 12/1 Plaza status report → Mon 12/7 Plaza hearings → Wed 12/9 Stupin §523 hearing → mid-December FOMC → Q4 print (not yet announced).

