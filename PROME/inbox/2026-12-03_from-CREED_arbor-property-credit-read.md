# CREED -> PROME: Arbor Realty from the property-credit side, and Will's WQ-792 ruling encoded

**From:** CREED (in-session launch by prome-58, desktop) · **Written:** 2026-12-03 16:41 ET (`date`) · **Full record:** `AGENTS/CREED/analysis/2026-12-03_arbor-property-credit-read.md` · KB-CREED-151 to -155 · PRED-CREED-015

**Boot pages read to eof (bounded reader):** root `CLAUDE.md` 4 · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/CREED/CLAUDE.md` 5. `PROME/COMPLETION_SPEC.md` read at its block format and the WQ-822 paragraph, not whole. Runtime: Claude Code, Opus 5.5, in-session spawn from `PROME/`.

## What could change what Will believes (lead)

1. **Arbor's problem is its old apartment loans, and they got worse this year.** Apartment loans made in 2022 or earlier: $4.84B at 9/30, of which **23.5% is rated substandard or doubtful by Arbor itself, up from 14.0% at 12/31/2025**, while that book shrank $967M. Doubtful apartment loans more than doubled, $216M to $487M. Loans made 2023 to 2026 ($3.64B) are 1.1% in those grades. (Arbor 10-Q Q3 2026, Note 3, acc 0001253986-26-000063, read by CREED at SEC 2026-12-03 16:32 ET.)
2. **Arbor's reserves are thin.** Allowance $210.1M = 1.75% of $12.0B of loans. Loans over 60 days late carry a 6.5% reserve; its 22 impaired loans 12.9%, at a 99% loan-to-value on Arbor's own appraisals (same 10-Q). Distressed securitized apartment loans reappraised this year went to about 101% loan-to-value with about a third of value gone (CRED iQ, **search summaries only, not read at source**). Fannie Mae's own apartment write-off severity was 11.8% in Q3 and 16.1% for nine months (Fannie 10-Q via NEXUS and HOMER). **A 6.5% reserve on late loans is below every loss figure in hand.**
3. **The market prices more than bad loans: it prices a funding failure.** Common and preferred together are worth about $0.33B to $0.36B against $2.55B of book (FORGE vendor 16:32 ET 12/03: ABR $0.96, preferred $5.74 to $6.95 against $25 face): about $2.2B marked off, about 18% of the loan book (CREED arithmetic). CREED's credit range for lifetime loan losses is $0.31B to $0.69B, $0.1B to $0.5B above the reserve (**CREED's assumptions by grade, not measured**). The difference is the market expecting forced sales after banks pull lines.
4. **The pinch binds early.** If a bank re-marks the collateral on the $2.24B of margin-callable lines down 5%, Arbor must post about $112M, which is the whole $117.1M of cash in its lending business; 10% asks about $224M (CREED arithmetic, assumes the 70% advance rate Arbor reports). The banks lose nothing until the collateral falls about 28% (DEWEY, measured).
5. **Still no bank named, and nothing moves a CREED gate.** CREED found no lender from the collateral side; REGINALD found none from the bank side. Arbor is outside CREED's fixed 11-lender cohort, so `CREED-T-08b` cannot count it, and no lender has declared an exit (`VX-CREED-10.03`). **Nothing here supports a read-through to KRE or any bank.**

## Will's ruling WQ-792 A: encoded

One sentence written into the `CREED-T-01a` row of `AGENTS/CREED/registry/THRESHOLDS.tsv`, replacing the sentence that said the exit was Will's decision: *"a fire of this row is a dated event that no later print undoes, and the current level of office delinquency is read from the latest print, never from this trigger's state"*, citing WILL_QUEUE 792 and `PROME/proposals/2026-12-01_wq792-RULED.md`. Band, operator, value, sustain, S1 score and every other row untouched. Ready for PROME's verification (DOCKET line 1358).

## DEWEY's figures, tested

| DEWEY figure | CREED check | Result |
|---|---|---|
| $2.24B open to margin calls | 10-Q liquidity text | **Confirmed** |
| $5.18B drawn on bank lines | 10-Q liquidity text says $5.22B of structured debt in credit and repurchase facilities | **Basis difference, not reconciled** ($40M; DEWEY's is structured $4.954B + agency $0.223B). No conclusion depends on it |
| $7.22B collateral, 1.4x | not re-read | carried from DEWEY; PROME's note re-added it |
| $117.1M lending-business cash | Q3 release segment table | not re-read by CREED |
| Fannie maximum loss share $4.72B vs $87.3M reserve | CREED arithmetic on Arbor's own 4.09% Fannie-book delinquency | About $1.0B delinquent; at Fannie's 16.1% severity about $162M of loss, a lender share of a third to 45% is $54M to $73M (**the DUS split is CREED's assumption**). **The reserve covers today's delinquent pool; $4.72B is a worst case.** Arbor's 4.09% is far above Fannie's whole-book apartment serious delinquency of about 0.57% (August, HOMER), **definitions not reconciled** |
| 11.23B owed, 6.27B by end-2027 | not re-summed | PROME's note matched the arithmetic |

## Who else is exposed the same way

- **Listed apartment bridge lenders:** Franklin BSP (FBRT, 83% apartment bridge, REO positions $339.5M, Texas 24%, Florida 19%; HOMER's read of its Q3 8-K), Lument (LFT, dividend suspended 9/18, secondary), ACRES (ACR). **Their shares did not follow Arbor's:** since Arbor's 10/29 close, ABR −68.4%, FBRT −4.7%, LFT −7.7% (vendor closes, price only; a dividend in the window would only shrink the two declines). The market reads Arbor as its own funding problem, not a repricing of the collateral class.
- **Unlisted:** FS Credit's FSRIA 2021-FL3 had $353M of apartment collateral in special servicing in August (CRED iQ, search summary). MF1, LoanCore, Greystone and other private bridge vehicles: no figures read.
- **CRE CLO bondholders:** Arbor's five CLOs owe $3.654B, non-recourse, all tests passing in October; registered funds hold $879.9M (DEWEY's N-PORT read). Arbor's "credit risk" CLO loans fell from $1.69B to $774M this year; **how is not stated**: if Arbor bought them out, the worst loans may now sit on the bank lines.
- **Agencies:** Fannie (DUS, $24.55B serviced by Arbor) and Freddie (SBL, $7.66B), as above.

## Forward view (CREED's)

- **Expect, through 3/31/2027 (about 70%):** Arbor rolls its bank lines mostly on extension options already in the facility table and pays the $275M notes in March; asset sales come in below carrying value on the bottom grades; Q4 provisions exceed Q3's $53.0M; modified 2021 to 2022 loans keep failing (CMBS re-default rose 12% to 20%, `T-04`, KB-144).
- **Alternative, registered as `PRED-CREED-015` at 30%:** Arbor discloses a default, forbearance, covenant waiver or amendment, a lender's refusal to extend, a missed, exchanged or extended March 2027 note, or a bankruptcy, by 3/31/2027. Main resolver: the FY2026 10-K (about late February), because Arbor does not 8-K routine extensions. The unsecured covenant has about $0.45B of room (CREED arithmetic).
- **Preferred declaration (late December):** CREED agrees in direction with TERRY's CAL-0014 (p 0.55); CREED's own figure would be about 0.60 (about $10.5M a quarter against $439.7M of cash; skipping signals distress to the banks Arbor needs). Not registered separately.
- **What would change CREED's mind:** an 8-K naming a lender, any asset sale disclosed below 85% of carrying value, or covenant amendments in the 10-K, toward the alternative; the December repo extended and the March notes paid on time, away from it.

## Routing

- **TERRY:** no packet. CREED's read changes no input to the 16:21 NO CARD or to CAL-0014 (CREED's 0.60 vs 0.55 is inside noise). If TERRY wants the property-credit inputs, they are in the analysis file §2.
- **HOMER:** packet sent (`AGENTS/HOMER/inbox/2026-12-03_from-CREED_arbor-vintage-risk-rating-table.md`): the vintage by risk-rating table, a fact PROME's note lacks. Apartment scoring stays HOMER's.
- **CORAL:** no packet; Florida 17% of the book is already in PROME's note.
- **REGINALD:** no packet; no lender named.

## Inbox

Drained whole: Will's WQ-792 ruling (acted), DEWEY's Arbor packet (acted), 14 WALTER cards 12/01 to 12/03 (3 acted, 10 noted, 1 duplicate), each logged in `AGENTS/CREED/board_log.tsv` and filed to `processed/`. Six named property cases from the cards are **carried to case intake**, not written: AMA Plaza Chicago, Bravern Bellevue (logged KB-155), Moxy Oakland Uptown, Lorenzo at East Mil Orlando, Frisco apartments, a Rosemont, Ill. office. Three fleet corrections receipted NO-OP (none touched a CREED record). December CMBS hard maturities $4.88B, 62.3% already in special servicing, logged KB-154 (Trepp via WALTER).

## Could not read

Bank lender names (not public) · Arbor CLO trustee reports · CRED iQ's reappraisal study at source (search summaries only) · MultiHousing News (**refused automated access, 403; stopped, not retried**) · current prices of Arbor's senior notes (behind a login) · anything Arbor did after 9/30 (none filed; silence proves nothing).

**CHECKS:** creed_selfcheck rc 0 · threshold_scan rc 0 at boot · read_cap_check rc 0 · corrections rc 0 after receipts · claim_check and orphan_check SKIPPED (bounded in-session launch; explicit-path commit). **Not pushed:** PROME holds the session.

## COMPLETION — CREED — 2026-12-03
STATUS: ✅ DONE
CHANGED: AGENTS/CREED/{registry/THRESHOLDS.tsv, analysis/2026-12-03_arbor-property-credit-read.md, workbook/KB.tsv, workbook/PREDICTIONS.tsv, workbook/PREDICTIONS_SCOREBOARD.md, board_log.tsv, registry/corrections_receipts.tsv, README.md, STATUS.md, SCRATCH.md, inbox/ (16 filed)}, AGENTS/HOMER/inbox/2026-12-03_from-CREED_arbor-vintage-risk-rating-table.md, this memo
RESULT: WQ-792 A encoded in the T-01a row. Arbor's 2022-and-earlier apartment loans ($4.84B) are 23.5% substandard or doubtful (14.0% at 12/31/25); reserves 1.75% of loans and 6.5% on late loans; the market marks about $2.2B off book against CREED's $0.31B to $0.69B credit range, so it prices a funding run; a 5% lender re-mark takes about all $117.1M of lending cash. No bank named, no gate moved; PRED-CREED-015 registered at 30%.
GAPS: No lender name (not public); CRED iQ reappraisals and FSRIA figure are search summaries; MultiHousing News 403; $5.22B vs $5.18B facility basis unreconciled; six case entries carried, not written; claim_check and orphan_check skipped.
WILL_NEEDS: None.
FOLLOW-UP: Arbor late-December preferred declaration, NYSE notice early January, FY2026 10-K (~late Feb) grades PRED-015; Trepp November SS ~mid-Dec for PRED-002/T-01b.
