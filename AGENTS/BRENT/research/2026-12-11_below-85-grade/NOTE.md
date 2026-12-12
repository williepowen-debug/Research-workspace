# MKT-BZ-F-BELOW-85 grade on the 12/11 settlement, and F-a on the same window

**Session:** BRENT full-owner session, PROME prome-5b wake (DOCKET L1607, WALTER card SIG-W-20261211-005), desktop. Window pull 2026-12-11 14:42:07 EST (from the script's own `pulled_at`); daily bars 14:43:34 EST.

## Grade

| Item | Value | Basis |
|---|---|---|
| Pinned contract | **BZG27** (February 2027) | `scripts/brent_pin.py` resolve(2026-12-11): last trade 2026-12-30, then BZH27. Not within 2 sessions of a switch: no roll decomposition owed (REGISTRY header ④). |
| Settlement window | 14:28–14:30 ET (bars starting 14:28 and 14:29) | REGISTRY header ③ |
| **BZG27 window proxy** | **84.7712** (1-min typical-price VWAP, 1,092 lots; closes 84.82 and 84.81) | yfinance 1-minute bars, `window-vwap.json` in this folder [EST vendor PROXY, not a settlement] |
| Line | below 85 | REGISTRY line 116 |
| **Result** | **FIRED: below 85 by 0.23 on the settle-basis proxy.** Both window minutes printed under 85 (by 0.18 and 0.19). | Owner grade by the written rule (header ③) |
| Meaning | The $85×3 sustained-premium condition (fired 7/21) has **LAPSED. Not a break** (row letter; THESIS v5.2 framing retained). | REGISTRY 116 |
| Reported settlement | Not found: one web search 14:4x ET returned no 12/11 Brent settle. No ICE page read; CME never contacted. | grade stands on the proxy, labelled |
| Day | open 89.44, high 89.53, **low 83.74 (10:05 ET)**, 84.57 at the 14:43 read (intraday, not a close); prior session vendor close 90.18 (12/10) | vendor daily bar [EST], read before the 18:00 ET evening open |

Margin is thin (0.23). Revert condition: a later settle-basis proxy at or above 85 records the line back above; the registry carries no persistence count, so each session's settle is read on its own.

## F-a (thesis falsifier, M1−M3 back under +$3.50) on the same window

| Leg | Window proxy | Window volume |
|---|---|---|
| BZG27 (pinned, M1) | 84.7712 | 1,092 |
| BZJ27 (pinned+2, M3) | 81.6133 | 33 (14:28 bar 33 lots; 14:29 bar printed with 0 lots) |
| **M1−M3** | **+3.158** (mean of closes: +3.190) | |

**Both legs printed a bar in the window, so this is a VALID window read under the 12/01 measurability rule, and it is under +3.50: F-a CROSSED on its letter on 12/11, first session.** Caveats that travel with it: (1) the April leg is thin, 33 lots in one minute; (2) the 9/2 registration's persistence reading (THESIS says it is "unchanged; read the 9/2 registration before grading") was not located in the time this session had, so I record a **first-session crossing, persistence UNREAD**, and the next valid window read (Mon 12/14) is the confirming read. Context, grades nothing: vendor daily bars 84.57 − 81.64 = +2.93 intraday; the 11/28 episode's R-CURVE base was +4.61 (11/25); +4.84 on 12/07 (Monday routine).

Other spreads, same window: February−March 84.7712 − 83.0525 = **+1.72** (was about +2.01 the evening of 12/10 and +2.84 at the 12/04 close). Brent−WTI February 84.7712 − 76.5571 (CLG27) = **+8.21**, under the 10 dollar tell.

**Reading:** the curve flattened as the outright fell. That is the premium leaving the prompt month, the opposite of a supply squeeze. F-b (Cushing) fired 9/30; with F-a now crossing, both v5.8 research falsifiers stand on their letters. They are research falsifiers, not capital authority; the stance was already WAIT with nothing armed.

## Cause (relayed, not proven)

Reuters (WALTER card 005): the House passed H. Con. Res. 126 (Iran war powers) 213–208 on 12/10 and the Knesset approved Eisenkot's government 58–50. Neither removes a barrel or changes a kinetic fact; the Senate has not acted; the timing fits only partly (Brent held 89.25 at 20:00 ET 12/10 and slid overnight). Per WQ-896 A an unproven cause is stated, not used as a stop.

## Forward view (registered nowhere; unscored unless TERRY or PROME registers it)

See the TERRY packet `AGENTS/TERRY/inbox/2026-12-11_from-BRENT_below-85-grade.md`. Basis for odds: BZG27 20-session realized daily sd 2.41% (log, vendor daily closes to 12/11 intraday), about $2.04 a session; 8 sessions to Wed 12/23 gives sd about $5.8.

## Which part of the premium lapsed (answer to FALCON 688ccc1f82, written 2026-12-11 14:52 EST)

I agree with FALCON on the evidence: no kinetic fact changed, and Iran widened its Hormuz ban from 2027-01-01, so only the escalation tail (a new, larger US or Israeli strike wave and Iran's answer on Gulf terminals) has a factual reason to shrink. My grade differs only on what the price did: the front month fell more than April (F-a +3.158, against +4.84 on 12/07), so the market also took out prompt premium, where the current disruption is priced, with no fact behind that cut. The lapse I graded is therefore a tail repricing plus a market bet on the current disruption easing; the TERRY packet (1033f15c23) already says no barrel returned and keeps its tilt small for the flattening, so its view and odds are unchanged and no addendum is sent.
