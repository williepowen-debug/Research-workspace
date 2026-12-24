# CASUALTY RATCHET — the instrument that replaces retired D-indicator #5

**Built:** 2026-09-08 ~23:3x ET. **Approved:** Will 2026-08-17 (spec batch item ①), as the replacement for D-indicator #5 (*"a SECOND fatality"*), which was **retired as written on 2026-08-10** because it was already satisfied at registration (the Mombasa B seafarer, 7/14, preceded the Kuwait worker, 7/30). **22 days late** — LESSONS FAL-08 is the post-mortem; three live demands arrived in the interval (Tihamah 8/11, Sirik 9/1-9/6, the 73 Saudi injured 9/8). **Owner:** FALCON. **Ledger:** `domain/casualties/CASUALTIES.tsv`. **Registered as:** `VX-FALCON-CASUALTY-01` (an INDICATOR feeding `EXIT_PROTOCOL.md` §3 #5 — NOT a mark trip; the only casualty event that moves a mark is the D→85 rung's trigger (d), a US service member killed on/after 2026-09-08, which this instrument feeds and does not duplicate).

## 1. Why a rate and a class, not an ordinal
*"A second fatality"* failed because an ordinal has no memory: it was true before it was written, and it can only ever be re-cut to "a third." The mechanism the tell was written for is real — **a casualty is what converts an intercepted-salvo exchange into a casualty-driven one** — but it has two faces: **WHO** died (a US soldier moves Washington; a GCC civilian moves Riyadh/Kuwait; an Iranian civilian killed by a US munition moves Tehran — Qalibaf's *"the era of proportionate responses has come to an end"* came after Sirik) and **HOW FAST** the count is growing. So the instrument carries a **class-step** and a **rate-step**, both computable from the ledger, neither re-derivable by hand.

## 2. Bands (STRICT: level · instrument · window · revision)
| Band | Condition | Instrument / window |
|---|---|---|
| 🔴 **RED — CLASS-STEP** | First CONFIRMED fatality in the post-MOU cycle (2026-06-27 →) in a class with NONE since 6/27: **MILITARY_US** [= D→85 trigger (d), on/after 9/8], **MILITARY_GCC**, **MILITARY_COALITION**. ⚖️ **RULED 2026-10-14 22:18 ET (Will, WQ-434, verbatim "Approve 434"; record `PROME/proposals/2026-10-14_wq434-RULED.md`): the MILITARY_US class-step is ANCHORED TO 9/8** — deaths before 9/8 (incl. 2 US KIA, Jordan, 7/17) sit before the anchor; no band or threshold moved | `CASUALTIES.tsv`, class column; graded at each session |
| 🔴 **RED — RATE-STEP** | Rolling 30-day confirmed-killed (all in-scope classes) **≥ 2× the preceding 30 days AND ≥ 5** | `CASUALTIES.tsv` killed column; two adjacent 30-day windows ending at the session date |
| 🟠 **ORANGE** | (i) rolling 30-day confirmed-injured ≥ 2× prior AND ≥ 20; **or** (ii) a mass-casualty event (≥ 5 killed) attributed to a US munition by a named third-party assessment with no official finding (the Sirik band) | same ledger |
| 🟡 **YELLOW** | Any new confirmed fatality in a class already hit since 6/27 | same |
| 🟢 **GREEN** | 30 days with zero confirmed killed in scope | same |
**Revision policy:** bands change only through PROME to Will with the ledger evidence; the ledger itself is append-only (corrections as new rows with pointers). **Scope exclusions (registered):** Iranian military/IRGC combatants; Israel-front casualties (HAWK's); claim-only counts from Iranian or Houthi media without a second route.

## 3. Current computed grade — 2026-12-24

**RED on the rate-step, unchanged.** 30 days 11/25-12/24: 8 killed, 45 injured; prior 30 days 10/26-11/24: 3 killed, 22 injured (killed 2.7 times). AL TARF adds 3 injured and 2 missing, no confirmed death (CAS-054); if both missing are confirmed dead it is 10 against 3. Class-step NOT MET. KB-FALCON-784.

**Prior grade 2026-12-23:**

**RED on the rate-step, unchanged.** 30 days 11/24-12/23: 8 killed, 53 injured; prior 30 days 10/25-11/23: 3 killed, 13 injured. Al Shamal: no casualties. Class-step NOT MET. KB-FALCON-776.

**Prior grade 2026-12-22:**

**RED on the rate-step.** 30 days 11/23-12/22: 8 killed, 53 injured; prior 30 days 10/24-11/22: 3 killed, 13 injured. Killed 2.7 times (line 2.0) and at least 5. Class-step NOT MET. Three of the eight are MULBERRY crew first listed as missing (IMO, as at 21 December). Moves no mark. Unknown cells excluded. KB-FALCON-759.

**Prior grade 2026-12-18:**

**ORANGE** on limb (i), narrowly. 30 days 11/19-12/18: 4 killed, 51 injured; prior 30 days 10/20-11/18: 6 killed, 23 injured (2.2 times, line 2.0). Rate-step NOT MET, class-step NOT MET (no US hostile death on or after 9/8 found). Unknown cells excluded. KB-FALCON-737.

**Prior grade 2026-12-15:**

**ORANGE** on limb (i). 30 days 11/16-12/15: 4 killed, 59 injured; prior 30 days 10/17-11/15: 6 killed, 13 injured. Rate-step NOT MET, class-step NOT MET. Unknown cells and the sensitivity are in KB-FALCON-704.

**Prior grade 2026-11-04:**

From CASUALTIES.tsv, recomputed 2026-11-06: recorded confirmed killed October 8–November 6 = 23 versus 5 September 8–October 7, RED rate-step stays lit. CAS-2026-026 (10/10) is 12 of the 23, so the multiple is not a stable figure. Unknown casualty cells are excluded. CAS-2026-038 (VELOS SAPPHIRE) now counts 1 killed, IMO as at 11/6.

Prior, 11/04: 25 October 6–November 4 versus 2 September 6–October 5.

**Prior grade 2026-10-26:**

From CASUALTIES.tsv: recorded confirmed killed September 27–October 26 = 24 versus 7 August 28–September 26 (3.43x), RED rate-step remains lit. Unknown casualty cells are excluded, so this is the confirmed recorded count, not complete theater mortality. CAS-036 adds 2 October 25 civilian debris injuries, with killed/missing UNKNOWN. Injury totals are incomplete (current recorded numeric 388, prior numeric 82 plus approximately 70 and other unknown cells); no fresh firm ratio or ORANGE comparison claimed. No newly confirmed military-class fatality recovered; the class-step letter remains §2 under WQ-434. Prior computed view retained verbatim in domain/sources/CASUALTY_RATCHET_section3_before_2026-10-26.md.

## 4. The 8/10 standing correction — folded here from STATUS (its permanent home)
On 7/30 the desk published that the Kuwait worker killed 2026-07-30 was *"the exchange's first fatality"* and built the ratchet argument on it. **False.** On 2026-07-14 (local) ADNOC L&S VLCCs Al Bahyah and Mombasa B were struck by Iranian cruise missiles in the Strait of Hormuz; one Indian seafarer was killed aboard Mombasa B and eight were injured (four seriously); neither sank — verified at the operator's own release (adnocls.ae 7/14) plus The National, Gulf News, Khaleej Times and Insurance Journal. And that correction was itself incomplete: `KB-FALCON-023` already showed **two confirmed deaths standing before 7/12** and a third (GFS Galaxy's engineer, body recovered by the Omani Navy 7/14). **Cause:** the casualty axis was graded off strike-ledger and land-target reporting; mariner deaths live in the vessel-incident stream that the facilities-scoped instruments exclude by construction. **Fix:** this ledger. `KB-FALCON-086`.

## 4b. 🔴 CORRECTION 2026-10-14 — the class-step baseline below is FALSE (self-catch; KB-FALCON-294, CAS-2026-032)
CENTCOM confirmed **two US service members KILLED (one missing, four hospitalized) in an Iranian missile-and-drone attack on a base in Jordan on 2026-07-17**. §5's *"ZERO US or GCC-military deaths in the post-MOU cycle"* and §3's *"no US … death since 6/27"* are therefore wrong; the ledger lacked the row (backfilled as CAS-2026-032). **Consequence for §2:** the MILITARY_US class-step as worded (*"first … fatality … in a class with NONE since 6/27"*) was consumed on 7/17, before registration — unless the bracket *"[= D→85 trigger (d), on/after 9/8]"* re-anchors it to 9/8. **The letter is AMBIGUOUS; routed to PROME → Will 2026-10-14 (bands change only that way). Interim grading, chosen to fail loud: a US service member killed on/after 2026-09-08 = 🔴 RED CLASS-STEP.** The 10/14 rate-step grade is unaffected (7/17 is outside both windows). ⟶ ✅ **RULED B — 2026-10-14 22:18 ET (Will, WQ-434, verbatim "Approve 434"; record `PROME/proposals/2026-10-14_wq434-RULED.md`): the class-step is anchored to 9/8.** §2 carries the ruling; §3 and §5's base-rate sentences were rewritten the same evening, each quoting the false original inline.

## 5. Base rate — the acute phase, for scale
March (acute phase): 7 US service members killed and 140 wounded by 3/11 (`KB-HAWK-067`), 6 of them in one drone strike inside Port Shuaiba (CAS-001); civilian and coalition casualties across the GCC and Iraq. **No US or GCC-military death on/after 9/8 (last: 2 US KIA, Jordan, 7/17)** — 36 days at 10/14 since the anchor, 89 since the last US combat deaths *[rewritten 2026-10-14 per WQ-434; the original claimed "ZERO US or GCC-military deaths in 74 days" of the post-MOU cycle, which was FALSE]*. Since 7/17 every salvo at US forces has been intercepted or evaded (8 Marines INJURED 9/14, none killed). **That is the class-step's base rate, and it is why trigger (d) was a rung trigger:** a single confirmed US death on/after 9/8 would be a step change, not an increment.

## 6. Cadence
Recompute §3's two windows at every FULL session (the ledger is the instrument; prose is never the source). A new row = a new KB row + this file's §3 refreshed. Boot has no reader for this file — `STATUS.md`'s tells list #5 and `VX-FALCON-CASUALTY-01` are where a session sees it.
