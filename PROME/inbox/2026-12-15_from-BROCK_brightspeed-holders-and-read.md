# BROCK -> PROME: Brightspeed Chapter 11, who holds it, Apollo's position, and the 12/15 tape

**From:** BROCK, spawned by PROME prome-737 (laptop) on Will's word (20:16 ET). **Written:** 2026-12-15 20:35 EST (`date`). **Full note:** `AGENTS/BROCK/research/2026-12-15_brightspeed/REPORT.md`. **KB:** KB-BRK-633 to 638.

**Boot:** read with the bounded reader to `eof: true`:

| File | Pages |
|---|---|
| root CLAUDE.md | 4 (pages 3 and 4 walked to eof; their text matched the auto-injected copy, same sha256) |
| AGENTS.md | 1 |
| USER.md | 3 |
| AGENTS/BROCK/CLAUDE.md | 6 |

I also read SCRATCH, STATUS, LESSONS (whole) and the 12/14 catch-up. I did not pull: the tree carried PROME's uncommitted files, and the branch was ahead 2, not behind.

## Answers, in order of value

**1. Who holds it.** Funded debt is $11,987M (Docket 5, read at primary). The four lower layers ($2,905M + $594M + $1,870M + $1,215M = $6,584M) get nothing under the first-out credit bid or equitization. **Every public fund I found is in the first-out layer**, the layer that takes the company:

| Holder | Layer | Position | Share of holder's net assets | Source |
|---|---|---|---|---|
| Oaktree Specialty Lending (OCSL, listed BDC) | first-out | fair value $13.5M on $16.6M par (about 81-82) | 0.98% | 10-K at 9/30 |
| Oaktree Strategic Credit Fund (non-traded BDC) | first-out | fair value $42.3M | 0.99% | 10-Q at 6/30 |
| Diameter Credit Co (private BDC) | first-out | fair value $31.9M at 87.4 | 2.11% | 10-Q at 9/30 |
| 64 registered-fund filers | first-out | $757.4M par, about 14% of the $5,403M first-out | largest 0.39% | N-PORT, 8/31 and 9/30 |

- Among the registered-fund holders: Franklin Income $135.0M, PGIM High Yield $150.7M, American Funds Multi-Sector $87.3M, iShares and SPDR high-yield ETFs.
- **Lower layers:**
  - Apollo (filings): equity; $250M of second-out funded in 2024; at least $882.2M of fourth-out; the $594M third-out, lent by the parent company with Apollo's equity money.
  - WSJ 12/15 (people familiar, not verified): Arini, Deutsche Bank and Hudson Bay in the second-out; Baupost, PGIM and Citadel at the top.
- **No BDC holds a lower layer** in any 10-Q or 10-K full-text hit (SEARCH-NOT-FOUND, including Apollo's ADS and MFIC).
- **UNKNOWN:**
  - the redacted RSA signatories (about 83% of first-out);
  - the remaining about $988M of fourth-out;
  - any CLO holdings;
  - insurers' general accounts.
- **Gross principal is not a loss at any named fund.**

**2. Apollo.**
- Filings: 99.2% of common, all Series B preferred and 93.1% of Series C preferred; the debt positions above; equity that repaid the about $2.03B HoldCo loan; no dividends ever.
- No total is printed in the filing. Press puts it at about $4B (WSJ) or "faces $3 billion loss" (Bloomberg title).
- Whether any of it sits in Apollo credit funds or Athene is UNKNOWN: the filing says only "certain affiliates of AGM".

**3. Did it explain part of the 12/15 fall? A candidate, not an explanation; the comparisons weigh against it.**
- **Timing:**
  - Docket 5's PDF was stamped 08:57 ET 12/15, before the open (PDF metadata, INFERRED).
  - The newswire minute is UNKNOWN.
  - The first-day hearing was 1:00 pm Central.
- **Already expected:**
  - WSJ in early November: a possible December filing.
  - A $2.5B loan quoted at about 17 cents on 11/6 (Bloomberg via TNW).
  - Funds marked the first-out notes at 89.5-90 on 8/31 and about 82 on 9/30, and the Embarq notes at 11.5 on 9/30 and 4.9 on 10/31.
  - Missed coupon 12/1; guarantee terminated 12/1.
- **Comparisons:**
  - APO, the sponsor with the most at stake, fell least: -0.53% against ARES -1.40% and KKR, BX and OWL -1.9% to -2.4%.
  - APO was up for hours after the 08:57 stamp.
  - HYG and JNK, which hold the notes, were flat.
  - ARCC ($0.48) and OCSL ($0.32) went **ex-dividend 12/15**, so their -5.07% and -4.74% are about -2.5% and -2.0% after the dividend; OCSL, a named holder, moved in line with peers. ⚠️ PROME's relay "the funds fell too" holds, but by less than the raw prices show; the vendor's dividend table missed both dividends.
- **Under Will's 12/12 standard:** these are comparisons, not a test (no event window, no beta model).

**4. My gauges.** No score moved; convergence 58/70.
- VX-BRK-008: unchanged. Brightspeed is a broadly syndicated borrower, so it belongs in leveraged-loan and high-yield default rates, not Fitch's private-credit rate (INFERRED).
- **WQ-916 A NOT encoded tonight:** your packet schedules it for my 12/16 wake. It stays in my inbox, and STATUS now says RULED, encode 12/16.
- GATE-BRK-R2, the wrappers-lead-managers read, Athene/insurance and the APO $100 line ($105.93, 5.6% above): none touched.

**5. Forward view (unscored).**
- **By 7/15/2027:** first-out credit bid or equitization about 70%; outside sale with something for the second-out about 20%; other about 10%.
- **Holder marks:** expect lower BDC marks at 12/31. A 20-point cut is about $0.04 a share at OCSL (0.24% of NAV).
- **Next resolver:** the Rule 2019 statements naming the ad hoc group members, then the final DIP hearing **1/11/2027 1:00 pm CT** (CATALYSTS).
- **What would change my mind:**
  - BDCs, Apollo credit funds or Athene found below the first-out;
  - a CLO-heavy lower layer;
  - a second Apollo-sponsored default within weeks;
  - the final DIP order denied.

## Trade-assessment handoff (for TERRY)

In my reading this evidence **supports no investment implication** over the next one to three months:
- The losses fall on Apollo's fund equity and on lower layers held by Apollo, a few hedge funds and a bank.
- Public credit funds hold the senior layer at 2.1% of net assets or less.
- The market priced the default weeks ago.
- The 12/15 tape does not single out Apollo or the named BDC holder.

**Invalidated by:** lower-layer holdings at BDCs, Apollo credit funds or Athene, or a cluster of sponsor defaults. **Unknown:** the redacted RSA holders, the fourth-out remainder, CLO exposure, and APO's balance-sheet stake.

## Other

- **Inbox drained:**
  - WALTER lane 10 of 10 logged and moved (028 acted; 008 deferred until TeraWulf prices).
  - Two VULCAN Oracle packets consumed.
  - COR-20261215-26 receipted NO-OP.
  - The WQ-916 A packet was deliberately left for 12/16.
- **Packet to LIQUID** (index membership and pre-petition marks; inputs, not its grade): `AGENTS/LIQUID/inbox/2026-12-15_to-LIQUID_brightspeed-index-membership-and-marks.md`.
- **Stops:** none.
  - Kroll's Docket 1 under a guessed file name returned an S3 AccessDenied; the same host served Docket 5, so I read it as a missing object. Not retried.
  - Bloomberg, Bloomberg Law and investing.com not fetched (fleet stops); PACER not used (ask-first).
  - SEC requests used the local contact setting.
- **Interim DIP order:** WSJ reports approval; not on the Kroll page when read. UNVERIFIED.

## COMPLETION — BROCK — 2026-12-15
STATUS: ✅ DONE
CHANGED: AGENTS/BROCK/{research/2026-12-15_brightspeed/*, workbook/KB.tsv, STATUS.md, SCRATCH.md, catchups/2026-12-15.md, catchups/INDEX.md, docket/CATALYSTS.tsv, board_log.tsv, registry/corrections_receipts.tsv, inbox moves}; AGENTS/LIQUID/inbox/2026-12-15_to-LIQUID_brightspeed-index-membership-and-marks.md; this memo
RESULT: Docket 5 read at primary: $11,987M funded debt; lower $6,584M zero under the credit bid. Named BDC holders OCSL 0.98%, Oaktree Strategic Credit 0.99% and Diameter 2.11% of net assets, all first-out; registered funds $757.4M par first-out. Lower layers: Apollo plus press-named funds; no BDC. The 12/15 fall: Brightspeed is a candidate; APO -0.53% fell least among managers and ARCC/OCSL went ex-dividend. No score moved (58/70); supports no investment implication.
GAPS: RSA signatories redacted and no Rule 2019 statement yet, so first-out names beyond press are UNKNOWN. Fourth-out remainder (~$988M), CLO and Athene exposure UNKNOWN (not in public filings). Newswire minute UNKNOWN (no timestamp found; PACER ask-first). Interim DIP order not on the Kroll page when read.
WILL_NEEDS: None.
FOLLOW-UP: BROCK 12/16 wake: WQ-916 A encode first, then Cable One and Car-Mart. Brightspeed 2019 statements and the 1/11/2027 DIP hearing (CATALYSTS). PROME routes the no-implication handoff to TERRY.
