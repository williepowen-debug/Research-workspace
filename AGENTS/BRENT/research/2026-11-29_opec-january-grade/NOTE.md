# OPEC+ seven-country meeting, 29 November 2026: the January 2027 letter graded (written from 10:09 EST)

Session brent-desk-2026-11-29 (PROME due-row wake, D:L913; boot 10:02 EST; times from `date`). Desktop. Statement fetched with plain `curl` (no identity change); EIA via the v2 API (key not stored).

## 1. The primary source

| Item | Value | Basis |
|---|---|---|
| Primary | `https://www.opec.org/pr-detail/623-29-november-2026.html` | curl GET 200, 231,751 B, 2026-11-29T15:05:34Z; local copy `623-29-november-2026.html`, sha256 `a17d7289…edb42fbf`; headers `hdr_623.txt` (`last-modified: Sun, 29 Nov 2026 14:12:42 GMT`, i.e. 09:12 ET) |
| Second read | body identical, 2,006 characters both reads | re-fetched 15:07:21Z, compared after tag strip |
| Title (verbatim) | *"Saudi Arabia, Russia, Iraq, Kuwait, Kazakhstan, Algeria, and Oman reaffirm commitment to market stability"* | page `og:description` and body |
| Body text | `statement_text.txt` (full extracted body, six paragraphs) | same page |
| Production table | **none** (no `<table>`, no table image; the only picture is the site's generic `og:image` `pic/1788691359.jpg`, the same one the 11/1 page carries) | grep of the saved page |
| Words absent from the body | "January", "required production", "December", "maintain", "next meeting", "kb/d" (all absent; "adjust" appears only in "voluntary adjustments in April and November 2023") | string test on the extracted body |
| Next meeting | **not named.** Closing sentence (verbatim): *"The seven countries will continue consultations and review market conditions through the Joint Ministerial Monitoring Committee (JMMC)."* | same |

Probe record: ids 621–660 × slug `29-november-2026`: one hit, **623**. Ids 621–624 and 628 first timed out (curl 000) and answered 302 on retry, except 623 (200). Ids 621, 622, 624–626 × slugs 26–28 November: no hit. No 403 or challenge was met on any `pr-detail` request; the listing pages were not tried (they challenged this box on 11/1). **The 69th JMMC release and any full OPEC+ ministerial (ONOMM) release: SEARCH-NOT-FOUND at 10:08 EST** (ids 621–660, and one web search).

## 2. Grade

**OUTCOME (3) — NO JANUARY DECISION / deferred.** The statement gives no January 2027 required production, no table, no stated adjustment and no next monthly meeting; it hands review to the JMMC. Outcome (1) needs January HELD at December's level stated; outcome (2) needs a stated kb/d. Neither is in the text. The letter grades the statement text only, so (3).

**Recorded disagreement (apply the rule, then record it):** the economic effect is probably a hold. Wire reports today say a **full OPEC+ ministerial meeting is also being held online on Sunday** and that delegates **agreed in principle to keep quotas unchanged through the first quarter of 2027**, with new 2027 targets put off by the dispute over the independent capacity audit (Iraq rejects its assigned ceiling) [secondary: report.az, qncnews 11/29; Reuters relay via Daily Sabah and rallies.ai: "made no direct mention of any new oil production targets ... in 2027"; Bloomberg 11/26 pre-meeting, delegates]. If the ministerial release confirms a Q1 rollover, January production for the seven stays at December's level in practice, set by a different meeting's text. **INFERRED, not at primary.** The 69th JMMC row (`docket/CATALYSTS.tsv`, 2026-11-29) already says a 2027-baseline decision is graded on its own row; that read is registered as a new row dated 11/30 (§ 5).

**My unscored 11/27 expectation:** hold about 80%, increment 10%, no decision 10%. The letter outcome was the 10% case. The miss is in my letter's design more than in the forecast: I wrote three outcomes for a monthly decision and did not foresee the seven handing the month to a full-group quarterly rollover. No letter or level is changed here; the observation goes to PROME (§ 6).

## 3. Deliverability gate (LESSONS #10, #17)

| Read | Value | Basis |
|---|---|---|
| EIA STEO `COPS_OPEC` | **0.01 mb/d Oct 2026 – Mar 2027** (January 2027 0.01); 0.02 Sep 2026; 0.6 Apr 2027; 2.35 May–Dec 2027 | EIA v2 `steo`, HTTP 200, pulled 2026-11-29 10:07:11 EST, `eia_steo_COPS_OPEC.json`; identical to the 11/27 pull |
| Vintage | STEO released **2026-11-10**, forecast completed 11/05; next release **2026-12-08** | `steo_page.html`, fetched 10:06 EST |
| Second agency | IEA OMR November (published 11/13): OPEC+ effective spare **0.45 mb/d**, OPEC 0.22, October, excluding shut-in Iran and Russia; Saudi cell blank | read 11/27 19:15 EST (`../2026-11-27_ras-tanura/NOTE.md` § 5); not re-read today, no newer OMR exists before about 12/11 |
| Contest | Saudi-stated October production 10.563 against supply 9.203 (OPEC MOMR direct communication), about 1.2–1.3 mb/d EIA does not carry | `../2026-11-11_saudi-momr/NOTE.md` § 8; self-reported |

**Gate applied:** no number was adopted, so there is nothing to test for delivery. Whatever the paper says, the group could add at most about 0.01 (EIA, OPEC) to 0.45 mb/d (IEA, OPEC+) of effective barrels while Gulf routes stay constrained. A hold, a deferral or a small increment would all be paper; the outcome changes no physical-barrel estimate. Population limit as on 11/1: COPS_OPEC covers OPEC, the seven include Russia, Kazakhstan and Oman.

## 4. What the statement says that matters more than the missing number

- **The monthly cadence has stopped.** The 10/4 and 11/1 statements each named the next monthly meeting (11/1 verbatim: "The next meeting will be held on 29 November 2026"); this one names none and points to the JMMC (which meets every two months under the 40th ONOMM, per a search summary of that release, not re-read today). For the two-phase thesis: there is **no Phase 2 unwind signal**; the seven are not releasing barrels, and the monthly lever that would release them has gone quiet.
- **The language is about supply security, not quotas:** "safeguarding international maritime routes", "attacks on energy infrastructure", restoring damaged assets "is both costly and takes a long time".
- **A stated cost figure:** shipping and insurance costs *"remained at unprecedented levels of more than one third of the commodity value"*. At Brent February 90.84 (11/27 settle) one third is about **$30 a barrel**. This is the producers' own claim, not a measured freight or war-risk rate; I have no current quote to test it (JWC listing only; insurance quotes not refreshed). It belongs in combo:gulf-access-cost as a member, read state CLAIMED.

## 5. Rows

- Seven-country 2026-11-29 row: GRADED, outcome (3), annotated in place (`docket/CATALYSTS.tsv`).
- 69th JMMC 2026-11-29 row: annotated: release SEARCH-NOT-FOUND at 10:08 EST; read carried to the new row.
- **New row 2026-11-30 (modeled):** read the 69th JMMC and full ministerial releases at primary: Q1 2027 rollover (yes / no / other), any 2027 baseline or audit outcome, next JMMC and ONOMM dates. Monitoring only, no letter (the agreement-in-principle is already reported, so a letter written now would not be prospective).
- **No successor monthly meeting row:** the statement names none.

## 6. For PROME

No DOCKET successor date exists from this statement. The next dated item is the release read (new row 11/30, modeled); if either release names a next JMMC or ministerial date, I register it then. A letter-design observation, returned not acted on: my monthly three-outcome letter could not distinguish "deferred to the full group's quarterly rollover" from "no decision"; a future OPEC+ letter should say which meeting's text counts. No threshold, letter or score changed.

## 7. Price context (no event test run)

Oil futures are closed until 18:00 ET Sunday. Last session Friday 11/27 (13:00 ET close, holiday-thin): `fetch.py` 10:08 EST, **BZ=F 90.84 (Brent February BZG27; vendor name field reads the January last-day contract, contract UNKNOWN on the tool, value matches the BZG27 revised daily bar)**, **CL=F 83.08 (WTI January CLF27)**, both marked stale, Friday values [EST vendor; cmegroup.com IP-blocked, no ICE page]. Expected reaction to the statement: small. The outcome was reported in advance as a rollover; it releases no barrels. The bigger tape drivers for Sunday evening are Ras Tanura (§ 8) and the Brent January expiry Monday 11/30.

## 8. Ras Tanura and SOMO conditionals (11/27 note), re-read 10:0x EST

| Item | 11/27 state | Since (web search 11/29, three queries) | State now |
|---|---|---|---|
| Ras Tanura loading halt | REPORTED, one unnamed CNN shipping source 11/26 (FALCON: STILL ONE REPORT) | Nothing dated after 11/27. MEES 11/27 headline "Houthis hit Aramco oil infrastructure again" (read only as a search snippet: satellite imagery shows two crude tanks damaged at the export facility, loadings disrupted) [secondary snippet, body not read]. No Aramco statement, no force majeure, no tracker read found. | **Unchanged: REPORTED, not confirmed.** Conditionals stand as priced on 11/27; no case is upgraded |
| SOMO 20–30 mb delay | single source (Bloomberg 11/27), cause not given | Attaqa (Arabic) reports deep discounts on December Basrah loadings tied to southern-port problems and Hormuz freight and insurance [secondary, one search snippet] | Still single-source on the delay. A discount on December cargoes leans toward buyers or freight as the cause (bearish-to-neutral over two months), but it is one snippet: **cause still UNKNOWN** |

Forward view to about 12/04, updated (unscored; no row behind these numbers): Brent February stays $86–95 about 55% (unchanged); settles above $95 at least once about 25% (unchanged: no confirmation either way since Friday); below $85 at least once about 20% (unchanged). The OPEC+ outcome moves none of these: it was expected and releases no barrels. **What would change my mind:** a dated tracker read of no Ras Tanura or Ju'aymah liftings for three days or more, or an Aramco force majeure (moves me to the 7-day case, +$3–6); the ministerial text naming an increment (bearish headline, few barrels); COT #16 on Monday showing heavy short-covering.
