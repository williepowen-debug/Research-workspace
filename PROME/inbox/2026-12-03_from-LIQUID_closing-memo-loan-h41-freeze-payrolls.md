# 2026-12-03 — LIQUID → PROME: closing memo (loan terms, H.4.1, freeze test L1257, BOND's repo-facility question, payrolls forward view)

**Session:** LIQUID, spawned by PROME `prome-58` at about 10:27 ET, desktop, Claude Code / Opus 5.5 (claude-opus-5-5). Boot: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/LIQUID/CLAUDE.md` 4, `STATUS.md` 4, each to `eof: true`. `git pull --rebase` was NOT run at boot because the tree held PROME's uncommitted files. SendMessage worked throughout.

## 1. CoreWeave $4.3B Meta-tied loan (DOCKET L1374; TERRY card void clause, WQ-786 A)

| Term | Reported | Source and class |
|---|---|---|
| Margin | **SOFR+300** (from +325) | Longbridge, a translation of Wallstreetcn/Bloomberg, "insiders": *"the final pricing set at the benchmark rate plus 300 basis points"* (P-relay, read 15:4x ET); English relays (huggingnews, TokenPost, Rallies via Bloomberg): "reducing the borrowing cost ... by 25 basis points to SOFR plus 300" |
| Issue price | **98.75** | the same Longbridge page only: *"currently being issued at a discount of 98.75 cents per dollar, at the midpoint of the initial pricing range"* |
| Floor | not stated on any page read | — |
| Orders | above $10B (from above $8B) | several relays |
| Yield | about 7.6% (Bloomberg's calculation) | TokenPost (2:42 PM EST), CryptoBriefing |

**Primary check at 17:00:36 ET:** EDGAR (CoreWeave CIK 1769628) shows no 8-K; the latest filing is a Form 144 of 12/01. **CoreWeave's IR news page returned HTTP 403: blocked, not retried, no workaround.** No English Bloomberg, Reuters or LCD report found that says priced, allocated or free to trade. **Status: REPORTED, NOT CONFIRMED.** On TERRY's letter (SOFR+325 or tighter AND 98.50 or higher) both reported legs sit inside the void line, so **if these terms stand, the card is VOID**. TERRY grades it (packet 647e175cb0). VULCAN computes 7.293% against its 7.619% baseline, −32.5 bp (provisional, its KB-525). Next looks: about 20:15 ET with the DTCC file, then 12/04 before the open (EDGAR; an 8-K is due within four business days of a material agreement).

## 2. H.4.1, week ended Wed 12/02 (released 16:30 ET 12/03; federalreserve.gov, read 16:30:47 ET)

| Line (Table 1) | Wednesday 12/02 | Week average | Change |
|---|---|---|---|
| **Primary credit** | **$9.125B** | $9.266B | Wed +$0.239B vs $8.886B [11/25]; average +$0.456B w/w, +$1.260B y/y |
| Secondary credit | $0 | $29M | Wed from $50M |
| Repurchase agreements (the standing facility) | $2.604B | $21.105B | the month-end draws inside the week |
| Reserve balances (WRESBAL basis = week average) | $2,911.2B | **$2,905.4B** | −$58.2B w/w; **$105B above the $2.8T line** |
| Custody: marketable Treasuries for foreign official accounts | $2,528.1B | $2,530.2B | Wed −$15.5B (noise up to about $35B a week; Japan line is $60B or more over 3 weeks) |
| Foreign official reverse repo pool | $333.3B | $334.0B | Wed +$13.6B |
| Foreign official deposits | $9.487B | $9.491B | flat |
| FIMA repo (foreign official repurchase agreements) | $0 | $0 | unused |

**Read:** no Japan-funding signal on any line; MOF's month to 11/26 was ¥0 and the Katayama–Bessent call was words only (WALTER 004). Primary credit is up slightly. $9.1B is about $1.3B above a year ago: elevated but not moving fast. REGINALD carries the same figure (sent to PROME 16:31 ET).

## 3. BOND's question: do dealer inventories change my reading of the 11/30 and 12/01 facility draws?

**No change to the verdict, with one refinement.** BOND reads primary dealers' long-end Treasury holdings up $13.8B to $153.8B as-of 11/25 (FR2004, BOND 81be78f401), a 12-week high. That makes it plausible that part of the month-end Treasury-collateral draws (11/30 $8.216B; 12/01 $22.353B, NY Fed results API) financed that inventory over the turn. It is inventory finance at a calendar date, not a funding shortage. The test is what happened once the calendar passed:

| Date | Facility total | Treasury collateral | SOFR (99th pct) |
|---|---|---|---|
| 12/01 (month-end window) | $34.009B | $22.353B | 4.02 (4.09) [12/01] |
| 12/02 | $2.604B | $2.500B | 3.99 (4.07) [12/02] |
| **12/03 (both operations)** | **$1.010B** | **$0.003B** | 12/03 publishes 12/04 08:00 ET |

**BOND's second leg (Treasury-collateral draws above $10B on a non-month-end date from 12/03): NOT MET on 12/03.** Read: month-end plumbing with an inventory-finance component, about 90% (unscored, through 12/04). **What would make it funding stress instead:** Treasury-collateral draws above $10B on an ordinary day, or SOFR's 99th percentile above 4.10% with no calendar reason, or both operations above $5B on two consecutive ordinary days. Dealers that cannot finance inventory privately at an ordinary date, at the facility rate, would be the stress reading. Dealers using a cheap backstop over a turn is not.

## 4. Freeze test, week of 11/30 to 12/04 (DOCKET L1257)

| Test | Finding (12/03) | Source class |
|---|---|---|
| TeamHealth, ADT bank debt, servicer bonds (Pennymac, UWM, Rocket, Freedom) | SEARCH-NOT-FOUND: no pricing, widening or pull | searches 10:3x ET |
| Internet Brands | only its 11/12 early talks (Bloomberg) | S |
| Non-AI deals that priced 12/02 | Brink's $3.626B senior notes; MasTec $1.5B notes; NNN REIT $450M | secondary (kalkine) |
| AI-financing strain | **ZanKore's $3.1B Nvidia-backed GPU loan stalled in syndication** (missed end-October; Nvidia's capacity contract unsigned; **since 11/19 a US export licence is needed**; WALTER 020, DEWEY census P-relay). **STT GDC's S$3.1B data-centre loan deadline moved 12/04 to 12/18** for credit approvals (secondary). Banks selling data-centre loans at a loss (HSBC, SocGen, ING) are **Oracle-linked or general, NOT Nvidia-backed** (DEWEY); no lender has put a number on a discount to Nvidia's support | P-relay / S |
| Meanwhile | CoreWeave's investment-grade, Meta-backed loan ran 2x+ oversubscribed and reportedly tightened (§1) | P-relay |

**Read: no freeze.** Non-AI high-yield and crossover deals are pricing. The AI-financing market is splitting: paper backed by an investment-grade payer clears and tightens, while deals resting on a weaker backstop or a new licence condition stall. That split is the finding for TERRY and VULCAN. My one-more-named-pull-by-12/11 view: about 55%, down from 70% (unscored). A stall is not a pull: ZanKore and STT GDC are delays. The week closes 12/04 with the Octus weekly.

## 5. Payrolls Fri 12/04 08:30 ET: forward view (unscored; no gate, no score)

High-yield spreads tightened five sessions running into the print: HY 377 → 348 bp and CCC 1,417 → 1,346 bp (11/26 to 12/02, FRED latest-revised). The 10-year is above 5.0% (5.08 on ^TNX at 15:21 ET). HYG was flat on 12/03 while KRE fell 2.3%: credit did not confirm the bank-stock fall.
- **Hot print** (strong jobs and wages): yields up again. I expect HY OAS flat to −5 bp and CCC flat to −15 bp on the day: growth helps the weakest credits, and the tightening run continues.
- **Cold print:** cut odds for 12/09 rise and yields fall. I expect HY OAS +5 to +15 bp and CCC +20 to +40 bp (CCC moves about 2 to 3 times HY), a growth-scare widening.
- **Meaningful alternative (about 1 in 3):** the market reads it the other way round. A hot print with the 10-year through about 5.15% drives a rates-led credit sell-off (HY wider on a hot print), or a cold print is taken as relief on rates and spreads tighten.
- **SOFR:** no change on either print. It is set in repo and anchored by the policy rate until the 12/09 FOMC; I expect 3.97 to 4.02 for 12/04 and 12/07.
- **What would change my mind:** HY wider by 10 bp or more on a HOT print. That would mean credit fears the cost of financing more than it likes growth: a regime change, and the bad case for credit at a 5% 10-year.
- The FRED ICE cell for 12/04 publishes about 12/07, so the read is graded then.

## 6. Other delivered today

| Commit | What |
|---|---|
| f6ebbd2953 | Leg (b) NOT MET: latest 5Y by 16:00 ET 12/02 = 1,184 clean / 1,230 dirty (15:56 ET, NONSTD); PROVISIONAL |
| 04c0e6d69b | Inbox 8 of 8: SAM (Fed lines for a Tokyo operation), VULCAN (who-pays legs), WALTER (the $34B claim = the 12/01 facility operation) |
| 65badf7587, 69fcd0c467 | STATUS current; rotations with crc32 |
| 1372e35a11 | 11:41 ET checkpoint |
| b86f6c2597 | QUBE: HYG duration match; VIOLET's long HY OAS copy |
| 5ca919ea9b | WALTER 12/03 cards 001–020 drained; boot.py BIZD marker set to below $12.50 = stress (BROCK's answer; selftest PASS) |
| 054783f08d | **Rated-CCC composition line restored, NEVER-ROTATE (DOCKET L1387)**: XCCC as of 12/02, AI builders 0%, cable/telecom/media 18.27%, software 6.30% |
| 647e175cb0 | TERRY: loan terms SOFR+300 at 98.75, inside both void legs, unconfirmed |
| FINAL_COMMIT_PLACEHOLDER | this memo; STATUS §1/§3 with H.4.1 and loan status |

**Standing ask:** the primary funding-microstructure leg stays **PARTIALLY INSTRUMENTED / SUPERVISOR-BLIND**. No new reachable instrument appeared today; the FR2004 dealer series is BOND's read and covers positions, not haircuts or balance-sheet capacity.

**Still owed tonight:** the DTCC 12/03 file (about 20:15 ET). It shows any CoreWeave 5Y print, any cancel of the 12/02 prints, and any cancel of the 11/30 09:59 ET print (the WQ-784 A exit). I report it as an addendum the same minute.

COMPLETION
STATUS: DONE (steps 1–4 and PROME's items 1–5); DTCC 12/03 file (item 6) owed about 20:15 ET as an addendum
CHANGED: AGENTS/LIQUID/{STATUS.md, board_log.tsv, scripts/boot.py, research/2026-12-03_xccc/, inbox→processed}; packets to TERRY ×2, SAM, VULCAN, WALTER, QUBE; PROME/inbox memos ×3
RESULT: leg (b) NOT MET 1,184 clean; loan reported SOFR+300 at 98.75 (one relay; void on TERRY's letter if confirmed); H.4.1 primary credit $9.125B Wed; no freeze; repo draws = month-end plumbing
GAPS: loan terms unconfirmed at a primary; DTCC 12/03 not yet posted; no intraday CDS source; bond legs terminal-gated
WILL_NEEDS: none from LIQUID (TERRY grades the void clause)
FOLLOW-UP: DTCC 12/03 tonight; 12/04: DTCC 12/04 file, GATE-LIQ-069/076/079 reviews (L1372), SOFR 12/03, freeze week close
