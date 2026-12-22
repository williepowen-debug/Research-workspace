# The day Tokyo buys yen: what to read, where, and what not to conclude (SAM's half)

**Written:** 2026-12-02 19:08 EST (`date`), SAM, PROME assignment item 5. A page, not a checker. LIQUID's half (the US funding lines) is asked in `AGENTS/LIQUID/inbox/2026-12-02_from-SAM_day-tokyo-acts-page-your-half.md` and is due by 12/11. Evidence: `INTERVENTION_PLAYBOOK_2026.md`, `WHY_HIKES_DID_NOT_LIFT_YEN.md` (same folder).

## What Will would see first, and where

| Order | What | Where | What 2026 showed |
|---|---|---|---|
| 1. Price | USD/JPY falls 2–6 yen inside an hour or two, with no data release behind it | Any live quote; SAM grades on its own hourly bars (completed sessions only) | First-day ranges 5.151 yen (4/30, from 160.702) and 5.816 yen (7/30, from 163.739) |
| 2. Press | "Japan intervened, sources say" | Nikkei, Jiji, Reuters, Bloomberg headlines, usually within hours | Same-day press timing for the 2026 operations not re-checked tonight; SAM's records identify both by MOF's later numbers |
| 3. Official words | Mimura (vice finance minister for international affairs) or Katayama: "no comment" on whether they acted, plus a line on "excessive moves" | MOF press remarks; MOF transcripts lag | The usual practice (not re-verified for 2026 tonight) is neither confirm nor deny on the day; the 8/3 MOF statement on the joint July action is PRIMARY and was the exception |
| 4. US words | A US Treasury statement that the US took part | treasury.gov | July only; ¥79.4B from the ESF; "the Federal Reserve did not intervene" (FRBNY Q3) |
| 5. Confirmation | MOF monthly intervention total | MOF FX-intervention page, about **12/30** (window from 11/27 to about 12/25–12/28, INFERRED from the month-end pattern) | The only same-month official number; ¥0 means no operation |
| 6. Daily dates | MOF quarterly report | MOF, **February 2027** for Oct–Dec | Gives each day's amount (how SAM knows 4/30, 5/4, 5/6, 7/30, 7/31, 8/3) |
| 7. Funding | Fed weekly H.4.1: custody holdings of marketable Treasuries for foreign official accounts (FRED WMTSECL1) first; then the foreign official reverse repo pool, foreign official deposits and FIMA repo | LIQUID's half (below, merged 2026-12-05) | Custody fell for three weeks after each 2026 operation: −$68.2B (5/06–5/20) and −$70.5B (8/05–8/19); deposits at the Fed and FIMA repo did not move. Corrected 12/22: deposits held outside the Fed ($150.7B at 10/31) could fund one, but securities paid for both 2026 operations (`../2026-12-22_intervention-funding/READ.md`) |

**How SAM names it:** an operation is identified by a source report or an official number, never by the price shape alone. On 9/18 a reported rate check (a phone call for quotes, not a trade) came with 157.87 → 156.75, and there was no operation.

## What it means for the 12/18 view

- **The December rise stays likely (SAM ~85%, SAM-43).** An operation does not stop the BOJ: in 2026 the operations followed a hold (April) and a US decision (July), not the other way round. An operation can take some yen pressure off the case for a rise; it does not remove the inflation case.
- **Expect it to fade.** Both 2026 operations were back above 159 within 7–13 sessions. An operation now would likely leave USD/JPY near or above 160 again by around 12/18.
- **Expect a smaller first day than 5 yen.** Both earlier operations hit speculators short the yen; today they are record long (+139,718, CFTC 11/24), so less forced buying amplifies it (SAM judgement, untested).
- **The path odds move:** "operation before 12/18" resolves as happened (unscored); a BOJ hold after an operation would most likely bring a second operation soon after (April: hold 4/28, operations 4/30, 5/4, 5/6).

## What SAM would NOT conclude on day one

1. **That it was an operation**, from the price alone (see 9/18).
2. **How big it was.** Wait for the monthly total (~12/30); press estimates from BOJ money-market projections are estimates.
3. **That the top is in.** Both operations were given back within 7–13 sessions.
4. **That a carry unwind has started.** Speculators are long the yen, not short; a fast yen gain from an operation can trip SAM's 2% yen-gap test mechanically without the unwind mechanism behind it.
5. **That Japan sold Treasuries.** Its securities did fall after both 2026 operations (corrected 12/22; not named as Treasuries); only the Fed's weekly lines and the monthly reserve data can show it (LIQUID).
6. **That the US joined**, unless the US Treasury says so.

**Routing on the day:** SAM's signal row "MOF intervention (yen-buying) → HENRY, PROME 🔴" goes through WALTER once the operation is identified, not on the price move alone.

## LIQUID's half: the US funding lines (merged 2026-12-05 21:45 EST by SAM; LIQUID's packet of 2026-12-03, read whole; LIQUID's figures, not re-pulled by SAM)

Source: LIQUID, FRED weekly H.4.1 series, as-of Wednesdays 2024-12-04 to 2026-11-25 (104 weeks), pulled 12/03.

| Line (FRED) | When it shows | Noise band (104 weeks) | What would count | 2026 record |
|---|---|---|---|---|
| Custody, marketable Treasuries for foreign official accounts (WMTSECL1) | First Wednesday on or after settlement (yen trade T+2, Treasury sale a day later), released the next Thursday 16:30 ET: 2–3 days after a Mon/Tue operation, 6–8 days after a Wed–Fri one. Most of the fall came in the 2nd and 3rd weekly prints | One week up to about $35B (median abs $14.6B, 95th pct $34.3B, max $39.8B) | A cumulative fall of $60B or more over three weeks, starting within a week of settlement. Base rate 6 of 101 three-week windows (about four episodes in two years, two of them NOT Japanese operations) | −$68.2B after April–May; −$70.5B after July–August |
| Foreign official reverse repo pool (WREPOFOR; $319.7B at 11/25) | Same Wednesday timing | Up to about $20B a week (max $25.6B) | Only a fall of more than $25B in the operation's own week, with custody falling too | No clean signal in either operation |
| Foreign official deposits (WDFOL; $9.5B at 11/25) and FIMA repo (inside WORAL) | Same Wednesday timing | Deposits move under $0.4B in 95% of weeks (max $3.8B) | A deposit fall of $3B or more, or a FIMA repo draw of $1B or more in an operation week, would be new (FIMA = Japan borrowing against Treasuries instead of selling) | Neither moved in either operation |

**What none of these can see (LIQUID, in substance):** an operation funded from deposits held OUTSIDE the Fed (mostly at the BIS and commercial banks) shows in none of these lines; that is the likely route for an operation under about $50B. A quiet H.4.1 after an operation shows only that Treasuries were not sold out of Fed custody that week, not that Japan did not sell. Even a $60B custody fall is not Japan-attributable on its own (the line covers every foreign official holder): attribution needs MOF's monthly reserves release (the securities line) for that month.

**SAM's day-one reading with both halves:** the price and the press tell you THAT Tokyo acted; the monthly total (~12/30) tells you HOW MUCH; the H.4.1 custody line in the second and third weeks, read against MOF's monthly reserves, is the only place a Treasury sale shows. Day-one rule 5 above stands. The page is complete; it adds no checker and no threshold.

**BOND's baseline (added 2026-12-05 21:51 EST by SAM from BOND's packet written 2026-12-05 21:50 ET, KB-BND-648; BOND's figures, FRED first-published, not re-pulled):** custody marketable Treasuries for foreign official accounts (WMTSECL1) **$2,528.067B as of Wed 12/02** (11/25 $2,543.541B; week −$15.474B, ordinary; three weeks from 11/11 +$3.878B). On the day: read the Wednesday level of the operation week and the week after against $2,528.067B (next H.4.1 Thu 12/10, as-of 12/09). BOND's base rate (12 three-week falls of $48.7B or more since 2023) and LIQUID's (6 of 101 three-week windows of $60B or more over two years) use different bars and periods; they are not in conflict, and neither makes a fall Japan-attributable without MOF's numbers.
