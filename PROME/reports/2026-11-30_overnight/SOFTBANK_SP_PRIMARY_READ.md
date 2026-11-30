# SoftBank and S&P: what the relayed report actually rests on

**Task:** Will's option 9, approved 01:08 ET 2026-11-30: read the SoftBank report at the source. **Reader:** read-only researcher for PROME. **Written:** 2026-11-30, about 01:30 ET. **Requests used:** about 23 (9 searches, 10 page reads, 4 plain `research-bot/1.0` downloads).

Tags: **VERIFIED** = I read it at the primary myself · **RELAYED** = a quotation, a news report or a desk's reading · **INFERRED** · **UNKNOWN**.

---

## 1. The whole story

S&P's own text could not be read: S&P's site refused this reader (HTTP 403, 06:25 UTC), so **nothing below is S&P's own wording**. The best available source is Bloomberg's story of 25 November 2026 (Takahiko Hyuga, 22:00 ET, republished on Yahoo Finance). It says that "S&P Global Ratings said this month that key metrics were approaching the tolerance limits for its rating on SoftBank. It estimated the loan-to-value ratio has risen above 30%, approaching its 35% threshold for considering a downgrade." (RELAYED.) S&P took **no rating action**. SoftBank's own investor deck of 10 November 2026 gives S&P at BB+ (one notch below investment grade), with the outlook moved from **Negative to Stable on 16 July 2026**, and Fitch at BB+ Stable, first rated on 11 September 2026 (VERIFIED, SoftBank's own disclosure).

The three desks that named it are SAM, SHADE and RED. All three took it from a single WALTER card (SIG-W-20261127-012), which took it from The Economy (27 November), which was repeating Bloomberg. Their core sentence matches Bloomberg. Two wording problems remain:
- They call 35% a "downgrade trigger". Bloomberg's words are "threshold for **considering** a downgrade": a point where S&P starts reviewing the rating, not an automatic cut.
- SHADE's later memo says "S&P negative outlook since March 2026". That has been out of date since 16 July.

One piece of context none of them carried: on S&P's own measure, SoftBank's loan-to-value was already **33% at the end of December 2025** (RELAYED, Japanese wire summary of S&P's March action). So "above 30%" is not new territory. It is a return toward the level S&P had in March, when it cut the outlook to negative.

## 2. The three desks against the source

| Desk | Its sentence (exact, from its own file) | What it rests on | Verdict |
|---|---|---|---|
| **SAM** | "S&P reported to put leverage above 30% vs a **35% downgrade trigger** (relay of Bloomberg; S&P not read)" (`PROME/inbox/processed/2026-11-29_from-SAM_catch-up.md` line 16). KB-SAM-262: "S&P: SoftBank LTV 'above 30%' vs a 35% downgrade trigger (The Economy relaying Bloomberg 11/27; S&P not read; S&P basis ≠ SoftBank's own)" | WALTER card 20261127-012 (SAM board_log: "card 20261127-012 (S&P line logged, sent to TERRY)") | **MATCHES** Bloomberg. Against S&P's own text: **CANNOT TELL** (S&P unread). "Trigger" slightly overstates "threshold for considering". SAM's caveats (S&P not read; S&P's basis is not SoftBank's) are correct. Its "about 4–5 points away, roughly Arm $100–115" is SAM's own guess, labelled INFERRED, not S&P's method |
| **SHADE** | Catch-up: "S&P says its loan-to-value is above 30% against a 35% downgrade trigger, rating BB+, no action" (`…_from-SHADE_catch-up.md` line 8, tagged "relays, not read at Bloomberg/S&P"). Sunday-night memo: "No new SoftBank rating action found (secondary search; **S&P negative outlook since March 2026**)" (`…_from-SHADE_sunday-night.md` line 24) | WALTER cards 11/27-010 and -012 | Catch-up line: **MATCHES** Bloomberg, with the same "trigger" wording issue. Sunday-night outlook line: **DIFFERENT CLAIM, and out of date**. The negative outlook of 3 March 2026 was reversed to Stable on 16 July 2026 (VERIFIED in SoftBank's deck). WALTER's card itself said "outlook stable since July" |
| **RED** | KB-RED-109: "SoftBank S&P loan-to-value above 30pct against a 35pct downgrade trigger, BB+ S&P and Fitch, no downgrade [relay of Bloomberg, card -012]" (also RED STATUS S71 and NEXUS_BRIEF line 8, "Logged, not weighed") | WALTER card 20261127-012 | **MATCHES** Bloomberg, with the same "trigger" wording issue. "BB+ S&P and Fitch" is VERIFIED at SoftBank's IR page. Correctly given no weight |

**Chain (VERIFIED in the repository; the external links RELAYED):** Bloomberg, Hyuga, 2026-11-25 22:00 ET → The Economy (economy.ac), Anne-Marie Nicholson, 2026-11-27 02:05 → WALTER card **SIG-W-20261127-012**, item 1 ("The Economy 11/27 relaying Bloomberg (read); Bloomberg 403") → SAM, SHADE, RED. **All three trace to one relay.** The other desks that carried a SoftBank item (BOND, WATT, CRUISE, AEOLUS, GIBBS) dealt with a separate correction card about the September bond deal and the CDS level, and none of them repeated the S&P claim.

A small attribution slip upstream: the card files the LTV line under "The Economy relaying Bloomberg". The Economy's own text gives it to "S&P Global Ratings" without naming Bloomberg, and credits Bloomberg only for the CDS (credit default swap) and bond-spread data (RELAYED, my read of economy.ac). Bloomberg's own story does carry the sentence, so the substance is unaffected.

## 3. What S&P said: quotations, rating and stated triggers

**S&P's own November 2026 publication: UNKNOWN.** I could not read it, and I do not know its date or its type (bulletin, research update or comment). Bloomberg says only "this month". spglobal.com refused (403).

| # | What | Quoted text | Source, retrieved | Tag |
|---|---|---|---|---|
| a | S&P, November 2026 | "S&P Global Ratings said this month that key metrics were approaching the tolerance limits for its rating on SoftBank. It estimated the loan-to-value ratio has risen above 30%, approaching its 35% threshold for considering a downgrade." | Bloomberg (Hyuga), 2026-11-25 22:00 ET, at finance.yahoo.com/technology/ai/articles/softbank-credit-risk-tops-500-030009520.html, read about 06:24 UTC 11/30 | RELAYED (quotation of S&P, not S&P's text) |
| b | Same claim, second outlet | "S&P Global Ratings recently estimated SoftBank's loan-to-value (LTV) ratio at more than 30%." "S&P's threshold for considering a downgrade is 35%." Also: S&P raised the outlook "from 'negative' to 'stable' in July", saying "a sharp rise in Arm's share price since the end of March … brought its LTV ratio below expectations." | The Economy, 2026-11-27, economy.ac/news/2026/11/202611300671, read about 06:24 UTC | RELAYED |
| c | Rating now | S&P **BB+**, outlook "Negative → Stable (Jul 16)"; Fitch BB+ Stable, "Sep 11 Newly obtained"; JCR A, outlook Negative. Slide note "As of Nov 10, 2026" | SoftBank Q2 FY2026 investor presentation, Finance 31 "Historical Credit Ratings", group.softbank/media/…/investor-presentation_q2fy2026_01_en.pdf, downloaded 06:26 UTC (copy saved) | VERIFIED (SoftBank's disclosure of its ratings) |
| d | Rating table | Fitch BB+, JCR A / J-1, S&P BB+; "As of November 10, 2026" | group.softbank/en/ir/stock/rating, 06:23 UTC (copy saved) | VERIFIED |
| e | Before: March 2026 action | Outlook Stable → Negative, BB+ affirmed, over the extra $30B for OpenAI. S&P's loan-to-value "33% at end-December 2025", expected to worsen by about 4 points, "likely to exceed the 35% guideline for considering a downgrade"; downgrade pressure rises if "LTV stays above 35%", Arm falls sharply, the OpenAI listing slips, or unlisted assets stay high | asset-alive.com (Japanese wire summary, 2026-03-03 16:58 JST); Bloomberg Línea (2026-03-03): S&P "We view OpenAI as one of its lowest-credit-quality investments"; outlook could improve with IPOs (including OpenAI) and asset sales | RELAYED |
| f | July 2026 action | Negative → Stable, BB+ affirmed, liquidity "adequate"; base case "did not factor in an OpenAI IPO"; "S&P estimated June LTV at 20%–25%" | l0g.fr analysis (2026-10-15), citing S&P's 16 July 2026 opinion, which it says it read only in part | RELAYED (one secondary; the 20–25% figure is not corroborated) |

**Before and after:** before November, BB+ Stable since 16 July 2026. After the November statement, still BB+ Stable, and no action was found (VERIFIED for SoftBank's deck as of 11/10; INFERRED for 11/10 to 11/30, from SAM's TDnet and press-list reads through 11/30 09:00 JST, RELAYED).

**Downgrade triggers S&P has stated (all RELAYED):** S&P-basis loan-to-value at or above **35%** makes S&P *consider* a downgrade. In March, S&P also named a sharp fall in Arm, a later OpenAI listing, and unlisted assets staying above about half of the portfolio. S&P's ratio counts margin loans and investment commitments that SoftBank's own ratio handles differently, so the two cannot be swapped for each other.

## 4. SoftBank's own loan-to-value and ceiling, against SAM

| Item | Figure | Date / basis | Tag |
|---|---|---|---|
| SoftBank's own loan-to-value, latest disclosed | **15.9%** = ¥11.30T adjusted net debt ÷ ¥71.14T value of holdings (USD/JPY 157.35) | 30 Sep 2026, SoftBank data sheet p.17, published 10 Nov 2026 | VERIFIED |
| Prior quarters, own basis | 17.0 · 16.5 · 20.6 · 17.0 · 13.0 · 15.9% | quarter-ends from 30 Jun 2025 to 30 Sep 2026, same sheet | VERIFIED |
| Policy | "Maintain LTV below 25% in normal circumstances (upper threshold of 35% even in extraordinary circumstances)"; "Financial policy remains unchanged" | Investor presentation Finance 5 and 33, 10 Nov 2026 | VERIFIED |
| S&P's measure, for comparison | 33% (31 Dec 2025, when SoftBank's own was 20.6%); 20–25% (June 2026, own 13.0%); "above 30%" (November 2026) | see §3 | RELAYED |
| **SAM, early November** | ~22% on SoftBank's definition, ~24% if the $10B OpenAI loan SoftBank guarantees is added, against the 25% ceiling. Basis: SAM's roll-forward of the 9/30 filing to later Arm prices | 2026-11-06, `PROME/themes/ellison/log.md` line 11 | RELAYED (SAM estimate) |
| SAM, restated | 22.5% at Arm $183.26 (11/10). The OpenAI loan turned out to be already inside SoftBank's ratio, so the "24% with" variant falls away | KB-SAM-261, graded CONFIRMED by SAM against its own pre-registered 21.6% | RELAYED |
| SAM, latest | 23.1 / 23.4 / 23.6% at Arm $171.55 (11/27 close), USD/JPY 159.515; 25% at about Arm $146–150 | `AGENTS/SAM/STATUS.md` line 14; KB-SAM-262 | RELAYED (SAM arithmetic) |

**Comparison:** SAM's figures are on **SoftBank's own basis**, and they are consistent with the disclosed 15.9% after Arm's fall. They are a projection, not a disclosure. S&P's "above 30%" is a different, stricter measure. The gap between the two has run about 7 to 15 points this year: 33% against 20.6% in December 2025, and 20–25% against 13.0% in June 2026 (INFERRED from the RELAYED S&P figures and the VERIFIED own figures).

**There are two different 35%s.** SoftBank's own "extraordinary" ceiling is 35% on its own measure. S&P's downgrade-review line is 35% on S&P's measure. SAM keeps them apart. Treating the two as one would make SoftBank look about twice as close to its own emergency limit as it is.

## 5. Why it matters for the AI-debt financing theme

The theme (`PROME/themes/ellison/README.md`) asks whether AI-buildout financing is moving onto collateralized holding-company balance sheets, naming "Masayoshi Son on Arm and OpenAI stock", all tied to one unproven payer, OpenAI. What the evidence here supports:
- **SoftBank's rating room moves with Arm's share price and OpenAI's value.** S&P raised the outlook in July because Arm rose. By November S&P was again saying the metrics were near its limits. That is a credit rating driven by the market value of the shares behind the debt, which is the mechanism the theme proposes (RELAYED on S&P's reasons; INFERRED as support for the theme).
- **S&P calls OpenAI one of SoftBank's lowest-credit-quality holdings** (March 2026, RELAYED).

What it does **not** support:
- Any spread of stress to a lender, a Japanese bank or Oracle. None was found here.
- The theme's "Ellison" leg. Nothing in this read touches it.

The one documented US link is Athene's $4,846M of SoftBank-linked paper at 9/30 (SHADE, RELAYED). It is a holder, not evidence that anything has been passed on.

## 6. Forward view (mine, unscored)

- **What I expect:** no S&P rating change on SoftBank before its Q3 FY2026 results (about mid-February 2027, INFERRED from the usual calendar). S&P's own pattern this year was to move the outlook first: negative in March, stable in July. A move straight to a downgrade is the less likely route.
- **The meaningful alternative:** S&P moves the outlook back to Negative within about three months, roughly 1 in 4 to 1 in 3 by my estimate. It would most likely come with an Arm drawdown (Arm $171.55 on 11/27), a write-down or delayed listing for OpenAI, or more borrowing against holdings. An actual cut to BB by end-February 2027 I put near 1 in 10.
- **Horizon:** to about 28 February 2027.
- **What would change my view:** S&P's own November text, if it gives a number or an explicit outlook condition. A disclosed SoftBank asset sale or margin-loan paydown would lower the odds. A fall in Arm toward the $130s would raise them. So would SoftBank's next own-basis ratio, at 12/31, crossing 25%.

## 7. BLOCKED and UNKNOWN

**BLOCKED (not retried, no workaround used):**
- **spglobal.com** (`/ratings/en/search?query=SoftBank Group`): HTTP 403 to `research-bot/1.0`, 06:25 UTC 11/30. S&P's own text was not read.
- **Bloomberg.com**: 403 to WALTER on 11/27, per card -012. Not requested again; read through the Yahoo syndication instead.

**Failed, not blocks:**
- finance.yahoo.com's March 2026 Bloomberg story returned 404.
- marketscreener.com's "S&P revises SoftBank outlook to stable" page returned empty.
- bondblox.com showed a headline only.

**Not attempted:**
- TDnet: SAM read the full TDnet lists through 11/30 09:00 JST and found no 9984 filing (RELAYED).
- Reuters directly.
- Any S&P Japan page (same blocked domain).
- cmegroup.com and Quartr: not used, as instructed.

**UNKNOWN:**
- The date, document type and exact wording of S&P's November 2026 statement.
- S&P's exact November ratio (only "above 30%").
- Whether S&P set a new condition in November.
- The July 2026 action's own wording, and its 20–25% June figure (one secondary).
- S&P's precise adjustments to the ratio (margin loans and commitments are named in secondaries only).
- Whether any S&P action happened between 11/25 and 11/30. None was found, through secondaries and SoftBank's own pages only.

**Saved primaries** (`PROME/reports/2026-11-30_overnight/softbank_sources/`):
- `group-softbank_ir_rating_2026-11-30.html`
- `sbg_earnings-datasheet_q2fy2026_02.pdf`
- `sbg_investor-presentation_q2fy2026_01_en.pdf`
