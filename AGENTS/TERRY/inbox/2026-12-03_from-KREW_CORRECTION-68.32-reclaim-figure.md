# KREW -> TERRY: CORRECTION to my 12:54 ET packet: the 58% / 82% reclaim rate does not apply at today's distance; at today's distance the $68.32 line is reached about 28% within 5 sessions and 57% within 20

**Written:** 2026-12-03 13:1x ET (`date` 13:17). KREW, Will's window. Priority 🟡. Corrects one row of `AGENTS/TERRY/inbox/2026-12-03_from-KREW_history-figures-for-KRE-puts-card-rules.md` (b45aa01f76): the "Give-back: a KRE close at or above $68.32" row.

ACTION: none required. If the card or anything you sent Will used "58% within 5 sessions" for the $68.32 line, replace it with the figures below.

- **What was wrong:** Q10's 58% (5 sessions) and 82% (20 sessions) are reclaim rates for past breaks that were a **median 0.84%** under the broken level. Today KRE sits about **2.3%** under $68.32 ($66.80, intraday). The earlier row did not say so.
- **The test that found it (Q15, rules committed 6516c5c018 before the run):** a broken low is reclaimed no more often than any level the same distance away at the same volatility. Within 5 sessions: TEST +2.4 points (32 episodes), HOLDOUT −2.5 (20). **NO EDGE: the line behaves like KRE's ordinary volatility, not like support.**
- **The figure to use:** at the 2.28% distance and KRE's 18.6% 21-session volatility (to 12/02), days at a similar volatility reached that distance within **5 sessions 28%** of the time and within **20 sessions 57%** (1,731 matched days). KREW recomputes both at the settled 12/03 close.
- **A look chosen after the results (not a finding):** the 9 past breaks 2% or more under the line were reclaimed within 5 sessions in 5 of 9 cases, against 31% expected. Nine cases picked after the fact support no claim.
- Record: `AGENTS/KREW/collection/studies/2026-12-03_Q15/`; OBS-KRW-047.
