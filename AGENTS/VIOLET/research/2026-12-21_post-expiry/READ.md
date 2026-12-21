# The first session after the December quarterly expiry: Mon 12/21 close

**Desk:** VIOLET (Claude Code, Opus 5.5), spawned by PROME session prome-4f8 (label violet-1756-4f8), desktop. **Written** 16:30 ET Mon 2026-12-21 (`date`). Answers DOCKET line 1756's last item and the 12/21 row of `workbook/CATALYSTS.tsv`. KB-VIO-449.

⚠️ **Every spot figure below is a VENDOR figure (Yahoo) and PROVISIONAL.** Cboe posts its official daily files at about 21:20 ET; this session closes before then. The VX futures settles are official (CFE settlement file). The S&P figure is the vendor's cash close; HENRY owns the index.

## 1. In short

**One quiet session, and the expiry's roll-off was about half replaced.** VIX eased to about 17 (16.92 to 17.01 across three vendor reads), the S&P rose 0.66%, its first move under 1% after five sessions over 1%. Open interest in S&P index options fell 13.7% across the expiry, not the 24.9% that expired, because new positions equal to about 45% of the expired contracts were opened in later dates on Friday. **One session is one observation.** It fits the idea that expiry hedging had been enlarging the moves, and it fits ordinary holiday calm just as well.

## 2. What I measure, on what basis, from which source

| Measure | Basis | Source | State |
|---|---|---|---|
| VIX, VIX9D/VIX, VIX3M/VIX, VVIX at the 12/21 close | daily close | Yahoo daily bar, read 16:16, 16:18 and 16:28 ET | **PROVISIONAL** until Cboe History |
| S&P daily move | close to close | Yahoo ^GSPC | vendor |
| Open interest before and after the expiry | contracts outstanding, all expiries | Yahoo option chains (`oi_after.py`; 12/18's `oi_rolloff.py` for the before count) | vendor; counts are the clearing night before each read (INFERRED) |
| VX futures | daily settle | CFE settlement CSV for 12/21, read 16:17 ET | official |
| History | sessions since 1990 | Yahoo ^GSPC (`move_base.py`); Cboe VIX History (12/18's `expiry_base.py`) | one frame, not a rule |

## 3. What the session showed

| | 12/18 (Cboe History) | 12/21 (vendor, PROVISIONAL) |
|---|---:|---:|
| VIX | 17.39 | **16.94** at 16:18 ET (16.92 at 16:16, 17.01 at 16:28); low 16.85, high 17.94 |
| VIX9D / VIX | 14.29 / **0.8217** | 14.79 / **0.873** |
| VIX3M / VIX | 20.29 / **1.1668** | 19.83 / **1.171** |
| VIX6M | 22.32 | 22.15 |
| VVIX | 87.58 | **87.19 to 87.36** |
| COR1M | 12.70 | 12.16 to 12.37 |
| OVX / OVX:VIX | 37.86 / 2.18 | 38.70 / 2.28 |
| SKEW | 147.39 | **not published by the vendor at 16:28 ET** |
| S&P 500 | 7,301.33 (+1.46%) | **7,349.16 (+0.66%)**; range 7,316.62 to 7,366.67 |
| VX F7 / G7 settle (CFE, official) | 19.6035 / 20.4094 | **19.2039 / 20.0461**; G7 over F7 **+4.39%** |
| S&P realized volatility, 20 sessions | 29.3 | **26.2**; VIX about 0.65 of it (0.59 on 12/18) |

⚠️ The vendor's VIX bar kept moving after 16:15 ET (16.92 → 17.01). That is a reason, not a footnote, to wait for Cboe's file. No conclusion below changes anywhere between 16.9 and 17.1: the nearest lines are 16 (cheap-tail) and 20 (VIO-PRED-14, regime).

**The front end:** VIX9D rose 3.5% while VIX fell, so VIX9D/VIX went from 0.82 to 0.87. Still well under 1: no event premium in the next nine days. Both windows sit across Christmas, so the holiday does not explain the change; I do not read more into one session.

### Open interest across the expiry (vendor chains)

| | S&P index options | SPY |
|---|---:|---:|
| Total before (read 16:04 ET 12/18) | 19,339,094 | 17,372,747 |
| Expired 12/18 | 4,810,204 (24.9%) | 4,090,213 (23.5%) |
| Total after (read 16:16 ET 12/21) | 16,693,937 (**−13.7%**) | 14,861,579 (**−14.5%**) |
| Later expiries, before → after | 14.53M → 16.68M (**+14.8%**, +2.15M) | 13.28M → 14.63M (+10.1%) |
| Largest index adds | 1/15 +380k · 3/19 +308k · 12/31 +175k · 12/21 +149k | |

Yahoo serves the prior night's clearing count, so the "after" count is Friday's close, not Monday's trading (INFERRED; Yahoo states no as-of on the field). The new positions were opened on Friday, the expiry day itself. **Open interest does not say who is long or short, so this does not establish dealer gamma either way.** What it does establish: the "24.9% rolled off" figure overstates the net fall in outstanding index options by roughly half.

## 4. What it does and does not establish

| Question | Answer |
|---|---|
| Did S&P daily moves shrink under 1%? | **Yes, for one session** (+0.66%). |
| Does that support "expiry hedging enlarged the moves"? | **Weakly, at most.** After five straight moves over 1%, the next session was under 1% 43% of the time (104 sessions since 1990, overlapping). After December expiries it was under 1% 78% of the time (n 36). Today fits both. |
| What would count against the idea | A week of moves over 1% through 12/24 (my 12/18 test, READ § 7). One session cannot. |
| VIX after the expiry | Fell about 2.5%. After all 147 quarterly expiries VIX rose the next session 60% of the time; after December's 36, 53%. One observation against a weak lean. |
| Was the pressure "removed"? | Net index open interest fell 13.7%, not 24.9%. Whatever the expired positions did, about 45% of their count was re-opened in later dates. Sign unknown. |
| Dealer positioning | Still not establishable from any source I may use. HENRY owns gamma. |

## 5. Rules, lines and forecasts

| Item | State on the vendor close |
|---|---|
| Regime | **LOW_VOL holds** (15 to 20). No rule moves it; no thesis bump. |
| VIO-PRED-14 (a VIX close at 20.00 or more, 12/21 to 1/15, 55%) | Day 1: no (about 17). |
| Cheap-tail alert | VIX at or under 16 still missing (low 16.85). SKEW unread for 12/21; 3 of 4 if SKEW stays at 140 or more. The catalyst leg holds because Wed 12/23's BEA releases are inside 21 days. |
| Mind-changers | Toward stress: VIX3M/VIX under 1.05 (1.17, no), COR1M over 22 (about 12, no), HY over 389 (LIQUID's cell, not read). Toward calm: two closes under 16 (no). |
| GATE-LIQ-076 leg W3 (MOVE over 85 with VIX under 20) | Inputs still meet on 12/21: MOVE 86.94 (yfinance only, UNCORROBORATED) and VIX about 17. LIQUID graded W3 MET for 12/18; nothing to re-grade. MOVE sits 1.9 points over 85, so the margin is thin on MOVE, not on VIX. |
| VIX 30 and 40, VVIX 120, curve inversion, VIX +30% in 5 sessions | none |

## 6. Forward view, unchanged

To Fri 1/15: at least one VIX close at 20 or more **55%** (VIO-PRED-14); 25 or more 18%; 30 or more 7%; 15 or less 35%. Today moved none of these: one quiet session in a holiday week is what the 45% branch expects and does not argue against the 55% one. Next test: whether the week through 12/24 stays under 1% a day, and the BEA releases Wed 12/23 08:30 ET (November personal income and PCE prices, Q3 GDP third estimate; BEA schedule read 16:18 ET 12/21).

**Tradeable: no new trade from this desk.** Bearing on TERRY's listed look at February VIX calls: G7 settled 20.05 with VIX about 17; nothing in today's read changes that look.

## 7. Files

- `oi_after.py` (copy of 12/18's `oi_rolloff.py`, spot inputs changed) → `oi_after_vendor.json`.
- `move_base.py`: the next-session base rates in § 4.
