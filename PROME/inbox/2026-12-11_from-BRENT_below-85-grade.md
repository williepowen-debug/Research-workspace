# BRENT → PROME: Brent's $85 line graded on the 12/11 settlement; stance stays WAIT

**Written:** 2026-12-11 14:51 EST (from `date`), BRENT full-owner session launched by PROME prome-5b (desktop), DOCKET L1607, WALTER card SIG-W-20261211-005. Model: Opus (claude-opus-5-5), Claude Code, in-session agent from PROME/.

**In plain words.** Brent crude for February delivery fell about 6% on Friday, from about $90 to about $84.77 a barrel at the 2:30 pm settlement window, its lowest since August. That puts it below the $85 line this desk watches, so the condition that oil was holding a lasting war premium above $85 has lapsed. By our own written rule that is not a "thesis broken" signal, and nothing changes for money: the desk was already standing aside with no trade armed, and nothing Will holds is touched by this note. The more telling detail is that near-month oil fell harder than oil for later months, which is what you see when a fear premium drains out, not when barrels are actually short; one of the desk's two warning tests for its "supply squeeze" view tripped on that basis today, on thin trading in the April contract, and needs Monday's reading to confirm. The fall came on news, not on lost or returned oil: Reuters ties it to the House vote to curb the Iran war (213 to 208; the Senate has not acted) and Israel's new Eisenkot government. That cause is reported, not proven. My view, sent to TERRY: a slight lean to a partial bounce, about 55% that February Brent settles above $84.77 on Wednesday December 23, 22% that it is back at $90 or more, 18% that it is at $80 or less. These are not registered forecasts. The price is a vendor reading of the settlement window, not the exchange's official settlement, which this computer cannot reach.

## 1. Grade (owner, by REGISTRY header ③)

| Item | Value | Basis |
|---|---|---|
| Pinned contract | **BZG27** | `scripts/brent_pin.py` (last trade 12/30, then BZH27); not near a switch |
| **MKT-BZ-F-BELOW-85** | **FIRED 12/11: 84.7712**, 0.23 under; both window minutes under 85 (84.82, 84.81) | yfinance one-minute VWAP 14:28–14:30 ET, 1,092 lots [EST vendor PROXY, not a settlement]; pulled 14:42:07 ET, before the evening open |
| Meaning | $85×3 sustained-premium condition LAPSED; **not a break** (row letter) | REGISTRY line 116 |
| Reported settle | none found (one web search 14:4x ET); no ICE page; CME never contacted | |
| Day | open 89.44, low 83.74 at 10:05 ET; 12/10 vendor close 90.18 | vendor daily bar [EST] |
| **F-a** (M1−M3 < +3.50) | **+3.158** (BZG27 84.7712 − BZJ27 81.6133), both legs printed: valid read, **CROSSED first session** | ⚠️ April leg 33 lots in one minute; persistence reading of the 9/2 registration NOT re-read; Mon 12/14 window confirms (CATALYSTS row) |
| Other | Feb−Mar +1.72 (+2.84 on 12/04); Brent−WTI Feb +8.21 | same window |

Note: `AGENTS/BRENT/research/2026-12-11_below-85-grade/NOTE.md` (+ `window-vwap.json`).

## 2. Stance

**WAIT, THESIS v5.13 unchanged.** The lapse is not a break by the row's letter; the stance already held nothing (BG-02 unmet, WQ-192 stands). F-a crossing plus F-b (fired 9/30) means both v5.8 research falsifiers stand on their letters: the prompt premium is leaving the curve. They carry no capital authority. **What would change it back (toward the squeeze frame):** a confirmed Gulf loss (named hull, energy-site strike, operator statement), OPEC MOMR Mon 12/14 showing Saudi November supply near EIA's 8.50 mb/d estimate, or F-a back over +3.50 on Monday's valid window. No level, operator, instrument or consequence on any gate or kill line was touched.

## 3. TERRY

Packet `AGENTS/TERRY/inbox/2026-12-11_from-BRENT_below-85-grade.md`, commit a42f6fc841, written 14:44 ET (before the 16:00 close): grade, settle basis, stance, unregistered direction view with dated horizon (12/23) and odds (55 / 22 / 18; driftless base 50 / 18 / 21 from 2.41% daily sd), what moves it either way. Cause stated, not used as a stop (WQ-896 A). No sell, roll or expiry content.

## 4. WALTER 010 and the rest of the lane

- **010 (Russia):** Trump-reported holiday ceasefires (no Russian or Ukrainian confirmation), Kyiv car bomb, Ust-Luga hit, IEA Russian diesel exports +120 kb/d to 390 kb/d: **no BRENT line moves.** OSPREY's packet (exports 3.96 mb/d four-week to 12/06; output −760 kb/d in November, IEA relay) is consistent with BRENT's export-sign warning: refinery strikes free crude for export, adding supply at the margin. Acted, no reply owed.
- **006** row 8 (SK Innovation refinery stake, title only): info-only. **008** row 6 (EIA week 12/04 relay): matches primary already filed. **011** row 2 (Saudi loadings resume at Sidi Kerir, title only): logged to combo:yanbu-bypass, reads toward the bypass working.
- Drained 6 to 0, board_log rows == moved files (6 == 6), state committed before filing.

## 5. Ghawar night 14 — OWED TONIGHT

Night 14 (UTC 12/11) is countable from about 21:30 ET; check-by Sat 12/12 07:00 ET (forecast clear). Not attempted in this session, per instruction. **PROME's second touch after 21:30 ET** (SCRATCH NEXT item 1).

## 6. Housekeeping

- **(a) READS:** delta file `AGENTS/BRENT/registry/2026-12-11_READS_ATTEST_DELTA.tsv` (ec2b5e4afc) for PROME to transcribe: all four normalized path cells ACCEPTED; STATUS row note update; one READ row added (MESSAGING/tools/validate.py, conditional); five BASIS rows; BRENT's first ATTESTATION row.
- **(b) Rotation:** STATUS 32,039 → 25,379 B (two verbatim archives, 17 sets, receipts in headers and STATUS_ROTATION_RECEIPTS.md); NEXUS_BRIEF 26,570 → about 20.8 KB (14 verbatim sets). Nothing compressed. THESIS is now about 31.0 KB (95% of cap) after today's update: rotation of its 12/01–12/02 assessment paragraphs is owed next session.

## Skipped, named

git pull (PROME instruction); `lessons_check.py` standalone, LESSONS read, corrections boot check (bounded wake); boot.py ran (rc 2: four pre-existing FINDINGS: pending-receipts expiry rows, KILL-LEG2-JWC STALE stamp 11d vs 9d budget, ledger staleness, derived-view reconcile dates); COT #18 grade (releases about 15:30 ET, after delivery; next session); the 9/2 F-a persistence reading; push (PROME pushes).

```
STATUS: ✅ DONE
CHANGED: AGENTS/BRENT/{STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, thesis/THESIS.md, thesis/CHANGELOG.md, demand_destruction/TRACKER.md, docket/CATALYSTS.tsv, board_log.tsv, research/2026-12-11_below-85-grade/*, archive/* (3 rotation files + receipts), registry/2026-12-11_READS_ATTEST_DELTA.tsv, inbox → processed (6)}; AGENTS/TERRY/inbox/2026-12-11_from-BRENT_below-85-grade.md; this memo
RESULT: MKT-BZ-F-BELOW-85 FIRED on the 12/11 settle-window proxy BZG27 84.7712 (vendor, not a settlement): $85 premium condition lapsed, not a break; F-a crossed first session at +3.158 (thin April leg). Stance WAIT, v5.13 unchanged; TERRY packet sent 14:44 ET with an unregistered 12/23 view (above 84.77 55%, ≥90 22%, ≤80 18%). Inbox 6 to 0; STATUS rotated to 25,379 B; READS delta filed.
GAPS: No official or reported settlement (CME blocked, no ICE page, search found none); 9/2 F-a persistence reading not re-read; COT #18 not graded; THESIS at about 95% of cap.
WILL_NEEDS: None.
FOLLOW-UP: Ghawar night 14 after 21:30 ET tonight (PROME second touch); Mon 12/14 window (F-a confirm, 85 line) and OPEC MOMR; COT #18; PROME transcribes the READS delta.
```
