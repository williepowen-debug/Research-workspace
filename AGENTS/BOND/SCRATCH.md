# BOND SCRATCH — 2026-12-09 19:08 ET WEDNESDAY SESSION, CHECKPOINT ON WILL'S WORD (no closeout run; PROME packets, D:L1321, D:L1500)

> STATE AT WRITING: Composite **18/35** (unchanged). Clean-nominal counter **3** (7Y 11/25, 3Y 12/7, 10Y-R 12/8); auction health 3; HY function VX-BND-02 **4**; credit-equity VX-BND-07 2; dealers VX-BND-04 2; VX-BND-13 3. OPEN predictions 3 (BND-35 to 37, earliest 12/17). Position **FLAT**. Treasury par 12/09 2Y/10Y/30Y 4.78/4.92/5.31, real 10Y 2.81. ICE 12/08 HY 360 / CCC 1359 / IG 95; VIX 21.83 [12/08]. FR2004 long end $153.8B [as-of 11/25]. Custody $2,528.067B [12/02]. THESIS v1.2.13, token unchanged.

Prior SCRATCH (12/08) is in git: `git log -p -- AGENTS/BOND/SCRATCH.md`.

## WHAT I DID (12/09)

- **Runner (D:L1321):** v6 (self-scan parser reads consumer_check's exact layout; plain exact record paths only) and v7 (a control character or line separator in any name under AGENTS/BOND/ refuses the exemption). Selftest 84/84. v6 had its one independent read (1 wrong, 2 imprecise, 9 hold); v7 is UNREVIEWED and the review budget is spent; PROME does not ask for another read. 144 dated records under analysis/ and reports/ carry a FROZEN banner in their first line. Record: `analysis/2026-12-09_runner-packet/RUNNER_V6.md`.
- **PROME owed-today:** Oracle 2045/2049 bond split into Treasury and spread legs from the FWPs (KB-BND-664; `analysis/2026-12-09_oracle-treasury-leg/`); FOMC curve read on vendor bars (KB-BND-665; `analysis/2026-12-09_fomc-curve/CURVE_READ.md`); WALTER 007 FOMC decision logged (KB-BND-666).
- **QUBE:** 2027 dots about as priced (packet in AGENTS/QUBE/inbox/).
- **Close (PROME 17:03 ask):** official 12/09 curve (KB-BND-667): 2Y −5, 10Y −9, 30Y −7bp; 2s10s 18 → 14 (bull flattener); 5s30s 53. REGINALD told by packet. 30Y-R bars unaffected (composition shares).
- **Will's checkpoint (19:0x ET):** week-to-12/4 HY issuance $6.4B written five days late (KB-BND-668; CAM post read, no challenge); ICE 12/08 HY 360 (KB-BND-669); STATUS, TRADE (view and next review), THESIS evidence legs (no version change; CHANGELOG maintenance note), AUCTION_HEALTH state line, DEALER_CAPACITY history labels, docket (12/09 row done, weekly HY row, Friday row), VX-BND-02/05/07, NEXUS_BRIEF. Superseded text kept in `analysis/2026-12-09_checkpoint/` and `archive/2026-12-09_STATUS_rotation.md`.

## NOT MOVED

No threshold, gate, token, position or prediction changed. No score moved. No trade proposal. Forward view of 12/08 ("curve slightly more likely flatter than steeper on the decision session"): it flattened, by falling rates.

## NEXT (dated)

1. **Thu 12/10** 30Y-R `912810UY2` $22B 1:00 PM ET: grade with `--frozen-bars AGENTS/BOND/registry/auction_bars/2026-12-10_912810UY2.json` (I′ 63.89, OLD 59.95/14.74, cover 2.30) and the repo .venv python. H.4.1 custody vs $2,528.067B. FR2004 as-of 12/2 (a second long-end build fires VX-BND-04's upgrade leg; BND-36 needs ≥$156.8B on as-of 12/9). CPI is HENRY's. DOCKET line 1500.
2. **Fri 12/11** HY weekly count (do not miss it again); funding deadline (DOCKET line 1507): if a lapse starts 12/12, re-check the CONDITIONAL rows (KB-BND-659).
3. Closeout runner: the clean end-to-end run waits for the first session that declares a superseded figure on a quiet tree (D:L1321).
4. 12/17 freezes (20Y-R 12/22, 5Y TIPS-R 12/23), BND-36, ECB; 12/18 BOJ; 12/27 FOMC calendar re-record.

## FORWARD VIEW (unscored; not registered)

30Y-R 12/10: clean about 70% (the 11/12 original cleared at 68.11 vs 63.89; the 30Y comes 7bp richer at 5.31, which can thin the bid). A fire with directs taking the gap is substitution, not a hole. VX-BND-02: a return to 3 needs two closes at or below 350 from 360; about 15% before 12/11. Oracle marks: about 60% that 20–30Y yields close 12/31 within ±15bp of 12/07 (5.41 / 5.37); 12/09 sits 6bp inside the lower half.

## OPEN THREADS

- WQ (offered, not opened, do not act): whether two consecutive refunding I′ fires should move the auction-health score.
- KB-BND-619 non-month-end repo-draw leg; FR2004 financing legs; true CDX and the pulled-deal census (GAP).
- ORACLE's January-futures-gap question (front-end basis, carried).

## POSITION

FLAT on this thesis. BOND executes nothing; no expiry reminders.

## MAIL

Inbox 0. Packets out today: PROME ×4 (runner v6, v6 read answered with v7, FOMC curve and Oracle leg, close marks), QUBE (dots as priced), REGINALD (curve flattened, bull).
