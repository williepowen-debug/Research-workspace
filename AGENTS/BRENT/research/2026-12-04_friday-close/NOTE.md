# Friday close 2026-12-04: Baker Hughes rig count (record only) and COT #17

**Written:** 2026-12-04 15:23 EST (`date`), BRENT live session.

## 1. Baker Hughes US rig count, week to 2026-12-04 (record only; alerts on nothing)

| Field | Value | Source (pulled 15:22 ET) |
|---|---|---|
| US total | **607, unchanged** (second flat week) | Reuters via BOE Report 12/04; Oil & Gas 360 12/04 18:19Z (own basin table) [CONF, two lineages] |
| US oil | **470, unchanged** | Reuters via BOE Report ("oil rigs held at 470"); FinScans 12/04 (likely the same Reuters lineage) [CONF, one lineage] |
| US gas / misc | 127 / 10, unchanged | Reuters via BOE Report |
| Permian | **278 (+1)** | Oil & Gas 360 basin table |
| Canada | 237 (+8) | Oil & Gas 360 |

- Primary `rigcount.bakerhughes.com` returned **HTTP 403** to this box (15:22 ET); recorded as this caller blocked, not a publisher outage (sentinel ④). No evasion.
- "Held at 470" implies week to 11/27 was also oil 470, total 607, gas 127: oil +1 and gas −1 from 11/20 (469/128) [inferred from the 12/04 wording; the 11/27 print itself was never pulled].
- BRT-26 is closed and the 457 line is retired: nothing grades on this. Permian 278 closes the disclosed gap (last known 272, w/e 10/23).

## 2. COT #17 (as-of 2026-12-01), COT-FUEL-35B: JOINT NOT-SPENT, eleventh consecutive

| Field | #17 (12/01) | #16 (11/24) | Change |
|---|---|---|---|
| Managed-money gross shorts (Leg A) | **131,953** | 135,229 | −3,276 |
| Managed-money gross longs | 143,915 | 147,143 | −3,228 |
| Open interest | 1,850,112 | 1,823,549 | +26,563 |
| Shorts as share of OI (Leg B, gating) | **7.1322%** | 7.4157% | −0.2835 points |

- Leg A 131,953 ≥ 118,326 → NOT-SPENT, **13,627 above the NOT-SPENT floor**. Leg B 7.1322% > 4.909% → NOT-SPENT. Joint **NOT-SPENT** (`cot_grade.py --expect 2026-12-01`, rc 0).
- Source: raw CFTC `f_disagg.txt`, WTI-PHYSICAL NYMEX (067651). File carried 12/01 at the 15:29:34 ET poll; graded and ledgered then (`workbook/COT_VINTAGES.tsv`, recorded_at 2026-12-04T15:29:34-0500). Re-run 15:29:38 and 15:29:58 ET: re-issue watch matches to the digit.
- Cross-checks: a bare `curl` of the raw file at 15:29 ET got a Cloudflare "Just a moment" challenge page (HTTP 403), not the file; not retried with another client string (blocked-site rule); the page was discarded. The CFTC API (Socrata `72hh-3qpy`) still served 11/24 at 15:29 ET, the known lag (raw file beats Socrata). Socrata re-check is for the Friday routine or next session.
- **For #18 (as-of 12/08, normally Fri 12/11):** a fall of **13,628 or more** in shorts (to 118,325 or below) puts Leg A in the deadband = joint NO-VERDICT (base-case sizing).
- Sizing modifier only; changes no gate. BG-02 NOT MET; WQ-192 stand-down stands.
