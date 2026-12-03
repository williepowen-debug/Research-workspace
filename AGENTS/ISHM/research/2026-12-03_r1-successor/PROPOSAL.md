# ISHM — R1 successor proposal: key the letter to ISM's published composition

**Written:** 2026-12-03, from 10:37 ET (clock from `date`), Claude Code, Opus 5.5, session ishm-2026-12-03 (PROME prome-58, DOCKET L1080). **Status: PROPOSAL for Will. Nothing is encoded.** The live R1 letter (WQ-643 A, S&P November final) is unchanged in `workbook/EXIT_PROTOCOL.md`; no letter, level, operator or consequence moved.

## Why a successor is needed

| Fact | Source |
|---|---|
| S&P Global's hosts refused this machine on November 25, November 29 and December 1 (HTTP 403) | ISHM STATUS; `research/2026-12-01_pmi-ism/REPORT.md` |
| December 3: **no request made** to S&P Global. A refusing site is a stop (root `CLAUDE.md` § Data Hygiene, Blocked sites); PROME's brief said the same. The one recovery row was retired unattempted | this session |
| The live letter's only print (S&P November final) is therefore graded **CANNOT-FIRE on source, both branches**, for good | EXIT_PROTOCOL § December 1 grade |
| WQ-643 A does not roll to a later month without a new ruling (WQ-601 unit 4) | EXIT_PROTOCOL § R1 |

R1 has no live print. A successor is a change to a frozen letter, so it is Will's call.

## The proposed letter, in full

**R1 — real end-demand, or borrowed?** (successor to WQ-643 A; source ISM)

**FROM state** (unchanged): mixed, selective industrial upturn; durability of broad end-demand unproved.

**Named print:** ISM Manufacturing PMI Report for **December 2026**, released **Tuesday, January 5, 2027, 10:00 ET** (date PRIMARY: ISM's November release text). Vintage: FIRST-PUBLISHED, read at the ISM-authored release. Comparison month: **November 2026** as first published December 1 (New Orders 56.9 · Production 54.8 · Inventories 51.0 · Customers' Inventories 42.6 · production-materials average lead time 91 days).

| Direction | Observation at the named print (ALL conditions in the row required) | State consequence / limits |
|---|---|---|
| **Toward real end-demand** | (a) New Orders index above 50 **and** above 56.9; (b) Production index above 50 **and** above 54.8; (c) Customers' Inventories index below 50 **and** not above 42.6 | FROM mixed, shift toward real end-demand: orders and output both accelerate while customers' stocks stay too low and are not rising, so the orders are not landing as customer stock |
| **Toward borrowed / rolling over** | (a) New Orders index below 50; (b) Inventories index (manufacturers' raw-materials stocks) above 50 **and** above 51.0; (c) production-materials average commitment lead time (Buying Policy) above 91 days | FROM mixed, shift toward borrowed: orders contract while manufacturers keep building input stocks and commit further ahead, the precautionary-buying signature |

**Rules carried unchanged from the S&P letter:** the conditions in a row share one survey root and count as ONE composition observation, never three confirmations · a qualitative research discriminator, not a calibrated numeric gate · GRADE-AT-PUBLICATION, STAND-WITH-ANNOTATION; no re-grade on a later revision (including ISM's annual seasonal-factor revision) · one print only, it does not roll without a ruling · a fire of either branch does not establish a recession or that all US demand is borrowed.

**Rules new to this letter:** strict comparisons at ISM's published precision (one decimal; lead time in whole days) · any of the six December values missing from the release = CANNOT-FIRE for that branch, never benign · ISM's chair commentary and respondent comments are annotation only, never a substitute for a number · the ISM <47 trigger (WQ-507 A) is graded on the same release and stays a separate letter; the two are not independent evidence.

## Source and how this machine reaches it

| Step | Result today (December 3) |
|---|---|
| ISM's newsroom on PR Newswire, `prnewswire.com/news/institute-for-supply-management/` | Plain curl GET, **HTTP 200, 10:32 ET**; lists every 2026 ISM Manufacturing and Services release with its own URL |
| ISM-authored November Manufacturing release (`…manufacturing-pmi-at-55-4-november-2026-ism-manufacturing-pmi-report-302952974.html`) | Plain curl GET, no custom client string, **HTTP 200, 10:34 ET**, sha256 `08b013a1c4bbe1a35f91dfc05831b05a14dffe7654e1a2172c55ae452c7b944a`; all six letter values present (New Orders 56.9, Production 54.8, Inventories 51.0, Customers' Inventories 42.6, lead time 91 days, December release date) |
| ISM-authored November **Services** release, same route | **HTTP 200, 10:32 ET** (today's print) |
| ISM month page on ismworld.org | HTTP 200 on December 1 (cross-check only). ISM's calendar pages sit behind a login and reCAPTCHA check: never bypassed |
| Fallback if PR Newswire fails on January 5 | None. The branch is CANNOT-FIRE; no relay grades it |

Archived: `sources/` here, hashes in `sources/SHA256_AT_RETRIEVAL.txt`.

## What the letter loses against the S&P wording

| # | Loss | Size of it |
|---|---|---|
| 1 | **The stated motive.** The S&P letter needed the issuer to *say* demand broadened beyond precautionary stockbuilding, or to *link* the stock rise to precautionary buying. The ISM letter uses two numeric stand-ins (customers' inventories; how far ahead buyers commit). They show where goods land and how buyers behave, not why | The largest loss. In exchange the letter no longer depends on issuer prose, which is what made both S&P instances CANNOT-FIRE at first |
| 2 | **A different panel.** Different respondents and weighting (ISM weights industries by GDP contribution, per its release). The two disagreed in November: ISM orders rose faster (56.9 from 55.5) while the S&P relay said orders rose more slowly | The successor is not a like-for-like swap; on November data the two surveys would likely have graded differently |
| 3 | **Timing.** ISM December comes January 5, about a day after S&P's final (January 4, rule-derived). S&P also publishes a flash three weeks earlier; ISM has none | About one day on the final; the early flash read is lost |
| 4 | **Comparability with the graded history.** The record has two S&P instances: October (both branches NOT-MET, November 6) and November (both CANNOT-FIRE on source). An ISM instance starts a new record | Nothing is back-filled: ISM is not re-scored onto October or November, and the S&P grades are not re-scored on ISM |
| 5 | **Independence.** R1 and the <47 trigger would ride on one release; the desk loses a second survey as a check on its main read (the S&P headline stays visible only as a relayed, non-grading figure) | Real but small: the S&P read was already unreachable |
| 6 | **Seasonality.** Customers' Inventories and lead times are not seasonally adjusted; December year-end stock management can move them | Raises the chance of a spurious move in leg (c) of either branch |
| 7 | **A harder bar for "real".** November orders at 56.9 is a high base; the S&P comparison base (October new work slowest since March) was soft | Makes the toward-real branch harder to fire than its S&P predecessor |

**What it gains:** a reachable issuer route measured today; published numbers instead of prose; a release the desk already reads monthly; and a free 60-month secondary history (DBnomics mirror, January 2021–December 2025) to price the branches, which S&P never had.

## How often the branches would have fired (descriptive, SECONDARY)

DBnomics mirror of ISM index levels, 59 month-pairs, January 2021–December 2025 (revised vintage, not first-published; `research/2026-11-06_due-items/sources/dbn_*.json`). Legs (a) and (b) only: customers' inventories and lead times are not in the mirror, so the full-branch rates are **lower and UNKNOWN**.

| Test | Count |
|---|---|
| Toward real, legs (a)+(b): orders and production both above 50 and both higher than the month before | 9 of 59 (15%) |
| Toward borrowed, legs (a)+(b): orders below 50, inventories above 50 and rising | 6 of 59 (10%) |
| Orders falling from 55 or more to below 50 in one month (the jump the borrowed branch needs from November) | 2 of 16 |

**Desk forward view, unregistered:** at the December print, toward real about 12%, toward borrowed about 2%, neither about 86%. Real needs output to re-accelerate past 54.8 while orders beat 56.9; plausible only if supply constraints ease. Borrowed needs a seven-point fall in orders in one month. What would change this view: a sharp December drop in the regional orders indexes (Empire December 15, Philadelphia December 17), which would raise the borrowed branch.

## What to do with the old letter's record (recommendation)

| Item | Recommendation |
|---|---|
| October and November S&P letters | Keep both verbatim in `EXIT_PROTOCOL.md`, marked consumed and NOT LIVE, beside their grades |
| November grade | Final: **CANNOT-FIRE on source, both branches**, annotated "relay text points to NOT-MET on both". Never upgraded to NOT-MET from a relay. No recovery: reading S&P's text through another host would route around the issuer's block |
| S&P headline series | Stays in `PRINTS.tsv` as SECONDARY context only (the January 4 row already says no R1 letter rides on it) |
| If Will declines the successor | R1 stays with no live print and the state stays mixed; the desk carries R1 by narrative until the R0 usefulness review, January 29, 2027 |
| If Will approves | ISHM encodes the letter as § R1 in one edit, moves the S&P November letter to the consumed section, and adds the R1 grade to the January 5, 2027 ISM docket row. No other rail moves |

## Alternatives considered, not proposed

| Source | Why not |
|---|---|
| Regional Fed five-district orders and inventories | Reachable and issuer-published, but a regional mix on five dates a month; the desk already recommended no band on it (survey calibration, November 6) |
| Census M3 core orders against inventories-to-shipments | Hard data in nominal dollars, revised, out five weeks after month end; cannot speak to motive at all |
| S&P via a relay (news wire text) | A relay cannot grade an issuer letter; rejected by the letter's own rule |

**Who decides:** Will (WQ-643 A successor; WQ-601 unit 4). PROME registers the WILL_QUEUE row; ISHM encodes only on his word.
