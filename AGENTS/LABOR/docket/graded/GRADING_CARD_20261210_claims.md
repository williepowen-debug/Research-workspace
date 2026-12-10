# 🔒 FROZEN GRADING CARD — Initial Claims w/e Dec 5, 2026

**Print:** **Thu 2026-12-10, 08:30 ET** — initial claims w/e **Dec 5** (+ continuing claims w/e **Nov 28**). ⚠️ **Release day MODELED** on the normal Thursday schedule; not checked at DOL. If nothing posts Thu 12/10 by 09:00 ET, check the DOL release page before grading anything as missing. The funding CR runs to Fri 12/11, after this print.
**Frozen:** 2026-12-03 (stamp on the commit), **in the session that graded the 12/3 card** (C2a recurring-print trigger) — **7 days ahead of the print.** PROME wake prome-58 (D:L943).
**Built from:** `docket/TEMPLATE_claims_card.md` + the 12/3 card (now `docket/graded/GRADING_CARD_20261203_claims.md`). **§1 · §3 · §5a · §5b · §5c · §5d REGENERATED from the 12/3 as-published window; §2 · §6 · §7 bands carried (no STATUS band changed on 12/3).**
**Why a card is owed:** multi-loaded — **T-01, T-02, vector 13 (band C re-escalation + R13-c return), Kill B (now 1 of 5)**, plus CARL's kill-rule leg 1.

> 🔴 **On this print the score-moving axes are §2 bands C/D/E, §5a T-01 and §5d R13-c** (higher v13 assignment governs; R13-c never lowers a score). §5b and §5c are **record-only**; v7 has **no** return letter (decided 10/21).
> ⚠️ **`R` is 202,000** (w/e Nov 7). The retained trio is `202,000 + 191,000 + 181,000 = 574,000`, so the zero-change print is 202,000: **any print up to 201,000 lowers the MA, even a post-holiday rebound.**

---

## §1 — INPUTS FROZEN AT CURRENT VINTAGE *(REGENERATED from the DOL release of 2026-12-03 08:30 ET — AS-PUBLISHED vintage)*

| Series | Value | Obs week | Source |
|---|---|---|---|
| Initial claims, latest (`W4`) | **181,000** | w/e 2026-11-28 | DOL/ETA advance release 2026-12-03 [CONF] (PDF text-extracted, sha256 `85909e1277051ae5`); FRED ICSA agrees |
| 4-week window `W1/W2/W3/W4` | **202,000 / 202,000 / 191,000 / 181,000** | w/e Nov 7 · Nov 14 · Nov 21 · Nov 28 | DOL 2026-12-03 (Nov 21 revised 189,000 → 191,000); FRED ICSA agrees |
| 4-week MA (`MA_cur`) | **194,000** | w/e 2026-11-28 | DOL 2026-12-03; FRED IC4WSA agrees |
| Continuing claims (`CC_cur`) | **1,730,000** | w/e 2026-11-21 | DOL 2026-12-03; FRED CCSA agrees |
| Kill B (`n_kb`) | **1 of 5** (181,000, 12/3) | — | graded 12/3 |
| v13 `<200,000` run (record-only) | **2** (191,000 rev; 181,000) · v13 at floor 1 | — | graded 12/3 |
| v7 CC `<1,750,000` run (record-only) | **2** (1,686,000 rev; 1,730,000) · v7 at floor 1 | — | graded 12/3 |

**Reconciliation (division written):** `(202,000 + 202,000 + 191,000 + 181,000) / 4 = 776,000 / 4 = 194,000` ✅ **equals the published MA exactly.**
**Vintage note:** the 12/3 print revised w/e Nov 21 189,000 → **191,000** (its MA 196,000 → 196,500) and w/e Nov 14 CC 1,697,000 → **1,686,000**. Expect `W4` (181,000, a holiday week) to revise at the 12/10 print.

---

## §2 — PRE-COMMITTED BANDS *(carried verbatim except the Kill B count — no STATUS band changed on 12/3)*

<!-- partition-axis: column="Initial claims, single print" -->
| Band | Initial claims, single print | Pre-committed assignment |
|---|---|---|
| **A** | ≤ 185,000 | **Kill B leg** — count 1 → 2 of 5 (whether a band-B print between legs resets the count is not written in the Kill B letter; flagged to PROME 12/3, not decided on this card) |
| **B** | 186,000 – 229,000 | **NO ACTION** (drift band, `<230,000`) |
| **C** | 230,000 – 250,000 | **Accelerating** — vector 13: 1 → **3** (KEY THRESHOLDS letter "230–250K accelerating (v13 → 3)") |
| **D** | 251,000 – 300,000 | **ARM T-01 provisional** (confirm on a 2nd consecutive `>250,000`) |
| **E** | ≥ 301,000 | 🔴 **T-02 FIRE** → REGINALD (all ORANGE→RED) + HENRY |

**Distances from the 181,000 base:** T-01 `250,000 − 194,000 = 56,000` on the MA basis; T-02 `300,000 − 181,000 = 119,000` to the bar; band C's floor is `230,000 − 181,000 = 49,000` away; band A needs a print no more than `185,000 − 181,000 = 4,000` above the last one. Band B is modal (see §4 holiday note).

---

## §3 — 🔴 THE MECHANICAL-DECLINE TRAP, PRE-COMPUTED *(REGENERATED)*

Rolling off: **w/e Nov 7 = 202,000** (`R = 202,000`).

`MA_next(X) = (202,000 + 191,000 + 181,000 + X)/4 = (574,000 + X)/4` ⚠️ **[VINTAGE-DEPENDENT — moves if ANY retained week revises]**
**`ΔMA(X) = (574,000 + X)/4 − 776,000/4 = (X − 202,000)/4`** ✅ **[depends only on `R`; measured against the REVISED prior MA, which is what DOL's "change from the previous week's revised average" reports]**

`R = 202,000` lies inside band B, so band B is **cut** by the zero-change line: prints 186,000–201,000 lower the MA, 202,000 leaves it unchanged, 203,000–229,000 raise it. Bands C, D, E lie wholly above `R` (MA rises); band A wholly below (MA falls).

| Worked point (not a band) | `X` | `MA_next` ⚠️ | `ΔMA` ✅ |
|---|---|---|---|
| A 181,000 repeat | 181,000 | `755,000/4 = 188,750` | −5,250 |
| Kill-B edge | 185,000 | `759,000/4 = 189,750` | −4,250 |
| **Zero-change point** | 202,000 | `776,000/4 = 194,000` | **0** |
| Accelerating edge | 230,000 | `804,000/4 = 201,000` | +7,000 |
| T-02 edge | 301,000 | `875,000/4 = 218,750` | +24,750 |

🔴 **READING RULE (carried, conditional form):** a falling MA on a band-B print below 202,000 is **mechanical** (a higher week rolls off), and so is a rising MA on a print above it. I will describe the MA move only from the **as-published** MA and the regenerated `ΔMA`, never from this table's `MA_next` column (L-31). **12/3 check of the rule:** card `ΔMA(181,000) = (181,000 − 191,000)/4 = −2,500` = DOL's published "−2,500 from the previous week's revised average" exactly.

---

## §4 — WHAT THIS PRINT DOES **NOT** DO *(carried; holiday and WARN lines regenerated)*

- A single weekly print is a realization gauge, not a demand-vs-supply discriminator.
- **A benign print is not a tightness finding.** Rate path → BOND, HENRY, ORACLE.
- 🔴 **REVISION JITTER (L-02), FOUR quantities regenerated BEFORE reading the level:** ① `ΔMA` (moves only if `R` revises) · ② `MA_next` column · ③ §5a bound · ④ §5d's 52-week MA minimum. The §2 BANDS key on fixed levels and are unaffected.
- ⚠️ **Post-holiday week:** w/e Dec 5 follows Thanksgiving week (181,000, the lowest SA weekly level on FRED's current vintage since w/e 1969-05-24). On FRED's current SA vintage, the week after a late Thanksgiving (Nov 26–28) rose 15,000 to 19,000 in all four years read (2015 +15K, 2019 +16K, 2024 +16K, 2025 +19K; 2020 excluded); after early Thanksgivings it moved −15K to +2K (2016–18, 2021–23). n = 4, revised data, not advance prints. **A rebound inside band B is the expected shape and is graded as printed; no holiday story is attributed to it in either direction.** By §3, a rebound to 196,000–200,000 still lowers the MA (`(196,000 − 202,000)/4 = −1,500`; `(200,000 − 202,000)/4 = −500`).
- ⚠️ **Dated WARN cohort in this week:** Workday 142 (`[CONF EDD]`, eff 11/30 ⇒ w/e Dec 5), `142 / 181,000 = 0.08%` of a week. L-08: state-level only.
- ⚠️ **A streak restart is not a de-escalation.** §5b/§5c counts move no score.
- 📅 **Shutdown risk:** CR expiry **Fri Dec 11**, the day after this print. A missing release is graded UNKNOWN, never as a band; the 12/17 print is the first at risk (KB-LAB-288).

---

## §5a — 🔴 T-01 ON THE **MA BASIS** — re-solved

`X > 1,000,000 − (W2+W3+W4) = 1,000,000 − 574,000` ⇒ **`X > 426,000`.** `426,000 → MA 250,000` (does **not** fire) · `427,000 → MA 250,250` (**fires**). ⚠️ Void the moment the window revises — re-solve at the print.

<!-- partition-axis: column="Initial claims, single print (T-01 MA axis)" -->
| T01 | Initial claims, single print (T-01 MA axis) | Pre-committed assignment |
|---|---|---|
| **T01-a** | ≤ 426,000 | MA ≤ 250,000 ⇒ **T-01 does NOT fire.** Bound re-solved at the print |
| **T01-b** | ≥ 427,000 | 🔴 **T-01 FIRES on the MA basis** → CARL + REGINALD, in addition to band E's T-02 |

## §5b — VECTOR-13 `<200,000` RUN — **record-only** (v13 at floor 1)

<!-- partition-axis: column="Initial claims, single print (vector-13 axis)" -->
| V13 | Initial claims, single print (vector-13 axis) | Pre-committed assignment |
|---|---|---|
| **V13-a** | ≤ 199,000 | run **2 → 3** if the trailing week (w/e Nov 28) is still `<200,000` on its revision, else restarts at 1 — **record only; no score change** |
| **V13-b** | ≥ 200,000 | run **resets to 0** — **record only; no score change.** Only band C (→ 3), §5d R13-c (→ 2) or T-01/T-02 move v13 |

## §5c — CONTINUING CLAIMS, w/e Nov 28 — v7 run **record-only** (v7 at floor 1)

Current **1,730,000** [w/e Nov 21]; `1,750,000 − 1,730,000 = 20,000` inside the line. ⚠️ Three weeks of seasonal-factor swing (11/25: −95,000 SA on NSA −5,578 vs factors +82,453; 12/3: +44,000 SA on NSA −47,659 vs factors −86,004); w/e Nov 28 is Thanksgiving week for CC too.

<!-- partition-axis: column="Continuing claims" -->
| Band | Continuing claims | Assignment |
|---|---|---|
| **CC-1** | < 1,750,000 | run **2 → 3** if w/e Nov 21 is still `<1,750,000` on its revision, else restarts at 1 — **record only; no score change** |
| **CC-2** | ≥ 1,750,000 | run **resets to 0** — **record only; no score change.** No v7 return letter exists (DECIDED 10/21, KB-LAB-218) |

⚠️ CC is a cost/duration gauge, not early warning.

## §5d — v13 RETURN LETTER R13-c *(adopted 10/21, KB-LAB-218; REGENERATED)*

`rel = MA_published(w/e Dec 5) / min(published 4-week MA over the 52 weeks before w/e Dec 5)` — **recompute the minimum on the vintage at grade time** (the DOL 53-week table, or FRED IC4WSA). Illustration on the 12/3 vintage: min **194,000 (w/e Nov 28)** [FRED IC4WSA read 2026-12-03 10:32 ET; the 60 weeks read reach back to w/e 2025-10-11 and none is lower] ⇒ bar `1.15 × 194,000 = 223,100` ⇒ needs `(574,000 + X)/4 ≥ 223,100` ⇒ `X ≥ 892,400 − 574,000 = 318,400`, i.e. **`X ≥ 319,000`** on DOL's whole-thousand grid (inside band E).

| R13 | rel (formula axis — the level is an illustration, L-27) | Pre-committed assignment |
|---|---|---|
| **R13-a** | rel ≥ 1.15 | **v13 1 → 2.** If §2 bands C/D/E also fire, the HIGHER v13 assignment governs; R13-c never lowers a score |
| **R13-b** | rel < 1.15 | no action |

---

## §6 — MECHANISM vs THRESHOLD — **no prediction resolves or is registered on this card.** Every band is a threshold/counter call. *(LAB-22 resolved TRUE on 12/3 at draw 4; it reads no further draws.)*

## §7 — ROUTING *(carried)*

| Outcome | Route | Priority |
|---|---|---|
| Band E | **WALTER** → REGINALD (all ORANGE→RED), HENRY — + CARL if ≥ §5a bound | 🔴 |
| Band D | **WALTER** → CARL, REGINALD | 🟠 |
| Band C (v13 1 → 3) | STATUS score + NEXUS brief; **direct 🟡 note to CARL** (its kill-rule leg 1 reads claims) | 🟡 |
| R13-c alone (v13 1 → 2) | STATUS score + NEXUS brief, no packet (watch-level move) | — |
| Bands A / B | STATUS only | — |
| §5b / §5c run changes | STATUS only — record, not a signal | — |

---

## §8 — CHECKER SCOPE AT FREEZE (BD-31)

🧾 **Checker receipt at freeze (2026-12-03 10:36 EST, `card_partition_check.py`, rc 2):** `GRADING_CARD_20261210_claims.md: 7 band table(s) — 1 verified, 6 unverified, 0 with defects` · `[✓] table 2: VERIFIED — axis 'Initial claims, single print', 5 bands, precision 1,000, bounds as written`. Tables 1 and 3 are §1's inputs and §3's worked points, not band tables; tables 4–7 hand-proved below (BD-31 one-declaration limit; the 11/25 and 12/3 cards froze on the identical receipt). ⛔ `UNVERIFIED` is not a pass; **freeze authorized on `0 defects` + the hand proof.**

| Table | Complement holds because |
|---|---|
| §5a T-01 | `≤ 426,000` / `≥ 427,000` — whole-thousand grid only; `426,000 → MA (574,000 + 426,000)/4 = 250,000` is not `> 250,000` |
| §5b v13 | `≤ 199,000` / `≥ 200,000` — exhaustive on DOL's whole-thousand grid only |
| §5c CC | `< 1,750,000` / `≥ 1,750,000` — true complement at any precision |
| §5d R13-c | `rel ≥ 1.15` / `rel < 1.15` — true complement at any precision |

Arithmetic re-run in python at freeze: `776,000/4 = 194,000`; trio 574,000; bound 426,000; worked points 188,750 / 189,750 / 194,000 / 201,000 / 218,750 and ΔMA −5,250 / −4,250 / 0 / +7,000 / +24,750; R13-c `X ≥ 318,400` ⇒ 319,000, `rel(319,000) = 1.1508`, `rel(318,000) = 1.1495`; WARN `142 / 181,000 = 0.08%`.

## §9 — GRADE (write 2026-12-10 off this frozen card — never re-read a band)

*Blank until print. Order: ① regenerate the four §4 quantities on the as-published vintage · ② grade §2 · §5a · §5b · §5c · §5d separately · ③ write into `STATUS.md` (KEY THRESHOLDS, matrix v13 if band C+ or R13-a, score, calendar) · ④ `git mv` to `docket/graded/` and build the next card the same session (w/e Dec 12, Thu 12/17 — the first print at risk in a funding lapse).*

**Graded 2026-12-10 09:07 ET (`date`), LABOR on PROME wake prome-82 (D:L1475).** Primary: DOL/ETA advance release, Thu 2026-12-10 08:30 ET, `https://www.dol.gov/ui/data.pdf`, fetched through `scripts/fetch_primary.py` (client `research-bot/1.0`, HTTP 200, 540,169 B, sha256 `200151ff70864c30`), text-extracted; `--expect` 193,000 · 1,661,000 · 191,750 all FOUND. FRED ICSA / IC4WSA / CCSA agree (read 09:05 ET).

**① The four quantities, regenerated on the as-published vintage (L-02):** the window did NOT revise (DOL: "the previous week's unrevised level of 181,000"; "unrevised average of 194,000"), so `R = 202,000` and the trio `574,000` stand.
- ΔMA ✅ `(193,000 − 202,000)/4 = −2,250` = DOL's published "decrease of 2,250" exactly.
- MA ✅ `(202,000 + 191,000 + 181,000 + 193,000)/4 = 767,000/4 = 191,750` = DOL's published MA.
- T-01 bound re-solved `1,000,000 − 574,000 = 426,000`, unchanged.
- R13-c minimum: FRED IC4WSA, the 52 weeks w/e 2025-12-06 to 2026-11-28 (52 observations), minimum **194,000 (w/e 2026-11-28)**, unchanged.

**② Grades, each axis separately:**

| Axis | Print | Cell | Assignment applied |
|---|---|---|---|
| §2 single print | **193,000** | **B** (186,000–229,000) | **NO ACTION.** Kill B does not advance: **1 of 5 stands, not advanced.** Whether this band-B print resets it to 0 is the question the letter does not answer (flagged 12/3, not decided here; it becomes live only if a later print is ≤185,000) |
| §5a T-01 MA axis | 193,000 | **T01-a** (≤426,000) | MA 191,750 ≤ 250,000 ⇒ T-01 does not fire; `250,000 − 191,750 = 58,250` away |
| §5b v13 run | 193,000 | **V13-a** (≤199,000) | trailing w/e Nov 28 still 181,000 (unrevised) ⇒ run **2 → 3**, record only, no score change |
| §5c CC w/e Nov 28 | **1,661,000** | **CC-1** (<1,750,000) | w/e Nov 21 revised 1,730,000 → **1,712,000**, still <1,750,000 ⇒ run **2 → 3**, record only. `1,750,000 − 1,661,000 = 89,000` inside |
| §5d R13-c | MA 191,750 | **R13-b** | `rel = 191,750 / 194,000 = 0.98840` < 1.15 ⇒ no action |

**Score: no vector moves; total stays 24/80.** T-02 `300,000 − 193,000 = 107,000` away.

**§4 holiday line, checked against the print (record, not attribution):** the post-Thanksgiving rise was `193,000 − 181,000 = +12,000`, under the 15,000–19,000 range of the four late-Thanksgiving years read (n = 4, revised data). NSA rose 82,175 where the seasonal factors expected 65,524 (DOL), so the SA rise came from a larger-than-normal NSA rebound. NSA 264,267 vs 314,915 in the comparable 2025 week: `264,267 / 314,915 − 1 = −16.1%`. No holiday story is attributed either way. WARN: Workday 142 ⇒ `142 / 193,000 = 0.07%` of the week, state-level only (L-08).

**Other release lines (record):** insured unemployment rate 1.1% (w/e Nov 28, unchanged); CC 4-week MA 1,712,750; UCFE initial claims 521 (w/e Nov 28, −360); no state on Extended Benefits. State comments for w/e Nov 28 (holiday week): largest decreases California −13,941, Texas −5,145.

**My unscored forward view (12/4 PROME memo) against the print:** I said about 195,000–201,000 and an MA near 193,000; the print was 193,000, `195,000 − 193,000 = 2,000` below the low end, and the MA 191,750. Direction right, range missed low by 2,000. The 215,000–230,000 alternative (my roughly 1 in 10) did not occur.

**③ Written into STATUS 2026-12-10 · ④ moved to `docket/graded/` this session; next card `docket/GRADING_CARD_20261217_claims.md`.**
