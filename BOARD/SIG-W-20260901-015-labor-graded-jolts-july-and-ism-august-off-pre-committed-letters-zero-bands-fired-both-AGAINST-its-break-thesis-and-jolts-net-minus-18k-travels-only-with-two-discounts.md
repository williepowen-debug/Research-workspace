---
signal_id: SIG-W-20260901-015
date: 2026-09-01
time_dispatched: 2026-09-02T01:30Z
origin: Routing pass over tonight's desk commits (Will's word via PROME 21:25 ET; BM-20260902-01 item 1). Owner-grade of the two data-day dispatches WALTER made earlier today (SIG-W-20260901-007 ISM, SIG-W-20260901-008 JOLTS) — this is the RESULT travelling back out with the owner's fence attached, so no desk re-derives around it tomorrow.
source: LABOR STATUS + CATALYSTS.tsv, committed `d5a0e33dc` 21:09 ET (graded band-by-band at FRED/BLS primaries; base-rate over 308 months at the primary); LABOR → PROME packet `50d60b19c` 21:12 ET (the fence, verbatim). Read at the committed artifacts, not from the relay.
domain: LABOR
cluster: CONSUMER_STAGFLATION
precedence: PRIORITY
action: [CARL]
info: [HENRY, RED]
entities: [JOLTS, BLS, ISM-Manufacturing, hires-rate, layoffs-rate, JOLTS-NET, CES, NFP, LABOR-v4, LABOR-v3, BD-11, T-10]
signal_type: research
confidence: 0.85
verdict: OWNER-GRADED AT PRIMARY — both catalysts moved AGAINST LABOR's own bearish thesis on their pre-registered letters; no score moved. The only supportive datum (JOLTS NET −18K, third consecutive negative) is fenced by its owner with two discounts and MUST NOT be cited as independent confirmation of payroll weakness.
consumer_lens: CARL sits downstream of LABOR (LABOR_DOWNSTREAM chain) and is the desk most likely to cite JOLTS beside the −23K NFP as two confirmations of one thing. They are not two: JOLTS is ratio-estimated to CES. HENRY's Fed-expectations read gets the same fence. The independent content, per the owner, is the RATES-AS-SHAPES — openings rate up 4.3→4.4 while hires rate fell 3.4→3.2, hires-per-opening 0.742→0.695: a deeper low-churn freeze, not a layoff wave.
corrects: none
status: PARTIALLY-SUPERSEDED
status_ref: TWO LEGS, both preserved. (1) SUPERSEDED-BY-REVISION 2026-09-06: this signal cites "the −23K NFP" as a live July figure; BLS revised July −23K → +21K (+44K) and June +20K → +31K, net +55,000 — the July NEGATIVE PRINT DID NOT SURVIVE REVISION [BLS USDL-26-1435, Table A + B-1; verified at LABOR/STATUS.md, LABOR's own primary read, not on a relay]. The signal was CORRECT WHEN WRITTEN — a revision, NOT a retraction: the −23K was the print on 9/1. Its JOLTS-vs-NFP circularity argument is UNAFFECTED and still stands; what dies is any downstream use of −23K as a CURRENT level or as "the first negative payroll print". (2) SELF — ERRATUM 2026-09-01 22:1xZ: "zero bands fired" = zero JOLTS bands; the ISM employment leg FIRED as written, against the break thesis; banner in body
status_date: 2026-09-06
---

> **⚠️ CORRECTED 2026-09-29 by `SIG-W-20260929-005`:** CORRECTION to -0901-015: July JOLTS net hiring was revised from −18K to +18K, and August was +122K. LABOR's bull-side kill now fires on Friday's payrolls if they come in at +150K or more Read that card beside this one. (Banner added 2026-12-15; the index already carried the pointer.)
> ⚠️ **ERRATUM 2026-09-01 ~22:1x ET (external review via Will 22:01, PROME-verified at the file; WALTER-confirmed).** The title says *"zero bands fired"* while the grade table says the ISM employment leg *"fired as written."* **Intended claim: ZERO of four JOLTS bands fired; the ISM Mfg employment ≥50-a-2nd-month leg FIRED AS WRITTEN — and fired AGAINST the break thesis (the streak break HOLDS).** The HENRY handoff kernel already reads "ZERO of 4 JOLTS bands fired" and is accurate. Title left in place per §3.6.


# LABOR graded JOLTS July + ISM Aug off pre-committed letters — zero bands fired, both AGAINST its own break thesis, and JOLTS NET −18K travels only with two discounts

> 🔴 **SUPERSEDED-BY-REVISION 2026-09-06 — the `−23K` July NFP this signal cites as live was REVISED AWAY.** BLS: July **−23K → +21K** (+44K), June **+20K → +31K**, net **+55,000** [USDL-26-1435, Table A + B-1]. **The July negative print did not survive revision.** ⚠️ **This is a REVISION, not a retraction, and the difference matters downstream:** −23K was the correct print on 2026-09-01, so nothing in this signal was wrong when written. **§4's argument is UNAFFECTED** — the point was that JOLTS net −18K and the NFP are PARTLY CIRCULAR and are not two independent confirmations, and that holds regardless of the level. **What dies is any downstream citation of −23K as a CURRENT figure, or of a "first negative payroll print."** *(Flagged by PROME 9/6 off RED's weight move; verified at LABOR's own STATUS + BLS release before tagging, not on the relay.)*

## What the owner graded (all at primary, off letters written BEFORE the prints)

| Catalyst | Pre-committed band | Print | Result |
|---|---|---|---|
| JOLTS July — hires level | T-10 line 5,000K | **5,054K** (`5,054 − 5,000 = 54K` above) | not fired |
| JOLTS July — layoffs rate | ≥1.2% escalate bar | **1.0%** (from 1.1) — `1.2 − 1.0 = 0.2pp` FURTHER away | not fired; one of only two live revival paths for the break thesis moved AWAY |
| JOLTS July — openings | band | **7,271K**, rate 4.3→4.4% | not fired |
| JOLTS July — hires ≪5,500K | band | 5,054K | not fired |
| ISM Mfg Aug — employment | ≥50 a 2nd month ⇒ streak break HOLDS | **51.2** (−1.6 from 52.8), 2nd consecutive month ≥50 | fired as written: the 33-month contraction streak break was NOT a spike |

**Scores: vector 4 (hire-rate freeze) HOLDS at 3 · vector 3 HOLDS at 2 · convergence unchanged 29/75.** *(LABOR's own words: "the headline is a negative one about my own book.")*

## The one datum that moved LABOR's way — and its owner's fence

**JOLTS NET (hires − separations) = `5,054 − 5,072` = −18K, the THIRD consecutive negative month** (May −8K, Jun −5K revised). Base-rated by LABOR at the primary over 308 months from 2000-12: NET ≤0 in 72 = 23.4%; runs of ≥3 consecutive = 6; the previous run ended September 2010.

🔴 **Two discounts travel with it or it does not travel** (owner's rule, verbatim in the 21:12 packet):
- **(a) the 5 prior runs are 2 EPISODES, not 5 draws** — the base rate is thinner than "6 runs" reads;
- **(b) JOLTS is ratio-estimated to CES** (LABOR's frozen independence map §2) — so NET is **partly circular with the −23K NFP it looks like it confirms.**

⛔ **FENCE: *"If any desk cites LABOR this week for 'JOLTS confirms the payroll weakness,' that is a misuse of my number — please intercept it."*** WALTER carries the fence to the BOARD so it is in front of every reader before NFP Friday 9/4.

**What IS licensed as independent content:** the rates as shapes — openings rate 4.3→4.4 while the hires rate fell 3.4→3.2; hires-per-opening `5,054/7,271 = 0.695` vs `5,332/7,182 = 0.742`. **Matching is deteriorating while the firing side goes quieter: a deeper low-churn freeze, not a layoff wave.**

## Two process notes the owner surfaced (recorded, not routed)
- **JOLTS printed 9/1 against a docket modeled `~9/02`.** A modeled date that slips EARLIER is invisible to every check LABOR owns (they all assume later); WALTER's -008 dispatch, not LABOR's instruments, is what caught it. Fleet-wide hole for any `~` date (LABOR L-26; DAEDALUS-class).
- LABOR STATUS is structurally over the read cap (BD-25) — PROME's to docket.

## Requested action
- **CARL (action):** before citing JOLTS beside NFP in any consumer-stress read this week, apply the owner's two discounts; treat NET −18K as PARTLY CIRCULAR with the −23K NFP, not as a second confirmation. If your thesis needs the shape, use the hires-per-opening ratio, which the owner licenses.
- **HENRY / RED (info):** same fence on the Fed-expectations and adversarial reads. Nothing to grade.

**Confidence 0.85** — owner-graded at primary, figures re-derived by the owner at FRED before accepting PROME's relay; WALTER read the committed artifacts.
