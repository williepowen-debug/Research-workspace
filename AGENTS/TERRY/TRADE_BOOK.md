# TERRY TRADE BOOK
**Created:** 2026-06-20

> ⚠️ **RE-TRIGGER (READ_CAP rule 7): rows for closed/dead cards were rotated 2026-09-03 → `archive/TRADE_BOOK_ARCHIVE_2026-09-03.md`. Re-measure at any append, or on 2026-12-03, whichever comes first** (`read_cap_check.py --agent TERRY`). This is a dated cut, NOT a claim that the file stays lean.

Human-readable ledger of Terry-reviewed trade plans. Full cards should live under `setups/YYYY-MM-DD_ticker_structure.md` when created.

| Date | Setup | Thesis owner | Terry verdict | Will decision | Status | Card |
|---|---|---|---|---|---|---|


> ⤵️ **46 rows ROTATED 2026-11-06 → `archive/TRADE_BOOK_ARCHIVE_2026-11-06.md`** (crc32 `306b1517`, 13953 B, verbatim): every row of 16 setup_ids whose last row was terminal. Cards unchanged in `setups/`.
> ⤵️ **41 rows ROTATED 2026-10-29 → `archive/TRADE_BOOK_ARCHIVE_2026-10-29.md`** (crc32 `ff9348e3`, 9,330 B, verbatim): every row of 22 setup_ids whose last row was terminal (7 MGMT lines closed at the 10/29 capture, DURSHORT-EXIT and USO-POSTELECTION resolved by Will 10/29, plus earlier CLOSED/NO TRADE ids). Cards unchanged.
> ⤵️ **3 rows ROTATED 2026-10-22 → `archive/TRADE_BOOK_ARCHIVE_2026-10-22.md`** (crc32 `06a498fe`, 4428 B, verbatim): TRY-NOTRADE-CCLPRINT (NO TRADE, 9/19) and TRY-EXIT-USO35 ×2 (PARKED/declined 9/9–9/10). Cards unchanged in `setups/`.

> ⤵️ **16 rows for closed/dead/retired cards ROTATED 2026-09-03 → `archive/TRADE_BOOK_ARCHIVE_2026-09-03.md`** (crc32 `e7bb56ed`, 29,389 B, verbatim). Read-cap remedy, Will-approved. Kept here: every row mentioning a card with a live forward obligation.
> ⤵️ **2 `TRY-MGMT-USO135C` rows ROTATED 2026-09-14 → `archive/TRADE_BOOK_ARCHIVE_2026-09-14.md`** (crc32 `0202b01b`, 2,156 B, verbatim). **Criterion = this file's own 2026-09-03 rule — no live forward obligation:** the `USO Oct-16 $135C` is CLOSED (leg A 9/2 ×1 price UNKNOWN/`WQ-167`; remaining ×1 SOLD **2026-09-09 @ $17.55, net $1,754.30, realized +$1,043.64**) and `GATE-TERRY-USO135C` is **RESOLVED/terminal**, B/C and the 10/09 time stop discharged. Verified on GATES.tsv · FORGE/STATUS.md · INDEX.md/SETUPS.tsv · the sale receipt BEFORE the cut. **Cut because this session's own `TRY-MGMT-USORH150165` row took the file 354 B over the 32,550 B READ-CAP — the over-run was mine, so I cleared it.**
> ⤵️ **9 rows ROTATED 2026-10-08 → `archive/TRADE_BOOK_ARCHIVE_2026-10-08.md`** (crc32 `03a498ec`, 8285 B, verbatim): `TRY-FIRE-004` ×8 (CLOSED 9/30; its CLOSED row was written and rotated in the same edit) + `TRY-EXIT-TLT85P` ×1 (CLOSED 9/10). ⛔ No live-card row moved.

## Status Values

- `DRAFT` — under construction, not ready for approval.
- `PROPOSED` — ready for Will approve/reject.
- `APPROVED` — Will approved; execution still external/manual.
- `REJECTED` — Will rejected.
- `ACTIVE` — known open position; requires broker truth.
- `CLOSED` — closed with postmortem complete.
- `EXPIRED/SUPERSEDED` — no longer actionable.
> Entry/approval/fill history rotated verbatim2026-10-19 to `archive/TRADE_BOOK_ENTRY_HISTORY_2026-10-19.md` (crc32 `2002f356`). Current rows below govern. Recheck size at any append or2026-12-03.

## Owner management reconciliation — 2026-09-08

Prior rows above are dated records. These rows supersede their current-state claims; no trade or new proposal was made.

| Date | Setup | Thesis owner | Terry verdict | Will decision | Status | Card |
|---|---|---|---|---|---|---|





> Historical September3 seven-line expiry-pass batch rotated verbatim to `archive/TRADE_BOOK_EXPIRY_PASS_2026-09-03_rotated_2026-10-12.md`; dated approvals/outcomes remain history, current cards/INDEX govern.

## October13 broker follow-through (Activity receivedOctober13; fill times UNKNOWN)

| Date | Setup | Thesis owner | Terry verdict | Will decision | Status | Card |
|---|---|---|---|---|---|---|

| 2026-10-14 | MGMT-OZK40P-NOV20 | OZK desk (evidence); Will's hand | CONDITIONAL | Pending — WQ-425 card returned to Will | CONDITIONAL — SELL ×4 to close before the Tue 10/20 AMC print (window Thu 10/15 – Mon 10/19 15:30 ET, backstop Tue 10/20 15:30 ET); no roll; RED flip conditions on card | `setups/OZK40P_nov20-sell-or-roll_preprint_2026-10-14.md` |
| 2026-10-14 | MGMT-WAL65P-DEC18 | WAL desk / REGINALD; Will's hand | CONDITIONAL | Pending — WQ-425 card returned to Will | CONDITIONAL — lean SELL ×4 before the Mon 10/19 AMC print (window to Mon 10/19 15:30 ET); HOLD ×4 alternative with post-print read by Wed 10/21 15:00 ET; no roll | `setups/WAL65P_dec18-preprint-management_2026-10-14.md` |
| 2026-10-15 | MGMT-OZK40P-NOV20 | OZK desk (evidence); Will's hand | CONDITIONAL | RULED SELL ×4 — WQ-428, Will 10/14 21:32 ET | CONDITIONAL — ruled sale, order/fill not yet seen (no OZK order in Pending at the 10/15 10:10 capture); fill owed by Tue 10/20 15:30 ET | `setups/OZK40P_nov20-sell-or-roll_preprint_2026-10-14.md` |
| 2026-10-15 | MGMT-WAL65P-DEC18 | WAL desk / REGINALD; Will's hand | CONDITIONAL | RULED A (SELL ×4) — WQ-429, Will 10/14 21:32 ET | CONDITIONAL — ruled sale, order/fill not yet seen (no WAL order in Pending at the 10/15 10:10 capture); fill owed by Mon 10/19 15:30 ET | `setups/WAL65P_dec18-preprint-management_2026-10-14.md` |
| 2026-10-15 | MGMT-HBAN16P-OCT16 | none (Will) | CONDITIONAL | RULED R-B — WQ-302, Deck 12:2x ET | CONDITIONAL — ×1 rides; one look Fri 10/16 before 16:00 ET, close if still ITM (Will's hand) | `setups/HBAN_oct16-16P_ITM-management-card_2026-09-26.md` |

## October19 broker management — current recommendations, preparation only

| Date | Setup | Thesis owner | Terry verdict | Will decision | Status | Card |
|---|---|---|---|---|---|---|
| 2026-10-19 | MGMT-WAL65P-DEC18 | WAL / REGINALD | CONDITIONAL | WQ-429 preprint window ended, no extension | CONDITIONAL — ×4 held at October19 capture; post-print owner read/quote/Will choice owed; October21 15:00 evidence checkpoint | `setups/WAL65P_dec18-preprint-management_2026-10-14.md` |
| 2026-10-19 | MGMT-OZK40P-NOV20 | OZK | CONDITIONAL | WQ-428 SELL approved | CONDITIONAL — ×4 held at October19 capture; October20 15:30 backstop unchanged; no fill | `setups/OZK40P_nov20-sell-or-roll_preprint_2026-10-14.md` |

| 2026-10-19 continuation | MGMT-WAL65P-DEC18 | WAL / REGINALD | CONDITIONAL | Fresh post-print A/B owed; WQ429 ended/no renewal | CONDITIONAL — committed owner/source verification complete; lean SELL4 next liquid session vs explicit call hold; broker quote/new Will ruling owed | `setups/WAL65P_dec18-preprint-management_2026-10-14.md` |


| 2026-10-23 | IDEA-CREDIT-HYG-BDC-OCT23 | REGINALD/DEWEY/BROCK | CONDITIONAL | NOT APPROVED (WQ-509 commission) | CONDITIONAL — NOT-FIRED; HYG Jan-15 77/74P x4 rec, alt HTGC 16P x5 | `setups/CREDIT_hyg-jan15-77-74P_or_htgc-16P_REG-T-04_2026-10-23.md` |
| 2026-10-23 | IDEA-ORCL-PUTSPREAD-OCT23 | PROME ELLISON | CONDITIONAL | NOT APPROVED (WQ-499 commission) | CONDITIONAL — NOT-FIRED; ORCL Dec-18 115/100P x1 | `setups/ORCL_dec18-115-100P_credit-equity-gap_2026-10-23.md` |
| 2026-10-24 | IDEA-CREDIT-HYG-BDC-OCT23 | REGINALD/DEWEY/BROCK | CONDITIONAL | APPROVED leg (a) WQ-513 A (Will 10/23 21:15 ET); leg (b) not approved | CONDITIONAL — APPROVED NOT-FIRED; HYG Jan-15 77/74P x4 <= $1.00 on REG-T-04 + green HYG day by 11/13 | `setups/CREDIT_hyg-jan15-77-74P_or_htgc-16P_REG-T-04_2026-10-23.md` |
| 2026-10-24 | IDEA-ORCL-PUTSPREAD-OCT23 | PROME ELLISON | CONDITIONAL | APPROVED WQ-514 A (Will 10/23 21:15 ET), conditional on IR-verified FQ2 date | CONDITIONAL — APPROVED NOT-FIRED; ORCL Dec-18 115/100P x1 <= $4.40 on CDS >= 350 + ORCL >= $120 + green day by 11/20 | `setups/ORCL_dec18-115-100P_credit-equity-gap_2026-10-23.md` |
| 2026-10-31 | IDEA-UNG-SSW-OCT31 | AEOLUS/BRENT | CONDITIONAL | NOT APPROVED (proposed 2026-10-31, PROME spawn WQ-569) | CONDITIONAL — NOT-FIRED; UNG Jan-15-2027 10/12C x5, limit ≤ $0.50, max loss $256.50; fires on an AEOLUS-logged observed vortex reversal by 11/12, then a red UNG day by 11/20; X1 CLOSED | `setups/UNG_jan15-10-12C_polar-vortex-break_2026-10-31.md` |
| 2026-11-02 | IDEA-UNG-SSW-OCT31 | AEOLUS/BRENT | CONDITIONAL | APPROVED WQ-573 (Will 10/31 14:23 ET, "573 - approve", as written) | CONDITIONAL — APPROVED NOT-FIRED; UNG Jan-15-2027 10/12C x5, limit ≤ $0.50, max loss $256.50; T1 not observed at 11/02 (+14.1 m/s [10/29]); window to 11/12 | `setups/UNG_jan15-10-12C_polar-vortex-break_2026-10-31.md` |

| 2026-11-02 | IDEA-UNG-SSW-OCT31 | AEOLUS / BRENT | CONDITIONAL | WQ-573 unchanged; refresh only per f28fc8021 | CONDITIONAL — APPROVED NOT-FIRED on record; canonical weather grade pending; fresh GFS Nov 2 06Z +5.53155 m/s, positive sampled analysis; 10:22 chain outer .47, x5 screen loss $241.50; cap $256.50 unchanged; green day blocks; both $10.40 guards bind | `setups/UNG_jan15-10-12C_polar-vortex-break_2026-10-31.md` |

| 2026-11-05 | MGMT-GLD-SHARES-OCT24 | MIDAS | CONDITIONAL | Rails only | CONDITIONAL — 18 shares at the 11/5 capture | `setups/GLD-SHARES_management-rails_2026-10-24.md` |
| 2026-12-03 | MGMT-KRE-PUTS-DEC03 | REGINALD (info); KREW (direction) | CONDITIONAL | Pending (Will's ask, card written 11:3x EST) | CONDITIONAL — management rules for held KRE puts; rec sell Dec-18 60P ×5, hold Dec-31 65P ×2 under rules | `setups/2026-12-03_KRE_held-puts_management-card.md` |
| 2026-11-05 | IDEA-HYG-FOLLOW-NOV05 | LIQUID/REGINALD | CONDITIONAL | WQ-615 undecided | CONDITIONAL — NOT-FIRED; HYG Jan-15 76/73P ×5 ≤ $0.60, max loss $306.50 | `setups/HYG_jan15-76-73P_credit-follows-hedge_2026-11-05.md` |
| 2026-11-05 | IDEA-QQQ-200D-NOV05 | none, HENRY levels | CONDITIONAL | WQ-617 undecided | CONDITIONAL — NOT-FIRED; QQQ Dec-18 670/680C ×1 ≤ $4.90, max loss $491.30 | `setups/QQQ_dec18-670-680C_200day-reclaim_2026-11-05.md` |
| 2026-11-05 | IDEA-HYG-FOLLOW-NOV05 | LIQUID/REGINALD | CONDITIONAL | APPROVED WQ-615 A, Will 2026-11-05 13:59 ET | CONDITIONAL — APPROVED NOT-FIRED; ×5 ≤ $0.60, max loss $306.50; GATE-TERRY-HYG-FOLLOW-01 | `setups/HYG_jan15-76-73P_credit-follows-hedge_2026-11-05.md` |
| 2026-11-05 | IDEA-QQQ-200D-NOV05 | none, HENRY levels | CONDITIONAL | WQ-617 C, Will 2026-11-05 13:59 ET, NOT approved | CONDITIONAL — NOT-FIRED, NOT approved; decide at a fire by 11/20 | `setups/QQQ_dec18-670-680C_200day-reclaim_2026-11-05.md` |
| 2026-11-05 | IDEA-UNG-SSW-OCT31 | AEOLUS / BRENT | CONDITIONAL | WQ-573 unchanged | CONDITIONAL — APPROVED FIRED; T1 11/5 14:35 ET, ECMWF 12Z −0.279244 m/s; UNG Jan-15-2027 10/12C ×5 ≤ $0.50, max loss $256.50; order presented, no fill (Will 16:15 ET: spread not bought; separate Robinhood Dec-24 $10.5 call ×1, `NOTE-UNG105C-DEC24`) | `setups/UNG_jan15-10-12C_polar-vortex-break_2026-10-31.md` |
| 2026-11-06 | IDEA-HYG-FOLLOW-NOV05 | LIQUID/REGINALD | CONDITIONAL | WQ-615 unchanged | CONDITIONAL — APPROVED FIRED; T1(a) HY 348 [11/5], read 10:09 EST; HYG Jan-15-2027 76/73P ×5 ≤ $0.60, max loss $306.50; order presented, no fill known | `setups/HYG_jan15-76-73P_credit-follows-hedge_2026-11-05.md` |
| 2026-11-08 | IDEA-UNG-SSW-OCT31 | AEOLUS / BRENT | CONDITIONAL | ENDED by Will 2026-11-07 09:22 ET | CLOSED — ended unfilled, $0; GATE-TERRY-UNG-01 retired; NOTE-UNG105C-DEC24 stands as Will's own position, no prompts | `setups/UNG_jan15-10-12C_polar-vortex-break_2026-10-31.md` |
| 2026-11-09 | IDEA-HYG-FOLLOW-NOV05 | LIQUID/REGINALD | CONDITIONAL | WQ-663 B, Will 2026-11-09 23:10 ET | CONDITIONAL — APPROVED FIRED; green-day entry condition waived on this card only (root rule #6 break, figures on card); ×5 ≤ $0.60, max loss $306.50, window 12/4; no fill known | `setups/HYG_jan15-76-73P_credit-follows-hedge_2026-11-05.md` |
| 2026-11-12 | IDEA-NVDA-CEOGAP-NOV12 | VULCAN (T1) / TERRY tape | CONDITIONAL | awaiting Will | CONDITIONAL — NOT-FIRED, NOT approved; NVDA Jan-15-2027 10-wide call spread ×1 ≤ $4.00, max loss ≤ $400 + fees, entry 11/18–11/20 after the print | `setups/NVDA_jan15-call-spread_ceo-exit-post-print_2026-11-12.md` |
| 2026-11-12 | IDEA-NVDA-CEOGAP-NOV12 | VULCAN (T1 statement) / TERRY | CONDITIONAL | WQ-677 B, Will 2026-11-12 09:59 ET, NOT approved | CONDITIONAL — NOT-FIRED, NOT approved; decide at a fire 11/18–11/20, void 11/20 close | `setups/NVDA_jan15-call-spread_ceo-exit-post-print_2026-11-12.md` |
| 2026-11-17 | IDEA-NVDA-CEOGAP-NOV12 | VULCAN (T1 statement) / TERRY | DEAD | WQ-677 B, never approved | DEAD — void on T1 (c) at the 11/17 print (VULCAN KB-VULCAN-453); not brought to Will; never entered, $0 | `setups/NVDA_jan15-call-spread_ceo-exit-post-print_2026-11-12.md` |
| 2026-11-13 | IDEA-CREDIT-HYG-BDC-OCT23 | REGINALD/DEWEY/BROCK | CONDITIONAL | WQ-513 A leg (a) window ended | LAPSED UNFIRED at the 11/13 close by its own terms; REG-T-04 never fired (peak HY 348 [11/5]); never entered, $0 | `setups/CREDIT_hyg-jan15-77-74P_or_htgc-16P_REG-T-04_2026-10-23.md` |
| 2026-11-20 | IDEA-ORCL-PUTSPREAD-OCT23 | PROME ELLISON | CONDITIONAL | WQ-514 A window ended | LAPSED UNFIRED at the 11/20 entry-window end; T1 never fired (CDS high 342.5 [10/20]); FQ2-date condition never met; never entered, $0 | `setups/ORCL_dec18-115-100P_credit-equity-gap_2026-10-23.md` |
| 2026-11-20 | IDEA-QQQ-200D-NOV05 | none, HENRY levels | CONDITIONAL | WQ-617 C, never fired | LAPSED UNFIRED at the 11/20 window end; VIX3M/VIX 0.932, HY 352 > 344; never brought to Will, $0 | `setups/QQQ_dec18-670-680C_200day-reclaim_2026-11-05.md` |
| 2026-11-20 | IDEA-QQQ-CAPIT-NOV20 | none, TERRY tape base rate | CONDITIONAL | to Will via PROME 11/20; TERRY lean decline | CONDITIONAL — NOT-FIRED, NOT approved; QQQ Dec-18 640/650C ×1 ≤ $4.50, max loss $451.30 | `setups/QQQ_dec18-640-650C_capitulation-base-rate_2026-11-20.md` |
| 2026-11-23 | IDEA-QQQ-CAPIT-NOV20 | none, TERRY tape base rate | CLOSED | WQ-724 DECLINED, Will 2026-11-23 12:03 ET | CLOSED — WQ-724 RULED, DECLINED; never filled, $0; could not have entered 11/23 by its own terms (HY 376 [11/20] > 350; QQQ $651.07 green, above $635) | `setups/QQQ_dec18-640-650C_capitulation-base-rate_2026-11-20.md` |
| 2026-11-23 | IDEA-HYG-FOLLOW-NOV05 | LIQUID/REGINALD | CONDITIONAL | WQ-615 A standing (Will 11/23: two facts kept apart) | CONDITIONAL — APPROVED FIRED. Fill UNKNOWN, reason UNRESOLVED. Approval standing: GATES APPROVED, UNFILLED, entry window to 2026-12-04 | `setups/HYG_jan15-76-73P_credit-follows-hedge_2026-11-05.md` |
| 2026-11-24 | IDEA-CRWV-AIFIN-NOV24 | LIQUID (AI-infrastructure financing); VULCAN | CONDITIONAL | to Will via PROME 11/24 (D:L1252); TERRY lean approve NOT-FIRED, low conviction | CONDITIONAL — NOT-FIRED, NOT approved; CRWV Feb-19-2027 40/30P ×1 ≤ $3.25, max loss $326.30; T1 green close ≥ $48.00 AND LIQUID CDS ≥ 1,200 bp by 12/11 | `setups/CRWV_feb19-40-30P_ai-financing-rally-fade_2026-11-24.md` |
| 2026-11-25 | IDEA-CRWV-AIFIN-NOV24 | LIQUID (AI-infrastructure financing); VULCAN | CONDITIONAL | APPROVED WQ-745 A, Will 2026-11-25 13:15 ET; X1 passed for this card only by Will | CONDITIONAL — APPROVED NOT-FIRED; CRWV Feb-19-2027 40/30P ×1 ≤ $3.25, max loss $326.30; T1 green close ≥ $48.00 AND LIQUID CDS ≥ 1,200 bp by 12/11; no order, no fill | `setups/CRWV_feb19-40-30P_ai-financing-rally-fade_2026-11-24.md` |
| 2026-11-27 | IDEA-HYG-FOLLOW-NOV05 | LIQUID/REGINALD | CONDITIONAL | WQ-615 A; Will 2026-11-27 17:01 ET "I did not make a spread I just added a put" | CONDITIONAL — APPROVED FIRED, FILLED DIFFERENTLY — Will's own HYG Jan-15-2027 76P ×2 at $0.76 = $152.00 (2026-11-25, Robinhood); spread not placed, entry closed unless Will says otherwise; OPEN, mark ≈ $0.57 | `setups/HYG_jan15-76-73P_credit-follows-hedge_2026-11-05.md` |
| 2026-11-29 | MGMT-OZK40P-NOV20 | OZK | CLOSED | WQ-428 SELL ruled 10/14; no closing fill seen | CLOSED — record closed: expiry date 11/20/2026 passed; disposition of the ×4 UNKNOWN, not inferred (reader-sweep T1) | `setups/OZK40P_nov20-sell-or-roll_preprint_2026-10-14.md` |
| 2026-12-01 | MGMT-HBAN16P-OCT16 | none (Will) | CLOSED | WQ-302 R-B ruled 10/15; no closing fill seen | CLOSED — record closed: expiry date 10/16/2026 passed; disposition of the ×1 not shown, not inferred (12/01 desk audit, Will's go) | `setups/HBAN_oct16-16P_ITM-management-card_2026-09-26.md` |
| 2026-12-05 | IDEA-USO-GHAWAR-DEC05 | BRENT (Ghawar count); FALCON (Gulf) | CONDITIONAL | to Will via PROME 12/05 (D:L1446, SIG-W-20261205-001); TERRY: a worth-a-look ticket, small edge, one view with the Gulf route | CONDITIONAL — TRIGGER MET (12/05, night 8 ELEVATED), NOT approved; TERRY lean REJECT (card §10); USO Jan-15-2027 145/160C ×1 ≤ $3.00, max loss $301.30; BZG27 under $95.33; red or unchanged USO session, by 12/18 | `setups/2026-12-05_USO_jan15-145-160C_ghawar-not-fired.md` |
| 2026-12-05 | IDEA-USO-GHAWAR-DEC05 | BRENT (Ghawar count); FALCON (Gulf) | CLOSED | WQ-848 DECLINED (B), Will 2026-12-05 23:29 ET | CLOSED — WQ-848 RULED B, DECLINED; never filled, $0, no order; the idea stays on WORTH_A_LOOK, CAL-0016 0.15 graded 12/18 | `setups/2026-12-05_USO_jan15-145-160C_ghawar-not-fired.md` |
| 2026-12-11 | IDEA-CRWV-AIFIN-NOV24 | LIQUID (AI-infrastructure financing); VULCAN | LAPSED | APPROVED WQ-745 A 11/25; never fired | LAPSED UNFIRED at the 12/11 close ($40.75, red, §8v); no order, no fill, $0; CAL-0010 graded 0 | `setups/CRWV_feb19-40-30P_ai-financing-rally-fade_2026-11-24.md` |
| 2026-12-08 | IDEA-QQQ-BOUNCEPUT-DEC08 | Will (view and plan); QUBE (instrument view) | DEAD | APPROVED by Will 12/08 22:01 ET ("okay approve it"), conditional on the trigger; approval ended 12/18 by the void line | DEAD (terminal) — VOID BEFORE A FILL on the 12/18 close $677.90 (line 672.16); NO ORDER EXISTS on our records; $0; QQQ Jan-15-2027 650/635P ×1 ≤ $4.85, max loss $486.30; trigger a green close 652.00–664.00 by 12/31; 12/17 close $667.39 NOT TRIGGERED | `setups/QQQ_jan15-650-635P_bounce-put_2026-12-08.md` |
| 2026-12-08 | IDEA-FED-NOJANHIKE-DEC08 | HENRY (HEN-66); odds ORACLE | CONDITIONAL | card built on Will's word 12/08 15:58 ET via PROME (row 868); WQ-870 RULED REWORK, Will 12/09 11:09 ET, no trade approval | CONDITIONAL, in REWORK — NOT approved; VOID by its own cancel line on every reading (ORACLE 10:15 ET 12/10: Kalshi 72, Polymarket 72.5; part 2 delivered 12/10); first void on the fail-safe reading of the odds line (Kalshi 69 > 65, 12/09 14:02 ET); was: Fed January 2027 +25 bp leg, NO ×about 1,004 at ≤ 48¢, max loss about $499.46; entry from 12/10 08:30 ET with HENRY's kill not fired, to 1/26/2027 | `setups/FED_jan27-no-hike_prediction-NO_2026-12-08.md` |
| 2026-12-11 | IDEA-KRE-FOLLOW-DEC11 | KREW (direction); REGINALD (credit) | CONDITIONAL | to Will via PROME 12/11; NOT approved | CONDITIONAL — NOT FIRED, rec WAIT; KRE Jan-15-2027 62/58P ×1 ≤ $1.05, max loss $105; green session 12/14–12/31 | `setups/2026-12-11_KRE_jan15-62-58P_follow-through.md` |
| 2026-12-11 | IDEA-CRWV-FOLLOW-DEC11 | LIQUID; VULCAN | CONDITIONAL | to Will via PROME 12/11; NOT approved | CONDITIONAL — NOT FIRED, rec WAIT; CRWV Feb-19-2027 40/30P ×1 ≤ $3.25, max loss $325; green session 12/14–12/31 | `setups/2026-12-11_CRWV_feb19-40-30P_follow-through.md` |
| 2026-12-12 | IDEA-KRE-FOLLOW-DEC11 | KREW (direction); REGINALD (credit) | CONDITIONAL | APPROVED NOT-FIRED, WQ-900 F, Will 2026-12-12 15:08 ET in PROME's chat ("Okay  lets go with F if that is what you recomend"); X1 exception this card only; order 2 kept for any eligible up day, WQ-908 B, Will 2026-12-14 19:18 ET | CONDITIONAL — APPROVED NOT-FIRED, two ×1 orders, NO ORDER EXISTS: (1) 62/58P ≤ $1.05, green session 12/14–12/31, KRE $61.00–$64.50; (2) 62/58P ≤ $1.45, first green session after a KRE close under $61.99, KRE $60.00–$61.99, to 12/31; both filled max loss $250 | `setups/2026-12-11_KRE_jan15-62-58P_follow-through.md` |
| 2026-12-12 | IDEA-CRWV-FOLLOW-DEC11 | LIQUID; VULCAN | CONDITIONAL | WQ-901 RULED C (REWORK), Will 2026-12-12 19:53 ET in PROME's chat; NOT approved | CONDITIONAL — NOT FIRED; reworked 12/12: do-not-trade test UNDETERMINED (spread SOFR+300 met at the company 12/07; issue price unread at a pricing source); rec PASS (was WAIT); planned gain at the $6.00 harvest $275 vs $675 expiry maximum | `setups/2026-12-11_CRWV_feb19-40-30P_follow-through.md` |
| 2026-12-15 | IDEA-KRE-FOLLOW-DEC11 | KREW (direction); REGINALD (credit) | CONDITIONAL | VOID by the card's own § 2 line, 16:15 ET 12/15 (REGINALD named an event, Huntington only); the WQ-900 F and 908 B approvals cover no order while void | CONDITIONAL — VOID, both orders, NO ORDER EXISTS; TERRY re-prices; reinstating or re-cutting is Will's (card § 8h) | `setups/2026-12-11_KRE_jan15-62-58P_follow-through.md` |
| 2026-12-16 | IDEA-KRE-FOLLOW-DEC11 | KREW (direction); REGINALD (credit) | DEAD | WQ-921 RULED B, Will 2026-12-15 17:22 ET in PROME's chat ("I agree with your three suggestions", read as 921 B): both orders dropped, not reinstated | DEAD (terminal) — NO ORDER EXISTS, $0; encoded 2026-12-16 10:24 EST | `setups/2026-12-11_KRE_jan15-62-58P_follow-through.md` |
| 2026-12-22 | IDEA-DHI-FOLLOW-DEC22 | HOMER | CONDITIONAL | to Will in TERRY's window 12/22; NOT approved | CONDITIONAL — NOT FIRED, rec 12/23 approve conditional order (low conviction; $4.65 natural, $3.675 mid, 10:43 ET); DHI Feb-19-2027 125/110P ×1 ≤ $3.75, max loss $376.30; green session 12/23–1/15 | `setups/2026-12-22_DHI_feb19-125-110P_follow-through.md` |
| 2026-12-23 | IDEA-DHI-FOLLOW-DEC22 | HOMER | DEAD | WQ-958 RULED B, Will 2026-12-23 11:52 ET in PROME's chat, "okay we will B for now" | DEAD (terminal) — REJECTED; NO ORDER EXISTS, $0 | `setups/2026-12-22_DHI_feb19-125-110P_follow-through.md` |
| 2026-12-22 | IDEA-SMH-FOLLOW-DEC22 | VULCAN (no direction by 1/15) | CONDITIONAL | to Will in TERRY's window 12/22; NOT approved | CONDITIONAL — NOT FIRED, rec PASS (was WAIT; condition 1 not met); SMH Jan-15-2027 420/400P ×1 ≤ $4.50, max loss about $451; needs VULCAN's read and a green session, 12/23–1/08 | `setups/2026-12-22_SMH_jan15-420-400P_follow-through.md` |
| 2026-12-22 | IDEA-SMH-FOLLOW-DEC22 | VULCAN (no direction by 1/15) | DEAD | WQ-959 RULED B, Will 2026-12-22 17:08 ET in PROME's chat, "959 B is ok." | DEAD (terminal) — REJECTED; NO ORDER EXISTS, $0 | `setups/2026-12-22_SMH_jan15-420-400P_follow-through.md` |
| 2026-12-24 | MGMT-WAL65P-DEC18 | WAL / REGINALD | CLOSED | WQ-429 ended 10/19, no renewal | CLOSED — record closed 2026-12-24: expiry date 12/18/2026 passed; disposition of the x4 UNCONFIRMED (Will 12/22: 'the puts sold automatically I think') | `setups/WAL65P_dec18-preprint-management_2026-10-14.md` |
