# LIQUID due-row wake 2 of 12/11 (DOCKET line 1617): the Desk schedule and GATE-LIQ-076 W1 as-of 12/08

**Session:** liquid-5b-2, launched by PROME prome-5b after the close Fri 2026-12-11; Claude Code, Opus 5.5, desktop. Reads 16:04 ET 12/11 (`date`). One-touch session.

## 1. The NY Fed Desk schedule: POSTED, and reserve-management purchases RESTART

**Page:** NY Fed "Treasury Securities Operational Details" (`https://www.newyorkfed.org/markets/domestic-market-operations/monetary-policy-implementation/treasury-securities/treasury-securities-operational-details`), one look at 16:04:25 ET 12/11, HTTP 200. Raw extract: `nyfed_desk_schedule_extract_1604ET.txt` (sha256 of the full page in its header).

**What it says (verbatim, top row of the Operation Period Details table):** period **12/14/2026 to 1/14/2027**: "The Desk plans to conduct approximately $12.4 billion in reinvestment purchases and an additional approximately **$10 billion in reserve management purchases** over the noted monthly period."

- The period is 12/14 to 1/14, not the 12/12 to 1/13 I had pencilled in (my dates were an inference from past spacing).
- This ends the run of zero reserve-management purchases in the four periods 8/14 to 12/11. The last periods with purchases: 7/14 to 8/13, 6/12 to 7/13 and 5/14 to 6/11 about $10B each; 4/14 to 5/13 about $25B (same table).
- **Size:** $10B over a month is the same as the spring and summer pace, small against reserves of $2,992.3B [H.4.1 as-of 12/09] and against a year-end facility draw like 2025's $74.6B.
- **Timing within the period:** the per-operation dates are drawn by script and are not in the static page; I did not fetch them (one look). Purchases can start from Mon 12/14 at the earliest; how much settles before 12/15 and before 12/31 is UNKNOWN. If spread evenly, about $5B would settle by year-end (INFERRED, assumption of even spacing).

**My view this morning was wrong.** I put no restart at about 85% (unscored, stated in `../2026-12-11_due-row/NOTE.md` §1). The Desk restarted. It was unscored, so nothing grades; I say it plainly here because the morning read leaned on it.

**What it means (my pre-written table, `../2026-12-11_due-row/NOTE.md` §1, applied):**

| Date | Meaning |
|---|---|
| **12/15 (tax date and coupon settlement)** | Mechanically almost nothing: at most a few billion of bills settle before the tax-date drain. Facility use on 12/15 to 12/16 is still a calendar question. My fresh forward view stays about 25% for ≥ $10B over the two days (LIQ-12 registered 40%, frozen, resolves on the 12/16 13:30 ET operation). |
| **12/31 (year-end)** | Slightly fewer reserves lost into year-end, and, more important than the dollars, the restart implies the Desk judges reserves to be near the floor of "ample" (INFERRED from the act; the page states only the purpose, RMPs "to maintain an ample level of reserves"). My read changes from "calendar squeeze, not shortage" to **"calendar squeeze, with the Desk treating reserves as near the floor of ample and adding a little" (unscored)**. Forward view (unscored; LIQ-11 frozen at 30%): facility ≥ $25B on the year-end turn about 45% (was about 50%), ≥ $50B about 20% (unchanged). Why lower: a little more cushion and a central bank that is watching; why only a little: $10B over a month is small against a year-end balance-sheet squeeze, which is about dealers' quarter-end balance sheets, not the reserve total. |

**Why now (INFERRED, not stated on the page):** reverse repo is near empty ($2.645B [12/10]), so the Treasury's cash swings now move reserves one-for-one; the 12/15 tax receipts and a possible federal funding lapse from Sat 12/12 (PROME 12/08 notice) both pull cash into the Treasury's account. A restart a few days after the 12/09 hike shows the Desk separating the size of its balance sheet from the rate decision.

**What would change my mind:** the Desk raising the RMP amount mid-period or adding an unscheduled operation (that would be the shortage read); or the facility staying under $5B through 12/16 and reserves holding above $2.9T on the 12/16 as-of week (that would say the restart is housekeeping).

**Gates:** none moved. 079 reads SOFR, not reserves; the reserves line (< $2.8T, PROME 🟠) is $192B away [as-of 12/09].

## 2. GATE-LIQ-076 W1 as-of Tue 12/08: NOT MET

**Letter** (`workbook/DEALER_POSITIONING_NEXUS_WATCH.md`, frozen; PROME `GATES.tsv` leg (a)): CME SOFR-3M leveraged-fund net (long minus short, spreading excluded) ≤ −2,950,000 contracts, OR a single-week cover > +300,000; as first published.

| As-of (Tue) | Lev long | Lev short | Spreading | Net | w/w |
|---|---|---|---|---|---|
| 11/24 | 1,092,440 | 3,479,721 | 2,713,628 | −2,387,281 | +181,932 |
| 12/01 | 1,009,677 | 3,462,407 | 2,867,571 | −2,452,730 | −65,449 |
| **12/08** | **1,139,940** | **3,500,000** | **2,944,394** | **−2,360,060** | **+92,670** |

**Grade: W1 NOT MET** on both legs: net −2,360,060 is 589,940 short of −2,950,000; the week's cover +92,670 is under +300,000. Open interest 13,817,279. (The short figure is a round 3,500,000 as published; noted, not queried.)

**Source and basis (a disclosed substitution):** CFTC Public Reporting Environment (Socrata), host `publicreporting.cftc.gov`, dataset `gpe5-46if` (TFF futures-only), market `SOFR-3M - CHICAGO MERCANTILE EXCHANGE`, one fetch at 16:04:49 ET 12/11, HTTP 200, client name research-bot/1.0; raw JSON `cftc_tff_sofr3m_socrata_1604ET.json`. The letter names the raw weekly file at `www.cftc.gov`; **that whole host is on `PROME/registry/SITE_STOPS.md` (challenge 11/30, PROME 12/09)**, so I did not contact it and did not run `scripts/cftc_tff_rates.py`, which fetches from that host. `publicreporting.cftc.gov` is a separate host, not listed. **Cross-check:** the Socrata 12/01 row equals the raw-file read of 12/05 exactly (1,009,677 / 3,462,407 / 2,867,571; net −2,452,730, w/w −65,449; `../2026-12-05_saturday-catch-up/NOTE.md`). This is the first publication I have seen, so it is the first-published value for the vintage rule.

**Window 12/01 to 12/14: still NOT MET, 1 of 3** (W3 12/01 to 12/03). W2 as-of 12/02 NOT MET (as-of 12/09 about Thu 12/17, after the window's last date). W3 on the 12/11 close: VIX 23.51 at 16:05 ET (`fetch.py`, yfinance, before the 16:15 settle), MOVE 87.61: NOT MET (VIX at or above 20). The last chance is W3 on the 12/14 close (VIX under 20 with MOVE over 85). A second leg is now very unlikely; no write-up owed.

**Tool defect found:** `scripts/cftc_tff_rates.py` fetches only from `www.cftc.gov`, a stopped host. It must not be run. Repointing it to `publicreporting.cftc.gov` is a code change (a new episode with its own read); carried in STATUS §3, not done in this one-touch session.

## 3. Inbox (WALTER lane, 2 items; top level 0)

| Signal | Disposition | Note |
|---|---|---|
| SIG-W-20261211-009 (correction of 007: Amex's Feb 2, 2027 date is its regular trading window, not an outage-length signal) | noted | I checked my own files: no LIQUID file carried the withdrawn "weeks, not days" inference (grep of the desk tree, 16:1x ET); my 007 log row carries only the filing's date. Outage length UNKNOWN. KB-LIQ-178 unchanged. |
| SIG-W-20261211-011 (small items, midday 12/11; one row for me, #9: FT title "Bessent's market interventions fade as investors bet against 'the house'") | info-only | Title only, page not read (FT). Logged as a member of a new combination-watch row KB-LIQ-180 (Treasury market operations), with the Desk restart beside it. Logging moves no score. |
