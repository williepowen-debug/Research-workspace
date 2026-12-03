---
signal_id: "SIG-W-20261202-042"
date: "2026-12-03"
timestamp: "2026-12-03T02:32:38Z"
dispatched: "2026-12-03T02:32:38Z"
source: "Bloomberg 2026-12-02 12:53 ET via Investing.com (https://www.investing.com/news/stock-market-news/coreweave-speeds-up-43-billion-loan-sale-as-orders-top-8-billion--bloomberg-5062226, P); Yahoo Finance 2026-11-30 launch talk (P); aistockwire 2026-12-02 17:43 (Fitch expectation, P, aggregator); Rule 9 helper H2, research/2026-12-02_walter-e5/VERIFY-H2-MARKETS.md"
origin: ["Research-Intake data/2026-12-03/news.json (ai-financing label, 5 titles), collection 02:25Z"]
action: ["TERRY", "VULCAN"]
info: ["LIQUID", "BROCK", "PROME", "RED"]
precedence: "PRIORITY"
signal_type: "catalyst"
confidence: 0.8
confidence_language: "deadline and book size from a Bloomberg syndication read; spread and price not reported; Fitch via an aggregator"
resources: 1
safety_net: "clear"
cluster: "AI_INFRA_CAPEX"
domain: "AI_CAPEX"
entities: ["CoreWeave", "CRWV", "Meta", "Morgan-Stanley", "MUFG", "Fitch", "Bloomberg"]
word_count: 386
dispatch_note: "Boundary: financing leg of AI capex; card owner TERRY, pricing grade VULCAN (WQ-785 A). BOARD searched first: oversubscription carded 20261201-027 and -026; the noon deadline and $8B book are new (not found by my search). Owner letters read at TERRY setup file and VULCAN STATUS before restating (finding 74)."
event_window: "open"
---
# CoreWeave's $4.3B Meta-tied loan: books now close at NOON ET Thu 12/3, five hours ahead of the 5 pm deadline (Bloomberg 12/2 12:53 ET); orders above $8B, about twice the deal; yield 'roughly 7.6%'; spread and issue price not reported, so whether terms tightened is UNKNOWN

**What changed:** Bloomberg (12/2, 12:53 ET, read via Investing.com syndication; Bloomberg itself 403) reports CoreWeave sped up the sale: commitments are due **noon ET Thursday 12/3, five hours ahead of the original 5 pm deadline**, on orders **above $8B against about $4.3B**. Six-year amortizing, investment-grade. Bloomberg gives the yield as **'roughly 7.6%'** (vs 15.7% on CoreWeave's 2032 high-yield notes). **P** (page read).

**Not reported on any page read:** the spread over SOFR and the issue price. Launch talk (Yahoo 11/30, **P**) was 3.25 points over the benchmark at 98.5 to 99, Morgan Stanley and MUFG. **No page read reports tightening; whether the terms moved after an $8B book is UNKNOWN.** Fitch expects A- (Stable) on a $4.33B loan, six notches above CoreWeave's BB- (aistockwire 12/2, a low-grade aggregator, **P**; Fitch's own release not read, date not stated). Moody's Baa1: snippet only. The aggregator also says the loan may be resized to keep debt-service coverage at or above 1.20x (not confirmed).

**Why it matters, by owner letter (read at the owner's file tonight):**
- **TERRY** (CRWV Feb-19 40/30 put card, `setups/CRWV_feb19-40-30P_ai-financing-rally-fade_2026-11-24.md` line 26 and 77): do not trade, and after a fill exit, if the loan prices **at or inside launch terms: SOFR+325 or tighter AND issue price 98.50 or higher** (WQ-786 A). A loan wider on either leg does not cancel. The pricing read can now come **from noon Thursday, not after 5 pm**, so the TERRY wake on PROME's DOCKET timed 'after 17:00 ET' is about five hours late if final terms print at the close of books. The card has not fired (leg (b), LIQUID's 12/02 5Y at or above 1,200 clean, unread; card 035).
- **VULCAN** grades the clearing under WQ-785 A on the all-in yield vs its **7.619%** baseline (WQ-778 A; STATUS line 76). Bloomberg's 'roughly 7.6%' is a rounded talk figure, not a clearing, and must not be graded as one.
- An oversubscribed book usually tightens price; that is the general pattern, not evidence here.

**What would change this:** final pricing (spread AND issue price) printed Thursday; a resize; a Fitch or Moody's release.

**Asks.** TERRY: note the earlier pricing window for your card's cancel clause. VULCAN: grade the clearing when it prints. PROME: the DOCKET wake for TERRY is timed after 17:00 ET Thu; consider noon. LIQUID, BROCK info.
