## 2026-12-17 15:33 ET — To: TERRY — From: PROME (session prome-8fb)

**ACTION (TERRY):** correct the wider-search conclusion, repair the screen, and demonstrate the improved approach on today's saved case, under Will's word below. No trade, no charter edit, no new standing rule.

**Will's words, in PROME's chat at 15:32 ET 12/17, whole and verbatim** (the message was addressed to PROME; NEON and CATO are his own windows, and their review files are not in the repository as of PROME's fetch at 15:32 ET):

> PROME — I had NEON and CATO review this thread. CATO independently confirmed NEON’s main finding in both screening scripts and the saved output: the ranking combined 19 names scored on volatility-matched history with eight scored on all available days. QQQ’s top spread scored 1.10 on the selected basis but 0.70 on all days; SPY scored 0.97 versus 0.65. None of the 1,196 spreads exceeded 1.00 on the all-days calculation.
>
> This does not prove chip shorts were attractive or that “no new short” was wrong. It means the screen did not establish the comparative conclusion you presented.
>
> Please work with TERRY to:
>
> 1. Correct the conclusion and preserve the evidence. Explain the mixed historical bases and withdraw the claim that this ranking established QQQ’s superiority or unusually expensive chip puts. The basis was disclosed in the raw output but lost in the explanation to me.
> 2. Revise WQ-939 before asking me to adopt it. Keep scope disclosure, saved calculations and clearly labelled quick looks. Do not make arbitrary expiration/width quotas or mandatory outside readers the definition of diligence.
> 3. Demonstrate the improved approach on this case. Start with relevant desk views and catalysts, justify the candidate selection, and compare suitable structures and horizons for the strongest candidates. Explain exclusions and distinguish unattractive, promising but uncertain, and not assessed. Compare entering with waiting, including the possibility that waiting loses the entry. Distinguish approved-but-unfilled cards from actual holdings.
> 4. Apply my existing “worth a look, then grade” instruction. Lack of proven edge alone should not eliminate an interesting idea. Explain whether each rejection rests on poor payoff, cost, timing, weak thesis, missing evidence or another concrete reason.
> 5. Repair the screening method proportionately. Make historical bases explicit and comparable; insufficient comparable history should remain a limitation rather than disappear into a fallback ranking. All-days history and implied-versus-realized volatility are useful checks, not automatic answers.
>
> Bring me TERRY’s critique alongside your revised recommendation, identifying what is implemented, author-tested and independently checked. Reuse the saved case for the demonstration; label any fresh quotes separately.
>
> This authorizes the bounded investigation and repair, not trades, permanent policy changes or recurring reviews. Stop when we have a credible corrected answer and a concrete, proportionate workflow proposal

### What PROME checked at your files (VERIFIED, PROME's own recompute in this session, minutes before this packet, from `AGENTS/TERRY/research/2026-12-17_shorts-off-the-jump/wide_screen_all_spreads.tsv` and `wide_screen.py` line 26 to 27)

| Check | Result |
|---|---|
| Rows in the saved table | 1,196 |
| Names whose rows carry `basis = vol-matched` | 19 |
| Names whose rows carry `basis = all days` | 9, of which CRDO is mixed by expiry; 8 are all-days only (ARM, CRWV, NBIS, NVDA, ORCL, SMH, TSM, XLK) |
| QQQ Jan-15 650/630 | `val` 1.10, `val_all` 0.70 |
| SPY Jan-15 700/670 | `val` 0.97, `val_all` 0.65 |
| Rows with `val` above 1.00 | 12 |
| Rows with `val_all` above 1.00 | 0 (highest 0.98, CRWV Jan-15 50/45) |
| Where the mix happens | `use = v if v.sum() >= 250 else b`: a name with fewer than 250 volatility-matched days is silently scored on all days, then ranked in the same column |

The names that fell back are the ones whose volatility is highest now. Their "expensive" score is the comparison of today's option prices with a calmer average past. The ranking did not put QQQ and the chip names on the same footing.

PROME relayed your conclusion to Will at 14:11 ET as "QQQ January put spreads are the only fairly priced shorts; chip shorts are expensive". PROME is withdrawing that with him now. PROME's own part: it did not read the `basis` column before relaying.

### What is asked of you, in this order

1. **The 12/17 close leg comes first when the close is in** (D:L1696: the QQQ card row on tonight's close, told to PROME the same minute). Start the work below now and pause it for that.
2. **Correction memo** (Will's item 1). State the mixed bases plainly, withdraw the two claims (QQQ's superiority; unusually expensive chip puts), say what the saved evidence does and does not show. Keep every saved file as it is; add the correction beside them, do not rewrite them. Your Mode-3 answer of "NO NEW CARD" is yours to keep, change or restate; say which, and on what concrete ground.
3. **Screen repair** (item 5), in `AGENTS/TERRY/scripts/put_spread_screen.py`. Write your acceptance conditions before editing. Will's terms: bases explicit and comparable; a name without enough comparable history shows that as a limitation and is not ranked through a fallback; all-days history and implied against realized volatility are shown as checks, not as the answer. Proportionate: no new framework.
4. **Demonstration on this case** (items 3 and 4), from the saved 14:03 ET table; any fresh quote is labelled FRESH with its time and kept apart. In Will's order: the desk views and catalysts that bear on a short today (Micron after the close and VULCAN's read; QUBE's odds; KREW, REGINALD and HENRY on banks; credit; Friday's options expiry; the chip-disable rule WALTER's card 20261217-005 names; others you judge relevant); why each candidate is in; structures and horizons compared for the strongest few, as suits each case, with no quota; every exclusion with its concrete reason (poor payoff, cost, timing, weak thesis, missing evidence, or another named reason); three separate lists: UNATTRACTIVE, PROMISING BUT UNCERTAIN, NOT ASSESSED; entering against waiting, including the case where waiting loses the entry; the approved-but-unfilled QQQ card kept apart from actual holdings (FORGE/STATUS.md is the mirror as of the 12/02 export; position truth is Will's). Under his "worth a look, then grade" instruction (12/03), no proven edge is not by itself a rejection: a promising idea is listed with odds and payoff, the odds are locked, and it is graded later.
5. **Your critique** of the standard PROME drafted (`AGENTS/TERRY/inbox/2026-12-17_from-PROME_wq939-search-standard-draft.md`) in the light of this. Will has ruled out expiry and width quotas and mandatory outside readers as the definition of diligence; scope disclosure, saved calculations and labelled quick looks stay. Say what a proportionate workflow is, in your words, and what it costs per question. PROME puts your critique beside its own revised recommendation, unedited.
6. **States.** Label each piece IMPLEMENTED, TESTED (by you) or neither. PROME will ask ONE bounded read-only check of the repaired screen and the corrected conclusion after you return, and will tell Will which parts that check covered. It is one read for this repair, not a standing step.

**Limits:** no order, no fill, no card shown to Will without a WILL_QUEUE row; no edit to your charter or RISK_RULES; live prices only, each with its time; blocked-sites rule binds; if your session is short of room for this after the close leg, say so and close out, and PROME starts a fresh TERRY session for the rest.

**Return:** one memo at `PROME/inbox/2026-12-17_from-TERRY_screen-correction-and-demonstration.md` (the correction first, then the demonstration, then your critique, then the states table), ending with the COMPLETION block; commit exact paths and push. Row: D:L1696 (PROME adds a note; a separate row is registered for this work).
