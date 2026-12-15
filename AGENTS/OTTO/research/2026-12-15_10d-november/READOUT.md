# OTTO s062 readout, Tue 2026-12-15: Santander November collections, the turn rule, and the same-age read

**Written:** 2026-12-15 11:53 EST (from `date`) · OTTO s062, Claude Code, Opus 5.5, spawned by PROME (prome-436). Source: SEC 10-D Ex-99.1 through `scripts/panel_10d.py`, run 11:51 ET; positive and seasoning controls PASS. Flattened exhibit text in `raw/`. Tables: `age_match_cnl.py` (read-only on the panel).

> **CORRECTED 2026-12-15 18:20 EST (s063, CATO RC15-6):** the cumulative-loss (CNL) figures below first read 10.22% against 9.19% (+1.03pp), from OPENING balances. They now carry the issuer's month-end ratios. Delinquency, the turn rule and the colour are unchanged. `research/2026-12-15_santander-loss-reader/READOUT.md`, ML-OTTO-454.

## 1. Santander (BROAD tier, 3 of 3 deals filed): the pre-committed turn did NOT fire

| Deal | 60+ DQ Nov-2026 | Nov-2025 | Gap | Gap from dollar balances | Oct gap | 10-D accession |
|---|---|---|---|---|---|---|
| SDART 2022-6 | 11.94% | 11.30% | +0.64 | +0.6473 | +0.90 | 0001193125-26-496288 |
| SDART 2023-1 | 10.32% | 10.31% | **+0.01** | **+0.0171** | +0.04 | 0001193125-26-496317 |
| SDART 2024-1 | 10.09% | 9.34% | +0.75 | +0.7467 | +1.21 | 0001193125-26-496348 |
| **BROAD mean** | | | **+0.47** | +0.470 | +0.72 | |

Rule as registered: a tier mean at or under 0, or any deal-month better on the year. BROAD mean +0.47, no Santander deal better: **NOT FIRED on Santander.** SDART 2023-1 was checked on unrounded balances because a 0.01 gap is inside display rounding: $19,109,118.22 of $185,125,662.25 against $35,736,463.25 of $346,784,174.06. Still worse, by less than two hundredths of a point. Count since April: 60 of 60 available deal-months worse (repeated, not independent, and every one 12 months older).

**The Bridgecrest (CARVANA) tier is NOT GRADED.** The BROAD tier is Santander only, so BROAD is complete; what is missing is the CARVANA tier's two deals, which could still fire the "any deal-month" leg.

Month on month all three rose (+0.88, +0.74, +0.52), each less than in the same month last year (+1.14, +0.77, +0.98). November is a seasonal rise.

## 2. The same-age read (CHG-RED-059 pairing): Santander's newer deal is below its older one for the first time

| Age (months) | 29 | 30 | 31 | 32 | 33 | 34 | 35 |
|---|---|---|---|---|---|---|---|
| SDART 2024-1 minus 2023-1, 60+ DQ | +0.84 | +0.51 | +0.21 | +0.53 | +0.23 | +0.03 | **−0.22** |
| SDART 2024-1 minus 2023-1, CNL (corrected) | +0.97 | +0.97 | +0.93 | +0.99 | +0.95 | +1.03 | **+1.05** |

Same calendar month in every pair. At age 35: DQ 10.09% against 10.31%; CNL 10.42% against 9.37% (corrected from 10.22% against 9.19%).
Exeter (October is its latest): EART 2024-1 vs 2023-1 mean −0.19pp (latest −0.95); EART 2023-1 vs 2022-2 mean −1.25pp (latest −3.58). Bridgecrest: no same-age pair exists.

**What cuts the other way (travels with the read):** the newer Santander deal has lost about 11% more of its original pool at the same age, in all seven months. Loans already charged off are no longer counted as delinquent, so part of the better delinquency number may be faster charge-off. Delinquency alone flatters 2024-1. On Exeter the newer deals' losses are lower or about equal. One Santander month is negative, not a run. Santander discloses no extension rate.

## 3. V4 colour: 🔴 → 🟠, score 4 → 3, composite 32 → 31

OTTO committed on 12/01, before this data, to decide V4's colour on the same-age read by 12/16 (reply to RED). RED wrote its own falsifier the same night: the Santander same-age gap at or below zero with Exeter flat or better. Both legs are met. The red colour said collateral was getting worse; on the two issuers that can be tested at equal age, delinquency is not worse. It is 🟠 and not lower because levels are high (every panel deal is above the charter's 8% red line on 60+ DQ), the newer Santander deal's losses run higher, and the Carvana tier cannot be tested this way.
This is OTTO's colour decision on the source cell. It is **not** the registered turn, which did not fire and is unchanged.

## 4. Bridgecrest: nothing filed at the time of the checks

SEC submissions feeds for BLAST 2023-1 (CIK 1993328), BLAST 2024-1 (2006743) and the depositor (1974820) show nothing after 2026-11-16. Both trusts filed on distribution day between 10:03 and 10:23 ET in each of the last 29 months (July 2024 to November 2026). **This is later in the day than usual, and it is not a missed deadline:** a 10-D is due within 15 days after the distribution date, so about 12/30. Cause UNKNOWN; no inference about Carvana or the servicer.

## 5. OTTO-10

`originations-credit-trends-dec-2026.pdf` and `-december-2026.pdf` at assets.equifax.com: 404 at 16:51Z 12/15; control `-nov-2026` 200. SEARCH-NOT-FOUND, not graded. Next probe 12/22.

## 6. Forward view (unscored)

The Santander same-pool gap on SDART 2023-1 has fallen every month since May (+1.35 to +0.01). OTTO expects the turn rule to fire on that deal within the next two cycles (December collections ~1/15, January ~2/16): about 65%, OTTO's judgement. If it fires it will mostly say that an old, small pool has stopped deteriorating, not that new lending is healthy. The meaningful alternative is a post-holiday rise larger than last winter's (10.31 to 10.89 to 10.86), which would reopen the gap. What would change OTTO's mind on V4: the Santander same-age gap back above zero for more than one month, or Exeter's November pairs (~12/30) both turning newer-worse.
Instrument note: SDART 2022-6 is at 11.4% of its original balance and 2023-1 at 13.2%. Auto deals commonly carry a clean-up call near 10%; these two deals' own call level was not checked (UNKNOWN). If they are called the BROAD tier shrinks to one deal.

**Tradeability:** no investment implication, so no TERRY packet. The finding weakens a bearish read on a collateral pool that has no listed instrument on any desk card; it says nothing on price, and the Carvana tier, the one with a listed equity behind it, is untested.
