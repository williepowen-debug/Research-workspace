# Stack (Q19), 12/24: the EVENTS vote and how tonight's close is read (fixed before QUBE's settled close read)

**12/24 was a half day** (US stocks closed 13:00 ET), so the close is a full settled close. **Seen before writing, disclosed:** one vendor quote at 16:19 ET, QQQ 680.84, +0.53% (`fetch.py`, as-of 12/24). ^VXN, VIX3M/VIX, the other funds and the settled daily bars were not seen. High yield, FRED at the keyed host by `fetch.py`, 16:20 ET: **3.55, i.e. 355 bp for 12/23** (12/22 3.58; 12/21 3.57).

## 1. The vote: NEUTRAL

- **Rule (Q19, family 4):** the owning desk's latest dated grade within the past 5 or next 10 sessions.
- VULCAN's latest grade for QQQ's chip holdings is still **MIXED** (Micron, 12/17 16:53 ET). 12/17 is 5 sessions back (12/18, 21, 22, 23, 24), so tonight is its last session in the window. MIXED is NEUTRAL.
- The chip export bill: **NO GRADE** until it becomes law (VULCAN 12/22, 12/23). No vote.

## 2. The lean's exits, at their own lines (THESIS § 3, fixed 602ce6f241)

| Exit | Before the settled read | What tonight can do |
|---|---|---|
| Two closes in a row under 657 | none (677.26 on 12/23) | at most a first close |
| One close with VIX3M/VIX under 1.00 | 1.22 on 12/23 | ends the lean if under 1.00 |
| Two HY cells in a row at 365 bp or higher | 358, 355: NOT MET | nothing: the cell is in, 10 bp under |

Line D at 50% or more, or a close under 600.41, re-cuts lower. An up close does not strengthen the lean: no rule says so.

## 3. Other existing rules

| Question | Rule already on file |
|---|---|
| The odds lines | THESIS § 2 rule v1 on the settled close: 4 sessions to 12/31, 14 to 1/15, 41 to 2/25; 11 to 1/12 (QUB-06) |
| Credit vote | 355 against 365 [12/09]: minus 10, so **NEUTRAL** (15 needed) |
| WEEK bands EM-QUB-0083 to 0086 | **The rule covers a shortened week:** `collection/expected_move/README.md` § When takes the target from QQQ's own listed expiries (the last one in the Monday-to-Friday week) and sets N to the number of listed expiries, "This handles holidays without a calendar file". The rows were written 12/18 with target 12/24 and N = 4. Graded as written, on the unadjusted close, base 677.90. The $1.18121 dividend of 12/21 is not added back |
| DAY bands EM-QUB-0107 to 0110 | same grading, base 677.26 |

## 4. QUB-06: RE-MARK tonight, by rule v1 (decided here, before its new figure is computed)

- **What it is:** the 1/12 close under 632.60, registered at 45% on the 12/10 stack fire, held there since. Its anchor was 7.4% on 12/23.
- **Why re-mark:** its first mark was itself a rule v1 figure. THESIS § 2 recomputes odds at each settled close, and `FORGE/PREDICTION_DISCIPLINE.md` (WQ-112) scores the forecast the desk holds, by its latest dated mark. QUBE does not hold 45%. Q19 never told it to freeze the row; QUBE left it out because it is not a THESIS line, which is no reason.
- **How:** rule v1's rounded figure goes in the Confidence field with its date, and the 45% stays visible as the first mark. The question, level, date and operator do not change. From tonight it is re-marked with the other lines.
- **What does not move:** Q19 asks whether the FIRE beat the baseline. That comparison uses the odds set on the fire day, **45%, against the 33.7% baseline**, both dated 12/10. A later mark has seen the rebound and would flatter the fire. At resolution both scores are reported: the latest mark (governs, WQ-112) and the first mark (answers Q19).

**Written:** Thu Dec 24 16:20:33 EST 2026 (`date`)
