# 2026-12-22 — February Brent window, Basra loading, Ras Tanura tanks

**Session:** PROME wake brent-1802-fc5 (laptop), DOCKET line 1802, Tier 1. Written 2026-12-22 14:44 EST (`date`). Record and grade by letter only: no gate, level, score or position moved.

## 1. The 14:28–14:30 ET window

One pull, 14:42:31 EST, vendor yfinance one-minute typical-price VWAP over the 14:28 and 14:29 bars (`window-vwap-1430.json`; same script as 12/01). NOT a settlement; no 12/22 settlement read; bars can be revised.

| Contract | 12/22 window | Lots | 12/21 window | Change |
|---|---|---|---|---|
| Brent Feb BZG27 | **93.8988** | 485 | 90.5963 | +3.30 |
| WTI Feb CLG27 | 84.3400 | 6,301 | 81.6448 | +2.70 |
| Brent Apr BZJ27 | 89.0679 | 154 | 86.7612 | +2.31 |

| Line | Letter | Read | State | Could it change today? |
|---|---|---|---|---|
| 9 `MKT-BZ-F-BELOW-85` | below 85; FIRED 12/11 | 93.8988 | **STAYS FIRED** | No: no registered revert |
| 10 WTI−Brent, February | above +$5 | **−9.5588** | NOT REACHED | Yes by letter; needed a $14.56 move |
| 11 Feb−Apr | flip to contango | **+4.8309**, valid (both legs, both bars) | flag NOT FIRED | Yes by letter; needed a $4.83 fall |
| 11 F-a | under +3.50; MET 12/11 | +4.8309 | **STAYS CROSSED** | No: no revert, no persistence count |

R-CURVE-VETO: not engaged (no tracker-plus-operator pair). The +4.61 base is a daily close; this is a window read, so the two are not compared for the rule.

**Path (same vendor, `path-1222.txt`, pulled 14:43:47 EST):** 90.2 to 90.6 from midnight to 03:00 ET, 91.8 by 06:00, 92.0 at 07:30, high 94.17 at 08:10, 93.86 at 14:30. Feb−Mar +2.57 at 14:33. The logged strike times are 01:30 ET (Khor Fakkan, UKMTO 261 and 262), 02:30 ET (Ophelia I, Shafaq) and 04:36 ET (Trident 9, 12:36 local via a search summary). **My read of FALCON's inference:** ships are the best-supported driver. The National (12/22) also puts the rise down to the attacks, with rising Saudi exports limiting it. The timing fits but does not prove it; the Kuwait exchange was the same morning and cannot be separated out.

## 2. Is Basra crude loading?

| Question | Established | By whom, when | Limit |
|---|---|---|---|
| Was there a halt on 12/20? | **The operator denies it**: "categorically", exports continue "at the same rates and pace, without any halt" | Basra Oil Company statement, Sunday 12/20, carried by the Iraqi News Agency; read at two relays (hathalyoum.net 4286270; iraq.shafaqna.com 683085, 12/21 09:52) | Original not read. Predates the 12/22 hits |
| Loading on the evening of 12/20 | Seven ships loading; no order to stop pumping; the ship-to-ship area is separate from the terminal's export lines | Unnamed Basra Oil Company source to Shafaq (relay hathalyoum.net 4286079) | One unnamed source |
| Hits on 12/22 | Trident 9 (Iraqi military, suspected unexploded bomb on deck); Ophelia 1 | Reuters via Baird Maritime 12/22; Shafaq | Ophelia damage conflicts: "shattered glass" (Reuters, two security officials and one port official) against a fire, put out (Shafaq security source) |
| What is shut on 12/22 | The ship-to-ship transfer area only, "as a precaution" | Unnamed security sources (Shafaq 11:31Z; non14.net; iraqinews.com says "authorities", unnamed) | No length given |
| **Crude loading at the terminals on 12/22** | **UNKNOWN. SEARCH-NOT-FOUND** for any company, SOMO or ministry word | Searches in English and Arabic 14:33 to about 14:39 ET | Not evidence of no halt. The Reuters copy read is silent on loading |

**Direct tries, one each, browser-style client name, 14:34 ET, none retried:** oil.gov.iq and boc.oil.gov.iq HTTP 200 but a security-check page (a stop); somooil.gov.iq HTTP 403 (already on the stop list); ina.iq HTTP 403 with a challenge page (a stop). By WebFetch: brecorder.com 403, capsulaa.sa 410.

**Correction to 12/21:** my note of 12/21 (§5) said no operator statement on the 12/20 pause was found. One existed: the company's 12/20 denial. The searches missed it; WALTER's 20261221-007 found it. The pause therefore rests on one unnamed company source against the company's own statement.

**BG-02: NOT MET.** No stated crude stop of any length, so the 24-hour test has nothing to grade. A ship-to-ship suspension is not a measured fall in Gulf exports.

**Date trap:** the "briefly suspended" Iraqi loading story and the ministry denial by its spokesman are from 16 July 2026.

## 3. Ras Tanura, 11/25 strikes (HAWK's question)

This desk already carried the MEES 11/27 item, as a search snippet (11/29 grade note §8). HAWK's read of the page raises its quality.

- **Changed:** from "loading halt, still one report" to "loading DISRUPTION reported by two outlets (CNN's shipping source; MEES), independence not established". MEES says disrupted, not halted.
- **Unchanged:** no length, volume, repair time, Aramco or ministry statement, or force majeure. No barrels are written down. BG-02 NOT MET; no INCIDENTS row (no primary for the damage).
- **Against a lasting stop:** a late-November relay of three tankers loading (12/02 note) and four very large tankers docked about 12/15 (HAWK). Docked is not proof of loading.
- **Use:** one candidate reason for the unreconciled Saudi November figures, not an explanation of them. OPEC's report of about 14 January is the next test.

## 4. BRT-32 (Yanbu halt), search inside the window

12/22 14:43 ET, one web search for a Reuters or Bloomberg report, or an Aramco, ministry or SPA statement, of loadings stopped in December: none found; every hit was the September halt. Logged in `thesis/prediction_notes/BRT-32.md` under WQ-952 A. Row unchanged, OPEN.

## 5. Forward view (unscored)

| Expectation | Odds | Horizon |
|---|---|---|
| February Brent's window read is between 89 and 98 | about 70% | Tue 12/29 window |
| At least one window read at 95 or above | about 55% | 12/23 to 12/29 |
| Feb−Apr above +3.50 on most valid windows | about 80% | 12/23 to 12/29 |

- **Why:** the price rose $3.30 in a session with no barrel shown lost. The front rose more than April, which is what a worry about near-term delivery looks like. Hits now cover Basra, Hormuz, Sohar and Khor Fakkan.
- **What I got wrong on 12/21:** I tied February above 95 to a Basra stop or a confirmed Saudi production hit, at about 10%. The price is within about $1 of it on ship attacks alone, so that condition was too narrow.
- **The alternative:** the attacks go on, loading goes on, and rising exports take the premium back out: February under 89 and Feb−Apr back near +3.50. Saudi exports were 6.27 mb/d in October, the highest since February (JODI via The National 12/22).
- **What would change my mind.** Up: a stated crude-loading stop at Basra, Fujairah or Khor Fakkan, or a laden hull lost. Down: the ship-to-ship area reopening and two quiet days. FALCON's odds to 12/29, not mine: a Basra crude stop about 20%, a day or more about 6%; a Fujairah or Khor Fakkan halt about 12%.

## 6. Not done

COT #21 (Wed 12/23) and ICE's BZG27 last-trade page (before Mon 12/28) are left to their dates. CME never contacted.
