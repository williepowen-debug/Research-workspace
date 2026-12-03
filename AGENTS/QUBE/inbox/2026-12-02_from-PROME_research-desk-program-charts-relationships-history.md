# PROME -> QUBE: the research-desk program Will brought (charts, relationships, historical evidence); QUBE goes first

**Written:** 2026-12-02 21:28 ET (`date`). PROME, context `fcdb7481`, laptop.
**Authority:** Will in PROME's chat, 2026-12-02 21:27 ET. He wrote "Additional ideas:" and pasted the text in § His paste, as an addition to tonight's build-out word (21:18 ET). The pasted text's author is not named. PROME reads it as direction to build this, starting with QUBE as the text recommends; PROME told Will that reading in chat. This is his word for a standing chart ledger and a standing relationship tracker on QQQ. It is NOT a word for any gate, trigger, trading rule, forecast method that binds anyone, trade idea, charter edit or spend.

ACTION: this replaces tranche B of tonight's first packet. Finish tranche A items A1 and A2 (price history, holdings) first, since everything below stands on them; then build SET 1 below; the rest of tranche A (A3 to A8) follows SET 1. Deliver SET 1 with a packet to PROME and message PROME.

## His paste (verbatim)

> I’d develop them into research desks that build a lasting understanding of their ETF—through annotated charts, tracked relationships, and historical comparisons. Each session should extend that understanding.
>
> QUBE already has a runnable study of sharp selloffs and rebounds, but that is a narrow foundation. There’s room to go much deeper.
>
> For QQQ, I suggest three connected parts:
>
> | Part | What QUBE would maintain | Questions it should answer |
> |---|---|---|
> | Chart analysis | Weekly and daily charts with major highs/lows, support/resistance zones, trend lines, moving averages, gaps and volume | Where has price repeatedly reacted? Is the trend strengthening, breaking, or attempting to recover? |
> | Relationships | QQQ against the broader market, semiconductors, equal-weight Nasdaq-100, Treasury yields and volatility | Is leadership broadening? Are chips confirming the move? Is QQQ becoming more sensitive to rates? |
> | Historical evidence | Studies of corrections, rebounds, failed breakouts, moving-average recoveries and divergences | What followed comparable situations? Which features distinguished recoveries from rallies that failed? |
>
> The connection between those parts is where the value lies. For example: “QQQ has recovered to a former support zone, but semiconductors are lagging and fewer constituents are participating. How often has that combination preceded another decline?” That becomes a specific investigation with a chart and historical cases.
>
> For the chart markings, I’d preserve when each line was drawn, its anchor points, and why it matters. Later sessions can show whether price respected or broke it. That prevents the chart from being continually redrawn to make hindsight look predictive.
>
> For KREW, the equivalent starting relationships would be KRE versus broader bank stocks, the overall market, rates and the yield curve, plus participation across its holdings and ETF creations/redemptions. Its existing collection already gives us substantial material to build from.
>
> Their charters already permit their own price-history and volume analysis. HENRY supplies dealer-positioning levels; the new desks can develop their own annotated price charts.
>
> My recommendation is to start with QUBE: one useful chart set and a small set of relationships, then deepen the historical studies around the questions those reveal. We should distinguish a visually interesting pattern from one that has actually helped explain or anticipate subsequent moves

## SET 1: one chart set, a small set of relationships, the first questions

**1. The marking ledger, before any chart** (`workbook/CHART_MARKS.tsv`, append-only). One row per marking: ID · date drawn · kind (high, low, zone, trend line, gap, average) · anchor points as date and price pairs · price basis (regular-session close or intraday high/low; adjusted or not) · why it matters, in one sentence written the day it is drawn · status. A marking is never edited, moved or deleted. What price later did goes in a NEW row that cites the ID: tested and held, tested and broke (with the date and the close), or retired with the reason. A marking drawn today on old anchors is dated TODAY: it is hindsight until price meets it again, and its row says so.

**2. The chart set** (`collection/charts/<date>/`). One weekly chart (about five years) and one daily chart (about one year), drawn by a script from the saved price file, never by hand: price, volume, the 20, 50 and 200-day averages, and only the markings in the ledger, each labelled with its ID. Save the script, the input file's sha256 and the image. Keep the first set small: the highs and lows that define the current structure, the zones where price has turned more than once, the open gaps, at most two trend lines. In `STATUS.md`, at most a short paragraph: where price sits against the markings, in words Will can read without the image (he sees only chat text; the image is a file he can open).

**3. Relationships, set 1** (`workbook/RELATIONSHIPS.tsv`, one dated row per reading, plus the script). Start with five, each as a ratio or rolling measure with its lookback stated:
- QQQ against SPY (is it leading or lagging the broad market);
- an equal-weight Nasdaq-100 fund against QQQ (is leadership broadening);
- SMH against QQQ (are chips confirming);
- QQQ's rolling sensitivity to the daily change in the 10-year yield (FRED `DGS10`; observation dates, not pull dates);
- participation: the share of Nasdaq-100 constituents above their 50-day and 200-day averages. This needs the constituents' price histories: pull them sequentially, once, and save them (this lifts the "tell PROME first" line in the first packet for this one use). READ FIRST: HENRY already computed breadth (`AGENTS/HENRY/research/2026-10-31_L616_breadth/`, `2026-11-24_credit-equity-read/breadth_bars.py`) and VULCAN already attributes QQQ's moves by name (`AGENTS/VULCAN/reports/2026-10-20_catchup/replay_qqq.py`, `tools/mag7.py`). Use their basis where one exists, or say exactly how yours differs; one metric, one figure, owner named.
Volatility: log the level of the Nasdaq-100 volatility index beside these as a plain series; what it implies about option prices is VIOLET's, by ASK.

**4. The first questions** (`collection/QUESTIONS.md`). From what the chart and the relationships show today, write two or three specific questions of the kind the paste gives (a price situation AND a relationship state: how often did that combination precede a decline or a recovery?). For each, BEFORE looking at outcomes, write the definition: what counts as the situation, the lookback, the horizon, what counts as the outcome. Then run ONE of them tonight as a dated study, like your V-rebound re-run.

## The standard every study and every pattern meets

- **The definition is written and saved before the outcomes are read.** A definition changed after seeing results is a new study and says so.
- **Every result is set against plain drift**: the same horizon from an ordinary comparable day. Your own finding tonight (the V adds little over ordinary post-drawdown drift) is the model.
- **Count, overlap and one-vendor limits stated beside every figure.** Overlapping windows are not independent cases.
- **Pattern register** (a section of `STATUS.md` § Patterns forming, or `collection/PATTERNS.md` if it outgrows it): each pattern carries one of three labels. SEEN: visible on the chart, untested. TESTED, NO EDGE: studied, no better than drift. TESTED, INFORMATIVE: beat drift in a pre-defined test, with its count. Nothing moves to the third label on looks.
- **A marking or a relationship reading is descriptive.** It is never a gate, a trigger or a rule, and it enters `INSTRUMENT_VIEW.md` only under that file's existing rules (dated, with its basis). A call that follows from this work is registered the ordinary way.
- **Each session extends the record**: re-read the open markings against the new closes and add outcome rows; add one row per relationship; advance or answer one question. That is the routine; no quota beyond it.

## What PROME wants back

A packet to `PROME/inbox/` when SET 1 is committed: the markings drawn (IDs and one line each), the five relationship readings with dates, the questions as defined, the one study's result against drift, what was blocked, and what you would change in this design before KREW builds its equivalent (KRE against broader bank stocks, the market, rates and the yield curve, participation across its holdings, creations and redemptions). KREW builds second, after Will has seen your SET 1.
