# BRENT pre-open pass, Mon 2026-12-14 (PROME prome-95f, label brent-95f; DOCKET line 1446; brief PROME/plans/2026-12-14_due-row-wakes-BRIEF.md § 6)

Written 2026-12-14 08:22 EST (`date`). Vendor quotes are yfinance one-minute bars, about 10 minutes delayed, NOT settles. No CME or ICE page read (CME never contacted).

## 1. Tape before the open (pulled 08:19–08:20 EST)

| Item | Value | Time and basis |
|---|---|---|
| Pinned contract | BZG27 (last trade Wed 12/30, then BZH27) | `brent_pin.py` 08:19 EST |
| BZG27 Brent February | **85.38**; overnight range 84.99 to 86.17; first bar 85.78 | 08:09 ET bar, vendor last [EST], 4,595 lots since 00:01 ET |
| 12/11 reference | 84.7712 window proxy (14:28–14:30 ET VWAP) [EST]; vendor daily 84.77 | not a settle; no reported settle found 12/11 |
| BZH27 March | 83.70 | 08:09 ET vendor last |
| BZJ27 April | 82.44 | 07:12 ET bar with ZERO volume (a quote, not a trade); 1,666 lots all session, 1,626 of them in one 01:42 ET bar |
| **F-a context: BZG27 − BZJ27** | **+3.08** (07:12 ET) · +3.43 (00:51 ET) · +3.39 (00:45 ET) | same-minute bars only; the April leg is thin; context, NOT a valid read (measurability rule, THESIS F-a paragraph, applied 12/01) |
| February − March | +1.68 | 08:09 ET same minute |
| Brent − WTI February (CLG27 77.08) | +8.30 | 08:09 ET same minute |

Reading: the $85 line (MKT-BZ-F-BELOW-85, FIRED 12/11) sits 0.38 under the pre-open last; Friday's crossing is not undone by an overnight quote, only by the window read. F-a pre-open context stays under +3.50 every minute both legs printed.

## 2. The 9/2 F-a registration's persistence reading: RESOLVED (VERIFIED at commit 12045c115b)

The registered sentence (THESIS v5.8, 9/2 closeout, `git show 12045c115b -- thesis/THESIS.md`): *"Registered falsifiers: `M1−M3` back under `+$3.50`, or Cushing building two more weeks on a halving draw pace."* The persistence clause ("two more weeks") belongs to the Cushing limb (F-b) only. **F-a carries no persistence count: one valid window read under +3.50 meets its letter.** So F-a was MET on its letter on 12/11 (+3.158, valid read); today's 14:28–14:30 ET window is BRENT's own confirming read, not a condition of the registration. THESIS line 43 already says no persistence count is to be invented; this note invents none. F-a is a research falsifier, not capital authority.

## 3. Overnight events: barrels lost or returned?

| Event | State | Barrel effect |
|---|---|---|
| IRGC drone claim on Ali Al Salem air base, Kuwait (12/14 early) | CLAIM; Kuwait says interceptions; no hit, damage or casualty stated (FALCON KB-691; WALTER 002) | NONE: a military base, no oil asset named |
| Claimed US strike on Hengam Island telecom tower (12/13 late) | Iranian CLAIM; no US acknowledgement | NONE |
| Tanker hit 11 nm NE of Limah, Oman, 00:05Z, outbound, fire, no casualties | UKMTO via relays; hull hit, not sunk (FALCON VI-2026-0137) | NONE measured: not a sinking, no cargo loss stated |
| AL SIDDEEQ damaged in the Strait 12/13; IMO 160 incidents / 27 deaths | IMO table as at 14 Dec (FALCON KB-694, relayed) | NONE measured |
| IRGC five-tanker mine claim | CENTCOM: "FALSE" (FALCON KB-695, relayed) | NONE |
| Houthi claims on East-West pipeline pumping station, Jeddah port (12/12) | CLAIM, no Saudi word (WALTER 003) | NONE confirmed |
| hormuz.now 7-day transits 14.0/day (7.6 at 12/07) | WALTER 003, a floor, about a sixth of normal | flow up from a very low base; not a barrel measure |

**No barrel lost or returned is on record this morning.** The events add to route risk and the premium, not to destroyed capacity.

## 4. OPEC December MOMR (released about 13:00 GMT = 08:00 ET 12/14) — READ BY RELAY

opec.org is a fleet stop and was NOT contacted. Coverage read 08:20–08:21 EST through a web-fetch helper, one request each, all HTTP 200:
- Reuters (syndicated at devdiscourse.com, "LONDON, Dec 14", 18:30 IST): "Saudi Arabia told OPEC that it pumped 9.30 million barrels per day of crude in November", "down from 10.563 million bpd in October" ("a copy of OPEC's monthly report seen by Reuters").
- Newsquawk (AI-translated at stocknow.ai, "December 14 at 08:00 AM"): Saudi direct communication "fell to 9.30mln BPD in November (prev. 10.56mln BPD)", "supply to the market rose to 9.53mln BPD (prev. 9.20mln BPD)"; "Saudi output rose by 308k BPD to 9.50mln BPD" (secondary sources by context; 9.194 + 0.308 = 9.502 reproduces October's secondary-source figure on record, board_log 2026-11-11); DoC crude "increased by 0.11mln BPD M/M to average about 41.45mln BPD"; 2026 world demand growth "slightly more than 0.1mln BPD" (prev. 0.2); 2027 "about 2.6mln BPD", unchanged.
- Bloomberg survey (12/07, a different method, not the MOMR): Saudi November 9.22 mb/d (−0.65); OPEC 23.24 (−0.61).

| Saudi crude, mb/d | October | November | Change | Basis |
|---|---|---|---|---|
| OPEC secondary sources | 9.194 | **9.50** | **+0.31** | MOMR via Newsquawk, RELAYED (single outlet; arithmetic consistent) |
| Saudi production (direct communication) | 10.563 | **9.30** | −1.26 | MOMR via Reuters and Newsquawk, RELAYED (two outlets agree) |
| Saudi supply to the market | 9.203 | **9.53** | +0.33 | MOMR via Newsquawk, RELAYED |
| Production minus supply | +1.36 (into storage) | **−0.23 (drawn from storage)** | reversed | own arithmetic on the relayed figures |
| EIA STEO estimate | 10.1 | 8.5 | −1.6 | EIA v2 API, VERIFIED 12/10 and 12/13 |
| Bloomberg survey | about 9.87 (implied) | 9.22 | −0.65 | Bloomberg 12/07, relayed |

**What it says (CORRECTED 2026-12-14 08:25 EST, on PROME's reconciliation ask; prior wording in git, 4bbbba7037):** the measures split. Saudi's OWN production fell sharply, 10.563 to 9.30 (−1.26; the Reuters headline 'cuts oil production sharply' is this figure; two outlets agree, so real in the report as relayed). Crude reaching the market rose slightly on OPEC's two market measures: supply to the market 9.20 to 9.53 (+0.33) and secondary sources 9.194 to 9.50 (+0.31). The two reconcile through storage: October production ran 1.36 above supply (into storage, MOMR primary footnote via WALTER 11/11); November supply ran 0.23 above production (a draw). Whether the footnote's 'supply' basis changed between editions is UNKNOWN from the relays; the MOMR footnote itself (Will's copy, WQ-912) settles it. A third measure points DOWN: Bloomberg's ship-tracking survey (12/07, not the MOMR; the headline 'OPEC's crude production slipped on Saudi setback') has Saudi 9.22, −0.65, from about 9.87, a different level basis from OPEC's 9.194. Net: production down hard, market supply flat-to-slightly-up on OPEC's measures, down on Bloomberg's. This weakens the 'running short' case only MODESTLY; it is not evidence of a Saudi supply loss in November, and not proof of a rise. OPEC's measures sit about 1.0 above EIA's 8.5. ⚠️ **Scope caveat that matters:** the Ghawar flaring episode began 11/28, so November covers at most three of its nights. These figures neither confirm nor refute a Ghawar crude loss; December's figures (MOMR about 14 January 2027) are the first real test.

**BRENT's own unscored forecast** (12/11: "OPEC's Saudi November secondary-source figure below October's 9.194, about 60%") **MISSED on the relayed figure** (9.50, above). Lesson for calibration: EIA's estimate pulled my odds; the three-month EIA path (8.6, 10.1, 8.5) was noisier than I weighted. The primary (Will's PDF copy, WILL_QUEUE 912) would upgrade the relay; nothing registered is graded on it.

## 5. BG-02 grade (spec `setups/SPECS_GATES.md` § BG-02) and the energy STAND DOWN

**BG-02: NOT MET.** The head clause needs a *confirmed destroyed-capacity event*: a clean FAL-01, a named major with confirmed capacity loss, a laden hull sunk with cargo loss, or a measured fall in Gulf export/transit throughput, supported by an R1 operator statement (Aramco, energy ministry or SPA) or an R4 FALCON grade with an output-loss figure (C2). This morning: no operator statement (none found 02:40Z 12/14 at Aramco's newsroom; none in the 12/14 coverage); FALCON grades no barrel loss (ladder held B 1 / C 14 / D 85); the Limah hull is hit, not sunk; the Kuwait target is a military base; Ghawar heat is FIRMS, which under C4 can never supply a supporting leg; and OPEC's relayed November figures show Saudi supply UP, not down.

**WQ-192 STAND DOWN: STANDS.** BRENT does not recommend lifting it. Lifting is Will's in his own words; BRENT's gate gives no reason to ask.

## 6. Forward view (unscored, horizon to Wed 12/16)

- Expect: Brent February holds a 83 to 88 band into the window read; the window proxy today above 85: about 55% (pre-open 85.38, Friday 84.77, a slightly firmer night on the Kuwait headline; OPEC's higher Saudi supply leans the other way).
- F-a at today's window: a valid read under +3.50 about 65%; NOT MEASURABLE (April prints no bar in the window) about 25%; a valid read at or above +3.50 about 10% (every pre-open same-minute pair +3.08 to +3.43; the April leg is thin).
- Meaningful alternative: a confirmed hit on a Gulf oil asset (FALCON's D rung) puts M1−M3 back over +4.61 within a session.
- What changes my mind: an Aramco or ministry statement with a volume; a second hull sunk laden; December tanker data showing Saudi exports down.
