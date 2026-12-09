# SHADE MEMORY — Persistent Learnings
**Created:** 2026-06-15 ET

Durable SHADE-specific learnings. This is the tier between ephemeral `SCRATCH.md` and cross-agent auto-memory. Keep it short; promote transferable process lessons to auto-memory and remove duplication here.

---

## Domain boundary — SHADE vs BROCK

- **BROCK owns asset/fund stress:** private-credit funds, BDCs, interval/non-traded BDCs, redemption gates, PIK, dividend cuts, NAV marks, CLO/BDC mechanics, alt-manager equity tape.
- **SHADE owns insurance-wrapper transmission:** PE-owned insurers, captive/offshore reinsurance, statutory reserve credit, affiliated assets, Schedule BA/private-credit holdings inside insurers, FABN/FHLB/funding-agreement liabilities, NAIC/SVO/AG 55/PBR regulatory pressure.
- Trigger SHADE when the question becomes: **did the insurer wrapper absorb, hide, finance, or amplify private-credit stress?**
- Do not duplicate BROCK's fund dashboard. Reference BROCK facts with `[CONF BROCK date]`, then analyze the insurer balance-sheet/funding consequence.

## Core transmission question

Private-credit impairment becomes more dangerous when it enters an insurance wrapper that is:
1. liability-matched on paper but exposed to illiquid/Level-3/affiliated assets;
2. dependent on optimistic statutory treatment, permitted practices, or offshore/captive reserve credit;
3. funded partly through runnable or refinance-sensitive liabilities (FABN, FHLB advances, funding agreements, deposit-type contracts);
4. vulnerable to NAIC/SVO/AG 55/rating-agency changes that turn opacity into forced capital pressure.

## Source-quality caveats

- Statutory insurance filings and primary regulatory documents beat media summaries. Use annual statements / NAIC / state insurance filings / SEC filings when trade-relevant.
- Old SHADE `STATUS.md` contains March position rows and market prices. Treat them as historical until refreshed.
- Bank NDFI exposure numbers should be routed through REGINALD/BROCK/LIQUID owner docs before SHADE uses them as system-wide facts.

## SHADE forensic-discipline lessons

- **FHLB "borrowing capacity" ≠ the drawn book.** An FHLB figure on an insurer's IR liquidity slide is often *undrawn available capacity*, not advances outstanding. (6/21: baseline carried "$2.4B FHLB capacity"; the FI deck showed **$28B advances out / $38B pledged collateral** — the $2.4B was the undrawn line.) Always pull advances-outstanding + pledged collateral from the FI deck / statutory, and net encumbered assets out of the "highly liquid" cushion. Concrete instance of auto-memory `finding_number_carries_threshold_unit_source`.
- **A funding-spread threshold needs a peer-relative sub-row.** An absolute spread can sit in the green band while the issuer is the *widest* of its cohort. (6/21: Athene 5Y FABN T+123 = green absolutely, but +43–48bp vs IG peers = the load-bearing kill-path-1 canary.) The peer-relative penalty, not the absolute level, is the signal. Single-issuer-vs-peers variant of auto-memory `finding_blended_index_masks_bifurcation`.
- **Surveillance ≠ a rating action.** Authoritative quantification (Moody's/FSB/FSOC/Treasury/Proskauer) can rise in chorus while zero downgrades/negative-outlooks land on watchlist PE-insurers. Keep "rising attention" on the surveillance side of the green/yellow line until a rating-agency *action* or enforcement *escalation* actually fires. Catalyst ≠ consequence (`finding_catalyst_vs_consequence_conflation`).
- **APO price is not a SHADE stress gauge.** Athene is ~60% of Apollo equity value but the wrapper risk is a balance-sheet/funding/ratings mechanism that can crack while the equity holds. The March APO threshold band is a stale tape level; confirm the canonical APO mark with BROCK rather than carrying a fixed band as "green = no stress."
- **The Athene FABN maturity wall is private-by-construction — kill-path-1's quantum is 144A-invisible.** (6/22) Athene Global Funding is **not an SEC filer**; FABN is **100% 144A/Reg S**, so per-tranche principal exists only in private Pricing Supplements and **no public ladder can exist by design.** ⇒ **When a number cannot be sourced, establish WHY before hunting harder — "unsourceable" and "not yet found" need different work.** The recovery route was **holder-side**: NPORT-P fund filings reconstruct a floor the issuer never publishes. *(Sized figures live in `REFERENCE.md` §2.)*

- **The related-party disclosure line is a self-graded exam — treat it as self-reported, not measured.** (7/27) SSAP No. 25 identifies related-party investments where return is *"predominantly contingent on the performance of related parties"* — and **the filer defines the threshold.** Delaware Life defined "predominantly contingent" as **>50%**, and **$16.4B of affiliate-linked private credit sat in the general-account BOND line, outside the related-party disclosure, until a federal grand jury forced a re-look** (restatement: FY2024 **$2.26B → $11.56B = 5.1×**; FY2025 total **$17.24B = 37.6% of GA assets**). It was not hidden offshore and not in a captive — **classification alone did it.** **Consequence to SHADE's own instruments: Key Ratio #1 (Affiliated Reinsurance) and #3 (Capital Leakage) are built on this self-reported line and inherit its error bar.** Athene's related-party figures get re-labelled **self-reported/unverified-by-construction**, the same treatment as the 144A FABN wall — *not* a claim they're wrong. Kin to [[finding_private_by_construction_unverifiable]] but distinct: the FABN wall is invisible because it's **144A**; this is invisible because the **filer sets the test**.
- **Statutory-basis audits ALWAYS carry an "Adverse Opinion on U.S. GAAP" — it is boilerplate, never a finding.** (7/27) SAP ≠ GAAP, so every statutory-basis audit pairs an **unmodified statutory opinion** with an **adverse GAAP opinion**, and routinely calls the variances "material and pervasive." Reading it as a red flag would have manufactured a scandal out of a formatting convention. **The real audit signals are: whether the STATUTORY opinion is modified (Delaware Life's was NOT), and whether an Emphasis of Matter was added (it was).** Concrete instance of auto-memory `finding_read_the_artifacts_own_header_first`.
- **Distinguish a DISCLOSURE correction from a CREDIT event — the loudest number may carry no loss.** (7/27) Delaware Life's 5.1× restatement moved **no** write-down and **did not restate surplus**. "Impaired vs mis-labelled" stayed open. A 12× headline multiple with a grand jury attached reads like a solvency event and is, so far, an **accounting-classification** event. Ask "what was written down?" before letting a restatement into any default/mark/loss series. Kin to `finding_catalyst_vs_consequence_conflation`.
- **N-VPFS is a real but ISSUER-SPECIFIC window into statutory financials — check per issuer, never assume.** (7/27) Delaware Life bundles the **depositor insurer's full statutory financial statements** (with the related-party notes) into its separate-account **Form N-VPFS** filings, making a normally-off-EDGAR statutory note free-text-searchable. **Athene does NOT** — Athene Variable Annuity Account A and ALAC Separate Account 1 (both FY2025, filed 2026-04-30) carry **separate-account statements only**. So: worth checking for any insurer with variable-product separate accounts (Global Atlantic/Commonwealth, Corebridge/American General, Brighthouse, F&G all file N-VPFS) — **the former Athene Schedule-BA wall claim was FALSIFIED on 10/1: US statutory schedules are public at the issuer (STATUS §0m).** EDGAR visibility and issuer visibility are separate tests. ⚠️ **And an EDGAR full-text screen for a statutory-note phrase is a FALSE ZERO as a cohort test** — it measures *which insurers bundle statutory financials onto EDGAR*, not which insurers use the practice; most statutory financials aren't on EDGAR at all (`finding_discovery_tool_wrong_slice_false_zero`).

- **⚠️ PRE-REGISTER AGAINST THE INSTRUMENT'S PUBLICATION CADENCE, NOT THE EVENT DATE.** A frozen card can be right about everything except *when the artifact appears*, and then it grades NO-VERDICT-BY-CONSTRUCTION. (8/4) Leg 1 was registered on Athene's earnings date; Athene publishes the FABN spread/peer table **only** in a standalone quarterly **Fixed Income Investor Presentation** on its own Item-7.01 cadence — **14-for-14, never on an earnings date.** ⚠️ **And the trap inside the trap: the absence-is-a-datum band FIRED, and its consequence text was unsupportable** — absence on an earnings date is the norm, so routing it as perimeter opacity would have manufactured a signal. ⇒ **Before registering a test, verify the instrument (a) EXISTS, (b) will SPEAK inside the window, and (c) CAN answer the question asked.** *(Worked example → `archive/STATUS_PRE-ROTATION_2026-08-28.md` §0g.)*
- **A deal's registered resolution instrument may already have spoken in an EARLIER filing — check the prior period before declaring a test unresolved.** (8/4) Athene's **Q1-26** 10-Q already said *"**we** entered into a definitive agreement… closed on April 24, 2026"* in its own name with no designation/portion language — a second primary, found only because the earlier filing was re-read. **A weak prior, never evidence.** *(Deal-specific state lives in `REFERENCE.md` §2 and the §2.8 thread, not here.)*

- **🔑 ALLOCATION DISCRETION is SHADE's unifying mechanism — the categories are set by the entities being measured.** (7/27, from two independent findings the same day) The filer sets the related-party test (**SSAP 25**, self-defined ">50%" — Delaware Life); the **buyer** sets the landing entity (**§2.8**, above); and the **measurement systems** set the perimeters (Moody's $807B illiquid vs Chicago Fed $849B life-insurer PC vs MBA $775B CM/MF — **three unreconciled perimeters that must never be summed**; the first two likely measure substantially the same balance sheets). **This is a stronger claim than "the data is incomplete."** It is why no "combined insurer sink" total can be stated, and it should be SHADE's through-line rather than any headline size. **Correction carried from the live REFERENCE §8.7 (10/12): “absorbing at PAR” was WITHDRAWN — n=1 on performing paper, where par is the null.** The allocation-discretion mechanism carries no general entry-pricing claim. Detail: `research/COMBINED_INSURER_SINK_WELD2_2026-07-27.md`.
- **Insurer-flow series are seasonal — never baseline a falsifier on the latest single quarter.** (7/27) MBA life-insurer CM/MF net change: **H1-2025 +$4.4B across two quarters** vs **H2-2025 +$23.6B** (5.4×); Q3-25 **+$12.1B**, Q4-25 **+$11.5B**, Q1-26 **+$3.3B**. A falsifier written as *"materially above the +$3.3B Q1 run-rate"* is anchored to the **seasonal trough** and resolves TRUE on a perfectly normal +$11B print. Stack four quarters before setting any insurer-flow threshold. Transferable kernel promoted to auto-memory: [[finding_seasonal_trough_baseline_resolves_true_on_normal]].

- **When testing an anomaly, hunt for SAME-PERIOD, SIZE-MATCHED controls inside the same filing before reaching for outside data.** (7/27) The DLIC accrued-interest anomaly (9.77% accrued-to-book on a 2025 CSLAC purchase) looked like it needed CUSIP-level data to test. It did not — **the same filing disclosed five other affiliate securities transactions** (CSLAC 2023 **0.88%** / 2024 **1.03%**, Barbco 2024 **0.43%**, GLIC 2025 purchase **1.86%**, and a **nearly size-matched same-year GLIC sale at 0.95%**). Those five controls killed the rate-environment, accounting-change and year-end-timing explanations in one pass, and the *mechanism* (deferred-interest trust notes) was named elsewhere in the same document. **Read the whole note for siblings of the transaction before declaring an anomaly unresolvable.**

- **When a threshold is wrong, the defect is almost always the BASELINE, not the level — and the fix usually inherits the same error inverted.** (7/27, caught in both directions inside one session) CREED baselined `PRED-006` on **one prior quarter** (+$3.3B) — a seasonal trough, so a normal +$11B print would have resolved it TRUE carrying zero information. I proposed **~+$20B** instead, anchored to **Q3/Q4 (+$11–12B)** — but those are **H2** quarters and **Q2 is an H1 quarter**, so my bar would have resolved FALSE **even if the entire $9B landed.** A false negative reading as *"the thesis is refuted"* is worse than the false positive it replaced. **Rule: anchor to a DISTRIBUTION and to the MATCHING SEASON, and state the baseline's percentile. Then check the counterfactual explicitly — "what does this print if the event does NOT happen, and what if it fully does?" Both bars failed that one-line test.** Also: **a threshold that derives its delta by subtracting a previously-recorded stock is fragile** — MBA rounds to the nearest $B and revises priors, so measure the change **as printed**. Transferable kernel: [[finding_seasonal_trough_baseline_resolves_true_on_normal]].

- **A self-reported metric can be independently rebuilt from holder filings — test that before declaring a refresh impossible.** (7/27, re-confirmed 8/28) I told Will an independent FABN refresh could not be done before the print; **122 NPORT-P filings later it could, and it bracketed the deck.** The control that makes it valid: **only funds holding Athene AND ≥1 peer in the SAME filing**, so pricing-vendor differences cancel. **8/28 rerun: Athene T+112.0 vs the deck's T+110, from unrelated data.** ⇒ **Holder-side filings are a standing route to any issuer-reported security metric.**
- **Report every estimator when they disagree, and carry the strictest.** (7/27) The same FABN dataset gave **+55.4bp** pooled, **+58.8bp** per-CUSIP, and **+40.2bp** within-fund paired. Quoting the pooled number would have been the most dramatic and the least defensible. **The within-fund paired design is strictest, so it is what SHADE carries — along with its dispersion (11/15 positive, IQR −1 to +52), because 4 funds showing zero-or-negative is part of the finding.** Corollary that saved a bad citation: **always check unique-instrument counts before quoting a bucket** — the 6–11y "penalty" rested on **4 holdings of ONE CUSIP.** One bond is not a tenor bucket.


### Rotated lessons — one line each, full text in `archive/MEMORY_lessons_rotated_2026-08-28.md`

*(Rotated 2026-08-28 under P1. These are **thesis- or deal-specific** lessons whose generative case is fully carried in `STATUS.md` / `REFERENCE.md`. The trigger is kept here so nothing becomes undiscoverable; open the archive for the worked example.)*

- **Statutory-disclosure visibility tracks PRODUCT MIX, not materiality** — and state examination is not the forcing function SHADE assumed. *(7/27, Delaware Life.)*
- **A fully-disclosed affiliated transfer can still be silent on WHERE the assets landed — check the ASSIGNMENT clause, not just price and vote.** *(ARI §2.8; the live thread is in `STATUS.md`.)*
- **A binary bar over a PARTITIONABLE quantity cannot distinguish "partial" from "none."** *(`PRED-006`; the surviving bar is in `STATUS.md` §6.)*
- **⚠️ Read the methodology note before using a published series as a perimeter** — MBA's $775B attributes by NOTE-HOLDER, making it a floor, not a measure. *(7/27.)*
- **n=1 on the null-hypothesis case supports nothing** — "absorbing at PAR" on performing paper, where par IS the null. *(7/27, withdrawn.)*
- **A "past due" test cannot detect contractually DEFERRED interest — and the reassuring number looks identical to a real one.** *(7/27 accrued-interest test.)*
- **Retire your own flags out loud when they fail** — the accrued-interest anomaly was mine, tested, and killed by my own test. *(7/27.)*

- **"Could not verify at primary" must distinguish MY QUERY MISSED IT from THE ISSUER DIDN'T DISCLOSE IT.** *(8/13; superseded in force by the 8/28 enumeration lesson above, which is the general form.)*
- **A price-only canary is confounded by supply withdrawal** — "credit improved" and "the issuer stopped issuing" are indistinguishable on a secondary spread. *(Live in `instruments/FABN_SUPPLY_ADJUSTED_CANARY_SPEC_2026-08-13.md`.)*
- **Denial of a NEW application ≠ revocation of an EXISTING registration.** *(Egan-Jones; the live state is in `STATUS.md` §3 / `REFERENCE.md` §3R.)*
- **A well-constructed calendar binary names a date the instrument is GUARANTEED to speak on** — prefer statutory/contractual deadlines over "earnings season" windows.
- **Before recording ANY tool or source as LACKING a capability, read its usage output** — a failed invocation is evidence about my syntax, not about the tool. *(8/13 `fetch.py --history`; first instance of the pattern the 8/28 lesson generalises.)*

- **A dated claim's CITATION rots even when its WORDING is right — and "a threshold that lives only in deltas and handoffs is not registered, it is remembered."** ✅ **The instance that generated this is CLOSED: `T-SHADE-01` was registered canonically in `CLAUDE.md` on 2026-08-28.**
- **Peer-set composition is chosen by the entity being measured** — Athene added LNC, its widest peer, cutting the reported penalty 3.0bp. **Always compute like-for-like against the prior edition's peer set and quote both.** Fifth instance of the allocation-discretion through-line.
- **A band derived as a PERCENTAGE of an unverified quantity must be registered as the RATIO, not as a LEVEL** — a level silently hard-codes an unverified input. *(M-11 leg 2: cost a band flip on $103M.)*

## Session arc

**Rotated 2026-08-28** (P1 read-cap). The full per-session arc (6/15 architecture pass · 6/21 first agent boot · 6/22 FABN ladder · 7/27 Delaware Life pulled to primary · 8/13 M-11 finals) is verbatim in **`archive/MEMORY_PRE-ROTATION_2026-08-28.md`** (35,782 B, crc32 `fdf1e872`). **Live session state lives in `SCRATCH.md`; live thesis state in `STATUS.md`.** This file keeps **lessons**, not history.

## 2026-08-13 — lessons from the M-11 dual FINAL grade

- ⚠️ **A dated carry-item is a string; reading it never re-evaluates it.** The "HY OAS level leg is MET" state went live 8/4 and **died on 8/3** — the very next session after the pull. It was carried on STATUS, SCRATCH and `NEXUS_BRIEF` for 9 days. **Anything asserting a *sustained* condition needs a re-pull date, not just a pull date.**
- ❌ **I found a real bug and then mis-attributed a specific event to it — a true, reproducible finding welded to an unverified premise about another agent's tooling, and the weld is what made it sound like an explanation.** *(Full account rotated 2026-08-28; banked fleet-wide as `finding_fused_true_facts_false_premise` and `finding_bare_since_date_drops_same_day_commits` — read those, not a local copy. Local duplicate removed per `CLAUDE.md` closeout step 9.)*
- 🔑 **The pattern under all three of that session's self-corrections was ASYMMETRIC RIGOR, always the same direction: rigorous about the thing I was MEASURING, credulous about the thing I was INFERRING — and the credulous half was always about MY OWN reach or ANOTHER AGENT'S tooling, never about the issuer.** **Rule: when a message mixes a verified claim with an inferred one, mark which is which IN the message. Confidence must not travel by adjacency.** *(Banked fleet-wide as `finding_asymmetric_rigor_counterparty_claims`; local detail rotated 2026-08-28.)*
- ✅ **Proof of delivery is the committed BLOB checked by ANCESTRY (`merge-base --is-ancestor`), never the worktree and never hash recall.** And **a chase is not an accusation** — work crossing in flight is the normal case in a serial multi-agent repo, so the answer to one is *evidence*, never defence. *(Detail rotated 2026-08-28.)*
- ✅ **THE PATTERN TO KEEP, named in the FORUM-5 rulings record: labelling an inference as UNVERIFIED is what makes being wrong free.** Twice in one day a claim of mine was falsified within hours — the BMA "JS wall" and C1's "no public Bermuda surface." **The first cost nothing** because I had already downgraded it to UNVERIFIED with the routes ranked by confidence; a reader who acted on it would have lost nothing. **The second cost a load-bearing claim in two forum posts**, because I had asserted it flat. **Same error rate, opposite blast radius — and the only difference was the label.** ⇒ **Mark inference as inference AT THE POINT OF WRITING, not when challenged.** Confidence must not travel by adjacency to a verified figure.
- 🔑 **Register a falsifier for your own load-bearing claim, then RUN it — the strongest output of a session can be your own claim dying.** FORUM 5's single most valuable finding was my C1 falsification, and it cost one paginated walk. **The claim had survived ~3 weeks of my own surfaces precisely because nobody, me included, had spent the ten minutes.** ⚠️ **Corollary that generalizes past my desk: "no data" and "I didn't look" are indistinguishable downstream.** Two desks failed to look and one looked and declared the surface closed; all three produced the same output, and none of it was the market being quiet.

## 2026-08-28 lessons — one line each, full text `archive/MEMORY_lessons_rotated_2026-11-06.md` (crc32 `33e552b9`, `tail -n +4`)

- A ladder of only official actors cannot see a counterparty move, the fastest evidence. A new rung is not a precursor unless the ordering is sourced.
- At a vector's scale maximum, record the BASIS change and leave the score.
- "Channel narrowed" ≠ "flows moved". n=2 is not a channel; state the denominator and the refutation.
- A share and its dollars can disagree: report the pair, and say which one the counterparty is measured on.
- A session delta in a state file is the accretion mechanism. Measure compressions; a pointer starves the reader; checksum rotations.
- A list you wrote is a claim about your search. Add the complement route; look at the issuer first.
- A stamp only in stdout is not a stamp. Rerunning a script can destroy its own comparator; date output names.
- Read the whole boilerplate negative. A clean negative on a standing suspicion is worth as much as a positive.

## 2026-11-06

- **An issuer's marketing total is a perimeter claim: test it against the same filer's own lists.** The AI deck's $12.9B could not hold the 10-Q's $3,097M SVF II Finco line, and its "committed" footnote was $6.2B in the 10-Q. Read the concentrations table and the related-party note beside any themed deck.
- **Read the footnote under a reassuring title.** "Guarantee from an IG counterparty" sits over a note saying the CML rating is "not a guarantee to Athene".

## 2026-11-26

- **"Third-party" in a rating release is relative to the obligor, not to the insurer.** KBRA called Saturn's parent WHCO "unaffiliated with SpaceX"; Athene's own Schedule Y lists it under Apollo control. Check the insurer's Schedule Y before accepting "third-party". The converse also holds: Schedule Y shows common control, never Athene capital.

## 2026-12-08

- **Read the clause the termination notice cites before grading any fee.** A press paraphrase of a merger agreement got the outcome right and the conditions wrong (closing vs signing within 12 months; same bidder vs any). The 8-K names the section; the fee sections are keyed to sections.

## 2026-12-08 (dig)

- **A fund's insurer exposure can sit in Schedule D as its bonds, not in Schedule BA as its shares.** The double-jeopardy dig was keyed on BA equity; the real Athene link to Apollo Debt Solutions was $527M of its notes. Search the issuer's name across every schedule. And a BDC's falling note carrying value can be a swap-hedge adjustment, not a credit mark: read its debt-measurement policy first.

## 2026-12-09

- **An equity stake by the chip maker is not a guarantee, and Schedule DB names loans Schedule B cannot.** Nvidia sits in xAI's GPU vehicle as anchor LP (first loss), not guarantor; check the sponsor's release before calling paper "Nvidia-backed". Mortgage-loan schedules show no borrower; the hedge schedule's descriptions (e.g. "CML EdgeConnex TL") do.
