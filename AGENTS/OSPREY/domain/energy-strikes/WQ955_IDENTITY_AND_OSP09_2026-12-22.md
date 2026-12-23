# WQ-955 and OSP-09: two separate questions (2026-12-22, evening ET)

Will, 2026-12-22 about 21:59 ET: not ruling A or B as drafted. This replaces my memo of 12/22 on this point. No ledger row, score, forecast or charter word is changed here.

## 1. OSP-09 is decided by its own registered terms

Registered 2026-11-06 (commit `f4414148c`); resolver unchanged since. It has three outcomes:

| Outcome | What it needs | Present evidence, 12/22 |
|---|---|---|
| CONFIRMED | A 14-day run at the ledger, after the full registered sweep | Not met. Ryazan 12/17 stands as a ledger row, and the sweep is incomplete |
| FAILED | Every 14-day span holds a refinery-class row "confirmed by a Russian official or two independent outlets" | Not met for 12/04–12/17 |
| NO-VERDICT | A run depends on an event whose date or class is unresolved at grading | **Where the evidence points now** |

**The 12/04–12/17 span.** TANECO 12/03 is the row before it. Three events fall inside:

| Event | Ledger | Does it confirm a refinery hit under OSP-09? |
|---|---|---|
| Tyumen 12/07 | Attempt, not counted | No. The governor names only "industrial facilities"; refinery identity is Astra witnesses only |
| Perm 12/14 | Not counted | No. Ukraine's General Staff only; the governor reports damage to homes |
| Ryazan 12/17 | Counted | No. The General Staff names the plant; the governor names none; Astra calls it possible |

Outlets that repeat the General Staff are one source, so they are not "two independent outlets" on my reading. That reading is a judgement about frozen words, stated before the grade so PROME can check it.

**TANECO matters too, which I had not said.** If TANECO 12/03 is itself unconfirmed, the span 11/29–12/12 also has no confirmed row except possibly Tyumen. So, for the spans after 11/28, FAILED needs either:
- TANECO confirmed **and** Perm or Ryazan confirmed; or
- a refinery hit at Tyumen 12/07 confirmed.

FAILED also needs the confirmed-row check on every span from 11/07 to 11/28. I have not re-tested those rows.

**What would produce CONFIRMED:** the full sweep, plus evidence that settles Perm and Ryazan as not refinery hits and leaves no other. Weak confirmation alone does not do that. After Ilsky 12/18–19, no new run can finish by 12/31.

**Corrections to my earlier statements**
- "B would very likely score OSP-09 a hit" was wrong. Dropping Ryazan by rule leaves its class unresolved, which is NO-VERDICT.
- "About 5%" was my unscored chance of CONFIRMED. It read as if the other 95% were FAILED. I withdraw it. The registered 30% stands.
- WQ-955 is therefore not needed to grade OSP-09.

## 2. The identity rule I propose for refinery strikes

The card's "an official source or an independent source" was a mis-statement. It is weaker than the condensate rule, and Ukraine's General Staff is itself official. Proposed text:

> **A refinery strike counts for the Channel 1 clocks when the plant's identity is confirmed by (a) a Russian official or the plant's operator, or (b) two independent identification chains.**
> **(a)** The statement must name the plant, or give a location or description that fits only that plant. "An industrial facility" or "an enterprise in the district" does not.
> **(b)** A chain is one original observation that places the hit at that plant. Two chains are independent when neither relies on the other.
> - All Ukrainian state bodies together are at most ONE chain.
> - Each of these can be one: footage geolocated to the plant by a named analyst or outlet; satellite imagery showing new damage there; a heat detection inside the plant's boundary after the strike time, with no similar heat on the nights before; industry sources telling a news agency about damage or a halt at that plant.
> - These are not chains: a repeat or translation of another source's claim; a "possible" or "preliminary" identification; a flash or smoke not placed at the plant; residents' accounts alone; a deleted post.
> - Imagery that cannot separate two strikes confirms the plant, not the date. The date then needs its own source.
> **If neither is met, the event is rowed UNRESOLVED.** It resets no clock, and the row says "not confirmed", never "no strike".

**When officials withhold names or there is no imagery**
1. Silence, cloud or missing imagery is recorded as missing. It counts neither for nor against a strike.
2. The event is re-read about 5 days and about 14 days later. NASA heat data is pulled within 7 days, because it is then deleted.
3. STATUS shows both clocks: counted events only, and with unresolved events included.
4. A step-down or kill waits until every unresolved event inside its window has had the 5-day re-read. After that it may proceed, naming the unresolved events.
5. If confirmation arrives later, the row counts from the **event** date. Any step-down that would not have passed is reversed.

**Direction:** stricter counting makes the refinery score of 5 easier to leave, which goes against this desk. Step 4 pulls slightly the other way.

## 3. Diagnostic on six rows (no row is rewritten)

| Row | Evidence and where it comes from | Test | Still uncertain | Clock effect if the test had applied |
|---|---|---|---|---|
| **Slavyansk ECO 11/26** | Operator statement carried by Reuters: crude unit significantly damaged. Ukrainian military intelligence claim | **Met (a)** | Plant was already stopped since September | None |
| **Novoshakhtinsk 11/28** | Ukraine's Defence Ministry and SBU (one chain). Astra places the fire at the tanks. Planet images 11/16 and 12/02, published by a Radio Liberty journalist: tank farm nearly destroyed | **Met (b)** | Images also span the 11/23 strike, so the date rests on the ministry and Astra | None |
| **TANECO 12/03** | General Staff names unit AVT-9 and a tank. Mayor and regional press service confirm industrial-zone damage, no plant named. Exilenova+ says "preliminarily". Astra carries residents and a deleted local post | **Not met** | Three neighbouring plants were cleared of staff; no imagery found | Anchor would have stayed 11/28 |
| **Perm 12/14** | General Staff only, repeated 12/21. Governor: attack repelled, homes damaged | **Not met** | A "plant stopped" report links to a different event | None; already uncounted |
| **Ryazan 12/17** | General Staff names AVT-1 and AVT-4. Governor confirms an industrial fire, no plant. Astra: "possible". Militarnyi cannot place the second flash | **Not met** | A rail substation was hit the same night. No imagery; the satellite heat passes predate the strike or were clouded | Would not have reset the clock |
| **Ilsky 12/19** | General Staff. Regional HQ: fire at an unnamed local enterprise. Astra names the plant. Radio Liberty imagery: at least two tanks destroyed. NASA heat 22:35 and 23:35 UTC 12/18 | **Met (b)** | Image date not stated | None; this is the current anchor |

"Not met" means not confirmed. It is not evidence that nothing was hit. My 12/04 note (KB-354) said TANECO had two chains; under this wording one of them is only "preliminary".

**Combined effect.** With TANECO, Perm and Ryazan all unresolved, leg A would have run from Novoshakhtinsk 11/28 and reached 14 days on 12/12. The score would still be 5, because the capacity half of the step-down was not met (S&P above 60% offline; the line is below 40%). From 12/19 the count restarts at Ilsky under every version: earliest **2027-01-02** (01-01 if dated 12/18).

## 4. Corrected decision wording for PROME

> **WQ-955. From now on, what must confirm which refinery was hit before a strike counts toward OSPREY's refinery clocks?**
> - **A (OSPREY recommends):** from the ruling date, require a Russian official or the operator naming the plant, or two independent identification chains, as written in section 2. Unconfirmed strikes are listed as UNRESOLVED and reset no clock. Earlier rows stay as recorded.
> - **B:** the same rule, and OSPREY also re-labels earlier rows that fail it. On present evidence that is TANECO 12/03 and Ryazan 12/17; rows before 11/26 have not been tested.
> - **C:** no identity rule. OSPREY keeps deciding case by case.
>
> **No answer:** current practice continues (C).
> **What it changes:** only future clock resets. The score stays 5 and the earliest step-down stays 2027-01-02 under A, B or C, unless there is a new strike.
> **What it does not decide:** OSP-09. That forecast is graded on or after 2027-01-04 under its own 11/06 terms, which already require confirmation for FAILED and give NO-VERDICT when an event stays unresolved.
> **Timing:** useful before 2027-01-02, the next step-down test. No money, no trade.
