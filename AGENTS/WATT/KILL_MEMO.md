# WATT — KILL_MEMO (pre-written cascade ladder)

**Created 2026-08-17 · last amended 2026-12-22 (A4; earlier A1 2026-09-25, A2 2026-11-05, A3 2026-12-22).** *Mandated by `CLAUDE.md` §THRESHOLDS — *"KILL_MEMO for any cascade trigger (pre-written ladder, decoupled from STATUS rewrites)"* — and absent since this seat was built (DAEDALUS §3 invalidation inventory, 8/7: **"KILL_MEMO absent"**).*

**Why it exists, in one line:** *when the thing fires, I will be composing under time pressure and with the tape in front of me — which is exactly when a threshold gets renegotiated.* This file is written **cold**, on a quiet day, so that the ladder is a **lookup** rather than a judgment.

> ⚠️ **THIS FILE IS DECOUPLED FROM STATUS ON PURPOSE.** It must **not** be rewritten as part of a normal closeout. Change it only by a **deliberate, dated amendment** with a reason — and never while a trigger is live. **If you find yourself editing this file during an event, stop: that is the failure it was written to prevent.**
>
> **Amendment log:**
> - **A1 — 2026-09-25 (quiet day; no trigger live — the 9/16–9/18 episode lapsed 23:59 9/18).** C1's *rationale* cell only; **no trigger letter changed.** Its base-rate sentence *"the pair has never co-occurred"* went false on **9/2** (EEA-1 #105479 live + 8 consecutive 5-min ≥$1,000, peak $1,868.78) and again on **9/17** (EEA-1 Max Gen Alert + 24 intervals ≥$1,000). What is still true is narrower: **EEA-2+ together with a sustained ≥$1,000 5-min tape has never been OBSERVED in this seat's record** — ⚠️ *not* "never co-occurred": the season's one EEA-2 (**7/3**) pre-dates the DM2 5-min feed (live 7/16), so its intraday tape is **UNKNOWN**; the only price read is the ICE daily proxy ($365.85 deliv 7/3, KB-021), and a daily average cannot rule out a sustained 5-min run. Asked by DAEDALUS PR-6 (R4 §WATT-5, 9/17). ⚠️ **Recorded, not reconciled:** C1 here (`EEA2+ AND LMP`) and the STATUS →5 RED conjunction (`EEA2+ OR (LMP AND [posting OR demand ≥97%])`) are **different boolean shapes for the same phenomenon** — on 9/2, 9/16 and 9/17 the STATUS rule fired and C1 did not, both correctly by their own letters. **The STATUS rule scores the channel; C1 triggers this ladder.** Do not read one as the other.
> - **A2 — 2026-11-05 (quiet day; no trigger live, P1 de-escalated this date, no emergency posting).** C1's *rationale* cell only; **no trigger letter changed.** DAEDALUS sweep 5 (October 30): the cell's "EEA-2+ with a RED 5-min tape has never been observed" and A1's "on 9/2, 9/16 and 9/17 the STATUS rule fired and C1 did not" are refuted for 9/17 by WATT's own October 20 primary re-read. Posting #105532 was EEA2 for BGE/DOM/PEPCO 14:00–22:00, and the verified 5-min feed shows 23 consecutive intervals ≥$1,000 from 18:15 to 20:05 inside it [KB-WATT-160, KB-WATT-194]. Historical C1 MET on 9/17; the ladder was not run live because the record then read EEA-1.
> - **A3 — 2026-12-22 16:04:21 EST (`date`; fixed BEFORE this desk opened any 2029/30 auction result; no trigger known to be live).** How C5 will be read; **no trigger letter changed.** Asked by DAEDALUS sweep 7 (December 21). C5's second limb, "interconnection queues draining", names no queue, instrument or level, and this desk holds no current total for the active generation queue. **Reading: limb 2 is CANNOT-GRADE until Will rules a letter and a current queue total exists.** So on a below-cap clear C5 is recorded "limb 1 as measured, limb 2 CANNOT-GRADE, C5 NOT ESTABLISHED": never FIRED, and never NOT-FIRED as if the queue had been checked. On a clear at the cap, limb 1 is not met and C5 is NOT-FIRED whatever limb 2 says. "Materially below" has no level either: a clear below the cap is reported as its percentage of the cap and is not called material or immaterial by this desk. PJM's lower data-center outlook (December 18, KB279/280) is not limb 2: it is vetting of a forecast, not a queue count. The missing letter goes to Will through PROME.
> - **A4 — 2026-12-22 16:20:00 EST (`date`; no trigger known to be live).** **C6 installed as the registered thesis-kill, replacing C5,** by Will's ruling WILL_QUEUE 957 A (16:18 ET December 22, "approve 957"; record `PROME/proposals/2026-12-22_wq957-RULED.md`). C5 named the 2029/30 auction only; that auction cleared at the cap on December 22, so C5 is NOT-FIRED, spent, and kept below as history. No other letter changed.

---

## 0. What this file is NOT

- **Not a trade proposal.** WATT produces signal; **TERRY** constructs, **Will** approves (root rules #5–#8). Nothing here authorizes a position.
- **Not a replacement for the exit triad** in `STATUS.md`. The triad says *whether* a rule fired. This says *what to do in the next 60 minutes* when one does.
- **Not a forecast.** No probabilities here. Only conditionals.

---

## 1. The cascade triggers (conjunctions — a single metric knee-jerks; that is the whole point)

| # | Trigger (ALL limbs required) | Why a conjunction |
|---|---|---|
| **C1** | **EEA2+ posting live** **AND** RT LMP ≥$1,000 sustained 2+ consecutive 5-min intervals | Either alone is common enough to be noise. EEA-1 happened twice in July with no RED price; **$1,217.52 printed 8/16 with no posting at all.** *(Amended A1, 9/25; A2, 11/5:)* EEA-**1** + sustained ≥$1,000 co-occurred on 9/2; **EEA-2 with a RED 5-min tape co-occurred on 9/17** (zonal EEA2 #105532 BGE/DOM/PEPCO, verified run 18:15–20:05). 7/3's EEA-2 pre-dates the 5-min feed — tape UNKNOWN |
| **C2** | **DOE §202(c) emergency order** naming PJM **AND** a named large-load / data-center curtailment | §202(c) orders issue for many reasons; the *curtailment of a data center* is the specific event the whole P1→P3 coupling predicts |
| **C3** | Demand **≥97% of trailing 24h peak** **AND** an emergency-class posting **AND** the 24h peak itself **≥158,000 MW** | The third limb stops a 97% reading on a *low* peak (an August Sunday) from masquerading as a July-grade event. **This limb was added because of 8/16** |
| **C4** | **Spark spread NEGATIVE on ONE consistent basis, sustained 3+ sessions** | Gas-fired uneconomic = supply withdrawal. ⚠️ **One basis.** A level change between the ICE OTC proxy and DM2 RT on-peak is a **basis change, not a market move** (L-17) |
| **C5** (SPENT December 22, 2026, NOT-FIRED; history, replaced by C6) | **29/30 BRA clears materially BELOW cap** **AND** interconnection queues draining | The registered **thesis-kill**. Both limbs required — a below-cap clear with queues still full is a *supply response*, not a demand collapse |
| **C6** | The next PJM base auction clears the RTO below 90% of its cap, or below $337.83 if there is no cap, AND PJM's latest January forecast cuts data-center load for that delivery year by 10% or more, with withdrawn projects given as the main reason. | The registered **thesis-kill** from 2026-12-22, WILL_QUEUE 957 A; the letter is Will's approved wording, verbatim. Both legs required. The 90% is this desk's existing orange line; the 10% is this desk's judgement with no test behind it. The next auction's date is unsettled (scheduled May 2027; PJM wants 2030). If "PJM's latest January forecast" or "withdrawn projects given as the main reason" cannot be read plainly at PJM's own documents when grading, the doubt goes back to Will as a new row; this desk does not settle it |

---

## 2. THE LADDER — what to do, in order, when C1/C2/C3 fires

**Do these in sequence. Do not skip to step 4 because the tape looks urgent.**

### Step 1 — VERIFY, before telling anyone (target: 10 min)
1. **Pull the PJM emergency-procedures board directly.** Record the **message ID**, the **exact posting type**, the **region** (PJM-RTO vs a local zone — a DOM/FE-AP local warning is **not** an RTO event), and the **effective window**.
2. **Pull DM2 5-min for the day.** Record max, the stamp, and **how many consecutive intervals** cleared the bar.
3. **Pull EIA-930 demand** and compute % of trailing 24h peak **and the absolute level of that peak**.
4. **Check the DOE §202(c) index** for an order naming PJM.

> ⚠️ **Two traps, both of which have already caught someone in this seat's record:**
> - **A relayed 🔴 flag from another agent is a LEAD, not an event.** On 7/22 AEOLUS routed a 🔴 alleging a §202(c) order and a record peak; four primaries refuted it and AEOLUS retracted unconditionally. **Verify at the primary before it enters my record — including when the sender is confident.**
> - **The 5-min tape is UNVERIFIED.** The verified hourly (`rt_hrl_lmps`) **lags ~4 days** (measured 8/17, KB-WATT-081) — so during a live event **the settlement-grade number will not exist.** Say "unverified 5-min" every time. Do **not** wait for verified data to act, and do **not** later present the 5-min figure as settled.

### Step 2 — CLASSIFY (target: 5 min). Answer these three, in writing, before routing:
- **Is it RTO-wide or local?** *(Local ≠ P1.)*
- **Is it demand-driven or supply-driven?** Demand-driven = high load. Supply-driven = outage/ramp at ordinary load. **8/16 was the second, and the two have opposite implications for P3.**
- **Is the price event coincident with the posting, or decoupled?** Decoupled → this may be **FL-WATT-10 (minimum-commitment fragility)**, which is a *different mechanism* and must not be logged as a heat-episode.

### Step 3 — ROUTE (target: 20 min). Written packets, not just a brief row:
| To | What they need |
|---|---|
| **HENRY** | 🔴 The curtailment-risk read for HEN-36. Say plainly whether the **power-cost FCF input** changed (a spike that retraces has **not** changed it) |
| **AEOLUS** | Whether this confirms or refutes a live C3 weather call — **reconcile to one figure** |
| **VULCAN** | Only if a **named** data-center load was curtailed or a cost lands on operators |
| **CARL** | Only if it reaches **retail**. A wholesale spike alone does not |
| **PROME** | Always, on C1/C2. Include the classification from Step 2, not just the number |

### Step 4 — SCORE, and be willing to not move
- Update the **exit triad** with the fired limb and a **literal fired-count**.
- **Move P1's score only if the STATE changed**, not because an event occurred. **A retraced spike is not an elevated state.**
- ⚠️ **The scoring trap, stated in advance so it is harder to fall into:** the pull during an event is to score the *excitement*. On 7/16 an EEA-1 fired and the correct answer was **🟠 holds, not 🔴** — because a 1,500-hour pull showed the episode was **milder** than 7/1–7/3 on all three axes and already rolling over. **Compare the live event to the season's own worst before scoring it.**

### Step 5 — WRITE IT DOWN THE SAME SESSION
KB row · VX state · FLOW pathway if the mechanism is new · **and a prediction with a resolution date** if the event implies a recurrence claim. **An event that produces no falsifiable claim produced no signal.**

---

## 3. Standing prohibitions during a live event

1. **Never relax a limb to make a trigger fire.** If it half-fires, it did not fire. Record **FIRED-ON-LETTER / MECHANISM-REFUTED** if the letter is met but the mechanism is absent (the 8/16 precedent, L-29) — **and do not retro-read the rule.**
2. **Never bank an unpassed forecast.** An EEA-1 is **not** an EEA2+. WATT-02's bar is EEA2+; a near-miss stays OPEN.
3. **Never cite a price from a STATUS file.** Pull live (root rule #4).
4. **Never let a price event satisfy a POSTING bar,** or vice versa. WATT-06's bar was a *posting*; the 8/16 price spike could not count toward it.
5. **Never edit this file during the event.**
6. **Do not spend more than ~4 PJM API calls in the first hour.** Non-member = **6 calls/min**; looping the instrument under pressure is how the key gets throttled at the exact moment it matters.

---

## 4. If C6 fires (the thesis-kill; C5 until December 22, 2026) — a different, slower ladder

C6 is **not** an emergency; it resolves on an auction date known ~a year ahead. **Do not run the fast ladder.**
1. Verify both limbs at PJM primaries. **A below-cap clear alone is NOT C6.**
2. Write a **falsification memo**, not a STATUS edit: what died, what survives, and **which channel the weight migrates to** — the same channel-kill-vs-thesis-kill discipline that governed P1's summer death.
3. Route to **PROME, HENRY, VULCAN, CARL** together — this reverses the direction of a signal all four consume.
4. **Expect to be wrong about the magnitude, not the direction.** P2 has been the highest-conviction leg since this seat opened; a genuine reversal deserves a slower, better-sourced write-up than a firing does.
