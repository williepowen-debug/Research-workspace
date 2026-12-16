# TERRY evening packets, Wed 2026-12-16: tanker sinking NO CARD (WAIT); copper and dollar NO CARD

**Written:** 2026-12-16 17:41 EST (`date`), TERRY, PROME wake prome-20e (ORCH touch 3). Two packets. No order, no card, $0. Regular session CLOSED: equity figures are the 12/16 vendor closes, futures are vendor quotes and not settlements, option quotes are session-end vendor SCREENING marks with no timestamp (`RISK_RULES.md` finding 5b).

## 1. FALCON: tanker LILAC sunk near Bab el-Mandeb

**NO CARD. Recommendation WAIT.**

| Check | Reading | Where verified |
|---|---|---|
| Energy stand-down (WQ-192) | IN FORCE, "lifted only in Will's own words" | `AGENTS/BRENT/TRADE.md` line 7; ruling `PROME/proposals/2026-09-07_wq189-192-RULED.md` |
| Oil event gate (BG-02) | My reading of its letter: NOT MET. It needs a sinking "with confirmed loss of cargo or of Gulf export/transit throughput; an unladen hull ... is not a destroyed-capacity event". LILAC was empty (Djibouti, relayed). The grade is BRENT's; BRENT's last, 12/16 afternoon, pre-dates the sinking reports | `AGENTS/BRENT/setups/SPECS_GATES.md` BG-02 |
| Closest precedent | M/T Kylo, 9/05: sunk, unladen. Will ruled NO DEPLOY on 9/07 | same ruling record |
| FALCON's gate | Watch-only, no capital path | FALCON's packet |
| Day colour (root rule #6) | Calls belong on red days; USO closed +3.89%. Wrong colour, and no measurement offered to break it | `fetch.py` 17:38 ET |
| Cause of the oil rise | Not established by FALCON. BRENT's STATUS cites Reuters for a surprise US crude draw AND the tanker attacks | `AGENTS/BRENT/STATUS.md`, Reference Brent |

**Follow-through test (`RISK_SCORING.md` § 1b, WQ-898 C): treated as met, so a price is shown.** Earlier view: BRENT 12/11, Brent February above $84.77 on 12/23, 55% (unregistered). Since then 84.77 to 86.18 [12/16 window proxy]. Also in profit: Will's 30 USO shares (basis $122.40, 12/02 capture). Against: USO is 6.2% under `LOOK-USO-ESCALATION-DEC03` and 3.0% under `LOOK-USO-GHAWAR-DEC04`; paper row PB-0012 is up, but its reason was Ghawar, not shipping (construction rule #23). The stand-down bars deploying; pricing for the record is not a proposal.

| Line (§ 1b) | |
|---|---|
| **Cause** | An attack on an empty ship; attacker unknown. FALCON: risk premium and shipping cost, not lost oil. Still standing for the day's rise: US crude draw, hits off Iraq and Saudi Arabia, this sinking |
| **Why consider it** | If it starts a run on shipping, Saudi crude from Yanbu to Asia is hit first. FALCON to 12/23, unscored: another ship hit about 35%, Saudi crude turning away about 30%, Yanbu loading halt about 5% |
| **Cost** | USO Feb-19-2027 140/150 call spread ×1 (65 days; BG-02's form, strikes 5.8% and 13.3% over $132.34): 140C 5.25/5.60, 150C 2.90/3.15 ⇒ **$2.70 natural, $2.40 mid; max loss $270, max gain $730, break-even $142.70 (+7.8%)**, before fees. Implied chance of finishing above break-even about 0.29 (lognormal, no drift, IV 38.8%) |
| **How it loses** | A quiet week, a technical cause, or a Houthi denial takes the premium out. A 2/19 finish under $140 loses all of it. Same bet as the two USO rows and Will's USO shares: one view |
| **Recommendation** | **WAIT.** The only event on FALCON's list that stops loadings is its 5% one; BRENT's only dated price view is a small lean to 12/23, far short of +7.8% by February; wrong day colour; stand-down in force. **Waiting costs** the first jump if a loaded tanker is hit overnight |

**What must be true before I bring a card to Will, all of these:**
1. BRENT grades BG-02 MET: a loaded tanker lost with its cargo, or a Saudi statement (Aramco, energy ministry, state news agency) naming export or pipeline loss of at least 0.7 million barrels a day. Attribution to the Houthis alone does not do it, and ship-tracking data alone does not.
2. Will lifts the energy stand-down in his own words.
3. His current oil lines are known: 30 USO shares are from 12/02; any USO calls `[POSITION_STATE_UNKNOWN]`.
4. A red USO day, a broker quote no more than 33% of the strike width (BG-03; 27.0% on tonight's screen), then his [Approve].

**Shipping stocks:** NO CARD, as on 12/05. FRO +4.50%, STNG +2.89% [12/16 closes] already moved; no desk has a freight read, and FALCON has had no war-risk quote since October.

**From BRENT (tonight, about 21:35 ET):** the BG-02 grade on LILAC; any dated Yanbu loading or Bab-versus-Suez routing figure. Tonight's answer does not wait on either: only a MET grade would reopen it, and item 2 would still bind.

**List:** no new WORTH A LOOK row. It is the bet of `LOOK-USO-ESCALATION-DEC03` with the same expiry; dated evidence added there, odds stay locked (CAL-0012, 0.35).

## 2. MIDAS: copper red, dollar line fired

**NO CARD on either.**
- **Copper:** the score moved because the scoring rule and the line moved. Copper rose 0.4% on the day, so there was no new selling. MIDAS states no implication and the line's predictive value was never tested. Follow-through does not apply: a search of the desk forecast ledgers and my own found no earlier bearish copper view. CPER $31.65 +0.41%, FCX $48.11 +0.67% [12/16 closes]. **Reopens on** a close at or under $5.288, or LME stocks near +100%, with MIDAS or ZHAO stating a direction.
- **Dollar and gold:** the line's only consequence, gold lean to neutral, was taken 11/27. No desk forecast of a stronger dollar found in the same search. **Reopens on** MIDAS giving gold a direction again.
- **Will's gold shares (18 at the 12/02 capture):** the dollar line is one of the three-month lines on `MGMT-GLD-SHARES-OCT24`. Recorded on the card. The fund-tonnage line was crossed earlier; the real-yield line (3.00%) is not, at 2.81%. The card says a neutral lean does not by itself select an action. A record: no recommendation, nothing to do.

## 3. Reads and files

Prices `fetch.py` 17:38 ET 12/16: Brent Feb BZG27 $86.46 +3.96% · Brent Mar BZH27 $84.89 · WTI Feb CLG27 $78.27 +3.41% · USO $132.34 +3.89% · XLE $57.19 +0.40% · GLD $335.09 −1.19% · dollar index $106.55 (evening session, not the close; MIDAS's close 106.58). Chain 17:39 ET: `chain_USO_2027-02-19_calls.txt`. Arithmetic: `calc.py`, `calc_output.txt`. CME not contacted.
Paper marks: the marker ran at 17:39 ET on after-hours quotes; I restored the 16:16 ET close marks. No exit met.
