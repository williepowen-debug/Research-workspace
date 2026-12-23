This page is a trade twin's reading of SAM's evidence. It is not a trade proposal and it is not SAM's view.

**Case 1, SAM (Japan). Result: NO TRADE today.** Written Wed 2026-12-23, after the US close. SAM paths are under `AGENTS/SAM/`; "US read" = `research/outputs/2026-12-22_yen-us-markets/READ.md`.

## 1. The finding
The dollar-yen has closed above 160 for fifteen sessions running (161.693 on 12/21), and SAM holds the risk of a Tokyo operation to support the yen as LIVE, not FIRED. Japan's reserve securities, not its deposits, paid for both 2026 operations. DESK SAYS (`STATUS.md:9`, 12/22; `research/outputs/2026-12-22_intervention-funding/READ.md:3`, 12/22).

## 2. Where the desk stands, in its own words (all odds are SAM's and unscored)
| Item | DESK SAYS | Where |
|---|---|---|
| Main case | "a slow grind at 160 to 163, little U.S. effect"; last 2026 close inside 160 to 163: 70% | US read :68, :71 |
| Rest of that forecast | below 160 18%, above 163 12% | `NEXUS_BRIEF.md:9`, 12/22 |
| Operation confirmed | by 12/31 15%, by 1/4 20%, by 1/22 30% | `STATUS.md:9, :12`; US read :66 |
| If Tokyo acts | "yen +3 to 5 in a day, fading over 7 to 13 sessions (n = 3)" | US read :71 |
| Dated events | Ueda 12/24; ministry's monthly total 12/30 05:00 ET (above zero: 10%); Bank of Japan 1/22 | `STATUS.md:9, :10` |
| What would change it | a close above 163, the words "approaching" or "last warning", or a reported rate check (operation odds to 35% to 40%); a close under 160 makes the risk dormant | US read :72; `STATUS.md:11, :54` |
| On a trade | "No trade proposed." and "SAM's lean is WAIT." No successor to the retired yen trade frame is declared | US read :3, :84; `thesis/THESIS.md:6` |

## 3. NO TRADE
SAM says WAIT without giving the arithmetic. This is the reason its packet does not state.

1. **The 70% case has no direction.** A range of 160 to 163 around 161.7 does not say whether a yen fund rises or falls. TWIN INFERS.
2. **The operation case has a direction, but SAM's own numbers leave little or nothing over.** It carries to the yen fund (FXY, gains if it rises):

| Step (TWIN INFERS, arithmetic on SAM's figures) | Result |
|---|---|
| 3 to 5 yen from 161.693 | FXY up about 1.9% to 3.1% before the fade |
| Times SAM's 30% by 1/22 | about +0.6% to +0.9% |
| Yen slippage in the other 70% that cancels it | about 0.8% to 1.3%, or 1.3 to 2.1 yen (USD/JPY about 163.0 to 163.8) |
| What followed the last three Bank of Japan rises | yen weaker by 0.6% to 0.8% at 5 sessions, 1.2% to 1.7% at 20 (DESK SAYS, `research/outputs/2026-12-02_evening/WHY_HIKES_DID_NOT_LIFT_YEN.md:16-18`, 12/2) |

The slippage that cancels the gain sits inside that record. The record is three cases, and its upper end would take USD/JPY past 163, which SAM thinks unlikely by year-end; so this shows no margin, not a loss. It also flatters the case: it assumes the first-day gain is kept, while SAM expects it to fade.

3. **The funding finding does not carry to Treasuries at a useful scale.** SAM: "real but small and delayed"; the 20-year-plus Treasury fund (TLT) moved -0.06% and -0.40% five sessions after the two 2026 operations (funding read :20).

**What would reopen it (SAM's triggers, not new ones):** a timing word or a reported rate check. At SAM's 40%, the cancelling slippage rises to about 1.2% to 2.1% (2.0 to 3.3 yen), beyond most of the record. Caution: SAM's 40% runs to 1/4, not 1/22, and a rate check moves the yen itself (157.87 to 156.75 on 9/18, `research/outputs/2026-12-02_evening/DAY_TOKYO_ACTS.md:17`), so part of the gain may be gone.

**One question for SAM:** if no operation comes by 1/22, where do you expect USD/JPY on that date? SAM gives a range to year-end only, and that answer decides this case.

## 4. What would kill the reopened idea, and what TERRY should check first
- **Kill (SAM's lines):** a completed close under 160; or an operation already done, since both 2026 moves were given back in 7 to 13 sessions.
- **Liquidity and cost:** FXY traded only 62,302 shares on 12/23, about $3.5M. Check the quoted spread.
- **Hours:** an operation in Tokyo hours reaches FXY as an opening gap. US stocks close 13:00 ET on 12/24 and are shut 12/25. TWIN INFERS.
- **Already in the price?** SAM's 12/22 ledger has FXY implied volatility to mid-January at 7.22%, from 7.86% on 12/18 (`workbook/FXY_OPTIONS.tsv`). SAM warns to read direction, not level (KB-SAM-183).

## 5. Also looked at
| Instrument | 12/23 price | Why it lost |
|---|---|---|
| FXY (yen fund), gains if it rises | $56.59 | The only clean carrier; lost on the arithmetic above. Link shown in SAM's record: +2.49% on 7/30 (`MOF_INTERVENTION_PLAYBOOK.md:157`) |
| TLT (20-year-plus Treasuries), gains if it falls | $79.89 | Effect too small in two cases; an unwind would push it the other way (US read, section 3) |

No instrument was taken further for the rest of SAM's file. Insurers bringing money home is a RETIRED channel (`STATUS.md:42`). SoftBank has a debt-ratio estimate but no stated direction (`STATUS.md:13`). On the next rate rise, SAM's ~80% by end-April is no higher than the market's 0.90 of a rise (`STATUS.md:12`; the two measures differ in kind).

## 6. Not verified
- NOT CHECKED: FXY's fee, yen income, holdings and spread, all at the fund's own documents; none is in the arithmetic.
- NOT CHECKED: USD/JPY closes for 12/22 and 12/23 on SAM's basis. The vendor showed 161.82 on 12/23, not a session close.
- NOT CHECKED: the Bank of Japan October minutes (due 12/23), any official yen remark since SAM's 12/22 closeout, and the cause of the 12/17 yen jump (SAM: not established).
- Operation dates and amounts, the reserve tables and the 12/30 release time are SAM's readings of the Finance Ministry; re-read them there before any use.
- Prices: `fetch.py price`, run 18:04 to 18:05 ET 12/23. It prints a date, no quote time.
- **Trial note:** SAM's files say TERRY lists an FXY idea at WAIT, and `HEARTBEAT.md` names some other TERRY ideas. I saw those mentions and opened no TERRY file.
