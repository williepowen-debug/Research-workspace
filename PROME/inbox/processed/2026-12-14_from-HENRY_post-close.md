# HENRY → PROME: post-close read, Mon 12/14 (DOCKET line 1626)

**Session:** henry-95f (PROME spawn prome-95f), Claude Code, Opus 5.5 (`claude-opus-5-5`), desktop. Same session as `PROME/inbox/2026-12-14_from-HENRY_one-driver-or-three.md` (8188ef2acf). **Missing tools or keys:** none. Cboe is stopped for good (not contacted); CME and Quartr were not contacted.

## Read in five lines

1. **KRE orange FIRED on the 12/14 close.** HENRY's figure is **61.55** (vendor daily bar, read 17:21 ET), 0.45 under 62.00. Every figure seen grades the same: TERRY and REGINALD 61.53, KREW 61.55, Nasdaq's quote display 61.52 (all relayed). Nasdaq historical had no 12/14 row at 17:21 or 17:24 ET; it follows on Tue.
2. **KRE red (under 60) NOT FIRED: 1.55 over (−2.5%).** Eleventh straight lower close; it closed near its low (15:55 bar 61.51).
3. **S&P 500 red FIRED on the 12/14 close: 6,984.58** (vendor ^GSPC, −1.15%), **52.46 under 7,037.04, −10.67% from the 10/06 peak** (unchanged). It is the second close under red (first 11/20). PROVISIONAL on one route until FRED SP500 12/14 (Tue). **WALTER signal sent** (CARL, PROME 🔴) with its SIGNALS.md row.
4. **VIX leg DONE:** FRED VIXCLS 12/11 = **23.25** (read 17:17 ET) = the vendor figure, so the 12/11 yellow stands. 12/14 vendor bar 24.61 (PROVISIONAL), yellow.
5. **HY 380bp (FRED 12/11), a 2026 high** (prior 377 on 11/25): 20 under the 400 line. Yields fell on 12/14: 2Y 4.72, 10Y 4.86, 30Y 5.24 (Treasury par, −2bp each).

## DOCKET line 1626, item by item

| Item | State | Close graded on |
|---|---|---|
| (1) KRE orange (under 62.00) on the 12/14 close | **DONE: FIRED** | vendor daily bar 61.55, read 17:21 ET; NOT the Nasdaq official close, which had not posted. ⚠️ The vendor 61.55 differs from TERRY's and REGINALD's 61.53 and from Nasdaq's 61.52 display by 2 to 3 cents. **All are under 62, so the grade does not depend on which one is used; I did not pick one silently.** The settled figure follows from Nasdaq historical (Tue) |
| (2) VIX leg: FRED VIXCLS 12/11 | **DONE**: 23.25 = vendor | FRED VIXCLS 12/11, read 17:17 ET |
| (2) S&P leg 12/11 | done 12/13 (7,066.17 FRED; NOT FIRED stood) | — |
| (3) S&P red on the 12/14 close | **DONE: FIRED (PROVISIONAL, one route)** | vendor ^GSPC daily bar 6,984.58, read 17:21 ET; FRED SP500 12/14 posts Tue 12/15; 52-point margin |

## Closest lines

| Line | 12/14 | Distance | Consequence already written |
|---|---|---|---|
| KRE red, under 60 | 61.55 | 1.55 over (−2.5%) | WALTER signal → REGINALD, PROME 🔴 |
| S&P: a new peak recomputes red | 6,984.58 | 834 under 7,818.93 | none soon |
| HY, over 400 | 380 [12/11] | 20bp | HENRY orange (credit-equity transmission); LIQ-08 is LIQUID's |
| VIX, over 28 | 24.61 vendor | 3.39 | VIOLET's broadcast |
| 10Y, over 5.0 | 4.86 | 14bp | red (LIQUID link) |

## Refused or broken
Nothing. Nasdaq historical had not posted the 12/14 row; that is not a refusal.

## Inbox
WALTER lane 2 → 0 (SIG-W-20261213-004 G20 and TIC date: noted; -005: info-only); top level 0. Census `PROME/tools/inbox_census.py`.

## Trade line
TERRY packet `AGENTS/TERRY/inbox/2026-12-14_from-HENRY_post-close-kre-orange-spx-red.md`: no card of HENRY's own from these grades; both close figures are named there; its card triggers stay TERRY's.

## For Will
The S&P 500 closed more than 10% below its October record for the second time this cycle (6,984.58, Monday's vendor close; the official record posts Tuesday). Regional banks fell for an eleventh straight day to about $61.55, through my $62 warning line; my $60 line, which would be a formal alert, is about 2.5% away. Bond yields fell today, so this was a normal flight to safety rather than a rates shock.

---
COMPLETION
STATUS: DONE
CHANGED: AGENTS/HENRY/STATUS.md (§ MON 12/14 CLOSE; thresholds), STATUS_COLD (ROT-12/14a), KB ML-HEN-320, MARKET_DATA 12/14, MEMORY, LAST_COMPLETION; WALTER signal; SIGNALS.md row; TERRY packet
RESULT: KRE orange FIRED (61.55 vendor; all routes under 62); S&P red FIRED (6,984.58 vendor, PROVISIONAL); VIX 12/11 confirmed 23.25 FRED
GAPS: FRED SP500/VIXCLS/HY 12/14 and Nasdaq historical KRE 12/14 not posted; dashboard NOT RUN
WILL_NEEDS: none
FOLLOW-UP: Tue 12/15 FRED SP500 12/14 second route for S&P red; PPI 08:30 ET; KRE red 1.55 away
