# TERRY POSTMORTEMS
**Created:** 2026-06-20

**What this file holds:** chronological trade and process postmortems; each dated record carries its own scope/outcome. The former September2 inventory is retained below as history, not a current count. October12 adds the three broker-reconciled option cohorts; no execution-quality or thesis grade is inferred from net cash.

---

## 2026-07-10 — TRY-FIRE-005 (FXY carry-convexity calls) — PROCESS postmortem, no trade
**Original card:** `setups/_archive/FLOW-TRIGGER_carry-convexity-FXY-call.md` *(archived 2026-07-17 in the setups/ reorg — dead card)*
**Outcome:** SHELVED on a correct DENY — **never entered, $0 at risk, no P&L.** The postmortem is about the *logging*, not the decision.
**Tags:** `GOOD_LOSS_PROCESS_WORKED` (the gate), `STALE_DATA` (the ledger)

### What happened
Card pre-built 7/10 ~11:15 ET (Will-authorized), gated on that afternoon's 3:30 PM ET Jul-7-data CFTC COT print with a pre-registered resolver: ≤−153K CONFIRM / ≥−140K DENY / between NOT-CONFIRMED. The print landed **−123,778 / 68.8%** — a +31,314-contract cover from Jun-30's −155,092/86.2%, clearing the DE-LOAD line by 16,222 and the largest one-week cover in SAM's tracked series. Unambiguous DENY. SAM graded it that same evening (v1.6.5; MED-HIGH→MEDIUM; "TRY-FIRE-005 entry NOT recommended").

**TERRY never logged it.** For 7 days `SETUPS.tsv` carried the card as ARMED-PENDING, `FIRE_CARDS_LADDER.md` showed the gate PENDING, the card's `Fired:` field stayed blank and its discriminator log ended at the pre-build. Caught and closed at the 7/17 boot only because the open-setups line of `boot.py` surfaced a row STATUS.md never mentioned.

### Diagnosis
| Dimension | Read |
|---|---|
| Thesis | Owner's call, correctly disconfirmed by its own registered resolver — the system worked |
| Timing | Gate resolved on schedule; **the log lagged 7 days** |
| Structure | Card structure fine; the pre-registered no-undefined-middle gate is what made the DENY mechanical |
| Sizing | N/A — never entered |
| Entry | **Correctly not taken.** Discipline held where it mattered |
| Exit | N/A |
| Rules | Trade rules followed. **Data-hygiene rule violated** (root CLAUDE.md: ledgers silently drift behind STATUS) |
| Calibration | Resolver pre-registered with exact thresholds → graded mechanically, zero judgment. This is the model to keep |

### Loss / success cause
**No loss.** The pre-registered gate did exactly its job: an intraday MED-HIGH reclaim that stood <12 hrs was killed by its own resolver before any capital moved. The failure was purely downstream — a resolved card left advertising itself as live on three surfaces.

### Lesson
**A card whose resolver fires outside a TERRY session has no owner.** The 7/10 session ended at ~11:15 with the gate 4 hours out; `LAST_COMPLETION.md` even pre-wrote the correct next step ("DENY → shelve") and nothing ever ran it. Boot surfaced the row but not its lateness. **Fix: any card gated on a resolver landing after session end must (a) name a grader — hand off to PROME like the arm-#3 TIC handoff did, or (b) carry an explicit next-session pickup line in STATUS.md.** Un-owned gates are the drift. Reinforced by the same-day contrast: arm-#3 was handed to PROME and got graded and routed back within hours.

---

## 2026-08-04 — **THE QQQ SHORT-DATED PUT CLUSTER** (11 tickets, 7/20 → 8/4) — CLOSED, REALIZED ≈ **−$4,341**
**Instruments:** QQQ puts, 0–1 DTE, strikes 672 / 675 / 680 ×2 / 687 ×3 / 693 ×2 / 696 / 698 ×2 / 712 — across Fidelity and Robinhood.
**Thesis owner:** **Will** (his own tape read; uncorroborated — no domain agent consulted on any of the 11).
**Outcome:** **11 of 11 short into a tape that rose +10.1% in four sessions.** ≈ −$4,311 to −$4,371 realized. One live remnant (`QQQ 720P Aug-06 ×1`).
**Tags:** `EVENT_MISALIGNED` (primary) · `OVERSIZED` · `NO_INVALIDATION` · `THESIS_RIGHT_BAD_TIMING` (partial — see §2)

> **Will, 2026-08-04, unprompted and recorded in his own words:** *"the mistake is mine. I was stubborn and kept placing puts not believing the rally."*
> **Logged at his instruction.** It is the correct attribution on direction and it is **not the whole diagnosis** — the rest of this entry is what the figures say beyond it.

### 1. ★ THE FINDING — the view was not the expensive part. The TENOR was.

The identical view existed in the book **twice**, expressed two ways:

| Same view, two expressions | Max loss | Outcome |
|---|---|---|
| `TRY-WILL-QQQ-VFADE` — QQQ **Aug-21** 680P/670P ×2, defined risk, kill line pre-registered at 712 | **$452** | **never fired — $0** |
| 11 tickets, **0–1 DTE**, undefined frequency, no executed stop | uncapped by count | **≈ −$4,341** |

**The swing card would ALSO have lost** — it dies today on its own 712 invalidation. **But it would have lost $452, capped, on a level named in advance.** Same view, same wrongness, **9.6× the cost — entirely from tenor and frequency.**

⇒ **A multi-week structural thesis was expressed through same-day instruments.** With 0DTE, *being early is being wrong* — the instrument makes timing the entire trade, so a view about the next three weeks cannot survive in it. **The correct expression was already built and sitting unfired while the incorrect one ran eleven times.**

### 2. What was NOT wrong

The direction was a **minority-probability view, not an unreasonable one.** Measured the same day (`qqq/RESEARCH.md`): the near-highs V cohort is **n=3 ex-bubble, 2 up / 1 down**, and **2022-03-18 matched this configuration and delivered −21.9% over three months.** That path is real. **Do not file this as "the read was stupid."** It was a live minority branch **sized as though it were the base case.**

### 3. 🔴 The desk's share, and it is mine

- **The hard stop was specified in four consecutive reviews and executed ZERO times.** I re-wrote the same manual stop each time rather than changing its *form*. I noted on 8/4 that *"a rule that has never once fired is a note, not a rule"* — **and then left it as a manual stop for the fifth time.** A control that requires overriding conviction in the moment was never going to fire in the moment.
- **The review loop never saw three of the eleven.** Session 4 closed 8/4 on a total **~$1,260 too small**, published to `STATUS.md` and to a new `qqq/README.md`. **The gap was closed by Will's broker capture, not by the process.** ⇒ *measuring intake, not activity.*
- **The profit-side gap was diagnosed and left unfixed until after it cost money.** The 687P was **+23.6% at Friday's close** with no rule that said take it. `QQQ_DESK_CARD.md` §4b was written the morning *after*.

### 4. What changed as a result

**Structural, because four of the five failure modes were "a rule was written and not followed":** `qqq/PLAYBOOK.md` **G1–G5** — risk computed before the ticket, one ticket per session, a **resting** harvest order at entry, loss capped by structure rather than intention, and a written refutation required after three same-direction tickets. **Plus `RISK_RULES.md` #16** (below): match the expiry to the view's horizon.

⚠️ **The record cannot be scored yet.** Eleven tickets with one direction, variable size, no executed stops and no harvest = **eleven observations with eight uncontrolled variables.** Re-examine at **n≥10 clean tickets under G1–G5**.

---

## Template

```markdown
## YYYY-MM-DD — [Trade / Setup]
**Original card:** [path]
**Outcome:** [win/loss/expired/superseded]
**Tags:** [BAD_THESIS, BAD_TIMING, BAD_STRUCTURE, OVERSIZED, CHASED_ENTRY, MISSED_EXIT, LIQUIDITY_COST, IV_CRUSH, THETA_DECAY, POSITION_TRUTH_MISSING, RULE_VIOLATION, GOOD_LOSS_PROCESS_WORKED]

### What happened
[Brief factual timeline]

### Diagnosis
| Dimension | Read |
|---|---|
| Thesis | Right / wrong / mixed |
| Thesis grade (owner desk) | Verdict for the card's window · dated evidence · grader and date — or UNRESOLVED with the resolving date/observation, or "owner Will, no desk grade" (PROME 11/16 packet, Will "yes lets do this" 11/16 23:16 ET). TERRY grades timing, structure, sizing, exit and process only. |
| Timing | Right / early / late |
| Structure | Clean / flawed |
| Sizing | Appropriate / too large / too small |
| Entry | Disciplined / chased / missed |
| Exit | Disciplined / late / early / missed |
| Liquidity | Fine / costly / blocking |
| Vol/theta | Helped / hurt / killed |
| Rules | Followed / violated |
| Calibration | Forecast recorded? Brier if applicable |

### Loss / success cause
[Pick primary tag and explain]

### Lesson
[One durable improvement]
```

---

## 2026-07-30 — TRY-VIOLET-VIXCS (VIX Aug-05 20C/25C call spread ×4) — CLOSED, REALIZED −$111.60 (−38.8%)
**Original card:** `setups/VIOLET_prefomc-vix-callspread_2026-07-26.md` (§11 = exit record + pre-registered evaluation)
**Outcome:** **LOSS, −$111.60 on $287.70 at risk (−38.8%)** — closed on its own pre-registered mandatory dated exit, not on a stop, not on a thesis break.
**Tags:** ⚠️ **RE-TAGGED 2026-07-30 ~11:50 after self-audit** — `NO_HARVEST_RULE` **(primary, new tag)** · `GOOD_LOSS_PROCESS_WORKED` (secondary) · ~~`BAD_STRUCTURE` (was primary — withdrawn, see Loss cause)~~ · ~~`EVENT_MISALIGNED`~~ (withdrawn: the event was **not** misaligned — it landed inside the window as designed)
**⚠️ PARTIAL — outcome-dependent grading is PRE-REGISTERED and PENDING 2026-08-05.** This is the second-ever TERRY postmortem and the first on a real P/L.

### What happened
Bought 7/27 at $0.70 (4 lots) as a long-vol convexity expression into the 7/28-29 FOMC, on VIOLET's short-dealer-gamma thesis. Card carried a **hard-dated 7/30 exit, mandatory regardless of P/L**, written at build time on 7/26. **The FOMC delivered exactly the event the card was built for** — VIX 17.45 → 20.88 intraday on 7/29, +13.45% on the settle, first >20 settle of the episode, VVIX to a new episode high. Fleet was offline that day on a usage outage, so nobody graded it live. By the 7/30 open the vol event was unwinding hard (VIX −11%, term structure back to contango, VVIX −8.4%). All three of the card's strength triggers were formally checked and none fired. Exited on the base branch at **$0.45** net credit.

### Diagnosis
| Dimension | Read |
|---|---|
| Thesis | **Mixed — and this is the interesting part.** The event VIOLET predicted *happened*. The trade still lost. Thesis was not refuted by the tape; the instrument failed to monetize it. |
| Timing | Entry fine (2 sessions ahead of the catalyst). Exit was date-forced, not judgment. |
| Structure | 🟡 **RE-GRADED (self-audit 7/30).** Was 🔴 "wrong — the primary cause." The spread was liquid and correctly sized, and — per VIOLET, ⏳ still unverified — its **LONG 20C leg** went through its strike on the forward. ⚠️ **NOT "the spread went through its strike"** — see the Loss-cause note below; nobody has marked the 4-lot. The defect was in the **management spec**, not the structure. |
| **Management spec** | 🔴 **WRONG — THE PRIMARY CAUSE, and the only row that carries that label.** Every trigger keyed to a further move; **none keyed to being in profit.** See below. |
| Sizing | **Appropriate.** $287.70, under the $300 rec and the $500 cap, N_eff held at 1. A −38.8% loss on a correctly-sized lottery is a rounding error to the book. |
| Entry | Disciplined. Filled **at the fill-moment mid** (not beaten — see the withdrawal note below); rule-#6 break justified with the refuting measurement, written before the fill. |
| Exit | Disciplined — mandatory rule executed without drift, softening, or a roll. |
| Liquidity | Fine — both legs deep OI. ~~the vertical traded inside its legs' quoted market~~ 🔴 **WITHDRAWN 7/30 13:10 — that claim is UNPROVEN, not proven.** It rested on an execution finding built on an **inferred timestamp** (my marks were 21 min after the ~09:50 fill); reconstructing the fill-moment mid collapses the gap to zero. Textbook-true in general, **not evidenced here.** *(`finding_grade_execution_only_against_same_timestamp_marks`.)* |
| Vol/theta | 🟡 **Contributory, NOT the cause** *(re-graded 7/30 13:10; previously 🔴 "Killed it — not theta, forward beta")*. Not theta. Forward beta is real but is **`beta(tenor)`, not a scalar**, and at this card's 9→6 DTE it is **~0.6**, not the 0.28 the original diagnosis used. **At ~0.6 the vehicle could plainly convert a correct call** — which is why the cause moved to the management spec and why VIOLET withdrew her own "losing trade by construction." |
| Rules | **Followed.** No guard relaxed. Stand-down (i) correctly graded MOOT-not-tripped (entry guard, scope expired at fill) rather than reinterpreted in either direction. |
| Calibration | Entry payoff estimate **+45–120%**; actual **−38.8%** → the estimated band **never contemplated the loss case**, which is itself a calibration defect. Exit-day center estimate −47% vs actual −38.8% (Will's better fill). Forward evaluation pre-registered at P≈20%. |

### Loss cause — ⚠️ **REWRITTEN 2026-07-30 ~11:50 ET after a Will-directed self-audit. The original diagnosis is preserved below and was probably WRONG.**

**PRIMARY CAUSE (current):** **`NO_HARVEST_RULE` — every management trigger on this card was keyed to the move going FURTHER, so no rule existed to fire when the position was merely in profit.**

| Trigger (card §6) | Keyed to |
|---|---|
| VIX **spot ≥23** touch → sell half | a much bigger spike |
| VIX3M/VIX **<1.0** → sell rest | a much bigger spike |
| SKEW crash during a spike → sell | a much bigger spike |
| Mandatory dated exit 7/30 | the calendar |

**Nothing was keyed to "this position is now worth more than you paid."** Compare the sibling card `TRY-FIRE-004`: **≥3× → take half** — a P/L-keyed rule that fires on the *position*, not the world. **This card had no such rule, and that is verifiable from §6 today, independent of anything below.**

**Compounding defect:** the trigger variable was **spot**; the payoff settles on the **forward**. Spot had to reach **23**; the position became profitable near spot ~20.7 / forward ~20.5. **The harvest trigger sat outside the path the trade actually travelled.** Same spot-vs-forward guard-spec defect flagged to VIOLET on 7/27 as an *entry*-guard issue — it was never only an entry-guard issue.

⏳ **PENDING VERIFICATION — ⚠️ CLAIM NARROWED 2026-07-30 13:10, at VIOLET's own insistence and against her interest. Do not restore the wider wording.**

~~VIOLET and PROME both assert the position was **profitable at the 7/29 close**.~~ **That overstated both sources.** What each actually said:
- **VIOLET:** the **LONG 20C leg** was through its strike on the forward (~20.5, *"first time through our 20 long strike"*, ~0.5 ITM). She **never** said the spread exceeded the **$0.70 debit** and **marked no option prices** — **she is not a source for "profitable."**
- **PROME:** has **re-labelled its own row an INFERENCE**, and confirms its line and VIOLET's forward are **one inference chain, not two corroborating sources.**

**No broker or chain mark of the 4-lot at the 7/29 close exists anywhere.** A long leg through its strike is **not** the same as a 5-wide vertical above its debit — the short 25C also gains, and the spread can sit under $0.70 with the long leg ITM. **TERRY has not verified it; valuation asks are routed to both owners and it stays PENDING on an actual chain mark.**

**⚠️ This does NOT weaken the primary cause, which is why the narrowing is safe to make honestly:** `NO_HARVEST_RULE` is established from the card's own §6 trigger set at **n=0** — *no trigger was keyed to being in profit* — and that is true whether or not the position was ever in profit. **If** a mark later confirms profit, it becomes direct proof rather than the load-bearing evidence.

<details><summary>~~ORIGINAL DIAGNOSIS (2026-07-30 ~10:50) — retained as the record, superseded~~</summary>

> ~~**A near-dated VIX call spread cannot capture a SPOT vol spike.** VIX options settle on the **forward**, which at ~9 DTE carried **beta ≈ 0.28 to spot** (derived by put-call parity at entry). Spot ripped +13.45%; the forward barely moved; our 20 strike never came into the money on the number that actually prices it.~~
>
> **Why it was withdrawn — two independent defects:**
> 1. **The beta figure was wrong.** ≈0.28 came from a single **0.36-point** intraday move at the fill — noise. **Realized fill→exit beta was 0.53** (spot 19.85→18.37 = −1.48; forward 19.60→18.81 = −0.79). ⚠️ **0.53 was ITSELF superseded ~5 hours later (7/30 13:10) and is retained here only as the 11:55 state:** VIOLET's independent OLS (ΔM1~ΔVIX, n=246 CBOE settles) gives **`beta(tenor)` — 21–35 DTE 0.274 · 11–20 DTE 0.505 · ≤10 DTE 0.591** ⇒ **~0.6 for this card's 9→6 DTE.** **0.28 was the right number for the wrong tenor; 0.53 still understated.** Current figure lives in the Diagnosis table's Vol/theta row — **do not cite 0.53 forward.**
> 2. **"The forward barely moved" is contradicted by the sources this postmortem was written from.** If the forward reached ~20.5 on 7/29 it went **through** the 20 strike — the structure **did** capture the move. The original text asserts the opposite without ever mentioning the claim, which sat in VIOLET's brief in my own inbox.
>
> *(The "aggravating detail" — that I derived the forward at entry, wrote the low-beta warning on the card, downgraded the payoff estimate, and left the strikes unchanged — remains factually true, but it is no longer the loss cause.)*
</details>

### Why `GOOD_LOSS_PROCESS_WORKED` is also true
The dated exit did precisely what it was written to do: it closed a losing convexity bet on schedule, at a fair market price, with no roll-by-hope, no expiry drift toward 8/5, and no re-underwriting under pressure. **The rule was written on 7/26 by someone who could not know the outcome, and it was honored on 7/30 by someone who did.** That is the whole point of pre-registration.

### Lesson — ⚠️ **REORDERED after the 7/30 self-audit; #1 is new and replaces the withdrawn structural lesson**
1. **★ EVERY CARD WITH A DIRECTIONAL PAYOFF GETS A P/L-KEYED HARVEST RULE — not only world-keyed triggers.** Before freezing management terms, ask: **"is there a path where this position is profitable and NO trigger fires?"** If yes, that path will happen. This card had three triggers and every one needed the move to go *further*; `TRY-FIRE-004` has *≥3× → take half* and would have caught it. **Adopt as a build-time check on every card.** *(→ auto-memory `finding_profit_zone_needs_its_own_harvest_rule`.)*
1b. **State triggers on the variable the payoff SETTLES on**, and treat the forward's beta as **`beta(tenor)`, never a scalar** — quoting one number is itself a specification error. VIOLET's independent OLS (n=246 CBOE VX M1 settlements): **21–35 DTE → 0.274 · 11–20 DTE → 0.505 · ≤10 DTE → 0.591** (pooled 0.345). *(Original lesson #1 said "set strikes against the derived forward"; that survives as build-time practice but is **not** the loss cause. **The beta was wrong twice**: ≈0.28 was the right number for the **wrong tenor**, and the §11.F "correction" to 0.53 **still understated** it — this position lived 9→6 DTE, so **~0.6**. The gradient is robust; the point estimate is not, n=19 in that bucket.)*
2. ❌ ~~**On a vertical where both legs carry OI >5,000, open the order in the aggressive third of the net bracket, not at mid.** … n=2, both directions, both 5¢ in his favour.~~ **WITHDRAWN IN FULL 2026-07-30 ~13:10 (card §11.G-2). n=2 → n=0.** The fill was **~09:50** (FORGE's 09:40 export still carries both legs — hard lower bound); **my marks were pulled at 10:11, after the trade was done**, with VIX 18.8 → 18.37 in between. Reconstructing the 09:50 mid gives **0.44–0.45 across every candidate beta** — **Will filled at the 09:50 mid, I recommended the 10:11 mid; both said "mid," there was never a divergence.** The entry leg collapses identically: $0.70 *was* the mark (§8). *The microstructure claim itself is textbook-true but is now **unproven, not proven** — re-establish with same-timestamp data or not at all.*
2b. **★ REPLACEMENT LESSON, and it is the more serious one: never grade an execution against marks from a different moment.** Establish the fill **timestamp** from a physically dated artifact first; if you cannot, the correct output is **"cannot grade,"** not a comparison. **I built a behavioural conclusion about myself on an inferred timestamp, wrote it to durable memory, and reported it to Will as measured** — in a tape moving ~2%/hour, 20 minutes of drift exceeded the entire effect I claimed to detect. ⚠️ **Self-findings need MORE scrutiny than market findings, not less**: they feel unfalsifiable, they flatter the finder, and they steer future decisions from memory. *(→ auto-memory `finding_grade_execution_only_against_same_timestamp_marks`.)*

### PENDING — resolves 2026-08-05 (pre-registered, card §11.C)
Counterfactual line, fixed before the outcome: **holding beat exiting iff the 8/5 VIX SOQ prints >20.45.** TERRY pre-registered **P ≈ 20%**. ⚠️ **The exit was transacted at the market's own fair value, so it is EV-neutral by construction — the 8/5 print alone does NOT grade the mandatory-exit rule** (that needs n>1). What 8/5 legitimately grades: VIOLET's fade verdict, her no-re-entry call, TERRY's forward-beta finding, and HENRY's short-gamma amplification steelman.

---

## 2026-08-07 — **TRY-FIRE-007 (FXY carry-convexity calls) — PROCESS postmortem, NO TRADE.** Killed by its own pre-registered gate. `$0` at risk, build to death.

**Thesis right/wrong:** **wrong, and graded so by its owner.** SAM's carry-convexity tail was built on a record-short JPY crowd (−163,412 = **90.8%** of the −180K peak, Jul-28 data). The Aug-4 print showed **−45,473 = 25.3%** — the crowd did not merely thin, it **reversed** (WoW +117,939 on OI that barely moved: shorts covered 71,982 *and* longs added 45,957). SAM's THESIS leg-1 SPF also fired ⇒ **frame → LOW, a thesis-BREAK.** SAM-40 ❌ · SAM-29 ❌. *(Cited, not re-adjudicated — thesis truth is SAM's.)*

**Timing right/wrong:** **right, and it is the only reason this line reads `$0` instead of `−$180`.** The card was built 8/3 and parked. Three brakes, all pre-registered *before* the number existed, all held:
1. **Card §8 — the root-rule-#6 break test.** *"As of this build I do NOT hold a measurement that refutes the proxy … no break, no early fire. 'The window is closing' is a chase, not a break."* SAM credits this as the reason the §5C override that fired **on the letter** on 8/3 was not acted on. ★ **This is the first time the Will-ratified 7/27 break test has demonstrably PREVENTED a loss rather than merely governed one.** It has been cited on cards for eleven days; this is its first outcome.
2. **Will's Monday-execution ruling**, recorded 8/7 AM pre-print.
3. **SAM's WAIT-FOR-8/7** entry recommendation, never overridden.

**Structure right/wrong:** ⚠️ **one real defect, and it is mine.** The whole §4 case for the 60C over 005's 58C/59C ladder was liquidity — *"OI 33,541 at a **10.5% spread**."* `RISK_RULES` **#14** classifies OI as a **structure** property (gradable any time) and **spread% as a MOMENT property** (grade once, at fire). **I let the moment half carry a vehicle-SELECTION argument four days ahead of any possible fill.** It quotes **40%** today. *Honest other side, because it cuts against my own finding:* a strike's liquidity is partly **contingent on the thesis being live** — spreads widen when nobody wants the strike — so part of 10.5% → 40% is the thesis dying, not a build-time measurement error. **Both are true.**

**Sizing right/wrong:** **right, and it was corrected against my own interest before it mattered.** On 8/4 I struck my own §7.5 `N_eff += 1` claim after NEXUS showed 004 and 007 share the policy-authority root, and cut ~~9× / $450~~ → **5–6× / $250–300**. The cut never had to be tested, but the reasoning that produced it was sound and independently measured by SAM.

**Rule violated:** none. **Lesson (and it is a rule, not a note):** ★ **when a vehicle is chosen on LIQUIDITY, split the claim — the OI half is structural and may be quoted ahead; the SPREAD half is a moment property and must be re-pulled at fire. Never let the moment half carry the selection argument.** → `RISK_RULES` #14 corollary.

**Cost, measured rather than assumed:** at build (8/3 10:13) FXY 58.60, Sep-18 60C 0.45/0.50 mark 0.47. At the **8/7 close** (`chain_fetch` 16:26; **market closed — a settled-session quote, not a live price**) FXY 58.24, 60C **0.20/0.30 mid 0.25**. An 8/3 fire at the $0.50 limit marks **≈ −50% at mid, ≈ −60% at the exitable bid** ⇒ **≈ −$150–180** at the recommended size, **≈ −$270** at the 9× I originally defended. **`$0` was at risk instead.**

**Loop closed:** SETUPS.tsv · setups/INDEX.md · TRADE_BOOK.md (revision row) · FIRE_CARDS_LADDER.md (§007 added — **it had been absent for the card's entire life**) · card §11 · STATUS. **A re-arm needs a fresh build and a NEW id.**

> ⚠️ **A second, smaller finding worth its own line: `FIRE_CARDS_LADDER.md` never listed 007 at all.** The card lived four days carrying a dated gate on a file whose header claims to be the fire-card comparison view. **A registry that is authoritative for 001–006 and silently partial for 007 is worse than one that is obviously incomplete — nobody greps a file they believe is complete.** Same class as the 005 `SHELVED` defect, where `INDEX.md` was right and the other tracker was the liar.

---

## 2026-08-07 — **TRY-VIOLET-VIXCS — the pre-registered evaluation, RESOLVED.** *(Appendix to the 2026-07-30 postmortem above; the trade's P&L is unchanged at −$111.60 / −38.8%.)*

**⏰ Graded two days late.** Resolver date was **Wed 8/5**; this is **Fri 8/7**, desk dark 8/5–8/6. **Logged, not glossed** — and the card's own §11.C named this exact failure mode (*"this desk's failure mode with dated gates is not getting them wrong, it is not grading them at all"*). **The pre-staged checklist is the only reason two dark days cost latency and nothing else.** Detection was never the gap; invocation was — for the third time.

**The number:** **VIX SOQ (`VRO`) 2026-08-05 = 17.10** vs the frozen line **>20.45** ⇒ `min(max(17.10−20,0),5)` = **$0.00**. We banked **$0.45** ⇒ **exiting beat holding by the full $0.45/spread = $180** on the 4-lot. **TERRY's pre-registered `P≈20%` was on the correct side** — **one** calibration observation, not a vindication: a 20% event failing to occur is the expected outcome 80% of the time.

> ⛔ **AND THE CAVEAT BINDS HARDER NOW THAT IT FAVOURS US.** We exited at the market's own fair two-sided price ⇒ the exit is **EV-neutral by construction**. **"We saved $180 by exiting" is the identical outcome-bias error as "we left $X on the table," with the sign flipped** — and it is the one this desk would actually be tempted by, because it flatters. It was rejected in writing on 7/30 before the number existed; **rejected again now that the number is known and friendly.** ⛔ **The dated-mandatory-exit RULE is still not graded and still needs n>1.** Refused for the third time on this card.

**Rows 1–4:** **1 ✅ TRUE** (VIOLET's fade — VIX never printed >20.45 after 7/29; window max **18.43** intraday 8/5, still **2.02** under) · **2 ✅ TRUE** (no-re-entry — the structure settled **$0.00**, so a re-entry at any price on any day lost 100% of the new debit) · **3 ⚠️ NO-VERDICT** · **4 ✅ TRUE** (short-gamma steelman — SPX **7,316.15** low 7/29 → **7,723.55** 8/5 close = **+5.6% in five sessions**, largest single-session drawdown in the window **−0.17%**, VIX 20.66 → 15.81; **the amplification HENRY warned about had no down-leg to amplify**).

**🔴 THE FINDING, and it is against myself — ROW 3 WAS A DEFECTIVE TEST.** Two independent reasons it cannot be graded:
- **(a) No instrument.** The 8/5 forward was never captured after the 7/30 exit; the contract has since expired. Per `finding_verification_zero_is_ambiguous` this is **"no measurement," not "no effect"** — it must not be recorded as a quiet pass.
- **(b) ★ It could not have discriminated even with perfect data.** The row reads *"FALSE if forward beta rises materially as expiry nears **(it should — beta→1 at settle)**."* **The parenthetical concedes it.** A futures contract converging to settlement is the definition of a settlement, not evidence about `beta(tenor)`. The endpoint arithmetic demonstrates the trap rather than escaping it (18.82 → 17.10 forward vs 18.35 → ~16.15 spot ⇒ ratio **0.78** > the ~0.6 OLS bucket) — **and it would have read that way whatever the market did.** ⛔ I am **not** publishing 0.78 as a beta measurement: a two-point endpoint ratio taken *through* the convergence window, across two differently-constructed quantities. **This card already carries a documented incident about publishing precision beyond what was measured** (18.71 → 19.11, 1.0888 → 1.0683).
- **✅ The §11.D-1 FINDING is unaffected** — established at the fill by same-chain put-call parity and re-derived by VIOLET's OLS at n=246. **The ROW was defective, not the finding** (`finding_claim_outlives_its_discredited_instrument`).

**⇒ DURABLE LESSON: a pre-registered row must have BOTH branches reachable.** Before locking one, ask the inverse of the escalation-line test — not *"would it fire on day one?"* but **"could the FALSE branch have failed to fire?"** If the answer is no, it is a description wearing a test's clothing. **This row shipped with its own defect written in a parenthesis and nobody caught it for eight days, including me, twice.**

**★ AND THE THING THAT WORKED, recorded because it is invisible by design:** row 4's 8/4 guard forbade grading on the retired **7,455** band (same number now live as a Goldman CTA trigger). The easy route — *"SPX 7,723 is miles above it ⇒ row 4 TRUE"* — reaches **the same verdict by an illegitimate path.** **A guard whose only effect is to change the REASONING while the ANSWER stays put is exactly the kind nobody notices is working — and exactly the kind that matters on the day the two answers diverge.**

**Evaluation CLOSED. `PB-0003` closes with it.** Final ledger: realized −$111.60 · counterfactual **exiting ≥ holding** · **P≈20% correct-side** · rows **1 ✅ · 2 ✅ · 3 ⚠️ NO-VERDICT · 4 ✅** · **the exit rule remains ungraded.**

---

## 2026-08-13 — TRY-BRENT-USOARM — died UNFIRED at arm expiry; the move arrived during the approval window

**What died:** USO Oct-16 125C/130C ×2 @ $1.50 limit ($300 max loss), BRENT's v5.0 main convex arm. Built 8/3-8/4, gate v3 (a: OVX daily state · a2: live non-reversal · b: net debit ≤33.0% of width at fill), arm window 20 days, expired 2026-08-13. Will ruled let-expire in session. **$0 at risk from build to death.**

**Thesis right/wrong:** RIGHT, on BRENT's axis — USO 115.96 → 126.11 (+8.8%) inside the arm window, through the card's own 126.50 breakeven zone. Not TERRY's grade to make beyond noting the tape.
**Timing right/wrong:** the GATE timed it correctly — leg (a) fired 8/3, leg (b) passed at 12:24 on 8/4 (26.0% worst-case, 7.0pp inside the line). The fire-ready state existed and was measured on the record.
**Structure right/wrong:** RIGHT. Clean on every construction axis; never retracted.
**Sizing right/wrong:** moot — never filled. The ×2/$300 spec was two-constraint clean after BRENT's 11:48 ruling.
**What actually killed it:** neither thesis, timing, structure, nor sizing. **The card sat DECISION-READY for 9 of its 20 arm days with no [Approve]/[Reject], and the move repriced leg (b) from 26.0% to 37.6%-at-mid/58.0%-worst-case — unpassable by intrinsic arithmetic alone (spot−125 = $1.11 = 22.2% of width).** On expiry day the correct action was refusal: filling would have required chasing a $1.50 limit to ~$1.90+ mid to catch a move already made — the exact chase the root-rule-#6 break test names.

**Counterfactual, measured both ways (11:39 chain vs the 8/4 12:24 grade):** 8/4 fill at worst-case $1.30 (or the $1.50 limit) → 8/13 **mid $1.88** (+45% / +25%) but **exitable at the touch $0.85** (negative). ⛔ **A modest miss at mid and a loss at the touch — NOT the large miss it feels like. Do not cite this episode as "latency cost us a multiple."** (TERRY's own in-session estimate of "~$3+" from intrinsic reasoning was wrong and is corrected here: an intrinsic floor settles *passability* — correct use — but does not *price* a spread whose short leg still carries 64 DTE of time value.)

**Rule violated:** none. **Lesson (routed to BRENT, his gate design):** a dated arm whose fire condition is a MOMENT property (RISK_RULES #14, half-life ~40 min) cannot depend on a human approval loop measured in days with only an EXPIRY date for pressure. Either a **DECISION-BY date** distinct from arm expiry, or a standing **[Approve in principle]** stage (durable finding 3) so a passing gate can fill inside its own half-life. The gate itself performed perfectly — including refusing the fill on the last day.

**Tags:** `GOOD_PROCESS_BAD_OUTCOME` (and the outcome-cost is measured small; arguably good-process-fine-outcome).

**Open design question, routed to the owed paper-book counter fix, NOT retro-actioned:** all v3 legs read MET at 13:57 on 8/4 — does an approval-gated arm in that state constitute a PAPER_BOOK would-fire row? Creating one retroactively today would violate the fill rule (fills at trigger timestamp); the question is whether the *next* such state auto-logs.

---

## 2026-08-13 — TRY-WILL-QQQ-VFADE — died VOID before it could die wrong; closed a day ahead of its time stop

**What died:** QQQ Aug-21 680P/670P debit spread ×2 @ $2.26 = $452 max loss. Will's own tape read (fade the unconsolidated V into the 704–712 shelf), built 8/3, labelled UNCORROBORATED on the card from the first line. Never approved, never armed. **$0 at risk from build to death.** Formally closed 2026-08-13 on Will's instruction, one day ahead of the 8/14 time stop.

**Thesis right/wrong:** WRONG on the card's own window — QQQ 697 (build) → 712+ (invalidation, 8/4) → 730.01 (closure, 11:59 live). The V never based. *(Scope: this grades the card's window, not the person — and the fade instinct's one real moment, the 687P at +23.6% on the 8/1 close, is already banked as the profit-side-gap finding in `QQQ_DESK_CARD` §4b.)*
**Timing right/wrong:** the entry was rule-#6 clean (first ticket of its class on the correct day-colour). The tape then went the other way immediately.
**Structure right/wrong:** RIGHT, and this is the card's whole value: defined risk, kill pre-registered at a named level (712), hard condition written against the owner's own book (ONLY QQQ short), time stop dated. Every control fired exactly as written.
**Sizing right/wrong:** $452 vs the 2R/$500 cap — inside, correctly.
**What actually killed it:** both kills at once, 8/4 — the 0DTE tickets voided the hard condition AND the 712 line went. It was dead before any approval decision was ever required.

**Counterfactual, measured at closure (QQQ 730.01, 680P 0.26/0.28 · 670P 0.17/0.18):** an approved 8/3 fill would mark **$0.08–0.10 vs $2.26 = ≈−$432 / −96% unmanaged**; the pre-registered 712 kill would have exited it earlier at a partial loss. **The kill line bounds even the counterfactual — that is what a pre-registered invalidation is for.**

**The durable point is already a rule and this closes its loop:** `RISK_RULES` #16 carries this card as its worked example — the identical view ran simultaneously as 11 tickets at 0–1 DTE (≈−$4,341, uncapped by count) and as this $452 defined-risk card (never fired, $0). **Same view, same wrongness, 9.6× the cost — tenor and frequency were the expensive part.** Nothing new to adopt; the closure makes the example's ledger entry complete.

**Tags:** `THESIS_WRONG` (window-scoped) · `GOOD_PROCESS_BAD_OUTCOME` does NOT apply — the outcome was good ($0); the process produced a correct refusal by construction.

---

## TRY-FIRE-006 — Kharg-strand → USO call spread — **RETIRED UNFIRED 2026-08-18** (Will-ruled, TERRY-recommended)

**Built:** 2026-07-17 ~15:40 ET · **Retired:** 2026-08-18 EVE · **Life:** 32 days · **Capital at risk: `$0` from build to retirement — never armed, never fired, no fill ever existed.**

**Tags:** `STALE_DATA` (primary — the pre-locked layer rotted) · ⚠️ **no P&L loss-cause tag applies: there was no trade.** Recording it anyway, because *"nothing happened"* is exactly the outcome that escapes review.

### Thesis / timing / structure / sizing
- **Thesis (RED + BRENT + FALCON): NOT GRADED — and deliberately not.** The card died on *lifecycle*, not on a thesis verdict. A Kharg strand may still happen; **retiring the card is not a claim that it won't.** ⛔ Do not cite this postmortem as evidence against the premise.
- **Timing: the trigger never fired — through the most favourable 32 days it will ever see.** MOU expired 8/17 no deal · extension refused · threat aimed at Muscat · crude cleared a settle it had failed 5 sessions · throughput ~21% of baseline. **That is the finding: if not then, the strand is either not happening or not measurable by us. Both are "no trade."**
- **Structure: SOUND, and re-verified at retirement.** Strikes were specified **relative to the post-gap print** (not locked), so USO's +12.7% run since 8/4 never staled them. The spread mandate was correctly conditioned on **fire-day** vol. **Two of three staleness hypotheses I tested FAILED — recorded as failed.**
- **Sizing: never reached.** $200 fenced, untouched.

### 🔑 The four lessons, and only one is about oil

1. **🔴 A PRE-LOCKED LAYER ROTS, AND IT ROTS SILENTLY IN THE PLACE YOU TRUST MOST.** ZONE 1 is written calm and read under pressure — so any hardcoded figure in it decays *while looking authoritative*. **Both rot instances here were hardcoded counts:** §9's concentration guard (**stale by 2.23×** — $2,813 assumed vs $6,262 actual) and the fire-time position line (still *"20 sh"*). ⚠️ **A stale concentration guard does not fail loudly — it PASSES.** ⇒ **never hardcode a position figure in a pre-locked layer; point at the live source.**
2. **🔴 A RELATIVE CLOCK CANNOT FIRE.** *"Retire if unfired at ~30d"* — a tilde has **no fire date**, so nothing can be *late* against it and no boot check can flag it. It drifted to **day 32** unnoticed. ⇒ **self-destruct clauses take ONE ABSOLUTE DATE**, and reaching it without a written grade is itself the defect.
3. **🔴 AUDIT THE TRIGGER'S EXECUTABILITY, NOT JUST ITS LOGIC.** The primary listed **four** corroborator doors; **one (Kpler/Vortexa dark-fleet read) is not available to this fleet** — no API, no credential, no fetcher — **and it was the only QUANTITATIVE door.** The card read as four doors and had three, for 32 days, unwritten. ⇒ **for each named corroborator, state HOW WE PULL IT. A door we cannot open is not a door.**
4. **⚠️ A GUARD FIXED ON ONE SIDE READS EXACTLY LIKE A GUARD ON EVERY SIDE.** FALCON's 7/18 inversion correctly made the AIS series **veto-only on the FIRE side** and left the **RETIRE side** grading on the same impeached instrument. The general form (written 8/18): **a measurement bias has a FIXED SIGN, but whether it is protective or dangerous belongs to the TEST it feeds.** AIS under-counts ⇒ nonzero is trustworthy, zero is worthless — **in both directions**. Unfixed, it allowed *"failure to retire"*: loadings could genuinely resume while the card rode a dead premise.

### ✅ What did NOT die with the card
Design extracted **before** archiving → **`research/PLAYBOOK_flow-trigger-supply-strand.md`**: the corroborator-anchored + AIS-veto-only pattern (FALCON) · the chokepoint-transit-count ban (PROME's denominator ruling — ≤18/day fires on **86.6% of ALL crisis days**) · the antecedent gate (BRENT/PROME) · the rule-#6 gap-continuation pre-authorisation · the one-directional-bias rule. **Retiring a card must not delete cross-agent work that cost real effort to produce.**

### ⚙️ Two process findings from the retirement itself
- **Reconcile EVERY surface BEFORE archiving.** Archiving removes a card from `ledger_sweep` check A, so the move **ends the only thing that would catch drift.** Doing it in that order caught **two live disagreements** (`TRADE_BOOK` still ARMABLE; a ZONE-3 template arguing with the header) that would otherwise have been frozen into the archive permanently.
- **`FIRE_CARDS_LADDER.md` failed a THIRD distinct way** — it still read `PRE-BUILT / SHELVED` (19 days stale, corrected on three other surfaces 7/30) **and** *"BLOCKED before ARM: needs a Kharg data source"* (32 days stale — discharged 7/18). `ledger_sweep` flagged **neither**. Prior failures: 007 absent entirely (8/7), 005 SHELVED (8/4). ⚠️ **A registry believed complete is worse than one obviously partial — nobody greps a file they trust.**

---

## 2026-08-21 — **TRY-RESHAPE-BC / the Aug-21 bank-put dust book** — LAPSED, all five legs to `$0`. *(Written back 2026-09-03, 13 days late, off `OPEX_2026-08-21_WRITEBACK_PREREG.md`.)*

**Legs and outcome** — own pulls, 8/21 regular-session closes: `OZK $45P ×4` and `OZK $42.5P ×1` (OZK **49.42**) · `KRE $60P ×3` (KRE **74.86**) · `KELYA $7.5P ×1` (KELYA **17.09**) · `VLY $14P ×1` Robinhood (VLY **14.16**). **All five expired worthless.**

### The graded decision, against a line written BEFORE the outcome
The card pre-registered: ***"ride beats salvage only if OZK <44.90 (−14.2%) by 8/21."*** **OZK closed 49.42 — up 0.3% on the day.** ⇒ **SALVAGE BEAT RIDE, and the ride cost ≈ `$41.75`.**

⚠️ **Scope of that grade, stated so it is not over-read: only the OZK legs were ever sellable.** `KRE` and `KELYA` **had no bid at any price**, so riding those was **forced, not chosen** — the gradeable decision surface was `$41.75`, and it lost by a wide margin on a variable that needed −14.2% and delivered +0.3%.

### The pre-registered probability resolved — and the NON-FIRE is the record
`VLY $14P` needed a close **≤ 13.99** to exercise by exception. On 8/20 this desk measured that branch at **`P = 21.1%`** (n=247, 52 days ≤ −0.92%) against PROME's *"known-accepted ~2% tail"* — **an order-of-magnitude correction made before the event.** **It did not fire: VLY closed 14.16, UP +0.28% on expiry day, OTM by $0.16. Brier `(0.211 − 0)² = 0.0445`.**
★ **Recorded explicitly as a non-fire.** A branch that does not fire is a graded outcome; leaving it unwritten is how a correct low-probability call silently becomes no call at all. **The 21.1% correction stands as the right analysis regardless of the draw** — a 1-in-5 that does not land is exactly what 1-in-5 looks like four times out of five.

### ★ The real lesson is not the $41.75
**`TRY-RESHAPE-BC` sat at `CONDITIONAL / DECISION-READY` for 13 days after every leg inside it had expired.** That is the phantom-position class — and **the checklist written specifically to prevent it was itself the thing never run.** The guard existed, was pre-registered the session *before* expiry, named `TRY-RESHAPE-BC` as the phantom risk by name, and was correct in every particular. **It simply was not invoked.**
⇒ **Same class as the `boot.py:93` terminal-filter defect found and fixed the same day: detection was never the gap, INVOCATION was.** A pre-registered checklist with no trigger that fires is a memory aid, and memory is what it was built to replace. **The fix is a dated re-trigger on the file itself, not a firmer intention.**

**Tags:** `GOOD_PROCESS_BAD_OUTCOME` (the VLY probability work) · `MISSED_EXIT` (the OZK $41.75, decided by riding an unsellable pair into a sellable one) · `PROCESS` (13-day write-back lag; phantom state survived it).

---

## 2026-09-11 — **`TRY-EXIT-XLE65C`** — CLOSED, realized **−$77.33 / −33.97%**. *(Written back same session, ~2h after the fill.)*

**The trade:** the ×1 survivor of a 2-lot XLE Sep-30 $65C position. `WQ-168 ⑦` (Will, 9/3) ruled SELL BOTH; one contract outlived it with no rule. `WQ-210` (Will, 9/10) ruled **BRANCH 1 — sell the ×1 at the bid at the 9/11 regular open**. Filled **$1.51** (limit, Day), gross $151.00 − $0.66 fees = **net $150.34** against a **$227.67** basis.

### Graded across the six dimensions

| Dimension | Grade |
|---|---|
| **Thesis** | Not TERRY's — BRENT's oil/energy leg. Not graded here. |
| **Timing** | ⚠️ The ruling's moment (09:30 open) was **missed**; the fill came mid-morning. **The miss did not cost.** |
| **Structure** | ✅ **Right, on the numbers that existed.** 83% time value, 19 DTE, BE $67.28 needing **+3.1%** from a stalled tape. **Theta was the case, and theta does not round-trip.** |
| **Sizing** | n/a — an inherited ×1, carded retroactively for management (#20). |
| **Entry** | n/a — no entry; this desk never owned the entry half (#20). |
| **Exit** | ✅ **CLEAN. Hit the quoted bid exactly — zero slippage, no chase, no mid-hunting.** |

### ⭐ The finding, and it is worth more than the $77

**This desk recommended the ticket off a vendor quote of `bid 1.66`. The broker showed `1.51 × 53` nine minutes earlier.** ~**10% high, on the side being SOLD, in the direction that flatters the sale.**

**Had the limit been set at 1.66 it would most likely never have filled** — and the position would still be open into a contract that printed **bid `1.30`** an hour later. ⇒ The realized outcome of a **correct** structural decision was nearly destroyed by a **mispriced instrument**, not by the decision.

Root cause, investigated the same session: **yfinance/Yahoo expose NO bid/ask timestamp and no delay flag for an option leg** (verified against the raw payload), while the *underlying* quote is declared real-time and timestamped. The one freshness check read `lastTradeDate` — the last **executed trade**, a different quantity — and compared it to a **date**, so it could not see intraday staleness of any magnitude **by construction**. ⇒ **`RISK_RULES` 5b adopted: vendor marks are SCREENING marks; the fill price comes from the BROKER.** Guard `FLAG_DIRINC` shipped advisory, with this incident as a permanent selftest regression.

### ⚠️ Two things deliberately NOT claimed

1. **The delay is NOT graded as a measured gain.** This desk does not hold the option's 09:30 bid, and comparing a fill to a reconstructed mark is exactly the 21-minute gap that once manufactured a fake n=2 finding (**#6**). The honest statement is *"the delay did not cost,"* not a number.
2. **No skill is claimed from the post-fill tape.** The contract printed bid `1.30` at 11:11 and `1.45` by 12:20 — **a round trip, not a trend.** Selling above the later bid is not evidence the timing was good.

### One process note in the desk's favour
TERRY proposed a **mid-limit at $1.73 with a 15-minute leash** to capture ~$3.50 of spread. **Will declined and took the bid. That was the better call** — the spread had tightened to 4.53%, the optimization was worth $3.50, and the tape fell 14% on the contract within the hour. **A small edge is not worth a fill risk on an exit you have already decided to take.**

**Tags:** `GOOD_PROCESS` (pre-registered dated rule, executed at the quoted bid) · `STALE_DATA` (the vendor-quote defect — the founding case for 5b) · `THETA_DECAY` (what the position actually died of)

---

## 2026-09-14 — `TRY-MGMT-USORH150165` (RH USO Sep-18 $150/$165 call spread ×1) — **PRE-EMPTED. The trade was fine; the bookkeeping was the failure.**

**Outcome:** Will closed by hand 2026-09-10 ~15:1x ET, **`$630.00` vs `$300.00` net debit ⇒ `+$330.00` / `+110%` realized.** Not a TERRY fill and not a TERRY exit.
**Rule outcome:** ⛔ **`NO-VERDICT` — the card's OR-joined rule (TIME 9/17 open · HARVEST ≥$165 close · BE-defence <$153 close) never got to act.** The close came seven sessions early; USO closed `$158.38` on 9/10, between the two override levels. **Do not score any leg of this card as right or wrong.**

### What actually went wrong, and it is not the trade

**PROME's packet of 2026-09-10 16:2x ET carried the close AND the explicit ACTION** — *"TERRY marks `TRY-MGMT-USORH150165` EXECUTED-EARLY … the nightly 165/153 close-check and the 9/17 tracking are RETIRED."* **It sat undrained in `inbox/` for FOUR DAYS**, including through a full Will-directed desk session on 2026-09-11 that produced a six-row obligations table and never opened it.

For those four days the card, `setups/INDEX.md`, `SETUPS.tsv` and `TRADE_BOOK.md` all carried a **LIVE management rule with a nightly close-check obligation on a position that did not exist.**

### 🔑 THE FINDING — `ledger_sweep` WAS CLEAN THE ENTIRE TIME, AND IT WAS RIGHT TO BE

Check **A** asks: *does every surface naming this `setup_id` claim the same current state?* **All four claimed `STAGED`. Perfect agreement. All four wrong.**

⇒ **An internal-consistency guard cannot see a position that died OUTSIDE the repo.** Its reference is the other surfaces, never the broker. **Adding a check would not have helped and I am not proposing one** — the instrument that carried the truth was the inbox, and the inbox is drained by hand. **The control that failed is a HUMAN step, and the honest fix is that the whole inbox gets drained at boot, every sender, before any analytical work** — which is exactly the WQ-184 outcome-① rule that found this, four days late, by reading a packet rather than by running anything.

⚠️ **The near-miss that makes this worth a postmortem rather than a note:** this card's own binding clause says a USO settle between `$150` and `$165` on 9/18 auto-exercises the `150C` into ~100 shares (**~$15,680**) against a Robinhood account last captured at **`$946.13`**. **Had Will not already closed it, four days of a card operating on a stale premise would have been running a real broker-liquidation exposure into expiry week.** The cost was zero only because the position was already flat. ⇒ **A stale management card is not a documentation problem; it is an unmonitored position that believes it is monitored.**

**Tags:** `record-of-an-action-is-not-the-action` · `internal-consistency-guard-blind-to-external-truth` · `undrained-inbox` · `pre-empted-rule-is-NO-VERDICT`

## 2026-09-18 — `TRY-EXIT-TLT85P` (TLT Sep-30 $85P ×1, approved exit) — **CLOSED 2026-09-10 by Will's hand, `+$140.67 / +55.9%`. Recorded EIGHT DAYS LATE — the second instance of the 9/14 class in four days.**

**Outcome:** Sell to Close ×1 at **`$3.93`** (Will's own limit `$3.92`, re-priced from the approved `$2.60`), net **`$392.34`** vs basis `$251.67` ⇒ **`+$140.67` realized** `[Fidelity activity 9/10; FORGE 9/10-close reconcile, ANVIL-verified to the cent]`. `+$133` more than the approved limit would have taken.

| leg | grade |
|---|---|
| Thesis | n/a — management-only under construction rule #20 (entry unrecoverable; no thesis owner of record). |
| Timing | **RIGHT, by Will.** The approved `$2.60` limit was set 9/3 at a `2.60/2.67` mark; by 9/9 the bid was `$3.25` and this card said so, naming the re-price as *"a NEW threshold and therefore Will's [Approve]."* He supplied it by acting. |
| Structure | RIGHT — the only leg of the 9/3 expiry pass above water; a clean sell-to-close. |
| Sizing | n/a — an exit of an existing lot. |
| Rule / lesson | **`STALE_DATA` — on MY side, not the market's.** ① **An approved LIMIT is a MOMENT property (construction rule #14): an approval that carries a price is stale the moment the mark moves, and the card should have re-asked at the first bid above it (9/9) instead of recording *"two readings the repo cannot tell apart."*** ② **The bookkeeping failure repeats the 9/14 `USORH150165` postmortem exactly** — the position died outside the repo, every surface agreed on `STAGED`, `ledger_sweep` A was clean and right to be. **The new fact: I read `FORGE/STATUS.md` on 9/14 for `D-49` and stopped at that row; the TLT `$85P` row two lines lower said SOLD.** ⇒ **A FORGE read scoped to one discrepancy is not a FORGE read.** At every touch after a reconcile: `grep` FORGE for EVERY instrument on a live TERRY card, not the one I came for. |

**Tags:** `STALE_DATA` · `record-of-an-action-is-not-the-action` · `internal-consistency-guard-blind-to-external-truth` · `approved-limit-is-a-moment-property` · `scoped-read-of-the-mirror`


## 2026-09-24 — WAL Sep-18 `$70P` + `$67.5P` ×1 each (Fidelity) — **LAPSED AT THE 9/18 CLOSE as `WQ-168 ①②` ruled. Expected realized −`$1,519.34` (−~99.7% of basis).**

**Outcome:** WAL closed **`$78.54` on 9/18** (own yfinance pull 2026-09-24, unadjusted), `$8.54` above the 70 strike and `$7.54` above `DOCKET L254`'s `<$71` re-open line ⇒ both legs expired out of the money. Basis `$768.67` + `$750.67` (FORGE rows). Both were `NOBID` at 11:03 ET on 9/18, so there was nothing to sell into. ⚠️ **"Expired worthless" is an owner's read of the quote, not a broker confirmation** (FORGE D-58). The realized figure is booked when a broker Activity view lands; until then it is EXPECTED, not RECORDED.

| leg | grade |
|---|---|
| Thesis | **n/a here.** REGINALD's WAL thesis (V1 hidden-CRE / V3 NDFI) is REGINALD's to grade. The thesis is **not refuted**: `REG-T-02` re-fired 9/1 and the view lives on in the Dec-18 roll. |
| Timing | **WRONG on tenor, and knowable.** The pair was keyed to the 7/21 print, which resolved NOT-FIRED. From there the pair was a slow-credit view held in a same-quarter instrument. That is construction rule #16's failure shape (match the expiry to the view's horizon). |
| Structure | **Entry unrecoverable at this desk.** The pair is in the FORGE mirror by May 2026, before TERRY existed (6/20), so this is a **management-only** grade (construction rule #20). |
| Management | **RIGHT, and it cost nothing extra.** 9/1–9/3: the desk **rolled duration** (bought Dec-18 70P ×1 @ `$2.20`, now +`$30` at the 9/24 bid). It **did not sell** the near legs: at `$0.05` marks a sale recovered ~$10 total against a spread and fees of the same order. The re-open condition (`<$71` in the week of 9/14) was pre-registered, graded daily, and never met. Root rule #7 applied as written: roll duration, don't trim. |
| Sizing | n/a — pre-desk. |

**Lesson:** nothing new. This is the tenor lesson (construction rule #16) that the Dec-18 roll already acted on. Recorded so the loss is on file, not to add a rule. **Tags:** `THESIS_RIGHT_BAD_TIMING` (provisional — thesis ungraded) · `EVENT_MISALIGNED` · `GOOD_PROCESS_BAD_OUTCOME` (management half only).


## 2026-10-01 — the four Sep-30 lines (004 TLT 77P · QQQ 730P · USO 159C · KRE 60P) — **all SOLD TO CLOSE 9/30 by Will's hand before expiry; three rolled.** Σ realized on the closing sales −$3,755.12 (FORGE `33bc8c293`)

**Disposition first, because this desk got it wrong once:** the 9/30 17:3x grades (`ee04fbb26`) read the closes right and called all four "expired". The broker Activity (transcription `PROME/data/2026-09-30_broker-capture-TRANSCRIPTION.md`) shows four SALES at $0.01–$0.02. Corrected 2026-10-01 on every surface (`5ce609f80`). Sales and rolls before expiry are Will's standing practice (`USER.md`, 9/30 19:03 ET) — recorded, never graded as deviations.

| line | entry | close-out (FORGE cents) | realized | grade (TERRY grades its own cards; Will's hand is recorded, not graded) |
|---|---|---|---|---|
| **004** TLT Sep-30 77P | TERRY card, filled 7/20 ×30 @ $0.11 ($346.89 fees-in); TLT $84.52 at the 7/17 build | 7/31 ×5 harvest @ 3.23× (+$128.86) · 9/10 ×5 and 9/28 ×5 @ $0.06 · 9/30 ×15 @ $0.01/$0.02 (net $18.80) | ×15 **−$154.64**; card all lots **≈ −$84.53** (−24% of deployed) | **Thesis (BOND/LIQUID's to grade):** direction RIGHT — TLT $84.52 → $77.78 (−8.0%). **Structure:** paid exactly as pre-registered — "grind pays $0"; the gap never came and the expiry-day low ($77.55) stopped $0.55 above the strike. **Management:** the P/L-keyed harvest rule (durable finding 9) fired once and banked the card's only gain (+$128.86). **Sizing:** $330 at risk, inside the $500 cap. |
| QQQ Sep-30 730P | Will-direct 9/24 ×10 (−$2,486.63); no entry card | 9/28 ×1 @ $1.98 · 9/30 ×9 @ $0.01 (net $8.43) → rolled to Oct-01 740P ×9 | ×9 **−$2,229.54**; campaign **−$2,280.86** (−91.7%) | **Management-only** (construction rule #20 — no entry card). Card 9/28 read SELL both (≈$2,180–2,230 at the 10:5x screening bid); QQQ then rose $732.18 → $739.77. Recorded, not graded. **Desk lesson:** a 6-session put on a directional view is construction rule #16's failure shape. |
| USO Sep-30 159C | Will-direct 9/18 ×2 (−$921.33); no entry card | 9/30 ×2 @ $0.01 (net $1.87) → rolled to Oct-09 150C ×2 | **−$919.46** (−99.8%) | **Management-only.** OTM by $13.34 at the close; the 9/28 card's SELL read was ≈$110–116. Recorded, not graded. |
| KRE Sep-30 60P | No TERRY entry card (INDEX/SETUPS/TRADE_BOOK grep: SEARCH-NOT-FOUND); WQ-168 ⑥ ruled LAPSE | 9/30 ×2 @ $0.01 (net $1.87) → rolled to Dec-31 65P ×2 | **−$451.48** | **Management-only.** KRE $69.44 vs the $60 strike (13.6% OTM) — construction rule #18's envelope (regional banks: median 2–3%, 0 of 32 ≥ 10%) says the strike was out of reach of any single print. |

**The finding — about this desk, not the book:** **a grade written from the tape at the close is a claim about the INSTRUMENT, not about the POSITION.** On 9/30 the desk had the right closes and no Activity view, and wrote "expired" four times; the only guard that could have stopped it was the rule it already carries (`[[finding_grading_a_disposition_on_a_book_you_do_not_own]]`; durable finding 4 — position truth is the broker's). **Lesson (a candidate for the rule register — NOT adopted here; it goes the draft → cold read → adopt route):** an expiry-day grade on a held option line states the TAPE outcome and leaves the DISPOSITION `PENDING BROKER ACTIVITY` until the Activity view lands — never "expired" from a close alone. This desk practised it as the default on 10/01; it is not yet a numbered rule.

**Tags:** 004 `GOOD_PROCESS_BAD_OUTCOME` · `THESIS_RIGHT_BAD_TIMING` (provisional — the thesis is BOND's) · QQQ/USO/KRE `EVENT_MISALIGNED` (management-only) · desk `STALE_DATA` (disposition written before the broker record).


## 2026-10-12 — broker reconciliation of three closed option cohorts
**Original cards:** QQQ755P October9, USO150C October9, QQQ740P October1 (cards' latest broker addenda).
**Outcome:** derived cohorts+$719.93,−$207.00,+$142.44 respectively. Remaining-lot additions+$123.28,−$298.67,−$747.91; all prior partials counted once. QQQ750C+$80.68 already recorded, no second postmortem booking.
**Tags:** POSITION_TRUTH_MISSING (prior booking gap).

| Dimension | Read |
|---|---|
| Thesis/entry | Not re-underwritten; entry record not reconstructed |
| Timing/exit | Transaction dates shown; fill time/initiator/gross price absent. No execution-quality grade |
| Structure | Expiry-management cards existed; actual receipts show sales, not an inferred exercise/lapse |
| Sizing | Cohort cash/basis arithmetic only; no sizing endorsement |
| Liquidity/vol/theta | Same-timestamp quote missing; no causal attribution |
| Rules/calibration | No Brier claim; compare fill to contemporaneous quote only. Source84a43c362 transcription |

Lesson: newer Activity evidence resolves disposition; net-cash cohort totals replace the unresolved aggregate, never stack over already-booked partials. USO “expired worthless” was superseded by$0.99 sell-closing evidence. These records do not establish future broker intervention. Source/unknowns: `research/2026-10-12_desktop-continuation/broker-reconciliation.md`.

### Historical September2 opening inventory (verbatim, superseded counts)

**What this file holds (re-cut 2026-09-02 — the line here said *"No Terry-reviewed trades have been closed yet"* for 34 days beside two closed entries; DAEDALUS PR#5 caught it, PAT-112 n+2 — a header over appended entries):** **TWO CLOSED TRADES WITH REALIZED P/L** — `TRY-VIOLET-VIXCS` (7/30, **−$111.60 / −38.8%**, the desk's first realized loss; evaluation appendix 8/07) and the **QQQ short-dated put cluster** (8/04, 11 Will-direct tickets, **≈ −$4,341**, not a TERRY card) — **FIVE PROCESS / NO-TRADE entries** at `$0` risked (`TRY-FIRE-005` 7/10 · `TRY-FIRE-007` 8/07 · `TRY-BRENT-USOARM` 8/13 · `TRY-WILL-QQQ-VFADE` 8/13 · `TRY-FIRE-006` 8/18) — and one partial harvest still open elsewhere (`TRY-FIRE-004`, 5 of 30 realized +$128.86 on 7/31; its postmortem is owed at close, not here). ⚠️ **The header is a COUNT, and counts rot: append an entry ⇒ update this line in the same commit.** Entries are chronological by event date below; the `## Template` block sits mid-file (after the 8/04 entry) and is not an entry.


## October12 — D-72 historical QQQ October2/October5 outcomes booked

**Observed:** 2026-10-12T14:46:14-04:00. Original cards `MGMT-QQQ740P-OCT02` and `MGMT-QQQ735P-OCT05`; source `PROME/data/2026-10-08_broker-capture-TRANSCRIPTION.md` at6bfaa9f98, WALTER/PROME broker Activity transcription. Screenshots are not independently viewed here.

| Identity | Broker cash evidence | Prior verified line basis | DERIVED realized line result |
|---|---|---:|---:|
| QQQ October2 740P | October2 OPTION LIQUIDATION sell-closing net$3.75 | $890.65 | −$886.90 |
| QQQ October5 735P | October2 sell-closing net$65.35 plus expired remainder posted October6 as of October5 | $1,368.32 | −$1,302.97 |

Combined line result −$2,189.87 is an arithmetic summary of these already-booked mirror outcomes, not a new portfolio loss or an addition to later QQQ cohorts. Per-row contract counts, gross prices, timestamps, initiator and broker intervention are unestablished; exact sold/expired allocation is not inferred. **Thesis/entry:** Will-originated, not re-underwritten. **Timing/exit:** actual dated cash/disposition record only; no execution-quality grade. **Structure/sizing:** no endorsement or retroactive changed rail. **Rule/lesson:** October7 absence-from-holdings alone did not settle disposition; saved October8 Activity now does. No Brier/new forecast. **Tags:** STALE_DATA (delayed owner bookkeeping), POSITION_TRUTH_MISSING (prior gap).

## October13 — broker follow-through, five incremental outcomes

Source: `PROME/data/2026-10-13_broker-capture-TRANSCRIPTION.md`§4, readOctober13; original screenshots not independently viewed, same-account continuity inferred. No execution/thesis/volatility grade or reconstructed entry.

| Line | New outcome | Incremental realized |
|---|---|---:|
| QQQ755C October12 | EXPIRED asofOctober12, postedOctober13; canceled sell not fill | −$144.66 |
| QQQ745P October15 | Remaining1 SOLD CLOSE October12, net$393.34 less$283.66 | +$109.68 |
| TLT82P October16 | Remaining1 SOLD CLOSE October12, net$400.34 less$167.67 | +$232.67 |
| TBT | SaleOctober12 net$210.40; sold5/removedbasis$174.45 derived from quantitybridge | +$35.95 |
| QQQ750C October13 | Two opening netrows$136.32, two-contract saleOctober13 net$1.97 at$0.01 | −$134.35 |

Sum+$99.29 acrossOctober12–13, not daily P/L and not additive over earlier booked partials. QQQ745P fullcohort+$431.33 includes prior+$321.65. AAPL sale$1,707.54 PROCESSING; soldlot basis/realizedUNKNOWN, do not halve aggregate basis. Broker OPTION LIQUIDATION description establishes neither initiator nor future intervention policy.

Tags: POSITION_TRUTH_MISSING (narrowed by Activity), STALE_DATA (owner record refreshed). Timing/exit evidence is transaction-date/cash only; liquidity, same-timestamp quote, entry quality and causal attribution remain ungraded. Management cards are proposals; this outcome does not prove an approved rail was ignored. No Brier/performance endorsement or broad daytrade review.

## October14 — QQQ744P closure and QQQ740P partial booking

Source `research/2026-10-14_broker-receipt-source.json`, PROME transcription of two Will-supplied images; originals not independently viewed, account continuity inferred, capture/filltimes UNKNOWN. QQQ744P×1 sold at$8.22/net$821.32 − basis$275.66 = DERIVED +$545.66, holding0/CLOSED. QQQ740P October15 sold1 at$6.71/net$670.32; remaining3/basis$1,591.99. Previous4/basis$2,122.65 implies removed$530.66/DERIVED +$139.66, conditional no unseen basis adjustment. Combined+$685.32 is the sum of these two receipts, not daily P/L and not additive to the display. No entry/thesis/sizing/volatility or same-timestamp execution grade; management only. No postmortem claim for the still-open remainder.

October13 AAPL sale now has a conditional basis bridge: prior$236.45 less remaining$118.22 gives removed$118.23; net$1,707.54 less removedbasis gives+$1,589.31 assuming no unseen adjustment. Prior UNKNOWN was correct at its dated receipt; this is not broker-reported realized P/L, an equal-basis assumption or a new transaction. Tags: POSITION_TRUTH_MISSING (narrowed by new receipt). Lesson: disposition follows the filled ticket and matching holdings; do not infer sale from the tape or add pending proceeds to account total twice.

### October14 conversational assessment — Will challenges prior hesitation

Original October7 card reviewed: strong flat-price/flat-vol decay warning, but preferred sale window was explicitly after CPI October14; it did not unconditionally reject holding the event. Its conditional break-even illustration needed roughly2.2% downside from$757.73; fresh October14 vendor QQQ$732.03/-1.55%day is about3.39% below that original reference. Successful directional outcome, not proof of model probability/expected-value calibration. Latest broker receipt:744P derived realized+$545.66;740P partial+$139.66 conditional basisbridge; remaining3 displayed gain+$919.01/+57.72% at unknown capturetime, not current executable P/L.

Assessment: acknowledge Will's successful direction/timing without relabeling entry quality or fitting the missing original thesis. Desk risk warnings remain valid; flat-market decay is a conditional scenario, not a forecast. The remaining740P expiry tomorrow changes the forward decision: realizable current option value is capital still at risk, with rebound/exercise risks and no newly approved management order. No new probability, rule, roll, order or performance endorsement. Further entry/process attribution needs Will's pre-entry reasoning; one winning event does not identify whether the earlier caution was quantitatively excessive.

## October19 — three complete QQQ call roundtrips; broker bookkeeping only

Source: `research/2026-10-19_broker-reconcile/broker-source.json`, source row keys in `ACTIVITY.tsv`. PROME transcription of Will's images, originals not independently viewed, fill/capture clocks UNKNOWN; broker continuity INFERRED. These three newly supplied complete threads are integrated once. Prior closures, partials and cohort totals remain booked in their dated records and are not added again.

| Contract | Opening net cost | Closing net proceeds | DERIVED realized USD |
|---|---:|---:|---:|
| QQQ October19 725C ×1 | 98.66 | 1.99 | −96.67 |
| QQQ October19 721C ×1 | 133.66 | 313.34 | +179.68 |
| QQQ October19 720C ×1 | 165.66 | 110.34 | −55.32 |
| Three complete roundtrips only | 397.98 | 425.67 | +27.69 |

This is arithmetic from supplied net cash, not broker-reported realized or full daily P/L. Canceled rows6/9/13 are not fills. QQQ719P partial's removed basis277.66 gives conditional−53.32, with0.50 allocation mismatch versus equal277.16: unresolved, excluded from the complete-thread total. QQQ712C sale739.32 and October21 700P sale91.34 have unseen opening bases; realized UNKNOWN. Expired QQQ715P October15/735C October16 and HBAN16P October16 outcomes remain UNKNOWN despite absence/no stock visible. Reduced USO/CMG dispositions also remain UNKNOWN.

Tags: POSITION_TRUTH_MISSING. No same-timestamp execution, thesis, entry, sizing or behavioral grade from this crop. The725C returned about2% of cost, but exact decision path/initiator are unknown; this is not evidence for a new rule. No scoring credit, sample promotion or automatic performance endorsement. Full discretionary-day review is not manufactured from19 cropped rows.

## October20 — QQQ720P closed; direct broker receipt, one new realized booking

Observed 2026-10-20T10:48:04.905951-04:00; Will supplied Capture1/2 directly; TERRY visually read both. Activity keyFID-20261020-CAP2-A05: Filled STC QQQOctober20 720P1 at6.66/net665.32, limit6.44. Prior October19 entry net190.66 already recorded; **DERIVED realized +474.66**, holding0. This is not broker-reported realized or a full daily P/L. Capture/fill/quote clocksUNKNOWN; no same-timestamp execution-quality/entry/behavior grade. Sale exceeded its submittedlimit by0.22perunit on the visible ticket; no comparison to a contemporaneous bid/ask is possible. Management-only record; no system scoring/sample credit.

Separately bought October22 QQQ715P1/net432.66 and added USOOctober30 165C1/net315.66: two open purchases, not closed P/L. ChangedQQQstrike means not same-strike720Proll; no closingfill of October20 715P. Netthreefills665.32−432.66−315.66=−83.00, matching pendingcash; do not add pending twice. Two canceledrows are not fills.

QQQ719P remains1; displayedbasis277.66 supersedes yesterday's276.66 currentbasis only. Earlier conditional−53.32 is a dated unresolved allocation, not certified or silently replaced; equalhalf277.16 still differs0.50. Need final cohort/taxlot evidence. Older closures/cohorttotals unchanged. Tags: POSITION_TRUTH_MISSING narrowed by actualfilledtickets. Lesson: captured gain and renewed exposure are separate facts; this receipt cannot establish the full intraday decision path.

## October23 — USO Oct-23 163C closed, USO Oct-30 165C 1 of 2 sold; broker bookkeeping only

Booked 2026-10-23 13:2x ET from PROME's transcription of Will's Fidelity Pending view (`PROME/data/2026-10-23_broker-activity-TRANSCRIPTION.md`; TERRY did not view the image; fill clocks not displayed). Arithmetic: `research/2026-10-23_broker-booking/NOTE.md`.

| Line | Fill | Net | Basis removed | Realized (DERIVED) |
|---|---:|---:|---:|---:|
| USO Oct-23 163C ×1 STC (limit $4.27) → `MGMT-USO163C-OCT23` CLOSED | $4.36 | +$435.34 | $289.66 (bought 10/19 @ $2.89) | **+$145.68** |
| USO Oct-30 165C 1 of 2 STC (limit $7.15) | $7.15 | +$714.32 | $270.66 or $315.66 (lot unknown) | **+$398.66 to +$443.66** |
| USO 5 shares, market | $168.595 | +$842.96 | $609.49 (avg cost) | **+$233.47** |
| AAPL 1 share, market | $346.635 | +$346.64 | $23.645 (avg cost) | **+$323.00** |

Not broker-reported realized P/L; mirror bases (FORGE 10/22 capture). Entry rationale for the USO calls is UNRECOVERABLE (construction rule #20); management-only record, no scoring/sample credit, no execution grade (no same-timestamp quotes). A second 163C STC at $4.50 was Verified Canceled. Tags: POSITION_TRUTH_MISSING narrowed. Lesson: the sale captured a gain on a line whose original card never existed — the result says nothing about the entry process.

## October29 — seven held option lines at holding 0; broker bookkeeping only

Booked 2026-10-29 from Will's own Fidelity IRA positions screenshot (~11:2x ET, viewed by TERRY in-session; `research/2026-10-29_ira-snapshot/NOTE.md`). A positions view shows what is held, not how a line left: **sale vs expiry, fill prices and proceeds are UNKNOWN for all seven**, so no realized P/L is derived and nothing is inferred.

| Line | Card | Last recorded basis | Expiry | How closed |
|---|---|---:|---|---|
| QQQ Oct-20 719P ×1 | `MGMT-QQQ719P-OCT20` | $277.66 | 10/20 (passed) | UNKNOWN |
| QQQ Oct-20 715P ×1 | `MGMT-QQQ715P-OCT20` | $200.66 | 10/20 (passed) | UNKNOWN |
| QQQ Oct-22 715P ×1 | `MGMT-QQQ715P-OCT22` | $432.66 | 10/22 (passed) | UNKNOWN |
| CRWV Oct-23 56P ×1 | `MGMT-CRWV56P-OCT23` | UNKNOWN on surface | 10/23 (passed) | UNKNOWN |
| USO Oct-28 165C ×1 | `MGMT-USO165C-OCT28` | UNKNOWN on surface | 10/28 (passed) | UNKNOWN |
| CMG Oct-30 28P ×1 | `MGMT-CMG28P-OCT30` | UNKNOWN on surface | 10/30 (not reached ⇒ closed before expiry) | UNKNOWN |
| USO Oct-30 165C ×1 (remaining of 2) | `MGMT-USO165C-OCT30` | $270.66 or $315.66 (lot) | 10/30 (not reached ⇒ closed before expiry) | UNKNOWN |

Management-only lines (construction rule #20); C5 reminders paused by Will 10/20, so no management grade. If Will supplies the activity rows, realized P/L is booked here once. Separately, Will's rebuy of TBT (×10 at the capture, WQ-357) is recorded on `MGMT-DURSHORT-EXIT-WQ291`. Tags: BOOKKEEPING · NO-SCORE.


## 2026-11-05 — TRY-WAL-ROLL70 WAL Dec-18 $70P ×1 (Robinhood) — **INTERIM. Not held at Will's 11/5 Robinhood capture; close date and price outside the view, no realized figure.**

**Record:** bought 9/02 @ $2.20 on a green day, $0.55 inside the $2.75 cap, after `REG-T-02` re-fired 9/1. Marked about $2.65 on 9/29 (+$45, Robinhood card). The same contract last $0.45, −$0.62 on the day [Will's Fidelity capture, 11/5 intraday], WAL $79.74 (09:48 EST). (Corrected 11/5: this note first cited a $1.07 vendor last, which was the prior session's price.) Robinhood has not been captured since 9/29. (Updated 11/5 from the Robinhood capture: Dec-18 70P ×1 absent; a separate Nov-20 70P ×1 is listed, implied basis $40.) Nothing here infers how it closed; a broker row sets the realized figure once.

| Leg | Grade |
|---|---|
| Thesis | REGINALD's and the WAL desk's; not graded here. |
| Timing | Same-strike roll past the Q3 print, the fix for the Sep-18 tenor error; right form, outcome not established. |
| Structure | Clean: same strike, later expiry, cap held, card written before the fill. |
| Exit rails | Harvest $4.40 never reached; the REGINALD exit read 0 of 3 through 11/4, and the gate was RETIRED 11/5 (WQ-610 A), so the Nov-20 line has no rule either. |

**Lesson:** nothing new. A write-off in chat is not a close; only a capture settled this, and it left the price unknown. PB-0006 is closed with a blank result. **Tags:** provisional `GOOD_PROCESS_BAD_OUTCOME`, thesis ungraded.

## 2026-11-05 — TRY-BRENT-REFINER / MGMT-VLO-SHARE VLO ×1 — **CLOSED by rule at $366.665. Realized −$45.33 (−11.0%).**

**Record:** bought 9/18 at $412.00 by Will's hand under WQ-213. Sold 11/5 at market after HELD-01 leg A fired on the December crack $89.2472 [11/2] against $90.16. Proceeds $366.67. Basis $1,296.73 → $884.73 shows the $412.00 lot went; the 2 added shares stay Will's. Best close $459.78 on 10/14; 35 vendor bars 9/18–11/5.

| Leg | Grade |
|---|---|
| Thesis | BRENT's and HENRY's, not graded here. HEN-46 ended no-verdict 10/22, so the $90.16 line had no live thesis at the fire. CME was never read; one feed lineage. |
| Timing | Entry fine by its gate. The first eligible exit session closed $387.65 (11/3); the sale was $20.98 lower. |
| Structure | Right. Common shares carried no decay through a 7-week hold, and the card said so. |
| Exit rule | Worked as written. **The miss is the desk's line:** the fire sat 2 days, with no TERRY commit from 11/2 ~10:35 to 11/4 20:23, a stretch when Claude usage had run out, and WALTER's evening boot found it. A commit gap is not proof of what ran. |
| Harvest | **Missing, and that is construction.** Neither card has a P/L-keyed harvest, though finding 9 and `NO_HARVEST_RULE` were in force when both were written. The share went from +$47.78 to −$45.33, a $93.11 round trip, with no rail that could fire in profit. |
| Sizing | $412.00 inside the $500 cap. SCALE stood the other 2 down. |

**Lesson:** nothing new; finding 9 already says it, and it was not applied to a share because the card thought in thesis exits. No new rule. **Tags:** `NO_HARVEST_RULE` · `GOOD_PROCESS_BAD_OUTCOME` for the exit itself.

## 2026-11-05 — IDEA-QQQ-PUTWALL-OCT22 QQQ Nov-20 690/670P ×2 — **CLOSED, holding 0. Whole-line result UNKNOWN.**

**Record:** opened 10/23 by Will's hand ahead of T1, ×2, net $936.70, against the ×1 gate. Short leg bought back 10/30 at $8.00, +$141.30. ×1 sold 11/5 at $28.83, net $2,882.28, +$1,542.62 on average basis $1,339.67. The other contract closed outside the visible Activity (FORGE D-94); price and date UNKNOWN, and the 10/30 $17.95 order is not shown filled. Known so far +$1,683.92, with $1,339.67 of basis unbooked.

| Leg | Grade |
|---|---|
| Thesis | HENRY's and VULCAN's, not graded here. |
| Card | The harvest lapsed with the short leg on 10/30 and no replacement was set; Will managed the long by hand. T1 never governed this entry. |
| Will's execution | Not graded: this desk grades its own rules and construction. |

**Lesson:** the card's rules did not produce this result, so it earns the desk no credit, and it stays outside GATE-OP-SCALE-01's N. **Tags:** none; recorded. Whole-line realized is booked here once if the row is supplied.

## 2026-11-13 — IDEA-CREDIT-HYG-BDC-OCT23 HYG Jan-15 77/74P ×4 (WQ-513 A) — **LAPSED UNFIRED at the 11/13 close. Never entered, $0.**

**Record:** approved NOT-FIRED 10/23 21:15 ET, leg (a) only, ×4 ≤ $1.00, max loss $405.20. T1 was REGINALD's REG-T-04 (HY OAS > 350 on 3 consecutive first-published closes), then the first green HYG day, by Fri 11/13. HY peaked at 348 [11/5] and ended the window at 320 [11/12] (FRED, re-read 11/13 16:01 EST). DOCKET L830.

| Leg | Grade |
|---|---|
| Thesis | REGINALD's, DEWEY's and BROCK's; not graded here. |
| Trigger | Never reached: 2 bp short at the peak. The 11/5 episode was caught by the separate ×5 hedge card at its lower line (344), so the book was not left without an expression. |
| Structure | Not tested. Vendor screens stayed inside the $1.00 limit on every dated read: outer $0.67 [11/5], $0.68 [11/10], $0.73 [11/13 close]. |

**Lesson:** nothing new; a gate that does not fire costs nothing. **Tags:** none; recorded.

## 2026-11-20 — close prices filled from broker rows already in the record (PROME 11/16 and 11/17 packets; D:L1170 item 1)

Rule used: broker evidence already in the record (PROME's transcriptions of Will's captures) or UNAVAILABLE; nothing derived, nothing asked of Will (WQ-548 declined further gap documentation 11/10). List and evidence: `research/2026-11-20_wake-L831-L929/POSTMORTEM_LIST.md` Table 2. Corrects the October 29 entry above, where all seven read UNKNOWN (that entry was written from a positions view only).

| Line | Card | Close as recorded by the broker | Evidence |
|---|---|---|---|
| QQQ Oct-20 719P ×1 | `MGMT-QQQ719P-OCT20` | **Sold by broker liquidation 10/20, +$208.99 net** (no per-contract price shown) | `PROME/data/2026-10-22_broker-capture-TRANSCRIPTION.md` l.82 |
| QQQ Oct-22 715P ×1 | `MGMT-QQQ715P-OCT22` | **Sold to close 10/22 at $7.31, +$730.32 net** (bought 10/20, basis $432.66) | same file l.53, l.68 |
| CRWV Oct-23 56P ×1 | `MGMT-CRWV56P-OCT23` | **Sold by broker liquidation 10/23, +$88.34 net** | `PROME/data/2026-10-30_broker-capture-TRANSCRIPTION.md` l.72 |
| QQQ Oct-20 715P ×1 | `MGMT-QQQ715P-OCT20` | UNAVAILABLE: needs the 10/20 Fidelity Activity rows before the 719P liquidation | — |
| USO Oct-28 165C ×1 | `MGMT-USO165C-OCT28` | UNAVAILABLE: needs a Fidelity Activity row dated 10/28–10/29 (D-90, permanently unsupplied) | — |
| CMG Oct-30 28P ×1 | `MGMT-CMG28P-OCT30` | UNAVAILABLE: needs a Fidelity Activity row dated 10/22–10/29 | — |
| WAL Dec-18 70P ×1 (Robinhood) | `TRY-WAL-ROLL70` | UNAVAILABLE: needs a Robinhood history row | — |
| QQQ Nov-20 690P, second contract | `IDEA-QQQ-PUTWALL-OCT22` | UNAVAILABLE: the 10/30 $17.95 sell order shows OPEN at capture, fill never shown; needs the 10/30–11/5 Fidelity Activity row (D-94, permanently unsupplied) | `PROME/data/2026-10-30_broker-capture-TRANSCRIPTION.md` l.44 |
| USO Oct-16 135C, first of two | WQ-167 | UNAVAILABLE by ruling: price permanently UNKNOWN (WQ-167); the sale date 9/2 is Will's word | — |

Also found: the WAL Sep-18 70P and 67.5P pair (entry 2026-09-24 above, "EXPECTED, not RECORDED") has broker EXPIRED rows dated 9/21 "as of 2026-09-18", no amount (`PROME/data/2026-09-27_broker-capture-TRANSCRIPTION.md` l.58–59): the expected realized −$1,519.34 now rests on a broker expiry row. Tags: BOOKKEEPING · NO-SCORE. Thesis grades asked of the owner desks by packet the same session (list § Table 3).

## 2026-11-20 — IDEA-ORCL-PUTSPREAD-OCT23 ORCL Dec-18 115/100P ×1 (WQ-514 A) — **LAPSED UNFIRED at the 11/20 entry-window end. Never entered, $0.**

**Record:** approved NOT-FIRED 10/23 21:15 ET, conditional on an Oracle-IR-verified fiscal-Q2 date written on the card before entry. T1: Oracle 5Y CDS ≥ 350 bp (DTCC disseminated) with ORCL ≥ $120, then a green ORCL day, by 11/20. DOCKET L831.

| Leg | Grade |
|---|---|
| Thesis (owner: PROME ELLISON theme) | Not graded here; asked of PROME by the 11/20 packet. TERRY's tape note only: the credit–equity gap closed from the equity side (ORCL $126.16 [10/23] → $104.10 intraday 11/20) while CDS stayed 293–318 bp. |
| Condition | Never met: the FQ2 date was never verified at Oracle IR (403/Cloudflare to automated reads, not evaded). |
| Trigger | Never reached: CDS high 342.5 [10/20], before approval; 305 [11/5] the closest after. |
| Structure | Not tested. Vendor screens ran over the $4.40 limit on the dated reads after 11/5 (outer $6.35 [11/5], $5.90 [11/6]). |

**Lesson:** nothing new; a credit trigger on a series the desk does not own fired never and cost nothing. **Tags:** none; recorded.

## 2026-11-20 — IDEA-QQQ-200D-NOV05 QQQ Dec-18 670/680C ×1 (WQ-617 C, not approved) — **LAPSED UNFIRED at the 11/20 window end. Never brought to Will, $0.**

**Record:** T1 = VIX3M/VIX ≥ 1.00 live on a red QQQ session; credit HY ≤ 344; debit ≤ $4.90; window to 11/20. DOCKET L929.

| Leg | Grade |
|---|---|
| Thesis | No owner ("none for a rebound"); TERRY's own construction. UNRESOLVED as a view: QQQ $627.32 at the window end (11:22 ET), 8.0% under its 200-day. |
| Trigger | Met twice on the ratio (1.037 [11/13 10:28], 1.034 [11/16 10:12]) on red days; both times the debit failed ($6.31, $5.25–6.14 vs $4.90). At the end: 0.932 and HY 352 > 344. |
| Structure | The debit limit bound twice: § 8's named case (QQQ bounced before the curve normalised) happened as written. Counterfactual, not a fill and not marked: a $4.90 fill on 11/16 would now sit 43–53 points under its strikes with 28 days left, so most of the debit would be at risk. |
| Calibration | CAL-0006 (ratio ≥ 1.00 on a close 11/9–11/20, p 0.75) graded 1 on 11/18. |

**Lesson:** the "no chase" debit line did its job. **Tags:** none; recorded.

## 2026-11-21 — owner thesis grades received (answers to TERRY's 11/20 asks; 10 of 12 desks so far, BROCK and REGINALD added 2026-11-23, RED, LIQUID and BOND added 2026-11-25)

*Each grade is the owner desk's, of the thesis **as written** on the card for the window the card named — not a re-forecast and not a view on the trade. Recorded by TERRY 2026-11-21 (from `date`, 18:2x EST), wording condensed, verdicts and figures as sent. Source packets in `inbox/processed/`. Still owed: none: all 13 asks answered (12 desks asked 11/20 + PROME ORCL; PROME received 2026-11-27; WAL 2026-11-26, recorded 2026-11-27; DEWEY 2026-11-26). LABOR's KELYA grade arrived unasked (14th owner in the table) (LIQUID and BOND received 2026-11-25 13:2x EST) (BROCK and REGINALD received 2026-11-23, RED 2026-11-25, rows below). BRENT's UNRESOLVED on FIRE-006 named FALCON's Kharg record as its resolver; that record has now arrived (row below), and BRENT grades its own leg.*

| Card (entry above) | Owner | Thesis grade (owner desk) | Basis, in the owner's terms |
|---|---|---|---|
| TRY-BRENT-USOARM (2026-08-13) | BRENT | **MIXED** | Direction right inside the arm window (USO 115.96 → 126.11, +8.8%, by 8/13); magnitude ("Brent $95–100+, roughly USO 140–148") never reached. |
| TRY-EXIT-XLE65C (2026-09-11) | BRENT | **WRONG on the energy-equity leg; oil premise not refuted** | XLE 65.14 [9/11], peak 65.93 [9/15], 61.50 [9/30]; the $67.28 breakeven never traded while Dated Brent printed $135.51 [10/2] (EIA RBRTE). Oil strength did not transmit to energy equities inside the window. |
| TRY-BRENT-REFINER / VLO (2026-11-05) | BRENT | **MIXED** | Right through mid-October (December crack peak $107.45 [10/13], VLO best close $459.78 [10/14], NYH spot crack record $124.55 [10/8]); wrong from late October (crack under $90.16 on 11/2 at $89.2472; about $82 intraday 11/20). |
| TRY-BRENT-REFINER / VLO | HENRY | **NO-VERDICT, final** | HEN-46 ended no-verdict 10/22, so no live HENRY thesis stood behind the $90.16 line when it fired 11/2; the line's July-23 contract identity is UNKNOWN and CME was never read. VLO's fall began about a week before the crack crossed, so the line did not lead the equity. |
| TRY-FIRE-006 Kharg strand (2026-08-18) | BRENT | **UNRESOLVED** | The card's discriminators never fired; a secondary account (Gulf News 9/16 citing Reuters and TankerTrackers) says exports halted by a channel the card did not measure. Resolves when FALCON's Kharg loadings for 7/17–8/18 are read against the card's FLOW trigger. |
| TRY-FIRE-006 Kharg strand | FALCON | **RIGHT on the card's window, FALCON leg (the strand)** | Kharg loadings halted 25 days, after 2026-07-18 to 2026-08-12 (TankerTrackers and Windward via The National 8/16; KB-FALCON-097). Caveat with the grade: the fleet could not see it live (PortWatch printed zero throughout, KB-FALCON-098; Kpler unavailable); established 8/16, two days before retirement. Premise right, observability wrong. The USO price leg is BRENT's and RED's, not graded. |
| TRY-FIRE-006 Kharg strand | RED (received 2026-11-25, recorded 09:5x EST) | **MIXED for the card's window (7/17 to 8/18), RED's leg (finding A of CHG-RED-042)** | Event half RIGHT (the strand, on FALCON's grade; RED did not re-read the primary). Price half NOT SHOWN: Brent spot (FRED DCOILBRENTEU, latest-revised) 85.01 [7/17] → 105.32 [7/23] → 85.51 [7/28] → 92.52 [8/12, loadings resume] → 95.29 [8/18]; the spike gave back within five sessions while loadings were still halted, did not fall on resumption, and sat on several concurrent shocks (CPC halt among them); the $80–82 pullback came close (85.51). Basis limit: spot, not the front future; USO not pulled. |
| IDEA-QQQ-PUTWALL-OCT22 (2026-11-05) | HENRY | **RIGHT, inside the time stop (HENRY's leg: amplification, not cause)** | QQQ 704.40 [10/23] closed under the 670 short strike 11/5 at 647.05; 679.89 at the 11/13 time stop. Kill never fired (peak S&P close 7,743.98 [10/28], 6 points short of 7,750). Gamma negative on every map 10/22–11/20; the record cannot separate how much of the move it added. Path risk real: QQQ 725.61 [10/28], +3.0% against the card first. |
| IDEA-QQQ-PUTWALL-OCT22 | VULCAN | **MIXED** | Direction and the AI tape leading were right (QQQ −3.48% at 11/13, −13.62% at 11/20 vs $704.40; SMH −7.67% / −24.12%); the mechanism VULCAN's evidence implied (AI-spend stress at the payers and their financing) not confirmed — no channel letter fired 10/23–11/20; the fall came through the supplier (Nvidia governance, the reported SEC probe, a chip and memory derating). Inside the named window to 11/3 the move was small (QQQ −2.71%). |
| TRY-VIOLET-VIXCS (2026-07-30 close) | VIOLET | **WRONG for the card's window (7/27 to the 8/5 expiry)** | Premise held (gamma negative, HENRY 7/23), conclusion did not: VIX 18.67 [7/27], 20.66 [7/29, high 20.88], 15.81 [8/5]; 8/5 SOQ 17.10 vs the 20.45 line; 23 never touched. VIOLET's lesson: "a negative-gamma premise is a condition, not a catalyst." |
| IDEA-CREDIT-HYG-BDC-OCT23 (2026-11-13) | BROCK (received 2026-11-23, recorded 12:1x EST) | **WRONG for the card's window (10/23 to 11/13), BROCK's share** | REG-T-04 never came inside the window: HY peaked 348 [11/5], 320 [11/12] (FRED). BROCK's X1 tape-substance test NOT MET and CCC/BB fell on the widening days (KB-BRK-439, 516): no private-credit-led move. After the window HY 352 [11/19] and 376 [11/20], with an AI and chip equity selloff, while CCC/BB fell again 6.48 → 6.12 (KB-BRK-522): not a re-grade, and not BROCK's mechanism. REGINALD and DEWEY grade their own shares. |
| WAL Sep-18 $70P + $67.5P (line 391) | REGINALD (received 2026-11-23) | **WRONG for its window (to the 9/18 expiry)** | Q2 print did not confirm the hidden-CRE / NDFI thesis: REG-26 DISCONFIRMED, ex-fraud NCO 37 bp, the ~$99M loan to nonaccrual, not charged off; WAL $78.54 on 9/18, above both strikes. Q3 10-Q (10/30) INVALIDATED WAL-01 and WAL-02. WAL's own desk may add. |
| TRY-WAL-ROLL70 (line 534) | REGINALD (received 2026-11-23) | **UNRESOLVED** | (a) price: WAL settled $67.90 on 11/20, under the $70 strike; resolves at the 12/18 close. (b) mechanism: against the thesis at the Q3 10-Q; the fall since September is broad, and REG-T-02 attributes no cause. |
| IDEA-CREDIT-HYG-BDC-OCT23 (line 574) | REGINALD (received 2026-11-23), REG-T-04 leg | **WRONG for its window; direction later borne out in part** | HY peaked 348 [11/5], 320 [11/12]; REG-T-04 never fired by 11/13. HY 352 [11/19], 376 [11/20] (2 of 3) is late and does not change the grade. DEWEY grades its own leg. |
| TRY-FIRE-004 TLT Sep-30 77P (line 405) | LIQUID (received 2026-11-25, recorded 13:2x EST) | **MIXED for the card's window, LIQUID's share only** | Direction right in the window: DGS10 4.55% [7/17] to 5.29% [9/30], DGS30 5.06% to 5.64%, DFII10 2.31% to 2.93% (FRED latest-revised, read 11/25); real yields carried +62 of the +74 bp. LIQUID's demand-hole channel was not the driver (refuted at the flow level 7/9: 30Y reopen indirect 77.74%, no tail, BOND's grade). The main thesis after the 7/9 re-scope (duration shock via inflation and term premium) is BOND's to grade. |
| TRY-FIRE-004 TLT Sep-30 77P (line 405) | BOND (received 2026-11-25, recorded 13:2x EST; packet uncommitted by BOND at recording) | **MIXED for the card's window (7/17 to 9/30), BOND's thesis** | Direction RIGHT: DGS10 4.55% to 5.29% (+74 bp), DGS30 5.06% to 5.64% (FRED latest-revised, read 11/25 13:18 ET). Term premium RIGHT for part (KW 10Y 0.7787 to 1.0773, +30 of +74 bp; BOND C-36 9/1); inflation WRONG (10Y breakeven +12 bp, 5Y5Y 2.21 to 2.36, never near 2.50); the rest came through the policy path (2Y +70 bp, real 10Y +62), the channel the card was not built on (BND-22, resolved FALSE 9/14). **BOND disagrees with LIQUID's reading** that real yields carrying the move fits term premium: a real-led move matched by the 2-year is the policy path. Each desk's verdict stands for its own share (KB-BND-601). |
| IDEA-CREDIT-HYG-BDC-OCT23 (line 574) | DEWEY (received 2026-11-26, recorded 2026-11-26 16:3x EST) | **MIXED for the card's window (10/23 to 11/13), DEWEY's share** | The descriptive claims held: neither widening burst was CCC-led in proportion (10/30 HY +18, BB +15, CCC +2; 11/5 HY +16, BB +14, CCC +23; CCC/BB ratio fell both days); window HY 338 to 323 (FRED current vintage, pulled 11/26; REG-T-04 counts first-published closes). The Optimum counter-case did not fire (DOCKET L825 PENDING). **What the card drew from them was wrong for the window:** breadth was read as persistence, and HY ended 15 bp tighter. DEWEY's lesson: a composition finding says what kind of widening, not whether more is coming. |
| KELYA $7.5P (line 301; expired 8/21) | LABOR (received 2026-11-26), thesis side | **Macro leg WRONG, inferable at entry** | The canonical BLS temp-help series (TEMPHELPS, as published, ALFRED) ran −2.33% YoY [Jan, pub 2/18] and −3.38% [Feb, pub 3/6] while LAB-01 carried 'below −6%' at 85% and a dashboard said −12% with no source; LAB-01 failed 6/2. KELYA's own weakness was real. LABOR's construction point, TERRY's to judge: check a single-name put that rides a macro thesis against the canonical industry series at entry. Noted for card writing; no rule added (no rule changes in this session). |
| TRY-WAL-ROLL70 (line 534) | WAL (received 2026-11-26, recorded 2026-11-27 12:3x EST) | **WRONG for its window (9/2 to the Dec-18 expiry; time stop 12/04)** | Every credit carrier resolved against the bear: Q3 NCO 30 bp (8-K acc 0001628280-26-066286; 10-Q acc 0001628280-26-068599) < 40, WAL-02 RESOLVED-INVALIDATED; office classified $272.75M < $500M, WAL-01 RESOLVED-INVALIDATED (10/30); DP2 DISCONFIRM final 10/21; MI3 19.81% < 25% (11/04); Bear-medium 16% to 12%, EV $76.60 (v2.5 10/30). Residual cautions below any confirm rule (OREO 22 to 27; special mention $316M to $397M; hotel franchise criticized $75M to $185M). The $99M life-science loan appraisal UNRESOLVED, registered WAL-07 (by 2027-03-01), cannot change this window. Price not graded (WAL $70.76 [11/25], no filing behind the fall, KB-WAL-299). REGINALD's UNRESOLVED (price leg to 12/18) stands beside it as REGINALD's share. |
| WAL Sep-18 $70P + $67.5P (line 391) | WAL (received 2026-11-26, recorded 2026-11-27 12:3x EST), as successor owner of REGINALD's thesis | **WRONG for its window (to the 9/18 expiry)** | Q2 print did not confirm on the frozen Q2 frame (KB-WAL-111): office classified ~$316M from $407M; Q2 NCO 37 bp < 40; Bear-medium 25% to 16% (v2.3 7/25); MI3 21.20% < 25% (8/7), Bear-fast 10% to 2% (v2.4 8/20). Bear-alive facts below any confirm rule: the $99M loan to nonaccrual, $0 charged off; CRE NOO gross charge-off five-quarter high $32.0M; NDFI 25.9% of loans (exposure, not stress). Agrees with REGINALD's WRONG. |
| IDEA-ORCL-PUTSPREAD-OCT23 (2026-11-20, line 605) | PROME, ELLISON theme (received 2026-11-27 12:43 ET, recorded 12:4x EST) | **MIXED for the card's window (10/23 to 11/20)** | Direction RIGHT: ORCL 126.16 [10/23] to 101.19 [11/20], −19.8%, the window's low close, under the 115 long strike. Mechanism NOT CONFIRMED: every DTCC 5Y read on file sat at or under 314 [10/22] (293 [10/30], 305 [11/5], ~295 [11/12]); none after 11/12, so 11/13–11/20 is UNKNOWN; the gap closed from the equity side, the counter-case the card named in § 7. Attribution PARTLY: QQQ −13.6% over the same closes; ORCL also traded 144.54 [10/28], +14.6% against the thesis first. PROME's lesson for the theme: the next statement should say which side it expects to move. |

**TERRY's note (one line, not a re-grade):** three of the nine grades (PUTWALL ×2, VIXCS) turn on the same point — negative dealer gamma was present each time and never supplied the move by itself; it is a condition on move size, not a direction. That is the reason the 11/21 red-line read is NO CARD (`research/2026-11-21_red-line-close-read/NOTE.md` §1). **Tags:** none; recorded.

## 2026-12-16 — IDEA-KRE-FOLLOW-DEC11 KRE Jan-15-2027 62/58P, two ×1 orders (WQ-900 F) — **VOID 12/15 16:15 ET by its own line, then DROPPED by Will (WQ-921 B, 12/15 17:22 ET). Never entered on our records, $0.**

**Record:** approved NOT-FIRED 12/12 (order 1 ≤ $1.05, green, KRE $61.00 to $64.50; order 2 ≤ $1.45, KRE $60.00 to $61.99, through 12/31). Void line: a bank, credit or funding event named by REGINALD or LIQUID. Written 2026-12-16 10:32 EST, TERRY (PROME prome-737 wake).

| Leg | Grade |
|---|---|
| Thesis (owners: KREW direction, REGINALD credit) | Not graded here. Tape only: KRE $62.54 [12/11] → $61.55 [12/14] → $60.24 [12/15] (vendor closes, card § 9b); the direction the card followed kept moving its way while no order existed |
| Trigger | Order 1: never eligible (the one green-session read, 09:51 ET 12/14, natural debit $1.31 against $1.05). Order 2: NOT ESTABLISHED as eligible on 12/15 (green 09:30 to 09:38 ET with no option quote readable) |
| Void | Fired 16:15 ET 12/15 by the letter (REGINALD named Huntington; it calls its own evidence weak). Graded by the letter, not re-litigated (durable finding 12) |
| Structure | Not tested |

**Lesson:** a void keyed on "an event named by another desk" fires on that desk's naming threshold, which this desk does not control; the question of what counts as an event is with Will, not ruled. Recorded, no rule changed. **Tags:** none; recorded.

## 2026-12-18 — IDEA-QQQ-BOUNCEPUT-DEC08 QQQ Jan-15-2027 650/635P ×1 — **VOID before a fill at the 12/18 close ($677.90 against the 672.16 line). Never entered on our records, $0.**

**Record:** approved by Will 12/08, limit $4.85. Written 2026-12-18 16:20 EST, TERRY (PROME prome-f62 after-close leg).

| Leg | Grade |
|---|---|
| Thesis (a bounce that fades) | Wrong through 12/18 on price: QQQ went up through the void line. QUBE had retired its lower lean on 12/17; the rest was Will's own view. No owner grade asked |
| Trigger | Met once, at the 12/09 close; the one order window, 12/10, passed with the best read $5.09 worst case against the $4.85 cap |
| Void | Fired by the letter, one vendor |
| Structure | Not tested. For scale only: the same spread screened $2.17 worst case after the 12/18 close, so a fill at the cap would be down about $268 (indicative, after-close quotes) |

**Lesson:** the price cap kept this card out of a losing entry by $0.24 on one observed morning. One case; no rule changed. **Tags:** none; recorded.
