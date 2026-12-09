# Nvidia 10-Q tradeability read and inbox drain, 12/09 after the close

**Written:** 2026-12-09 17:2x EST (`date`), TERRY, PROME prome-e4 second launch (WALTER SIG-W-20261209-008 ACTION; Will 17:03 ET "Can you direct all necessary agents to update based on market close"). Memo for Will and PROME: `PROME/inbox/2026-12-09_from-TERRY_nvidia-10q-tradeability.md`. No order, $0, no term changed.

## Prices (FORGE `fetch.py`, read 17:19 ET 12/09; all are settled regular-session closes; the filing came after the close)

| Ticker | Close 12/09 | Day |
|---|---|---|
| NVDA | $132.82 | +2.28% |
| QQQ | $653.69 | +0.61% |
| CRWV | $46.94 | +4.61% |
| SMH | $435.76 | +3.04% |
| SPY | $724.75 | +0.05% |
| RSP | $218.26 | +0.22% |
| HYG | $76.34 | +0.17% |
| NBIS | $100.11 | +8.19% |
| AVGO | $316.37 | +1.39% (before Broadcom's results) |

After-hours, NOT closes: NVDA 123.00 to 135.67, 134.00 at 16:43 ET (VIOLET via WALTER card 008, thin); QQQ $653.96 at 16:23 ET (Will's chart capture).
NVDA Jan-15-2027 chain (`chain_fetch.py --no-cache`, 17:21 ET; quotes as of the 16:00 close; SCREENING marks, durable finding 5b): 135C 10.25 / 10.45 (IV 66.3%), 135P 11.70 / 12.05 (IV 62.5%); the 135 straddle at mid, $22.23, is about ±16.7% to 1/15. 130P row crossed (XSD), not used.

## Verdict on the filing: NO CARD (four-part line)

1. **What the evidence implies:** the worst outcome (changed numbers, Item 4.02) did not happen; what remains is an unsized governance and legal overhang (controls not effective, four material weaknesses, SEC/DOJ/Commerce/state investigations, export fines "reasonably possible and could be material") and a financing sentence (neocloud capital raising delayed). The filing gives no direction for the stock: the after-hours range runs from −7.4% to +2.1% around the close.
2. **Horizon:** the 12/10 session (first close with the filing; VULCAN's supplier-led test), Oracle 12/14, Micron 12/17, the FY27 10-K about 2/26/2027 (estimated).
3. **What would change NO CARD:** an Nvidia 8-K Item 4.01 (PwC out; VULCAN about 0.10 before the 10-K, unscored) or Item 4.02 (about 0.07 by 3/31), or a stated accrual for export fines: each is dated and primary and gets a fresh read via WALTER's IMMEDIATE. A QUBE view change after the filing is read for the QQQ card when it arrives.
4. **What remains unknown:** PwC's interim review (INFERRED done; not stated); the fine's size; the board investigation's findings; the Taiwan customer.

**Why no card:** the event is priced at its size (12/11 straddle about ±7.2%, ATM vol 122, VIOLET; January ATM IV about 66%, screen above). A long-premium card on either side pays for the move in advance, with no trigger that is not the tape itself; a card keyed to Thursday's reaction would be a chase. Not a WORTH_A_LOOK either: the only dated, gradeable events (4.01, 4.02) are VULCAN's, at about 0.10 and 0.07, and a long put at about 62% to 66% IV for a 0.10 event is a bad shape.

**The DEAD Nvidia card (IDEA-NVDA-CEOGAP-NOV12): not revived, and no revival recommended.** Its void reason (neocloud commitments cut $36B to $32B, unexplained) is now written into the 10-Q as a risk; its entry belonged to the November print window (a red session under $163.60, 11/18 to 11/20); NVDA at $132.82 is a different trade. A revival would be a new card priced from scratch (old terms: Jan-15 call spread ×1, debit ≤ $4.00, max loss ≤ $400 plus fees) and would cost Will a decision TERRY does not think worth spending.

## The two live cards, by their own letter (no level, operator, instrument or consequence changed)

- **IDEA-QQQ-BOUNCEPUT-DEC08:** nothing touched. Trigger already printed (12/09 close $653.69). Voids are closes (≥ 672.16, < 608.45); Thursday's order would come before Thursday's close. QUBE's up-invalidator: closes over the 200-day (685.65 [12/08]) NOT met; chips leading NOT met; 10-year under 5% met on the vendor figure 4.937 [12/09, SAM]: one leg of three. CPI 08:30 ET is named in no term. Window: Thu 12/10 only, green at order time, broker debit ≤ $4.85, Will's hand. Card §9 note. Model check 17:2x ET (Black-Scholes, 36 days, 4% rate, scaled to the 16:01 mid $5.61 at 653.8; moment property, construction rule #14): at constant IV the mid reaches $4.85 near QQQ 662; an IV fall on an up day lowers that toward the 12/08 estimate of about 656. Not a quote.
- **IDEA-CRWV-AIFIN-NOV24:** nothing touched. CoreWeave 8-K (acc 0001769628-26-000490, 16:05:42 ET, read at EDGAR by TERRY 17:20 ET) = the $3.0B equity offering closed 12/09; no loan terms. WQ-831 C: no pricing source, no entry. Last triggering close 12/10 needs (a) a green close ≥ $48.00, (b) a LIQUID 5Y ≥ 1,200 clean dated 12/09 or later, (c) a loan pricing source, (d) the earnings date read, (e) a broker debit ≤ $3.25. Card §8s.

## Inbox drain (10 files at the end: 9 at the start plus WATT's, which arrived 17:22 ET)

| Sender | Disposition |
|---|---|
| VULCAN, Nvidia 10-Q facts | acted: the verdict above; BOARD 008 logged `acted` |
| BROCK, neocloud gap, Cable One, Fermi | noted, NO CARD: the neocloud sentence logged to `combo:ai-financing-epicentre`; Cable One's 12/15 coupon date and Fermi's 12/18 Hillcore odds (about 25%) kept for angles F and H, which wait for those dates (12/08 verdicts) |
| GIBBS, BAC fee cut, Citi not alone | noted, NO CARD: guided, public and traded the same day (GIBBS's own read); January prints are the horizon; possible 12/10 capital rules noted for the Fed rework |
| SAM, yen after the Fed | noted, NO CARD: no operation marker present; SAM's odds (operation before 12/18 about 15%) give no instrument with a defined-risk shape in this book; the 2027 dot (4.625) and the −7 bp yields go to the Fed card rework (D:L1560) |
| KREW, view v8 | noted, NO CARD: odds re-anchored only (≤ $65 by 12/31 80%); the KRE puts are Will's (MGMT-KRE-PUTS-DEC03); Q41 NO EDGE |
| REGINALD, after close, no card | noted, NO CARD: REG-38 not fired (about 3% by 12/11, REGINALD); equity-only weakness, credit flat |
| VIOLET, FOMC vol read | noted, NO CARD: Fed premium out, Nvidia and CPI premium in; QQQ put skew not building (context for the QQQ card only); for the Fed rework |
| QUBE, Will's 16:23 ET capture (md + png) | acted: checked against the image; booked as QQQ history rows 87 and 88; rows 84–86 marked absent after the 12/9 expiry; packet to QUBE |
| WATT, Nvidia power wording | noted, NO CARD: a timing constraint at the grid, not falling demand; PJM auction results 12/22 are WATT's |
