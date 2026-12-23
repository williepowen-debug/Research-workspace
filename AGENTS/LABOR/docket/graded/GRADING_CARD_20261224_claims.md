# 🔒 FROZEN GRADING CARD — Initial Claims w/e Dec 19, 2026

**Print:** **Thu 2026-12-24, 08:30 ET** — initial claims w/e **Dec 19** (+ continuing claims w/e **Dec 12**). ⚠️ **Release day: FRED's release calendar lists 2026-12-24 (read 12/17 12:54 ET); no DOL holiday notice read.** Christmas Eve: the report could move to Wed 12/23, as it did before Thanksgiving (Wed 11/25). Check from 08:30 Wed 12/23. **If no release posts, the card is graded UNKNOWN, never as a band, and rolls forward unchanged.**
**Frozen:** 2026-12-17 (stamp on the commit), in the session that graded the 12/17 card (C2a recurring-print trigger) — 7 days ahead. PROME wake prome-8fb (D:L1586).
**Built from:** `docket/TEMPLATE_claims_card.md` + `docket/graded/GRADING_CARD_20261217_claims.md`. **§1 · §3 · §4 · §5a–§5d REGENERATED from the 12/17 as-published window; §2 · §6 · §7 bands carried (no STATUS band changed on 12/17).**
**Why a card is owed:** multi-loaded — **T-01, T-02, vector 13 (band C re-escalation + R13-c return), Kill B (count under two readings, with Will)**, plus CARL's kill-rule leg 1.

> 🔴 **Score-moving axes: §2 bands C/D/E, §5a T-01, §5d R13-c** (the higher v13 assignment governs; R13-c never lowers a score). §5b and §5c are **record-only**.
> ⚠️ **`R` is 191,000** (w/e Nov 21). The retained trio is `181,000 + 195,000 + 181,000 = 557,000`: **any print up to 190,000 lowers the MA.**

---

## §1 — INPUTS FROZEN AT CURRENT VINTAGE *(REGENERATED from the DOL release of 2026-12-17 08:30 ET — AS-PUBLISHED vintage)*

| Series | Value | Obs week | Source |
|---|---|---|---|
| Initial claims, latest (`W4`) | **181,000** | w/e 2026-12-12 | DOL/ETA advance release 2026-12-17 [CONF] (sha256 `b48a5987a37ac248`); FRED ICSA agrees |
| 4-week window `W1/W2/W3/W4` | **191,000 / 181,000 / 195,000 / 181,000** | w/e Nov 21 · Nov 28 · Dec 5 · Dec 12 | DOL 2026-12-17 (w/e Dec 5 revised 193,000 → 195,000); FRED ICSA agrees |
| 4-week MA (`MA_cur`) | **187,000** | w/e 2026-12-12 | DOL 2026-12-17; FRED IC4WSA agrees |
| Continuing claims (`CC_cur`) | **1,683,000** | w/e 2026-12-05 | DOL 2026-12-17 (w/e Nov 28 revised 1,661,000 → 1,653,000); FRED CCSA agrees |
| Kill B (`n_kb`) | **2 of 5** with no reset · **1 of 5** with a reset | — | graded 12/17; which applies is with Will (12/17 memo) |
| v13 `<200,000` run (record-only) | **4** (191,000; 181,000; 195,000; 181,000) · v13 at floor 1 | — | graded 12/17 |
| v7 CC `<1,750,000` run (record-only) | **4** (1,686,000; 1,712,000; 1,653,000; 1,683,000) · v7 at floor 1 | — | graded 12/17 |

**Reconciliation (division written):** `(191,000 + 181,000 + 195,000 + 181,000) / 4 = 748,000 / 4 = 187,000` ✅ **equals the published MA exactly.**
**Vintage note:** expect `W4` (181,000) to revise at the next print; it is an advance figure with six estimated states.

---

## §2 — PRE-COMMITTED BANDS *(carried)*

<!-- partition-axis: column="Initial claims, single print" -->
| Band | Initial claims, single print | Pre-committed assignment |
|---|---|---|
| **A** | ≤ 185,000 | **Kill B leg** — 2 → 3 of 5 with no reset, 1 → 2 of 5 with a reset. If Will has ruled the reset rule before the print, apply his ruling; otherwise record both and choose neither. Kill B cannot fire on this print under either |
| **B** | 186,000 – 229,000 | **NO ACTION** (drift band, `<230,000`). Under the reset reading the Kill B count returns to 0 |
| **C** | 230,000 – 250,000 | **Accelerating** — vector 13: 1 → **3** (KEY THRESHOLDS letter "230–250K accelerating (v13 → 3)") |
| **D** | 251,000 – 300,000 | **ARM T-01 provisional** (confirm on a 2nd consecutive `>250,000`) |
| **E** | ≥ 301,000 | 🔴 **T-02 FIRE** → REGINALD (all ORANGE→RED) + HENRY |

**Distances from the 181,000 base:** T-01 `250,000 − 187,000 = 63,000` on the MA basis; T-02 `300,000 − 181,000 = 119,000` to the bar; band C's floor is `230,000 − 181,000 = 49,000` away; a repeat print is already in band A by `185,000 − 181,000 = 4,000`.

---

## §3 — 🔴 THE MECHANICAL TERM, PRE-COMPUTED *(REGENERATED)*

Rolling off: **w/e Nov 21 = 191,000** (`R = 191,000`).

`MA_next(X) = (181,000 + 195,000 + 181,000 + X)/4 = (557,000 + X)/4` ⚠️ **[VINTAGE-DEPENDENT — moves if ANY retained week revises]**
**`ΔMA(X) = (557,000 + X)/4 − 748,000/4 = (X − 191,000)/4`** ✅ **[depends only on `R`; measured against the REVISED prior MA]**

`R = 191,000` lies inside band B: prints 186,000–190,000 lower the MA, 191,000 leaves it unchanged, 192,000–229,000 raise it. Bands C, D, E lie wholly above `R` (MA rises); band A wholly below (MA falls).

| Worked point (not a band) | `X` | `MA_next` ⚠️ | `ΔMA` ✅ |
|---|---|---|---|
| 181,000 repeat | 181,000 | `738,000/4 = 184,500` | −2,500 |
| Kill-B edge | 185,000 | `742,000/4 = 185,500` | −1,500 |
| **Zero-change point** | 191,000 | `748,000/4 = 187,000` | **0** |
| Accelerating edge | 230,000 | `787,000/4 = 196,750` | +9,750 |
| T-02 edge | 301,000 | `858,000/4 = 214,500` | +27,500 |

🔴 **READING RULE (carried, conditional form):** I describe the MA move only from the **as-published** MA and the regenerated `ΔMA`, never from this table's `MA_next` column (L-31). **12/17 check of the rule:** card `ΔMA(181,000) = (181,000 − 202,000)/4 = −5,250` = DOL's "decrease of 5,250" exactly, while the card's `MA_next` inputs had moved (565,000 → 567,000).

---

## §4 — WHAT THIS PRINT DOES **NOT** DO *(regenerated)*

- A single weekly print is a realization gauge, not a demand-vs-supply discriminator. **A benign print is not a tightness finding.** Rate path → BOND, HENRY, ORACLE.
- 🔴 **REVISION JITTER (L-02), FOUR quantities regenerated BEFORE reading the level:** ① `ΔMA` · ② `MA_next` column · ③ §5a bound · ④ §5d's 52-week MA minimum. The §2 BANDS key on fixed levels.
- 🔴 **STATE FILING SYSTEMS, THE MIRROR IMAGE (pre-committed 12/13, sized 12/17).** Two effects work against each other in w/e Dec 19, and the bands grade the headline as printed whichever wins:
  - **Up:** claims held back in w/e Dec 12 can arrive backdated. The largest measured hole was Texas: `12,351 − 7,309 = 5,042` NSA, `5,042 / 1.1524 = 4,376` SA; all nine AP-named states 5,463 SA. Texas returning to normal **and** filing the backlog in one week would add about `2 × 4,376 = 8,752` to a print like 12/17's. **A rise of that size is not a layoff signal until the outage states' counts are back at their comparable weeks.**
  - **Down:** Social Security suspended its identity-check links to state systems on Sat 12/12 (CYPHER 12/15); this is the first full week under it. Size UNKNOWN.
  - **Read first, in this order:** DOL's text for an outage note · which states are starred as estimates · the nine states against their comparable week (w/e 2025-12-20, NSA, FRED): MD 2,674 · KS 1,582 · NJ 14,495 · WI 5,395 · MO 5,769 · PA 15,843 · SC 2,800 · SD 397 · TX 16,723 = **65,678, `65,678 / 264,566 = 24.8%`** of the national week. Compare **advance with advance** (DOL 12/17: nine states 39,234; Texas 7,309), not advance with revised.
  - **No attribution in either direction** without those state figures. If a state is starred, name it on the grade.
- ⚠️ **Third week after a late Thanksgiving:** on FRED's current vintage it FELL in all four years read (2015 −8K, 2019 −6K, 2024 −3K, 2025 −9K; n = 4, revised data). Another band-A print is the ordinary seasonal shape, and it would be graded as printed.
- ⚠️ **Dated WARN cohorts in this week:** none known in a qualifying size. Boeing: 835 Washington notices, about 2,500 in all (titles only), effective about 60 days after notice. **Stellantis idles nine North American sites for one to eight weeks, mostly from Jan 4** (CNBC 12/14 via WALTER): temporary layoffs can file claims, first in w/e Jan 9 (print about 1/14); no worker count found. Not in this print.
- ⚠️ **A streak is not a de-escalation.** §5b/§5c counts move no score.

---

## §5a — 🔴 T-01 ON THE **MA BASIS** — re-solved

`X > 1,000,000 − (W2+W3+W4) = 1,000,000 − 557,000` ⇒ **`X > 443,000`.** `443,000 → MA 250,000` (does **not** fire) · `444,000 → MA 250,250` (**fires**). ⚠️ Void the moment the window revises — re-solve at the print.

<!-- partition-axis: column="Initial claims, single print (T-01 MA axis)" -->
| T01 | Initial claims, single print (T-01 MA axis) | Pre-committed assignment |
|---|---|---|
| **T01-a** | ≤ 443,000 | MA ≤ 250,000 ⇒ **T-01 does NOT fire.** Bound re-solved at the print |
| **T01-b** | ≥ 444,000 | 🔴 **T-01 FIRES on the MA basis** → CARL + REGINALD, in addition to band E's T-02 |

## §5b — VECTOR-13 `<200,000` RUN — **record-only** (v13 at floor 1)

<!-- partition-axis: column="Initial claims, single print (vector-13 axis)" -->
| V13 | Initial claims, single print (vector-13 axis) | Pre-committed assignment |
|---|---|---|
| **V13-a** | ≤ 199,000 | run **4 → 5** if the trailing week (w/e Dec 12) is still `<200,000` on its revision, else restarts at 1 — **record only; no score change** |
| **V13-b** | ≥ 200,000 | run **resets to 0** — **record only; no score change.** Only band C (→ 3), §5d R13-c (→ 2) or T-01/T-02 move v13 |

## §5c — CONTINUING CLAIMS, w/e Dec 12 — v7 run **record-only** (v7 at floor 1)

Current **1,683,000** [w/e Dec 5]; `1,750,000 − 1,683,000 = 67,000` inside the line. ⚠️ w/e Dec 12 is the first continued-claims week inside the outages: people who could not certify are missing from the count, and Texas had already fallen 136,040 → 107,574 in w/e Dec 5. A low CC carries that note; nothing is attributed.

<!-- partition-axis: column="Continuing claims" -->
| Band | Continuing claims | Assignment |
|---|---|---|
| **CC-1** | < 1,750,000 | run **4 → 5** if w/e Dec 5 is still `<1,750,000` on its revision, else restarts at 1 — **record only; no score change** |
| **CC-2** | ≥ 1,750,000 | run **resets to 0** — **record only; no score change.** No v7 return letter exists (DECIDED 10/21, KB-LAB-218) |

⚠️ CC is a cost/duration gauge, not early warning.

## §5d — v13 RETURN LETTER R13-c *(adopted 10/21, KB-LAB-218; REGENERATED)*

`rel = MA_published(w/e Dec 19) / min(published 4-week MA over the 52 weeks before w/e Dec 19)` — **recompute the minimum on the vintage at grade time.** Illustration on the 12/17 vintage: min **187,000 (w/e Dec 12)** ⇒ bar `1.15 × 187,000 = 215,050` ⇒ needs `(557,000 + X)/4 ≥ 215,050` ⇒ `X ≥ 860,200 − 557,000 = 303,200`, i.e. **`X ≥ 304,000`** on DOL's whole-thousand grid (inside band E).

| R13 | rel (formula axis — the level is an illustration, L-27) | Pre-committed assignment |
|---|---|---|
| **R13-a** | rel ≥ 1.15 | **v13 1 → 2.** If §2 bands C/D/E also fire, the HIGHER v13 assignment governs; R13-c never lowers a score |
| **R13-b** | rel < 1.15 | no action |

---

## §6 — MECHANISM vs THRESHOLD — **no prediction resolves or is registered on this card.** Every band is a threshold/counter call.

## §7 — ROUTING *(carried)*

| Outcome | Route | Priority |
|---|---|---|
| Band E | **WALTER** → REGINALD (all ORANGE→RED), HENRY — + CARL if ≥ §5a bound | 🔴 |
| Band D | **WALTER** → CARL, REGINALD | 🟠 |
| Band C (v13 1 → 3) | STATUS score + NEXUS brief; **direct 🟡 note to CARL** (its kill-rule leg 1 reads claims) | 🟡 |
| R13-c alone (v13 1 → 2) | STATUS score + NEXUS brief, no packet (watch-level move) | — |
| Bands A / B | STATUS only | — |
| §5b / §5c run changes | STATUS only — record, not a signal | — |
| No release | STATUS calendar UNKNOWN; card rolls forward | — |

---

## §8 — CHECKER SCOPE AT FREEZE (BD-31)

🧾 **Checker receipt at freeze (2026-12-17 12:58 ET, `card_partition_check.py`, rc 2):** `GRADING_CARD_20261224_claims.md: 7 band table(s) — 1 verified, 6 unverified, 0 with defects` · `[✓] table 2: VERIFIED — axis 'Initial claims, single print', 5 bands, precision 1,000, bounds as written`. Tables 1 and 3 are §1's inputs and §3's worked points, not band tables; tables 4–7 hand-proved below (BD-31 one-declaration limit; same receipt as the prior three cards). ⛔ `UNVERIFIED` is not a pass; **freeze authorized on `0 defects` + the hand proof.** Arithmetic asserted in python at freeze (trio, MA, worked points, T-01 bound, R13-c bar).

| Table | Complement holds because |
|---|---|
| §5a T-01 | `≤ 443,000` / `≥ 444,000` — whole-thousand grid only; `443,000 → MA (557,000 + 443,000)/4 = 250,000` is not `> 250,000` |
| §5b v13 | `≤ 199,000` / `≥ 200,000` — exhaustive on DOL's whole-thousand grid only |
| §5c CC | `< 1,750,000` / `≥ 1,750,000` — true complement at any precision |
| §5d R13-c | `rel ≥ 1.15` / `rel < 1.15` — true complement at any precision |

## §9 — GRADE (write at the print off this frozen card — never re-read a band)

*Blank until print. Order: ① read §4's state-systems block · ② regenerate the four §4 quantities on the as-published vintage · ③ grade §2 · §5a · §5b · §5c · §5d separately · ④ write into `STATUS.md` · ⑤ `git mv` to `docket/graded/` and build the next card the same session (w/e Dec 26, Thu 12/31 on FRED's calendar). If no release posts: grade UNKNOWN and roll this card forward.*

**Graded 2026-12-23 10:48 ET (`date`), LABOR, PROME wake prome-ebe (D:L1723).** DOL release published **Wed 2026-12-23 08:30 ET**, a day before the card's date. Retrieved 10:37 ET: `https://www.dol.gov/ui/data.pdf`, one request, `research-bot/1.0`, HTTP 200, 542,758 B, sha256 `f5e10cc345078336`. `--expect` 181,000 · 184,500 · 1,652,000 · 1,671,000 · 218,957 all FOUND. FRED had not posted the week. **Order kept:** state rules committed (`ff163ea032`) before the state table was opened; Kill B rule installed (`92a72b9891`) before this grade. **Both were written after I had seen the 181,000 headline.**

**① State block, read first.** Texas 7,937 against 16,723 a year earlier (−52.5%); against last week's advance 7,309, +8.6%. Texas has not recovered. Nine AP-named states 46,117 against 39,234 last week (+17.5%) and 65,678 a year earlier (−29.8%). Rest of the country `172,840 / 198,888 − 1 = −13.1%` on the year (−13.8% last week): no change of pace. Starred: KS, ME (DOL), CT, MD (state). Mississippi entered as 0, unmarked. DOL text carries no outage note. Sizing: about 6,300 to 7,600 SA too low (caveat file §5).

**② Four quantities, regenerated:** no retained week revised (191 / 181 / 195 / 181).
- ΔMA `(181,000 − 191,000)/4 = −2,500` = DOL's "decrease of 2,500".
- MA `(181,000 + 195,000 + 181,000 + 181,000)/4 = 738,000/4 = 184,500` = DOL.
- T-01 bound `1,000,000 − 557,000 = 443,000`, unchanged.
- R13-c minimum, 52 weeks w/e 2025-12-20 to 2026-12-12: 187,000 (w/e Dec 12), FRED IC4WSA.

**③ Grades, each axis separately:**

| Axis | Print | Cell | Assignment applied |
|---|---|---|---|
| §2 single print | **181,000** | **A** (4,000 under 185,000) | Kill B leg. Will ruled before the print, so his rule applies, below |
| §5a T-01 | 181,000 | **T01-a** | does not fire; `250,000 − 184,500 = 65,500` away |
| §5b v13 run | 181,000 | **V13-a** | w/e Dec 12 still 181,000 ⇒ run 4 → 5, record only |
| §5c CC w/e Dec 12 | **1,652,000** | **CC-1** | w/e Dec 5 revised to 1,671,000 ⇒ run 4 → 5, record only. Second week inside the Texas outage; Mississippi is 0 here too |
| §5d R13-c | MA 184,500 | **R13-b** | `184,500 / 187,000 = 0.9866` < 1.15, no action |

**Score: no vector moves; 24/80.** T-02 is 119,000 away. Routing: band A, STATUS only.

**④ Kill B under the installed rule (`docket/KILL_B_RULE.md`): 0 of 5.** The rule grades each week on its revised figure, so this release settles w/e Dec 12, not w/e Dec 19.

| Week | Latest figure | Class | Count after |
|---|---|---|---|
| Nov 28 | 181,000 | not needed: the next week resets the run | |
| Dec 5 | 195,000 | not LOW (above 185,000) | 0 |
| Dec 12 | 181,000, not revised | **EXCLUDED.** (a) The Texas Workforce Commission said its benefits portal was offline, from between 12/04 and 12/05 with no return found (its statement relayed by CNBC 12/17; the state page itself came back empty to CYPHER). (b) Texas alone: `181,000 × (1 + 16,334 / 255,177) = 192,586 > 185,000` | **0** |
| Dec 19 | 181,000, advance | not graded until the next report. On today's figure Texas alone gives `181,000 × (1 + 16,723 / 264,566) = 192,441`, so it would be excluded unless revised to 174,000 or less | pending |

Other states that met (a) only add to `s`; none is needed for the Dec 12 result. **Earliest firing: Thu 2027-02-04**, if w/e Dec 26 to Jan 23 are all LOW; Thu 2027-01-28 only if w/e Dec 19 is revised low enough to count. **The frozen card's "2 → 3" and "1 → 2" counts are not used:** the card defers to Will's ruling.

**⑤ What this does not say.** A low print with Texas at half its normal count is not labor-market strength. It is not evidence of rising layoffs either: outside the nine states the yearly pace barely moved.

**Forward view, unscored (12/18):** I said about 174,000 to 190,000. 181,000 is inside.
**Miss in my own dating:** FRED's calendar said 12/24 and was wrong. The card's "check from Wed 12/23" line is what covered it. The next card carries the same line.
