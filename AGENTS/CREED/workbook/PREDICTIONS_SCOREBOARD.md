# CREED Predictions Scoreboard

**Created:** 2026-07-27 · **Updated:** 2026-12-01 (**TENTH RESOLUTION — `PRED-CREED-014` RESOLVED-FALSE at 60%, wrong side, Brier 0.36; n=9 → n=10, mean Brier 0.300 → 0.306 (3.0575 / 10)**; Trepp November DQ office 11.87, PRIMARY-READ at the public hubfs PDF) · **PRIOR:** 2026-11-16 (**NINTH RESOLUTION — `PRED-CREED-013` RESOLVED-TRUE at 40%, wrong side, Brier 0.36; n=8 → n=9, mean Brier 0.292 → 0.300**; Trepp October SS office 16.60, PRIMARY-READ) · **PRIOR:** 2026-11-06 (EIGHTH RESOLUTION — `PRED-CREED-012` RESOLVED-FALSE at 55%, wrong side, Brier 0.3025; n=7 → n=8, mean Brier 0.291 → 0.292; `PRED-CREED-011` NO-VERDICT at $6.44, excluded) · **PRIOR update:** 2026-11-05 (**SEVENTH RESOLUTION — `PRED-CREED-001` RESOLVED-TRUE at 40%, wrong side, Brier 0.36; n=6 → n=7, mean Brier 0.279 → 0.291; Will's ruling, WQ-304 option B path, Kernel record stays OPEN**) · **PRIOR update:** 2026-10-22 (open-book rows `001`/`002` carry the September prints; no resolution; mean Brier unchanged 0.279, n=6) · **PRIOR update:** 2026-09-29 evening *(**SIXTH RESOLUTION — `PRED-CREED-006` RESOLVED-FALSE (30%, correct side, Brier 0.09)** on the MBA Q2-2026 release, PRIMARY-READ: life-insurer CM/MF change as printed **+$7,830M** < +$10.0B. n=5 → n=6; mean Brier 0.317 → **0.279**. **`PRED-CREED-010` recorded PARTIAL and NOT scored (Will, in-session 9/29)**: excluded like 002a. Joint read in §006/010 below. Notes of six rows moved verbatim to `notes/PREDICTIONS_NOTES.md` (read-cap rotation, Will-approved).)* · Prior 2026-09-29 *(**FIFTH RESOLUTION — `PRED-CREED-005` HIT (70%, Brier 0.09)**: ARI stockholders approved the Plan of Complete Liquidation and Dissolution on 9/29, 8-K Item 5.07 filed the same day, PRIMARY-READ. n=4 → n=5; mean Brier 0.37375 → 0.317. Not Kernel-pinned, so no ledger divergence on this row.)* · Prior 2026-09-28 *(**THIRD + FOURTH RESOLUTIONS — `PRED-CREED-004` HIT (60%, Brier 0.16) and `PRED-CREED-007` MISS (15%, Brier 0.7225)**, graded on CREED's own ledger under **WQ-304 option B** (Will verbatim *"Approve WQ-303 at 4 and WQ-304 option B"*, 2026-09-28, `PROME/WILL_QUEUE.md` @`47623f8b1`). n=2 → n=4. ⚠️ **The Kernel ledger disagrees until a Gate C sitting settles it** — see §SCORE.)* · Prior 2026-08-27 *(**SECOND RESOLUTION — `PRED-CREED-003` RESOLVED-FALSE** on the FDIC Q2 QBP, correct side, Brier 0.1225. n=1 → n=2.)* · Prior 2026-08-20 *(row `002` refreshed to the July SS print in a self-audit — it had carried a June distance AND a since-reversed direction)* · (**FIRST RESOLUTION — `PRED-CREED-009` RESOLVED-TRUE**, and it is a calibration MISS: called at 30%, resolved TRUE, Brier 0.49, worse than a coin flip. n=0 → n=1.)
Tracks resolution outcomes and calibration for CREED's pre-registered predictions. Open rows live in `PREDICTIONS.tsv`; this is the **summary + calibration read**.

> **Created at n=0 on purpose.** CREED registered **10 predictions with self-set confidences** on 2026-07-27 (Will's §10 decision 2, 7/21: *"YES, you set them — your conviction, your numbers"*) and had **no calibration surface at all**. The discipline has to exist **before** the first resolution — otherwise the first resolution sets the precedent for skipping it. *(Adopted from BROCK's scoreboard, which at n=10 produced a read that changed its behaviour.)*

---

## SCORE (fully-resolved, gradeable)

| Hit rate (correct side) | Brier (mean) | Baseline |
|---|---|---|
| **n = 10 — 4/10 (40%)** | **0.306** *(3.0575 / 10; was 0.300 at n=9, 0.292 at n=8, 0.291 at n=7, 0.279 at n=6, 0.317 at n=5, 0.37375 at n=4, 0.30625 at n=2)* | 0.25 (coin-flip) |

| ID | Call | Conf | Outcome | Side | Brier |
|---|---|:--:|---|---|---:|
| `PRED-CREED-009` | matured-balloon share sustains >50% | 30% | **TRUE** | ✗ wrong | 0.49 |
| `PRED-CREED-003` | large-bank CRE PDNA RISES on Q2 QBP, ending the streak | 35% | **FALSE** | ✓ right | **0.1225** |
| `PRED-CREED-007` | VNQ trails SPY ≥10pp over a trailing 3-mo window (the S8a trigger) | 15% | **TRUE** (−10.12 TR 9/24 · −13.06 9/25) | ✗ wrong | **0.7225** |
| `PRED-CREED-004` | a further CRE mREIT cuts / reviews / winds down | 60% | **TRUE** (GPMT review 9/23 + cut $0.05→$0.01) | ✓ right | **0.16** |
| `PRED-CREED-005` | ARI liquidation plan receives stockholder approval (not amended / terminated / merged) | 70% | **TRUE** (9/29: For 72,217,727 · Against 799,088 · Abstain 439,400; 8-K Item 5.07) | ✓ right | **0.09** |
| `PRED-CREED-006` | MBA life-insurer CM/MF line rises ≥ +$10.0B QoQ, as printed in the Q2 release | 30% | **FALSE** (+$7,830M, +1.0%; MBA by-sector table) | ✓ right | **0.09** |
| `PRED-CREED-001` | office DQ > 12.00 and holds 2 consecutive prints | 40% | **TRUE** (12.16 Sep, 12.33 Oct, Table 2) | ✗ wrong | **0.36** |
| `PRED-CREED-012` | ACRE book value at or below $8.55 | 55% | **FALSE** ($8.86, EX-99.2) | ✗ wrong | **0.3025** |
| `PRED-CREED-013` | contrarian: October office SS < 16.75 | 40% | **TRUE** (16.60, Trepp Oct SS Table 1) | ✗ wrong | **0.36** |
| `PRED-CREED-014` | November office DQ > 12.40 (FALSE < 12.28) | 60% | **FALSE** (11.87, Trepp Nov DQ Table 2) | ✗ wrong | **0.36** |

> **`014` read (2026-12-01).** Priced 60% from a base rate of 5 of 7 monthly moves on the TRUE side (n=9, inside one trend), cut 11 points for ONE named risk: the Wilshire Courtyard loan flipping back. The print missed by 41bp below the FALSE line, and not through that loan: the largest cure was a different office loan ($470M One & Three Allen Center, moved to performing matured balloon, still in special servicing), and the named office loans net to about +$19M of delinquency, so the fall came from unnamed office cures. **What it shows:** the price named a single-loan path and the series moved on a broad month the base rate did not price; the base rate itself (n=9, one trend) was the weak input. Not a calibration read at n=10. Three of the last four graded rows are office prints called on the wrong side (`001`, `013`, `014`), each at Brier 0.36: CREED's office-print calls are running worse than a coin flip at n=3, and that is the readable fact, not the mean.

**Excluded, NO-VERDICT:** `PRED-CREED-011` RC book value: $6.44, inside the registered band $6.43 to $6.55. Not scored.

> **`006` + `010` joint read (2026-09-29).** `006` is graded on MBA's by-sector **table** (+$7,830M; it reconciles to the release's own prose: total +$42.9B, MF life +$4.2B, and to Fed Z.1). ⚠️ **The same release's p.11 chart labels the Q2 life-insurer bar 20,523**, which would have cleared the bar. The chart does not reconcile with the prose: its agency bar (50,644) is exactly 4× the table's 12,661, and MBA's text says agency rose $12.7B. It is recorded, not used. **`010` = PARTIAL, not scored** (Will): the frozen card never said whether PARTIAL counts as right or wrong, and picking after both prints are known can't be neutral (TRUE 0.09 / FALSE 0.49). **What the pair shows:** +$7.8B sits in the pre-registered partial-landing row (+$7–9B) and above the no-ARI H1 counterfactual (+$2–4B). **But** the release's own split puts MF at +$4.2B, so commercial-only is **+$3.6B** (derived: 7,830 − 4,231), against Athene's own commercial **+$8.3B** QoQ, and Athene consolidates Bermuda reinsurers. ⇒ **Neither "partial landing in the US life sector" nor "the MBA line is a bad instrument" is established.** Do not write it up as either.

> 🔴 **2026-09-28 — the mean Brier WORSENS 0.30625 → 0.37375, and that is the honest consequence of grading, not a defect.** Leaving 004/007 open would have FLATTERED the record (CATO WR30/WR31; PROME recomputed the figures from this ledger). **`007` is the book's worst score:** the 15% "honesty anchor" priced the office-demand counter-signal and did not price a rate shock — the fire was rate-led (10y 4.38 → 5.18% on the window, FOMC +25bp 9/16) while tenant demand was still improving. ⚠️ **n=4 is still not a calibration read.**
>
> ⚠️ **`PRED-CREED-001` joins the same divergence (2026-11-05):** graded here under Will's ruling; its Kernel record stays OPEN; Gate C inactive. The 40% was a real miss on the level, though the second print's +17bp is largely one loan (`KB-CREED-095`).

> ⚠️ **TWO LEDGERS DISAGREE, DELIBERATELY (dated 2026-09-28).** Both rows are Kernel-pinned (Sitting 2). Under option B this ledger grades them now; **the Kernel records stay OPEN** until a Gate C sitting resolves them retroactively. **No Gate C window is live; carve-out ④ is inactive.** Reconciling the two is option B's deferred cost. Cite THIS ledger for CREED's score, and name the divergence when you do.

**`PRED-CREED-003` resolved FALSE and CREED was on the correct side of it.** Called at **35%** — *probably not* — and the FDIC Q2 QBP showed large-bank CRE PDNA **falling** (>$250B nonfarm-nonresidential **2.73% → 2.48%, −25bp**; all-institutions **1.66 → 1.52**, which the QBP itself names the largest quarterly PDNA decline of any portfolio). Brier = (0.35 − 0)² = **0.1225**. Mean Brier improves **0.49 → 0.306**.

> ⚠️ **Do not read that improvement as calibration improving.** It is two observations, and §the finding below is that *neither* of them scored for the reason its rationale gave.

> ⚠️ **n=1 is not a calibration read.** One resolution cannot distinguish a bad process from an unlucky draw, and the Brier number above must not be quoted as CREED's calibration. **What IS readable at n=1 is the RATIONALE**, and that is where the finding is.

### 🔴 The finding at n=1: the confidence was low for a reason that was FALSE WHEN WRITTEN

`009`'s registered rationale held it at 30% **explicitly** on data-availability grounds:

> *"Held at 30% because CREED does not currently receive the new-delinquency COMPOSITION split monthly… **RESOLVABILITY RISK IS REAL: if the composition data stays unavailable this becomes STUCK, not wrong.**"*

**Trepp publishes that split, in prose, in every monthly report — and published it in all four of April, May, June and July.** The confidence was suppressed by an assumption about CREED's own *reach*, not by a judgement about the *world*.

**This matters more than the score.** A prediction priced low on a false unavailability premise:
- **scores as well-calibrated whenever it resolves FALSE**, for reasons unrelated to the analyst's model of the world, and
- **teaches nothing when it resolves TRUE**, because the miss reads as ordinary bear-skew rather than a broken input.

**Rule adopted 2026-08-20:** *before pricing a prediction low on resolvability, establish that the datum is genuinely unpublished rather than merely unfetched.* Same root cause, same channel, same session as FORUM 5 item **W1** (`VX-CREED-3.01`, where CREED and HOMER both declared a published figure "not published" after reaching only the Connect-CRE secondary). **Two independent instances of one defect, found the same day — a process finding, not two coincidences.**

### 🔴🔴 The finding at n=2 — **THE SAME DEFECT, ON THE OTHER SIDE OF THE SCORE**

`003`'s registered rationale priced it below 50% on an explicit factual premise:

> *"Below 50% deliberately: **the series has improved for SIX straight quarters**, the Q1 print was still improving…"*

**That premise is not verifiable on any source CREED can currently reach, and it is FALSE on the nearest available one.** Grading this prediction forced the first like-for-like pull of the cited cell across four QBP editions, and the >$250B nonfarm-nonresidential PDNA series reads **Q3-25 3.20 → Q4-25 3.23 → Q1-26 2.73 → Q2-26 2.48**. **Q4-2025 is a RISE.** There is no six-quarter streak on that basis, and the same pull showed the row's **3.40% baseline cannot be reproduced from the FDIC Q1 2026 QBP it cites at all** (`KB-CREED-024`).

**So both of CREED's two graded predictions were priced on premises that did not hold — and the scoring is uninformative about the model in both cases:**

| | `009` | `003` |
|---|---|---|
| Premise in the rationale | "CREED does not receive the composition split" | "the series has improved for six straight quarters" |
| Was it true when written? | **No** — Trepp published it monthly | **Not verifiable; false on the only basis reachable** |
| Resolved | TRUE | FALSE |
| Scored | **badly** (0.49) | **well** (0.1225) |
| What the score tells us about CREED's model | **nothing** | **nothing** |

> 🔴 **This is the sharper version of the 8/20 rule, and it now has two instances pointing opposite ways.** A prediction priced on a false premise is not a forecast — it is a coin weighted by an error, and **the Brier score cannot tell you which.** `009` looked like bear-skew and was a broken input; `003` looks like well-judged restraint and rests on a streak that is not in the data. **A good score from a bad premise is the more dangerous of the two, because nothing prompts anyone to look.**
>
> **Rule extended 2026-08-27:** *before pricing a prediction on a stated fact about a series' own history — its streak, its trend, its level — pull that history.* The 8/20 rule covered **resolvability** premises; this one covers **baseline** premises. **Both defects were invisible until a resolution forced a primary pull**, which is the argument for pulling at WRITE time.

**Next resolutions due (as of 2026-09-29 evening):** ~~`006`+`010` joint~~ (graded 9/29) · `001`/`002` (Trepp monthly, by 12/31; Sept DQ ~10/01) · `008` (KREF Q4, ~Feb 2027).

### Excluded from calibration (recorded for provenance only)

| ID | Call | Conf | Outcome | Why excluded |
|---|---|---|---|---|
| `PRED-CREED-002a` | June office SS prints above 17.00%, up from May's 16.75% | **none recorded** | ✅ correct — June office SS = **17.11%** | Written into `WORKBOOK_DESIGN` §7 on 7/4 as a build candidate and **resolved 7/15, before the workbook existed**. **No confidence was recorded at the time, so it is not gradeable.** Counting it would inflate the hit rate with a call that carried no risk. |
| `PRED-CREED-010` | Athene's Q2 mortgage-loan balance rises materially (~+10%), absorbing ARI's book | 70% | **PARTIAL** — +$6,897M QoQ (+7.4%), $103M short of the frozen $7.0B LANDED bar; the 10-Q names the $8.7B ARI purchase | **Will, in-session 2026-09-29: "Record PARTIAL, no score."** The card never fixed whether PARTIAL counts as right or wrong; choosing after seeing the print can't be neutral. Status token `RESOLVED-PARTIAL` (added to the ledger header). |

---

## OPEN BOOK (3 open, 6 graded + 2 excluded) — what each one actually tests

| ID | Conf | Resolves | Tests |
|---|:--:|---|---|
| `001` | 40% | Trepp monthly DQ, by 12/31 | office DQ >12% **and holds 2 consecutive** — the "holds" clause is doing the work. 🆕 **Sep print (2026-10-22): 12.16% = 1 of 2** — the October print (~early Nov) resolves the condition at ≥ 12.01 (`registry/PREREG_2026-11_TREPP_PRINT.md`; Kernel-pinned row: CREED does not edit it, PROME/Will resolve). 🆕 **Aug print (2026-09-29 refresh, CATO CW1): 12.00% — exactly AT 12, which is NOT > 12 under the frozen as-published tie rule, so 0 of 2 legs. NOT resolved.** September (~10/01) can start leg 1 only (`registry/PREREG_2026-10_TREPP_PRINT.md`). ⛔ The ledger row itself is Kernel-pinned and stays byte-identical; progress lives here. *(Prior: Jul 11.91%, +34bps.)* |
| `002` | 45% | Trepp monthly SS, by 12/31 | office SS crosses **18%** (the S1 trigger). 🆕 **Sep print (2026-10-22): 16.85% (−5bp), 115bp away and moving AWAY; series since registration Jun 17.11 → Sep 16.85. NOT resolved.** 🆕 **Aug print (2026-09-29 refresh, CATO CW1): 16.90% (+32bps MoM), 110bps away and moving TOWARD the bar. NOT resolved.** A leg-1 start needs +111bp in one month, larger than any observed monthly move (PREREG_2026-10 §1). ⚠️ *(Prior, 8/20:)* **UPDATED 8/20 — the trajectory REVERSED and this row had missed it.** July SS **16.58% (−53bps)**: now **142bps away and MOVING AWAY**, not "89bps away at +36bps/mo". **The direction, not just the distance, was stale.** Trepp attributes the fall to workout/resolution activity on the seasoned book — **not** to absent distress, which is entering via the DQ door instead. **Confidence UNCHANGED at 45%** — the resolution window runs to 12/31 and one month against does not re-price a 4-month call. |
| ~~`003`~~ | ~~35%~~ | **RESOLVED-FALSE 2026-08-27** | S3's trigger — **did NOT rise.** >$250B CRE PDNA 2.73 → **2.48** (−25bp), 2nd straight decline; reserve coverage 166.8 → **172.7**. `CREED-T-03` **NOT FIRED**. **Moved to SCORE above.** ⚠️ Its "six straight quarters" premise does not survive the primary pull — see the n=2 finding |
| ~~`004`~~ | ~~60%~~ | **RESOLVED-TRUE 2026-09-28 (event 9/23)** | **HIT** — GPMT formal Board review (sale / combination / capital raise) + dividend cut. ARI's template propagated to one more name. **Moved to SCORE above.** Kernel record still OPEN (option B) |
| ~~`005`~~ | ~~70%~~ | **RESOLVED-TRUE 2026-09-29** | **HIT** — dissolution **approved** at the 9/29 Special Meeting (98.9% of votes cast For; ~57.1% of outstanding represented). No amendment, termination or merger. **Moved to SCORE above.** ⚠️ First-distribution amount/dates NOT yet declared |
| ~~`006`~~ | ~~30%~~ | **RESOLVED-FALSE 2026-09-29** | the **aggregate** life-insurer line rose **+$7,830M**, below +$10.0B. **Correct side, Brier 0.09. Moved to SCORE above** *(re-spec'd 7/27 — see below)* |
| ~~`007`~~ | ~~15%~~ | **RESOLVED-TRUE 2026-09-28 (condition met 9/24)** | **MISS** — the S8a trigger fired (`CREED-T-08a`). The counter-signal it anchored is gone, taken by rates rather than tenants. **Moved to SCORE above.** Kernel record still OPEN (option B) |
| `008` | 45% | KREF Q4, ~Feb 2027 | management's own <10% legacy-office target |
| ~~`009`~~ | ~~30%~~ | **RESOLVED-TRUE 2026-08-20** | the S2 trigger — **FIRED.** May 70 / Jun 65 / Jul 66; sustain met at the **June** print. **Moved to SCORE above.** The "resolvability risk" clause was the defect, not the safeguard |
| ~~`010`~~ | ~~70%~~ | **RESOLVED-PARTIAL 2026-09-29, NOT SCORED (Will)**, see Excluded above | the **acquirer's own balance sheet** — second independent surface for the ARI $9B. **Athene leg read 8/13, off the primary 10-Q (filed 8/10): Δ +$6.9B — PARTIAL band, $103M short of the $7.0B LANDED bar. Primary now confirms final purchase price $8.7B (not ~$9B). Joint read with `006` done 9/29 (see SCORE); recorded PARTIAL, not scored** |

---

## CALIBRATION READ

**🆕 n=6 (2026-09-29) — still NOT a calibration read.** Mean Brier **0.279**, worse than the 0.25 coin flip; 4/6 on the correct side. Since n=4: `005` HIT at 70% (0.09), `006` correct side at 30% (0.09); `010` recorded PARTIAL and excluded (Will). No confidence on an open row is adjusted post hoc. *The n=4 read below is preserved as written.*

**n=4 (2026-09-28) — still NOT a calibration read, but the n=0 baseline's `007` bullet has now been tested and FAILED.** The "honesty anchor" at 15% resolved TRUE (Brier 0.7225) — **its rationale priced the tape as a proxy for office demand, and the tape moved on RATES instead.** Unlike `009`/`003`, the premise was not factually false when written (REITs *were* outperforming, +2.04pp 7/27); what it omitted was a channel. **Read: a low confidence on a trigger must name which drivers it is betting against, not only which it is honouring.** `004` resolved on the correct side at 60% on its stated template-propagation mechanism (GPMT). Confidences on open rows **unchanged** — no post-hoc adjustment at n=4. *The n=1 text below is preserved as written.*

**n=1 — still nothing gradeable, but one structural read is now available and it runs AGAINST the pre-registered expectation below.**

🔴 **The bear-skew hypothesis just took its first hit, from a direction it did not anticipate.** The note below pre-registered that if the low-confidence structural calls resolved correct, the read would be *"structural calls under-priced."* `009` — one of the two lowest in the book at 30% — **did** resolve in CREED's thesis direction. But it was under-priced **not** out of analytical conservatism about a structural call; it was under-priced on a **false belief about data access**. **So the first datum does not support "raise the structural confidences." It supports "audit every rationale for availability assumptions before touching any number."** Confidences unchanged this session — moving them on n=1, off a rationale defect, is exactly the post-hoc adjustment this book was built to prevent.

*Original n=0 baseline, preserved unchanged:*

- **The book is deliberately bear-skewed-LOW.** Seven of ten sit at or below 45%, and the two trigger-crossing predictions most aligned with CREED's own thesis (`003` FDIC at 35%, `009` S2 composition at 30%) carry the **lowest** confidences in the book. That is intentional — betting against a **six-quarter improvement streak** (`003`) needs more than a thesis. **If these resolve correct at high rates, the read is "structural calls under-priced" and confidences should rise. If they resolve wrong, the thesis is over-weighted, not the confidences.**
- **`007` at 15% is the honesty anchor.** It is the trigger for the signal that most contradicts CREED's bear read, and writing a low number on it holds the thesis accountable to a tape that has moved *against* CREED for three consecutive sessions (−2.9pp → −1.6pp → **+2.04pp**).
- **`006` + `010` are a matched pair and must be graded together, not separately.** Both test the same event (the ARI→Athene $9B) on different surfaces. **Grading them independently would double-count one transaction.** The joint read: both move = confirmed; only Athene moves = `006` is a **bad instrument, not a bad thesis**; **neither moves = the migration read needs re-derivation.**

---

## RE-SPEC LOG — `PRED-CREED-006` (resolved 9/29) → `archive/PREDICTIONS_SCOREBOARD_HISTORY_2026-10-22.md`

Moved verbatim 2026-10-22 (read-cap rotation, crc32 `cf201721`, 4591 B).

## RESOLUTION PROTOCOL — both writes, or neither counts

1. **Update the `PREDICTIONS.tsv` row AND this file in the same session.** *(BROCK's `BRK-29` was substantively graded in STATUS prose on 7/4 but its ledger row sat `Status=OPEN` for **5 days** past its own resolve date — a "said it but didn't file it" gap caught only by an explicit resolve-date scan.)* **A narrative grade in STATUS is not a substitute for the ledger row.**
2. **Scan resolve dates at boot**, not at closeout — an overdue row is information the session should have *before* it does its work.
3. **A prediction that cannot resolve is `STUCK` — a Status change, never a confidence cut.** Ask *"what number goes from X% to Y%?"*; if there isn't one, it's a resolvability defect. *(Named `PRED-CREED-009` as the live candidate until 2026-09-29; 009 resolved TRUE on 8/20, and no open row is a STUCK candidate now.)*
4. **Grade the premise, not just the outcome.** BROCK's `BRK-09` missed at 60% because the underlying framing was **factually inverted** — the fix was verifying the premise at *creation*, not lowering confidence. **A wrong-premise miss and a well-calibrated low-confidence miss are different species and must be labelled differently here.**
5. **Never retro-fit a confidence.** See `PRED-CREED-002a` above.

## Open, registered 2026-11-05 14:20 ET (Will via PROME, WQ-596)

| ID | Call | Conf | Print | Bounds |
|---|---|:--:|---|---|
| `PRED-CREED-011` | RC book value down at least 6.0% | 55% | RC Q3, 11/05 after close | TRUE <= $6.42 · FALSE >= $6.56 |
| `PRED-CREED-012` | ACRE GAAP book value down at least 3.0% | 55% | ACRE Q3, 11/06 before open | TRUE <= $8.55 · FALSE >= $8.65 |
| `PRED-CREED-013` | **Contrarian:** October office SS falls | 40% | ✅ **GRADED 2026-11-16: TRUE, 16.60** (in the SCORE table) | TRUE < 16.75 · FALSE > 16.95 |
| `PRED-CREED-014` | November office DQ a clear new high | 60% | Trepp November DQ, ~12/1 to 12/3 | TRUE > 12.40 · FALSE < 12.28 |

Prints between the bounds are NO-VERDICT and leave Brier.

## Open, registered 2026-12-03 (CREED's own confidence, standing authority of 7/21; analysis `analysis/2026-12-03_arbor-property-credit-read.md`)

| ID | Call | Conf | Resolver | Bounds |
|---|---|:--:|---|---|
| `PRED-CREED-015` | Arbor Realty discloses a default, forbearance, covenant waiver or amendment, a lender's refusal to extend, a missed/exchanged/extended March 2027 note, or a bankruptcy, by 2027-03-31 | 30% | Arbor 8-Ks, releases, FY2026 10-K, any docket, read 2027-04-07 | TRUE if any; FALSE if none; STUCK if no 10-K by 2027-04-07 |

⚠️ Arbor does not 8-K routine facility extensions, so the 10-K is the main resolver: no news before it proves nothing.
