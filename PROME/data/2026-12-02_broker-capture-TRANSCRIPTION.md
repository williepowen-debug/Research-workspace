# Broker captures 2026-12-02 (Fidelity positions + Robinhood Individual): PROME's verification and deltas

**Written:** 2026-12-02 by PROME prome-99 (context e68b1e42, desktop). Stamp of the checks below: the commit that adds this file.

## ① Source (one home; not copied here)

- **Cells:** `AGENTS/TERRY/research/2026-12-02_broker-captures/TRANSCRIPTION.md` § A (Robinhood) and § B (Fidelity), as committed by TERRY in 11e6256214. Will posted the two screenshots in TERRY's window at 13:25 ET 12/02, no words. **PROME and ANVIL did not see the images**; TERRY's file is the only transcription.
- **As-of:** INTRADAY, 12/02 session, no clock on either capture ("Today" columns populated). Not a close, not settles, not executable quotes.
- **Accounts:** Fidelity (account number blacked out on the capture; the mirror carries the last four from 11/10) and Robinhood Individual.
- **Views supplied:** positions only. No Fidelity Activity view, no Orders panel, no Robinhood Recent list.
- **Intermediate capture, never reconciled into the mirror:** 12/01 12:13 ET, `AGENTS/TERRY/research/2026-12-01_broker-captures/TRANSCRIPTION.md` (TERRY's record only; same holdings in Fidelity; two Robinhood puts seen there and gone by 12/02).

## ② Arithmetic (PROME, by script, Decimal)

| Check | Result |
|---|---|
| Fidelity: each row value = last × qty × (100 if option), 11 rows | 11 of 11 exact |
| Fidelity: each row total G/L = value − basis, 11 rows | 11 of 11 exact |
| Fidelity: Σ values + cash $33,250.50 | $45,055.92 = account total shown, exact |
| Fidelity: Σ total G/L | −$3,715.65 = shown, exact |
| Fidelity: Σ today's G/L | −$205.10 = shown, exact |
| Fidelity: positions / cash share | $11,805.42 / 73.80% |
| Fidelity: pending activity | no line shown (not proof of none) |
| Robinhood: cost DERIVED = P/L ÷ P/L %, 8 lines | each resolves to exactly one whole-dollar cost: 54, 32, 125, 292, 251, 350, 152, 53 |
| Robinhood: Σ derived values $1,013 + buying power $377.20 | $1,390.20 against $1,391.20 shown: **DOES NOT TIE, $1.00** (derived values; same class as the 11/27 card's $2.00, D-107) |
| Robinhood: buying power 12/01 $938.28 → $377.20 | −$561.08 against −$561.00 of derived new buys |
| Both accounts | $46,447.12 |

**Fidelity ties to the cent. Robinhood does not (derived, $1.00).**

## ③ Deltas against the mirror (`git show HEAD:FORGE/STATUS.md`, Fidelity at 11/18 intraday, Robinhood at the 11/27 card)

PROME's read through `positions_from_forge.py` and TERRY's two transcriptions; **ANVIL re-derives every line from the mirror itself and its count governs.**

**Fidelity**
- MARK ONLY, 11: GLD 18 · USO 30 · VLO 2 · WAL 70P Dec-18 ×2 · WAL 65P Dec-18 ×4 · KRE 65P Dec-31 ×2 · KRE 60P Dec-18 ×3 (M) · KRE 60P Dec-18 ×2 · VLY 12P Dec-18 ×1 · APO 95P Dec-18 ×1 · FLG 10P Mar-19-2027 ×1. Quantities, average costs and bases unchanged.
- GONE from the view, disposition NOT SHOWN (no Activity view; every one dated on or before 11/27; nothing inferred), 10 lines as TERRY's 12/01 file lists them: NVDA 155P Nov-18 ×1 · QQQ 655P Nov-18 ×1 · QQQ 648P Nov-19 ×1 · USO 170C Nov-20 ×1 · KRE 66P Nov-20 ×3 · KRE 70P Nov-27 ×2 · KRE 68P Nov-27 ×10 · KRE 67P Nov-27 ×4 · OZK 40P Nov-20 ×4 · ZION 62.5P Nov-20 ×2.
- NEW: none. QTY CHANGE: none.
- CASH: $32,243.61 [11/18] → $33,250.50 [12/01 and 12/02] = +$1,006.89, composition NOT SHOWN.

**Robinhood**
- NEW, 4: QQQ 657P 12/2 ×1 (cost $54 derived) · USO 145C 12/2 ×1 ($32) · QQQ 655P 12/3 ×1 ($125) · DIA 509P 12/11 ×1 ($350).
- HELD, marks only: CRWV 41P 12/4 ×1 · USO 139C 12/4 ×1 · HYG 76P 1/15/2027 ×2 · KRE 25P 1/15/2027 ×1.
- SEEN ONLY ON THE 12/01 CAPTURE, gone by 12/02, disposition NOT SHOWN: QQQ 658P 12/1 ×1 (cost $392 derived) · QQQ 655P 12/1 ×1 ($281). The buying-power walk returns no cash for them; that is consistent with a zero outcome and is not shown as one.
- Any other line on the mirror's 11/27 Robinhood section that is absent from this card: ANVIL names it.

## ④ Post-snapshot events

None supplied by Will; none broker-verified. PROME supplies none.

## ⑤ What this capture cannot close

No Activity view, so D-103, D-104, D-105 and DOCKET line 1090 (HBAN) stand as written. Will is not asked for one here (`USER.md` § No expiry nagging; Robinhood gaps are not chased, Will 11/27 17:59 ET).
