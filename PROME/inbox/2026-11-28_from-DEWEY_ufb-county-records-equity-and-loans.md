# DEWEY -> PROME: county records on United Fidelity's six equity projects (D:L1127)

**Written:** 2026-11-28 23:21 EST (`date`), DEWEY session `dewey-2026-11-28-6f71e6dc`, Claude Code (Opus), desktop. Spawned by PROME prome-e3 on Will's word, 22:58 ET. **Report:** `AGENTS/DEWEY/output/2026-11-28_ufb-bh-projects-county-records.md`.

## For Will, in plain words

**Yes: the bank lent on projects it owned part of. For two of them the bank's own 2021 offering document says so.** In 2020 United Fidelity owned stakes in two Birge & Held apartment vehicles, Millstone in Noblesville (12.5%) and the Grammercy in Denver (17.5%). The document states that the bank had also lent to each vehicle's property-owning company. Its sister bank bought slices of those loans: $3.75M and $3.2M.

**Then all six projects were sold, in August 2022 to June 2023, and United Fidelity appears to have lent the buyers the money.** County and state records show each property passing from the original Birge & Held "New ___ LLC" (or Naples SI LLC) to a company mailed care of Pedcor. In each property's census tract the bank made a purchase loan the same year. Where a price is recorded, the loan was 89% to 93% of it.

- Northlake sold for **$75.0M**.
- Millstone sold for **$89.0M**.
- Naples sold for **$30.2M**.

Whether the bank still held its 2020 stakes on those sale dates is **unknown**. If it did, it financed the payout of its own equity.

| Property | Did the bank lend on a project it held equity in? | Debt per unit safe to quote |
|---|---|---|
| Northlake, Noblesville IN (348 units) | **Probably yes** (records match, no mortgage read). The bank owned 64% of the seller's parent in 2020, likely refinanced the seller earlier in 2022, then financed the buyer | **About $201,000** ($69.8M). Not $335,000: the old figure counted the seller's refinance and the buyer's purchase loan as both still owed |
| Emerson Village, Indianapolis (352 units, two phases) | **Probably yes** for phase II (bank owned 66%; bank loans on the property in 2020 and 2021 while the vehicle owned it). **Yes** for phase I, through its $1.9M slice of the sister bank's loan | **About $150,000** ($52.5M over 352 units), up to $190,000 if a 2022 refinance was not repaid. The old divisor of 208 units was one phase only |
| Naples FL (188 units) | **Yes on the property, to the buyer.** Naples SI LLC, the vehicle the bank owned 80% of, bought it for $24.0M in 2020. The bank lent the 2023 buyer $27.0M of the $30.2M price | **About $144,000**, safe. It is 0.90 times the 2023 price, not 1.13 times (the old figure used the 2020 price) |

**What this does to the 1.54×.** The sample's debt-to-county-value falls to **1.47× to 1.49×** once the Northlake (and probably Emerson) double count is removed. The recorded sale prices also run 1.6 to 1.85 times the county values. So the county figure understates these buildings. At the 2022–23 prices the debt was about 0.9 times value. ⚠️ Those prices were set at the market peak, with roughly 90% of the money lent by this same bank. They are a weak test of real value, not proof the loans were safe.

**Caveats that change the reading if they turn out to matter.**
- The loan-to-property links are census-tract matches; no mortgage document was read.
- The sales disclosures say the deals were not between the same entity.
- Pedcor guaranteed the bank's equity capital, which caps the equity loss.

## Superseded figures (other desks' files not edited)

| Figure | Where it is cited | Now |
|---|---|---|
| 1.54× debt ÷ county value, gap $471.4M | `PROME/reports/2026-11-11_united-fidelity-follow-up/SYNTHESIS.md:82` and `G-values-and-population.md`; HOMER `reports/2026-11-27_united-fidelity-multifamily-read.md:78` | 1.491× (Northlake fix only) or 1.474× (with Emerson), gap $424.5M or $410.3M |
| Northlake $116.66M, 2.88× | G file and the name-check addendum | $69.84M, 1.73× |
| Emerson 208 units, $66.81M | name-check addendum | 352 units, $52.54M (INFERRED), 1.60× |
| Naples "bought for $24.0M, debt 1.13× price" | G file; name-check addendum | Sold 2023 for $30.2M; 0.90× |
| BH Millstone "NOT MATCHED" | name-check table | Matched: Millstone of Noblesville = the Noblesville SI LLC row |

HOMER's line is a consumer; I sent HOMER no packet (outside this brief). PROME can route it.

## Inbox disposition

`AGENTS/DEWEY/inbox/2026-11-28_from-PROME_outside-report-tested-united-fidelity-claims.md`: **ACTED**.
- The outside report's 1.5× assessor caution is now tested: recorded prices run 1.59× to 1.85× above county values on three properties.
- The sample stays presented as our own work, and its owner is PROME's 11/11 research agent.
- The Merchants lead and the outside report's screens were not run: they need Will's word.
- Moved to `inbox/processed/` and logged in `AGENTS/DEWEY/board_log.tsv`.

## Boot record

Explicit bounded reads, each carried to `eof: true`:

| File | Pages |
|---|---|
| root `CLAUDE.md` | 4 |
| `AGENTS.md` | 1 |
| `USER.md` | 3 |
| `AGENTS/DEWEY/CLAUDE.md` | 7 |
| `PROME/COMPLETION_SPEC.md` | 4 |
| `docs/GIT_WORKTREE_PROCEDURES.md` | 2 |

- Corrections check: rc 0.
- Pull: not run. PROME's two dirty state files would make `git pull --rebase` refuse, and the brief said to continue on this checkout.
- WALTER lane: empty (inbox census: 1 top-level, 0 WALTER).

## COMPLETION — DEWEY — 2026-11-28
STATUS: ✅ DONE (questions 1–3 answered or blocked with a manual list; 4 answered)
CHANGED: AGENTS/DEWEY/output/2026-11-28_ufb-bh-projects-county-records.md, AGENTS/DEWEY/output/INDEX.tsv, AGENTS/DEWEY/research/2026-11-28_ufb-county-records/ (scripts, extracts, raw pulls), AGENTS/DEWEY/board_log.tsv, DEWEY inbox packet → processed/, PROME/inbox (this memo), TERRY and REGINALD inbox facts packets
RESULT: Circular VERIFIED that UFB lent to the subsidiaries of 2 of its equity projects (Millstone, Grammercy; participations $3.75M and $3.205M). All 6 projects were sold Aug 2022 to Jun 2023 to Pedcor-addressed buyers, with UFB purchase loans at 89–93% of price (Northlake $75.0M, Millstone $89.0M, Naples $30.2M). Northlake debt $116.66M → $69.84M; Emerson divisor 352; sample 1.54× → 1.47–1.49×.
GAPS: No recorded mortgage read. Collier clerk refused (Blazor app plus Cloudflare challenge); Hamilton documents are pay-per-document (Tapestry); Marion map server returned HTTP 429. Emerson and Village Green prices withheld on the disclosures. Whether UFB still held its equity at each sale is UNKNOWN.
WILL_NEEDS: Optional browser checks (report § 5): Collier OR 5837/1715 and 6263/1968 plus mortgages; INBiz managers of the "New" sellers; Tapestry documents only if he chooses to pay.
FOLLOW-UP: PROME to route the superseded 1.54× to HOMER and to correct its own SYNTHESIS/name-check (owner PROME). A 2010-tract re-match of 2021 HMDA would add loans the sample could not see (scope: Will/PROME).
