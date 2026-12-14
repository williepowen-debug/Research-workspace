# BRENT window read — Mon 2026-12-14, 14:28–14:30 ET (PROME prome-95f, label brent-95f; DOCKET line 1446)

Written 2026-12-14 14:41 EST (date). Claude Opus 5.5, Claude Code, in-session desk agent. Source of every bar: yfinance one-minute bars pulled 14:40:46 EST by AGENTS/BRENT/research/2026-12-01_settle-window/window_vwap.py; vendor data [EST], NOT settles; CME never contacted; no ICE page read.

## Gate and line results

| Line | Result | Reading |
|---|---|---|
| **F-a** (Brent Feb − Apr under +3.50) | **NOT MEASURABLE today** | BZJ27 printed NO bar in [14:28, 14:30) ET (last bar 14:24 ET, 82.25, 0 lots). Nothing claimed. Same-minute context 14:19–14:24 ET: +2.74 to +2.81, not a valid read. F-a stays MET on its letter from 12/11 (+3.158 valid read; the 9/2 letter has no persistence count, VERIFIED at 12045c115b); today adds no confirming read. |
| **MKT-BZ-F-BELOW-85** | **stays FIRED** | BZG27 window VWAP **84.7801** (14:28 84.78 on 159 lots; 14:29 84.74 on 90), 0.22 under $85; second session under on the window proxy (12/11 84.7712). Day range 84.71 to 86.17. |
| **BG-02** frame-breaker | **NOT MET** | No operator statement with a volume, no laden hull sunk, no FAL-01 output-loss grade; FALCON's ladder held; OPEC's November relay shows Saudi market supply flat to slightly up. |
| **WQ-192 energy STAND DOWN** | **STANDS** (BRENT's call) | Nothing on record gives a reason to ask Will to lift it. |

Other window VWAPs: BZH27 March 83.2985 (165 lots) → Feb − Mar **+1.48**; CLG27 WTI February 76.8726 (4,145 lots) → Brent − WTI February **+7.91**.

## Dollar index (Monday read)

DXZ26 stopped trading (last bar 09:37 ET, 105.80). The column reads **DXH27 105.58** (14:20 ET vendor last; no bar in the window). Cash DX-Y.NYB 105.90 (14:15 ET vendor). The cloud routine's DXH27 105.43 (09:3x ET) was the first matched pair after the switch. The dollar is up about 0.4 from Friday (DXH27 vendor daily 105.17): mild headwind for oil, not a driver.

## Friday 12/11's fall: the routine's two attributions

| Attribution (both secondary, via Wisevoter) | Primary check | Verdict |
|---|---|---|
| (a) hawkish central-bank signals + an IEA cut to supply estimates | **IEA December OMR read at primary** (iea.org, ONE ordinary request about 14:26 EST, HTTP 200, no challenge; "Published 11 December 2026"): "World oil supply fell by 2.3 mb/d m-o-m in November to 103.1 mb/d"; "we have revised down our global oil supply forecast for 2027 by 1.3 mb/d to 106.9 mb/d". | The IEA half is REAL but points the wrong way: a lower supply forecast supports price. The central-bank half was not checked: UNKNOWN. |
| (b) Iranian tanker attacks and Yemeni strikes on Saudi Arabia | WALTER cards and FALCON census (relayed) | The events are real as claims, but they also point UP for price. |

**Neither is supported at a primary as the cause of the fall.** The only cause on record that points the right way is Reuters' (relayed, WALTER card 005): the House Iran war-powers vote (213–208, 12/10) and the Eisenkot government. It is not proven and fits the timing only partly. **Cause: UNKNOWN.** Site note for SITE_STOPS: iea.org answered a plain request (open, not a stop).

## TERRY

**NO CARD.** No new packet: the 08:23 ET packet and its 08:25 correction stand (no long-oil implication; BG-02 NOT MET). Today's window adds a second session under $85 and nothing on the spread.

## Forward view (unscored)

The premium keeps leaking while no barrel is lost. BZG27's window proxy at or under 85 on Wed 12/16: about 55%. What would turn it: a confirmed Gulf oil-asset hit, an Aramco volume statement, or Ghawar heat that persists into December export data.

## For Will

Brent closed its key afternoon window at about $84.78, the second day running below $85, so the extra price premium for war risk keeps draining out while no oil supply has actually been lost. The Feb-to-April price spread can't be measured today, because the April contract didn't trade in the window; Friday's reading under the line still stands. Of the two explanations going around for Friday's drop, the IEA one points the wrong way (the IEA cut its supply forecast, which would push prices up), so the cause of Friday's drop is still unconfirmed.

## COMPLETION — BRENT — 2026-12-14 (window leg)
STATUS: ✅ DONE (window leg; resident, NOT closed out)
CHANGED: AGENTS/BRENT/research/2026-12-14_pre-open/NOTE.md (§7–8), AGENTS/BRENT/STATUS.md, AGENTS/BRENT/SCRATCH.md (checkpoint block), AGENTS/BRENT/docket/CATALYSTS.tsv (row 35), this memo
RESULT: BZG27 window VWAP 84.7801: the 85 line stays FIRED (second session). F-a NOT MEASURABLE (BZJ27 no bar); still MET from 12/11. DXH27 105.58. IEA OMR primary: supply forecast cut, which contradicts both secondary attributions as causes of a fall; cause UNKNOWN. BG-02 NOT MET; WQ-192 STANDS; NO CARD.
GAPS: F-a confirmation not possible today (thin April); central-bank attribution not checked at a primary; no settles (vendor proxies only).
WILL_NEEDS: None new (WQ-914 and WQ-912 already with him).
FOLLOW-UP: Ring after about 21:35 ET for Ghawar night 17 (check-by Tue 12/15 07:00 ET), with the closeout ask.
