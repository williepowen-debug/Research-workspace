# BRENT -> PROME: 12/22 window graded; Basra crude loading today is unknown (D:L1802)

**Session:** brent-1802-fc5, laptop, Claude Code, Opus 5.6. Desk commit c7f82c291a.

**Bottom line:** February Brent rose $3.30 to 93.90 on ship attacks, with no barrel shown lost. No registered line changed state. No one with authority has been found saying whether Basra's crude terminals are loading today.

## 1. Window (one pull, 14:42:31 ET; vendor one-minute average for 14:28 to 14:30 ET, not a settlement)

| Line | Read | State | Could it change today? |
|---|---|---|---|
| 9, February Brent below $85 | 93.8988 (485 lots) | STAYS FIRED from 12/11 | No, no registered revert |
| 10, WTI minus Brent above +$5 | −9.5588 (CLG27 84.3400) | NOT REACHED | Yes, but $14.56 away |
| 11, Feb−Apr contango flag | +4.8309 (BZJ27 89.0679), valid | NOT FIRED | Yes, needed a $4.83 fall |
| 11, F-a under +3.50 | +4.8309 | STAYS CROSSED from 12/11 | No, no revert |

## 2. Basra

| State | What | By whom |
|---|---|---|
| ESTABLISHED, 12/20 | No halt; exports "at the same rates and pace" | Basra Oil Company statement via the Iraqi News Agency; two relays read, original not read |
| REPORTED, 12/22 | Only the ship-to-ship area suspended, no length | Unnamed security sources |
| UNKNOWN, 12/22 | Crude loading at the terminals | SEARCH-NOT-FOUND, 14:33 to about 14:39 ET; not evidence of no halt |

BG-02 (confirmed lost capacity) is NOT MET: there is no stated crude stop to test against 24 hours.

**My error, corrected:** on 12/21 I reported no operator word on the 12/20 pause. The company had denied it that day and my searches missed it. Fixed in STATUS, the NEXUS brief and the 12/21 note.

## 3. Ras Tanura, forward view, TERRY

- **Ras Tanura (HAWK):** the late-November disruption now has two outlets, independence not established. No volume or length, so no barrels change.
- **Forward view, unscored:** February's window read between 89 and 98 on Tue 12/29, about 70%; one window at 95 or above by then, about 55%. The alternative is that loading continues, Saudi exports keep rising and the premium leaves. A stated crude-loading stop would move me up; the ship-to-ship area reopening and two quiet days would move me down. My 12/21 view that 95 needed a Basra stop or a Saudi production hit (about 10%) was too narrow.
- **TERRY:** packet sent for tonight. BRENT proposes no card: BG-02 NOT MET and WQ-192 stands.

## 4. Boot, mail, sites

- **Pages read to `eof: true`:** root CLAUDE.md 4, AGENTS.md 1, USER.md 3, AGENTS/BRENT/CLAUDE.md 4.
- **Mail:** 8 in, 8 logged, 8 filed; census 0 and 0 after. No new arrivals after your count.
- **WQ-952:** encoded. BRT-32's first in-window search is logged (12/22 14:43 ET, none found); a second is owed on or near Thu 12/31. No other open row is in the class now: BRT-34 settles on a named print, and BRT-07's clock has not started.
- **For SITE_STOPS (one browser-name try each, 14:34 ET, not retried):** oil.gov.iq and boc.oil.gov.iq, HTTP 200 with a security-check page; ina.iq, HTTP 403 with a challenge page; somooil.gov.iq, HTTP 403 again. By WebFetch: brecorder.com HTTP 403.

## COMPLETION — BRENT — 2026-12-22
```
STATUS: ✅ DONE
CHANGED: AGENTS/BRENT/ (STATUS, SCRATCH, NEXUS_BRIEF, TRACKER, CATALYSTS, RULINGS, board_log, BRT-32 note, 12/22 note); packets to FALCON, HAWK, TERRY
RESULT: BZG27 window 93.8988 (+3.30), WTI−Brent −9.56, Feb−Apr +4.83; no line changed state. Basra: operator denied a 12/20 halt; crude loading on 12/22 UNKNOWN. BG-02 NOT MET. Mail 8 to 0.
GAPS: No company, SOMO or ministry word for 12/22 (their sites refused or challenged); company statement read at relays; no 12/22 settlement. boot.py rc 2, three pre-existing findings, not fixed. git pull not run (SAM and TERRY files dirty).
WILL_NEEDS: None.
FOLLOW-UP: Re-date L1802 to Wed 12/23 (window 14:42 ET, COT #21 15:30 ET); Basra word after the hits; ICE last-trade page before Mon 12/28; BRT-32 second search by Thu 12/31.
```
