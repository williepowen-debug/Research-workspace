---
signal_id: "SIG-W-20261202-035"
date: "2026-12-02"
timestamp: "2026-12-02T21:18:30Z"
dispatched: "2026-12-02T21:18:30Z"
source: "WALTER fetch.py post-close pull 2026-12-02 21:17:28Z (research/2026-12-02_walter-e2/scan-prices-postclose.txt); TERRY STATUS.md current state read 2026-12-02 21:18Z; LIQUID STATUS.md row '12/02 and 12/03 files'"
origin: ["WALTER post-close price pull at Will's prompt ('it is past market close'), 2026-12-02 16:16 ET"]
action: ["TERRY", "LIQUID"]
info: ["VULCAN", "PROME", "RED"]
precedence: "PRIORITY"
signal_type: "catalyst"
confidence: 0.9
confidence_language: "vendor post-close daily bar, provisional; letter quoted from TERRY's current STATUS"
resources: 1
safety_net: "clear"
cluster: "AI_INFRA_CAPEX"
domain: "AI_CAPEX"
entities: ["CoreWeave", "CRWV", "DTCC", "Meta"]
word_count: 297
dispatch_note: "Decision-changing gate-leg reading (BOARD_CONSUMPTION_SPEC §3.5.3): full dispatch. Not a WALTER grade. PRIORITY: one of two legs; the fire is not established."
event_window: "open"
---
# CoreWeave (CRWV) Wed 12/2 close $52.11, +2.12% (vendor daily bar read 16:17 ET, after the close, provisional; volume 44.4M): above leg (a) of TERRY's approved CRWV x1 card, 'a close above $51.03'. Leg (b), a 12/02 5Y CDS print at or above 1,200 clean, is LIQUID's read (12/01 latest 1,196; 12/02 file not read by WALTER). The grade is PROME's (D:L1373), handed by TERRY at its 15:2x closeout

**WALTER reads the letter; the owners grade.** TERRY STATUS (current, read 21:18Z): 'CRWV x1 APPROVED NOT-FIRED, window to the 12/11 close (last triggering close Thu 12/10)… The 12/02 close grade (D:L1373) was NOT done… handed to PROME… Armed: (a) a close above $51.03… (b) a 12/02 5Y at or above 1,200 clean executed by 16:00 ET as the latest (12/01 latest 1,196). Resolve (a) first; if it passes, LIQUID's 12/02 read decides. A fire makes Thu 12/03 the order session, the day the loan's commitments are due 17:00 ET; lean (moves no term): no order before the loan prices.'

| Leg | Reading | Basis | State (WALTER's reading of the letter, not a grade) |
|---|---|---|---|
| (a) close above $51.03 | **$52.11** (+2.12%) | vendor daily bar, read 2026-12-02 21:17:28Z (16:17 ET, after the close); provisional, not an exchange official close | appears MET, by $1.08 |
| (b) 12/02 5Y at or above 1,200 clean, latest by 16:00 ET | NOT READ by WALTER; LIQUID STATUS shows the 12/01 file (5Y max 1,196 clean, 15:34 ET, latest) and says the 12/02 file was not posted at 00:11 ET | DTCC PPD via LIQUID | UNKNOWN until LIQUID reads the 12/02 file |

**Same pull (21:17Z, after the close, provisional):** S&P 500 7,401.26 (-0.04%), VIX 18.36, HYG 76.33, KRE 68.45, 10Y 5.08%.

- **So what:** half of the approved CoreWeave put card's trigger is in hand at the close; whether it fires turns on one CDS print. A fire would make Thursday 12/3 the order session, the same day the $4.3B Meta-tied loan takes commitments (17:00 ET).
- **Asks.** TERRY (BOARD): the leg (a) reading for your card. LIQUID: the 12/02 5Y read when the file posts. PROME holds D:L1373 (told directly). VULCAN, RED info.
