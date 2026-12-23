# 🔒 FROZEN GRADING CARD — Initial Claims w/e Dec 26, 2026

**Print:** **Thu 2026-12-31, 08:30 ET on FRED's calendar** (read 2026-12-23 10:48 ET). ⚠️ **FRED listed 12/24 for the last one and it came out 12/23. Check from Wed 12/30 08:30.** Initial claims w/e **Dec 26** (+ continuing claims w/e **Dec 19**). If no release posts, grade UNKNOWN and roll forward.
**Frozen:** 2026-12-23 10:48 ET, in the session that graded the 12/23 print. PROME wake prome-ebe (D:L1723).
**Built from:** `docket/TEMPLATE_claims_card.md` + `docket/graded/GRADING_CARD_20261224_claims.md`. §1 · §3 · §4 · §5 regenerated; §2 bands carried except the Kill B cell, which now points to the installed rule.
**Why a card is owed:** T-01, T-02, v13 (band C, R13-c), Kill B, CARL's kill-rule leg 1.

> 🔴 **Score-moving axes: §2 bands C/D/E, §5a T-01, §5d R13-c** (the higher v13 assignment governs; R13-c never lowers a score). §5b and §5c are record-only.
> ⚠️ **`R` is 181,000** (w/e Nov 28): any print of 182,000 or more raises the MA.

---

## §1 — INPUTS FROZEN AT CURRENT VINTAGE *(DOL release of 2026-12-23, as published)*

| Series | Value | Obs week | Source |
|---|---|---|---|
| Initial claims, latest (`W4`) | **181,000** | w/e 2026-12-19 | DOL 2026-12-23 [CONF] (sha256 `f5e10cc345078336`) |
| Window `W1/W2/W3/W4` | **181,000 / 195,000 / 181,000 / 181,000** | w/e Nov 28 · Dec 5 · Dec 12 · Dec 19 | same, page 6 table |
| 4-week MA | **184,500** | w/e 2026-12-19 | same |
| Continuing claims | **1,652,000** | w/e 2026-12-12 | same (w/e Dec 5 revised 1,683,000 → 1,671,000) |
| Kill B | **0 of 5** | — | graded 12/23 under `docket/KILL_B_RULE.md` |
| v13 `<200,000` run · v7 CC `<1,750,000` run | **5** · **5**, both record-only, both vectors at 1 | — | graded 12/23 |

**Reconciliation:** `(181,000 + 195,000 + 181,000 + 181,000) / 4 = 738,000 / 4 = 184,500` ✅ equals the published MA.
**Vintage note:** expect `W4` to revise. Mississippi was entered as 0 (about 780 SA short).

---

## §2 — PRE-COMMITTED BANDS

<!-- partition-axis: column="Initial claims, single print" -->
| Band | Initial claims, single print | Pre-committed assignment |
|---|---|---|
| **A** | ≤ 185,000 | **No action.** Kill B is graded in §5e, on w/e Dec 19's revised figure, never on this print |
| **B** | 186,000 – 229,000 | **NO ACTION** (drift band, `<230,000`) |
| **C** | 230,000 – 250,000 | **Accelerating** — vector 13: 1 → **3** |
| **D** | 251,000 – 300,000 | **ARM T-01 provisional** (confirm on a 2nd consecutive `>250,000`) |
| **E** | ≥ 301,000 | 🔴 **T-02 FIRE** → REGINALD (all ORANGE→RED) + HENRY |

**Distances:** T-01 `250,000 − 184,500 = 65,500` on the MA; T-02 `300,000 − 181,000 = 119,000`; band C floor `230,000 − 181,000 = 49,000`.

---

## §3 — THE MECHANICAL TERM *(regenerated)*

Rolling off: **w/e Nov 28 = 181,000**. `MA_next(X) = (195,000 + 181,000 + 181,000 + X)/4 = (557,000 + X)/4` ⚠️ [moves if any retained week revises]. **`ΔMA(X) = (X − 181,000)/4`** ✅ [depends only on `R`].

`R` lies inside band A: prints up to 180,000 lower the MA, 181,000 leaves it unchanged, 182,000 to 185,000 raise it. Bands B, C, D, E lie wholly above `R` (MA rises).

| Worked point (not a band) | `X` | `MA_next` ⚠️ | `ΔMA` ✅ |
|---|---|---|---|
| **Zero-change point and last print** | 181,000 | `738,000/4 = 184,500` | **0** |
| Band A edge | 185,000 | `742,000/4 = 185,500` | +1,000 |
| Accelerating edge | 230,000 | `787,000/4 = 196,750` | +12,250 |
| T-02 edge | 301,000 | `858,000/4 = 214,500` | +30,000 |

🔴 **READING RULE (carried, L-31):** describe the MA move only from the as-published MA and the regenerated `ΔMA`, never from the `MA_next` column.

---

## §4 — WHAT THIS PRINT DOES **NOT** DO

- A single weekly print is a realization gauge, not a demand-vs-supply discriminator. A benign print is not a tightness finding. Rate path → BOND, HENRY, ORACLE.
- 🔴 **Regenerate BEFORE reading the level (L-02):** `ΔMA` · `MA_next` · §5a bound · §5d minimum.
- 🔴 **STATE FILING SYSTEMS. Read first, before the headline:** DOL's text · starred states · zeros with no mark · then these states against w/e 2025-12-27 (NSA, FRED 12/23): TX 8,772 · GA 3,415 · MS 973 · KS 1,610 · MD 3,062 · CT 8,747 · ME 742 · NJ 21,366 · MO 8,301 · WI 6,518 · PA 21,249 · SC 2,195 · SD 280 = **87,230, `87,230 / 271,346 = 32.1%`** of the national week. Compare advance with advance (DOL 12/23: TX 7,937 · GA 2,162 · MS 0 · KS 1,734 · MD 2,231 · CT 4,922 · ME 1,053).
  - **Up:** Kansas hoped to take new claims by phone from Wed 12/23, with backdating (WIBW 12/22). Georgia came back late 12/21. Texas, Maryland and Connecticut had no date. **A jump those states lead is backlog, not a layoff signal, until their counts are back at their comparable weeks.** A week already filled by an estimate can be counted twice (INFERRED).
  - **Down:** any state still offline.
  - No attribution in either direction without the state figures. The bands still grade the headline as printed; a score-moving band led by backlog is graded, then annotated.
- **Christmas week:** the SA change in this week was −42K to +16K in the eight years read (2015, 2019 to 2025), and −12K to +3K in the last four (FRED current vintage). One print in this week is weak evidence.
- **WARN cohorts:** none of 20,000 or more known in this week. Stellantis idling starts Jan 4 (w/e Jan 9, print about 1/14).

---

## §5a — T-01 ON THE MA BASIS

`X > 1,000,000 − 557,000` ⇒ **`X > 443,000`.** Re-solve at the print.

<!-- partition-axis: column="Initial claims, single print (T-01 MA axis)" -->
| T01 | Initial claims, single print (T-01 MA axis) | Pre-committed assignment |
|---|---|---|
| **T01-a** | ≤ 443,000 | T-01 does NOT fire |
| **T01-b** | ≥ 444,000 | 🔴 **T-01 FIRES** → CARL + REGINALD, in addition to band E's T-02 |

## §5b — VECTOR-13 `<200,000` RUN — record-only

<!-- partition-axis: column="Initial claims, single print (vector-13 axis)" -->
| V13 | Initial claims, single print (vector-13 axis) | Pre-committed assignment |
|---|---|---|
| **V13-a** | ≤ 199,000 | run **5 → 6** if w/e Dec 19 is still `<200,000` on its revision, else restarts at 1 — record only |
| **V13-b** | ≥ 200,000 | run resets to 0 — record only |

## §5c — CONTINUING CLAIMS, w/e Dec 19 — v7 run record-only

Current 1,652,000; `1,750,000 − 1,652,000 = 98,000` inside. Texas, Mississippi and others are still inside outages; a low figure carries that note.

<!-- partition-axis: column="Continuing claims" -->
| Band | Continuing claims | Assignment |
|---|---|---|
| **CC-1** | < 1,750,000 | run **5 → 6** if w/e Dec 12 is still `<1,750,000` on its revision, else restarts at 1 — record only |
| **CC-2** | ≥ 1,750,000 | run resets to 0 — record only; no v7 return letter exists |

## §5d — v13 RETURN LETTER R13-c

`rel = MA_published(w/e Dec 26) / min(published 4-week MA over the 52 weeks before)`, minimum recomputed at grade time. Illustration: min **184,500** ⇒ bar `1.15 × 184,500 = 212,175` ⇒ `X ≥ 848,700 − 557,000 = 291,700`, i.e. `X ≥ 292,000` (inside band D).

| R13 | rel (formula axis) | Pre-committed assignment |
|---|---|---|
| **R13-a** | rel ≥ 1.15 | **v13 1 → 2.** A higher §2 assignment governs |
| **R13-b** | rel < 1.15 | no action |

## §5e — KILL B: GRADE w/e DEC 19 ON ITS REVISED FIGURE (`docket/KILL_B_RULE.md`)

Let `P19` be w/e Dec 19 as revised in this release. Fix the list of states meeting 2(a) first, from public statements, then compute `s` from w/e 2025-12-20 (FRED: TX 16,723 · CT 5,381 · MD 2,674 · KS 1,582 · MS 1,092 · ME 1,057 · GA 4,165 · NJ 14,495, over 264,566).

| KB | w/e Dec 19, revised | Pre-committed assignment |
|---|---|---|
| **KB-a** | `P19 ≤ 185,000` and `P19 × (1 + s) ≤ 185,000` | LOW: count **0 → 1** |
| **KB-b** | anything else | not LOW or EXCLUDED: count stays **0** |

With Texas alone (`s = 0.0632`) KB-a needs `P19 ≤ 174,000`. Kill B cannot fire on this release.

---

## §6 — No prediction resolves or is registered on this card.

## §7 — ROUTING *(carried)*

| Outcome | Route | Priority |
|---|---|---|
| Band E | **WALTER** → REGINALD (all ORANGE→RED), HENRY — + CARL if ≥ §5a bound | 🔴 |
| Band D | **WALTER** → CARL, REGINALD | 🟠 |
| Band C (v13 1 → 3) | STATUS score + NEXUS brief; direct 🟡 note to CARL | 🟡 |
| R13-c alone | STATUS score + NEXUS brief | — |
| Bands A / B, run changes, §5e | STATUS only | — |
| No release | STATUS calendar UNKNOWN; card rolls forward | — |

## §8 — CHECKER SCOPE AT FREEZE

🧾 `card_partition_check.py`, 2026-12-23 10:49 ET, rc 2: `7 band table(s) — 1 verified, 6 unverified, 0 with defects` · table 2 VERIFIED (5 bands). Table 3 is §3's worked points, not a band table; tables 4 to 8 hand-proved below (BD-31). `UNVERIFIED` is not a pass; freeze rests on 0 defects plus the hand proof.

| Table | Complement holds because |
|---|---|
| §5a, §5b | adjacent whole-thousand bounds on DOL's grid |
| §5c, §5d | `<` / `≥` at one point: true complement at any precision |
| §5e | "anything else" is the complement by construction |

## §9 — GRADE *(blank until print)*

*Order: ① §4 state block · ② regenerate · ③ grade §2, §5a to §5e separately · ④ STATUS · ⑤ `git mv` to `docket/graded/`, build the next card (w/e Jan 2).*
