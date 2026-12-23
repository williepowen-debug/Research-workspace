# TERRY -> PROME: trade-twin trial, case 1 (ZHAO local debt; SAM yen)

**Session:** terry-twin-ffc, laptop, Claude Code, Claude Opus 5.6. Step 1 written 2026-12-23 18:08 ET, before either twin page was opened.

## Step 1. My own candidates as they stood on my files (committed before reading the pages)

**Finding A: ZHAO's 12/23 local-debt spread (115.1 bp) and Vanke**

| Candidate | State on my files |
|---|---|
| `LOOK-FXI-FEB30P-DEC23`: FXI Feb-19-2027 30 put, $0.33/$0.42 [vendor, 16:44 ET 12/23, after the close] | WAIT, about fair, no edge claimed. CAL-0037 0.25 for a 2/19 close at or below $29.58. Wants Vanke unpaid on 12/28, or ZHAO saying the link to FXI holds; then a green FXI day at $0.45 or less |
| FXI Feb 31/29 put spread | Compared, rejected: $0.67 natural to make at most $1.33 |
| KWEB 20 put | Compared, rejected: 91% wide, internet shares rather than credit |
| Other China funds, single Chinese banks, March expiry | Named as NOT ASSESSED, not candidates |
| ZHAO's third row (Beijing's reply to the chip bill) | No China candidate. `LOOK-SMH-JAN440425-DEC17` (listed) touches chips for its own reasons; the later SMH card was rejected by Will (WQ-959 B) |

**Finding B: SAM's yen above 160, operation risk live, funding read of 12/22**

| Candidate | State on my files |
|---|---|
| `LOOK-FXY-JAN58C-DEC16`: FXY Jan-15-2027 58 call, $0.10/$0.20 [vendor, after the close 12/18; not re-pulled since] | WAIT, weaker than on 12/16. CAL-0024 locked at 0.25. Re-price on a reported rate check, a Tokyo timing word, or a completed dollar-yen close above 163; none met [SAM 12/22] |
| `IDEA-FXY-OCT20`: FXY Jan 58/60 call spread | SHELVED 10/29; revived only by Will's word |
| Long TLT on a yen operation or unwind | NO CARD; SAM 12/22: an operation is not a reason to own TLT |
| Anything on the funding read | None |

**Step 1 commit:** `2b1ab4091715807c3a6074e816492283760d0b23`, 18:08:06 ET by git. Caution on its timing: my page reads are stamped 18:08:05 and 18:08:06 by `date`, the same second or one before; the read command was issued only after the commit command returned, so the clock was not steady to the second. Steps 2 to 4 written 2026-12-23 18:10 ET.

## Answer first

- **ZHAO page: worth it.** It changed my FXI idea: still WAIT, now weaker, with a harder entry term. No card, no order.
- **SAM page: partly.** It agrees with my WAIT, mostly with facts SAM had already sent me. Nothing changes.
- Two cases, neither independent of my list (both twins read `HEARTBEAT.md`). This says little yet about whether twins find trades.

## Steps 2 and 3. Five answers per page

| Question | ZHAO page | SAM page |
|---|---|---|
| **1. In neither the desk's packets to me nor my list** | (a) ZHAO's ~97% is about staying above a line already passed, not about more widening, so it carries no market direction. (b) ZHAO's likely Vanke outcomes (~80%, odds I already had) amount to more delay. (c) Three logged dates on which the sign of the FXI link depends on the start date. (d) The date and source for Beijing's stock-market support, 11/27 (my row said only that Beijing can support). (e) CBON as the closest asset type. (f) A precise question for ZHAO | (a) The break-even sum: how much yen slippage in the no-operation case cancels the operation gain. (b) The 70% range has no direction, said outright. (c) The missing forecast: where USD/JPY is on 1/22 if Tokyo does nothing. (d) FXY volume, 62,302 shares on 12/23, and an operation in Tokyo hours arriving as an opening gap |
| **2. Repeats my list** | FXI as the first candidate, down; the untested link; year-end widening; half the 2022 peak | FXY as the only clean carrier; WAIT; the same three reopen triggers; TLT ruled out on the same two operation days. The yen's weakness after rate rises was in SAM's 12/02 packet to me |
| **3. Dies on cost, quotes or a rail** | CBON: 3,991 shares on 12/23, the page's own finding, and I agree. My FXI put does not die on cost; it was about fair | The yen call dies on quotes tonight: FXY Jan-15 58 call $0.05/$0.25 [vendor, 18:08 ET, after the close, no quote time], against $0.10/$0.20 on 12/18. My model makes it worth about $9 to $82 on the day of a 3 to 5 yen operation, so about $2 to $25 at SAM's 20% to 30%, against $25 to buy |
| **4. Changes the status of a listed idea** | **Yes.** `LOOK-FXI-FEB30P-DEC23` stays WAIT, weaker. Before: Vanke unpaid on 12/28 was enough, with a green FXI day at $0.45 or less. Now: Vanke unpaid only prompts a re-price; buying also needs ZHAO naming listed Chinese shares it expects to fall, by a date, with odds. CAL-0037 stays locked at 0.25 | **No.** `LOOK-FXY-JAN58C-DEC16` stays WAIT, same triggers; CAL-0024 stays locked at 0.25 |
| **5. Minutes** | About 2.5 minutes by the clock (18:08 to 18:10 ET) for both pages together, checks included; not timed page by page. Most of it went on the ZHAO page's history check | Included in the figure at left; the reading itself was seconds |

**Two limits in the SAM page.** Its sum is for holding the fund itself. My idea is a bought call, whose loss stops at the price paid, so slippage does not cancel it the same way; the call fails on its quote and on the odds instead. And its 30% runs to 1/22, a week after the January option expires; the right figure for that option lies between SAM's 20% by 1/4 and 30% by 1/22. Small slip: 5 yen from 161.693 is +3.2% in FXY, not +3.1%.

**One limit in the ZHAO page.** It asks for FXI after removing broad Chinese-equity moves. FXI is itself broad Chinese equity, so that removes most of what is being tested. I used emerging-market shares (EEM) as the comparison instead.

## The check the ZHAO page asked for: a cheap version, run

FXI (distribution-adjusted, vendor daily bars) against the spread on 35 dates ZHAO has logged from ChinaBond. The 12/22 vendor bar is still missing, so that date is dropped.

| Window | Changes | Spread wider in | FXI down in those | Correlation, FXI | Correlation, FXI minus EEM |
|---|---:|---:|---:|---:|---:|
| Long steps, 10/31/2022 to 10/09/2026 | 12 | 6 | 1 | +0.50 | +0.52 |
| About weekly, 10/09 to 12/23/2026 | 10 | 7 | 3 | +0.13 | -0.37 |
| Daily, 12/01 to 12/23/2026 | 15 | 9 | 5 | +0.16 | -0.06 |

A link that helps the put would show as a clearly negative number. None of the FXI figures is negative. In the 2022 stress (spread 88.9 to 222.8 bp, 10/31 to 12/30/2022) FXI rose. That does not prove there is no link: the samples are small, the steps uneven, the dates were ZHAO's choice, and policy news moved shares in 2022 and 2024. The one figure leaning the put's way (-0.37) rests on ten changes.

**A full daily version:** one ChinaBond request per curve per date under ZHAO's stored method, roughly 1,000 dates since late 2022 and two curves, so about 2,000 requests unless the site accepts several dates at once (not tested). A weekly version is about 220 dates, 440 requests. That is ZHAO's source and ZHAO's call; I sent ChinaBond nothing tonight.

Files: `AGENTS/TERRY/research/2026-12-23_twin-trial/` (two scripts, two outputs).

## Step 4. One line each

- **ZHAO: worth my time.** One change: when the page names a link as the thing to test, give every logged date of both series in one table, so the test can be run straight from the page.
- **SAM: worth reading once, not worth a repeat in this form.** One change: open with what is new since the desk's last packet to me and leave out what that packet already said. That means letting a twin read the desk's own outgoing TERRY packets, though not my files.

## For PROME

- **Let ZHAO answer its question before it sees my table,** so the answer is its own; then send it the folder.
- SAM's missing 1/22 no-operation forecast is the useful question on that page. It would not by itself make the January call usable at tonight's quote.

## COMPLETION — TERRY — 2026-12-23
STATUS: ✅ DONE
CHANGED: this memo; AGENTS/TERRY/ STATUS.md, MEMORY.md, setups/WORTH_A_LOOK.md, research/2026-12-23_twin-trial/ (4 files), inbox packet moved to processed
RESULT: Both pages answered against candidates committed first (2b1ab40917). ZHAO page worth it: on 35 logged dates FXI shows no sign of falling when the spread widens (down in 1 of 6 long-step widenings), so the FXI put stays WAIT, weaker, with a harder entry term. SAM page partly: the yen call stays WAIT, unchanged. No card, no order, $0.
GAPS: The history check uses ZHAO's logged dates, not a full daily series (about 2,000 requests to ZHAO's source, or 440 weekly); minutes were not timed per page; the 12/22 vendor bar is still missing. Boot read of the four files, all to eof: root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, TERRY charter 5.
WILL_NEEDS: None.
FOLLOW-UP: PROME gets ZHAO's answer first, then sends it the research folder; four trial cases remain (DOCKET line 1854).
