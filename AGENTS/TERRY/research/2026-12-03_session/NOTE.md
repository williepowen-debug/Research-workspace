# TERRY session note — Thu 2026-12-03 (PROME wake prome-58, desktop)

Runtime: Claude Code, Claude Opus 5.5, spawned by PROME from `PROME/` (desk files read explicitly). $0. No order. Every clock from `date`.

## §1 CoreWeave card (GATE-TERRY-CRWV-AIFIN-01) — 12/02 close: NOT FIRED
Card §8i. Leg (a) MET ($52.11 vs $51.03). Leg (b) NOT MET: latest 5Y executed by 16:00 ET 12/02 = **1,184 clean / 1,230 dirty (15:56 ET, $2M, NONSTD)**; other 12/02 5Y prints 1,162 and 1,152 clean. LIQUID's packet (DTCC 12/02 file fetched 10:28 ET 12/03); **TERRY re-ran `AGENTS/LIQUID/scripts/crwv_cds_grade.py` on the 12/01 and 12/02 files at 10:29 EST: identical ids and figures.** No 12/03 order session. Window to the 12/11 close, last triggering close 12/10. ⚠️ Dirty column over 1,200 on both 12/01 (1,241) and 12/02 (1,230): the card grades clean by its letter; a basis change is Will's.

## §2 KRE — tradeability read on the 12/03 break (intraday; KREW grades the settled close)

**Tape (vendor `fetch.py`, intraday, not a close):** KRE $66.82 −2.38% (10:28:59 EST), $66.69 −2.57% (10:30:34 EST); KBE −2.29%, KBWB −1.78%, SPY −0.36%, IWM −0.23%, 10Y 5.06 (−0.32%). Volume 24.2M by 10:29 (a normal full day about 10M by KREW's figure; may include pre-market). CRWV +2.54% the same minute: not a risk-off tape, a regional-bank tape.

**Implied vs realized (vendor screen; screening marks, durable finding 5b; Dec-18 strip NONMONO 67%, so only high-OI strikes trusted):**
| Expiry | Strike | Bid / Ask | IV | OI |
|---|---|---|---|---|
| Dec-18 | 60P | 0.22 / 0.29 | 41.7% | 30,931 |
| Dec-18 | 65P | 0.96 / 1.06 | 33.2% | 39,021 |
| Dec-18 | 67P | 1.60 / 1.82 | 30.9% | 32,798 |
| Dec-31 | 65P | 1.32 / 1.72 | 34.0% | 4,007 |
| Jan-15 | 65P | 1.78 / 1.94 | 29.6% | 67,170 |
| Jan-15 | 60P | 0.71 / 0.75 | 33.9% | 40,597 |
KREW realized vol to 12/02: 17.3% (10 sessions), 18.6% (21), 17.5% (63). **Near-money implied 29–34% is about 1.6–1.9× realized.** No earlier KRE implied read is on file to compare against (implied vol is VIOLET's; KREW has no free read).

**Existing exposure (position truth: Will/broker; FORGE 12/02 mirror for line list only; values here are vendor screen at 10:29 EST):**
| Line | Qty | 12/02 mirror value | Screen now (bid–ask × 100 × qty) | What it is now |
|---|---|---|---|---|
| Fidelity KRE Dec-18 60P | 5 | $25 | $110–145 | 10% below spot; pays only on a further ~10% fall in 11 sessions |
| Fidelity KRE Dec-31 65P | 2 | $116 | $264–344 | 2.6% below spot; the only line with real sensitivity to the break |
| Robinhood KRE Jan-15-2027 25P | 1 | about $1 | not quoted in window | no sensitivity |
No instruction attached (USER.md: no expiry or sell-or-roll pushes). No harvest or give-back line is registered on any of the three (fact, not a recommendation). A management card on them is available on Will's ask.

**What the evidence implies:** a sector-wide regional-bank fall (KREW: 166 of 166 holdings down at 09:42 ET, median −2.55%, fund about 0.4 pt under its holdings) on a day yields FALL. That is the opposite of KREW's rates-first view of 12/02 and matches neither HENRY's rates-led break (10Y over about 5.10 with equal weight down) nor a single-bank event. Cause UNKNOWN (WALTER searching). Unexplained broad selling with the fund trading under its holdings looks more like flow (a large holder or hedge) than news, but that is an inference, not established.

**Forward view (unscored, not registered):** through 12/31 the base case is that KRE stays in a 63–70 range; KREW's own odds (written at $68.45) were about 30% for a close under $65 by 12/31; from $66.7 the same arithmetic gives about 50–60% (2.6% away; 19% vol, 19 sessions; reflection rule 2·N(d) = 0.62 continuous, lower on closes only; arithmetic, not a model). Meaningful alternative: a named credit cause (a bank disclosure) appears and the fall extends toward REG-T-01's $60 (KREW: about 5% by 12/31 before today; the same arithmetic from $66.7 gives about 4% at realized vol, so a $60 close needs a regime change, not drift). What would change this: the cause, the settled close vs 68.32 (KREW grades), and whether KRE keeps falling on yield-down days.

**Verdict: NO CARD (new puts), NO CARD (calls).**
- **New puts today:** KRE is RED, so root rule #6 says no puts today; a break needs a direct measurement that the convexity is cheap (RISK_RULES § Breaking root rule #6). The one measurement available says the opposite: implied 29–34% against realized 17–19%. Not a legitimate break; declined. The view is also not TERRY's to form: KREW's view is unchanged until its close grade, and the bank-transmission call is REGINALD's (REG-T-01 UN-FIRED, about $6.7 away).
- **Calls (root rule #6's red-day side):** no evidence of a rebound edge. KREW: large five-session drops have not told direction; its Dec 3→31 base rate (+2.39% median, 14 of 20 up) is a base rate only; its market-wide-episode study leans the other way (falls kept falling). Paying 29–34% implied for a base-rate bounce is not a trade.
- **What would make a card:** (1) a KREW view-change packet after the settled close (direction, horizon, levels) — TERRY then builds on KREW's call, per CLAUDE.md boundary 3; (2) a named credit cause from WALTER/REGINALD; (3) for any put structure, a green KRE session or a live chain showing near-money implied back toward realized. Reference shape only, not a card: Jan-15 65/60P screen mid about $1.13, outer about $1.23 (×1 max loss about $124 plus fees), inside the $500 default.

## §3 KREW SET 2, 3, 4, 5, 5A and QUBE packets — see §4 below
