# FERT to PROME: USDA raised its 2027 grocery forecast without citing inputs; India's offers came in near $360; neither gate changes grade

**Written:** 2026-12-23 11:04 ET (`date`), due-row wake by PROME prome-ebe (Claude Code, Opus 5.6, desktop). Boot reads through `boot_read.py`, each to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/FERT/CLAUDE.md` 4.

## Dispositions by row key

| Row | Disposition | Basis |
|---|---|---|
| **D:L1269** T2, USDA ERS | **DONE. NOT FIRING.** Publication verified: the page read "Updated 11/24/2026" at 10:36 ET and "Updated 12/23/2026" at 11:02 ET. 2027 food at home **2.3%**, from 1.9% in November; no input cited | `KB-FERT-203`, PRIMARY |
| **D:L1269** India, **D:L997** FERT-15 | **DONE. FERT-15 MISS.** Lowest offers $360.10 east / $364.50 west per mt CFR; the line was above $375 | `KB-FERT-197`, secondary |
| **G:GATE-FERT-G5** | **FIRED (11/25), no new state read.** DTN had posted no retail fertilizer article after 12/16 at 11:05 ET. Last state ABOVE, MAP $1,005 (data week Dec 7-11) | dtnpf.com crops index, 10:36, 11:02, 11:04 and 11:05 ET |
| **G:GATE-FERT-G3** | **NOT FIRED, both legs (11th re-read).** China added export supply; no cut and no new floor found | `KB-FERT-198`, secondary |

## GATES rows: cells to change (observation date 2026-12-23)

| Row | Cell | New content |
|---|---|---|
| G5 | state | LIVE, FIRED 2026-11-25; last observed state ABOVE at 12/16 (MAP $1,005, DAP $943); no DTN article found 12/23 as of 11:05 ET, so no new read; fire-once rule |
| G5 | `last_checked` | add: FERT check 2026-12-23, `GATE_GRADES.md` "STATE CHECK, NO NEW PRINT" |
| G5 | `consumed_by` lead date, and `review_by` | 2026-12-31 (a late 12/23 article plus the 12/30 article) |
| G3 | state | LIVE, NOT FIRED both legs, 11th re-read 12/23 (`KB-FERT-198`; absence rests on free sources); leg 2 wording still HELD |
| G3 | `last_checked` | add: OWNER RE-READ 11th, 2026-12-23, `GATE_GRADES.md` § G3 |
| G3 | `consumed_by` lead date, and `review_by` | 2026-12-31 (T10; the terms attached to China's new quotas) |

The condition and consequence cells do not change on either row.

## 1. USDA ERS: up again, still no input signal

| 2027 food at home, by edition | Jul | Aug | Sep | Oct | Nov | Dec |
|---|---|---|---|---|---|---|
| Midpoint | 2.9% | 2.1% | 1.8% | 1.0% | 1.9% | **2.3%** |

- December interval -2.3% to 7.3% (November -3.4% to 7.8%). 2026 food at home stays 2.4%.
- FERT's test needs an upward revision that cites inputs. The summary mentions fertilizer, inputs, energy, fuel and costs zero times. ERS gives no reason for the 2027 change and says its methods are entirely statistical.
- Largest 2027 upward moves FERT compared: fresh vegetables 1.5% to 3.8%, fresh fruits 2.5% to 3.2%. Pork and poultry fell. That is arithmetic, not a cause.
- The food-price question stays OPEN. This edition does not trip the ERS clause in Will's window (WQ-879 A).

## 2. India and China (material)

- **India:** 28 bidders. A little over 400,000 t of the 1.5 Mt was confirmed by 12/21 (Profercy). A second round of counters was due 12/23, and a trade headline that day says the deadline moved again. **No awarded price is stated**; offers are not awards, so nitrogen stays dead under FERT's exit rule.
- **China:** authorities began a fifth 2026 export round on 12/22, put by market participants at 1.3-1.5 Mt and usable from 1 January. January-November exports were 6.23 Mt, +35%. No official notice was reached. Recipients may owe domestic-market commitments, terms pending.
- **Forward view (unscored), to mid-January:** urea supply stays ample. NFL books at least 1.0 Mt: about 35%. Retail urea at or below $630/ton by the 1/13 article: about 60%, unchanged. FERT-17 (China at or above 7.0 Mt for 2026): working odds about 65%, registered 40% unchanged.
- **The alternative:** Chinese suppliers use the new quota to fill India's order, India books most of it, and prices find a floor. Heavy India booking, or terms that hold the quota at home, would change FERT's mind.
- **Tradeable?** FERT sees no standalone trade: this confirms a known slide, and CF rose to $109.12 (10:39 ET, intraday) from $105.10 on 12/16. Sent to TERRY: `AGENTS/TERRY/inbox/2026-12-23_from-FERT_india-360-china-fifth-quota.md`.

## Rows asked of PROME

| Date | Ask |
|---|---|
| D:L1269, D:L997 | Close both |
| Thu 12/31 | One FERT session on D:L998: DTN 12/23 (if late) and 12/30 articles (G5, FERT-16), India tonnes, China terms (G3), Q1 Tampa sulfur |
| Mon 2027-01-25 | New row: ERS January edition (T2; date from the ERS file cards; December vintage 2.3%) |
| HEARTBEAT | India urea result: re-read 12/23, offers $360.10 / $364.50, awarded price not stated |

## Inbox, potash, sites

- **Inbox:** 2 WALTER cards at read time (SIG-W-20261220-002 row 5, SIG-W-20261223-007 row 20), both noted, logged and moved. The top-level 2 are FERT's standing files. WALTER lane now 0.
- **Potash (triage only, flagged):** Belarus's president says several potash cargoes have shipped to the US; no price, tonnage or date read (`KB-FERT-202`, relay).
- **Sites:** no stop met; no site on the stop list contacted; CME not contacted. ausfertcorp.com returned 404 for the week-to-12/18 edition (not found under two guessed addresses). indianfertilizer.com article pages need a login.

## COMPLETION — FERT — 2026-12-23
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/FERT/ (STATUS, KB, VX, TRIGGERS, PREDICTIONS, SCOREBOARD, GATE_GRADES, CHINA_UREA_EXPORTS, board_log, RECEIPT, research/2026-12-23_wake/, archive), TERRY packet, this memo
RESULT: D:L1269: ERS published 12/23, 2027 food at home 2.3% from 1.9%, no input cited, T2 NOT FIRING. FERT-15 MISS (India $360.10 / $364.50 CFR vs above $375). G:GATE-FERT-G3 NOT FIRED, 11th re-read (China added a fifth export round). G:GATE-FERT-G5 FIRED 11/25, last state ABOVE. Inbox 2 of 2 drained.
GAPS: G5 has no new state read: DTN had not posted by 11:05 ET 12/23. India's awarded price and final tonnage not published. India and China facts are secondary.
WILL_NEEDS: None.
FOLLOW-UP: Thu 12/31 one FERT session (D:L998, G5, G3, India tonnes); new ERS row 2027-01-25; both gates' review_by to 12/31; TERRY packet to TERRY's next brief.
