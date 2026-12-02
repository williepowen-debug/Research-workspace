# FORGE — Trading Operations

🧊 Management mapping table [position_management.tsv](position_management.tsv) is FROZEN 2026-11-11 (WQ-674 A): not maintained, no re-review after a capture; [dashboard notes](DASHBOARD.md) are history. Holdings remain in this file; approval, order and fill evidence are separate.

> ✅ **2026-12-02 (Wed) — RECONCILE BY ANVIL (anvil-1202) to Will's two captures posted 13:25 ET in TERRY's window, no words: one Fidelity positions view and one Robinhood Individual card. INTRADAY: marks are last prices in the December 2 session, no clock on either capture — NOT a close, NOT settles, NOT executable quotes. Positions views only: no Fidelity Activity view, no Orders panel, no Robinhood Recent list.** Cells: `AGENTS/TERRY/research/2026-12-02_broker-captures/TRANSCRIPTION.md` § A and § B (TERRY `11e6256214`; ANVIL and PROME did not see the images); PROME's checks: `PROME/data/2026-12-02_broker-capture-TRANSCRIPTION.md`. ANVIL re-verified **11/11** Fidelity row values, Today and total G/L to the cent: positions **$11,805.42** + cash **$33,250.50** = **$45,055.92** = displayed total (no pending line shown); Σ Today −$205.10 and Σ total G/L −$3,715.65 tie (percent as displayed: on 7 of 11 rows it differs from G/L ÷ basis by 0.01 point, display rounding; the dollars tie). Against the mirror at HEAD `38b00a2e8d` (Fidelity at 11/18 intraday, `814245c3df` and `1c83d2cfc4`; Robinhood at the 11/27 card, `ce4a4a8f71` and `9cbf835c76`): **Fidelity 0 NEW / 0 QTY CHANGE / 10 GONE (disposition NOT SHOWN, nothing booked, D-109) / 11 MARK ONLY. Robinhood 4 NEW / 0 QTY CHANGE / 0 GONE / 4 MARK ONLY / T UNKNOWN; two 12/1 QQQ puts seen only on the 12/01 capture (D-112).**
>
> ⚠️ **ACCOUNT SCOPE, ONE VINTAGE — ONE Fidelity Traditional IRA (•1326; last four only, the repo is public; blacked out on the 12/02 capture, carried from 11/10) for every Fidelity row, and the Robinhood Individual section; both sections are at 12/02 intraday, so the file now carries ONE vintage (the 11/18 and 11/27 split is over). The Robinhood account is not in the Fidelity total and does not tie by $1.00 (D-111). Absence from a single view proves no closure. No Orders panel on either account: working orders not shown (D-89).**
>
> **Updated:** 2026-12-02 · marks = 2026-12-02 intraday (Fidelity and Robinhood last prices, posted 13:25 ET; quote clock not displayed; not a close, not settles) — all cells `[12/02 intraday]` · **Fidelity cash (money market):** $33,250.50 (73.80%) · **Pending activity: no line shown** (not proof of none) · **Fidelity account total:** $45,055.92 (Today −$205.10 / −0.45%; total G/L −$3,715.65 / −23.94% on displayed basis $15,521.07). Snapshot change vs 11/18: **−$283.02 = positions −$1,289.91 + cash +$1,006.89** = mark change on the 11 held lines −$110.91 − the 10 GONE lines' 11/18 values $1,179.00 + cash +$1,006.89 (DERIVED; composition of the cash move not shown, D-110); not a daily return. **Realized booked 12/02: none, either account.** Robinhood $1,391.20 / buying power $377.20 `[RH 12/02 intraday]`, does not tie by $1.00 (D-111). Bare "chunk X" below = `FORGE/_archive/STATUS_ROTATION_2026-11-10.md`; "rotation 12/02 chunk A–H" = `FORGE/_archive/STATUS_ROTATION_2026-12-02.md` (the 11/18 header, the GONE lines' rows, the 11/27 Robinhood, discrepancy and actions sections), byte-exact; no history rebooked.

---

## Thesis

Current regime + scenario weights → `HEARTBEAT.md` (its own header names the current base and amendment count). Per-domain reads in agent STATUS files. Forward catalysts → `PROME/DOCKET.tsv` (canonical).

---

## Fidelity — Longs

*All Fidelity marks `[12/02 intraday]`; no clock on the capture; intraday lasts, not closes. Cost = basis ÷ qty (DERIVED); Mark = the displayed last (value = last × qty, verified); not exact fills.*

| Ticker | Type | Qty | Cost | Mark 12/02 intraday | Value | P&L | Owner note |
|--------|------|-----|------|-----------|-------|-----|-----|
| GLD | Stock | 18 | $373.93 | $334.44 | $6,019.92 | −$710.75 / −10.56% | Today +$68.76; MARK ONLY; basis $6,730.67 (value = last × qty to the cent this capture, D-79). **`MGMT-GLD-SHARES-OCT24` (TERRY rails, MIDAS WQ-451 lines): 1-month lines "GLD close < $360.71" (TERRY recorded it crossed at the 10/30 close $355.78; card note 1: a price-path line, "not by itself a trim signal") and "GLD close > $391.08". This $334.44 is an INTRADAY last, $26.27 below the first and $56.64 below the second; the lines read the CLOSE — not graded here.** The card's choices are Will's, none recommended. 28→18 sale history → chunk B. MIDAS; largest line. |
| USO | Stock | 30 | $122.40 | $144.25 | $4,327.50 | +$655.49 / +17.85% | Today +$21.00; MARK ONLY; basis $3,672.01. **WQ-200 DECLINED 9/10: NO harvest/give-back rule live; Will manages by hand** — the +17.85% is a mark, not a gate reading. 10/23 sale history → chunk B. BRENT thesis. |
| VLO | Stock | 2 | $442.37 | $351.00 | $702.00 | −$182.73 / −20.66% | Today −$0.86; MARK ONLY; basis $884.73 = the two added shares. `GATE-TERRY-VLO-HELD-01` RESOLVED 2026-11-05 EXECUTED in PROME/GATES.tsv (the original $412.00 share sold 11/5, −$45.33 booked then; chunk B). The −20.66% is a mark and no gate reads it (D-78). `GATE-TERRY-VLO-SCALE` stays TERMINAL. |

*CLOSED stock lines AAPL ×3 and APD ×2 (11/2–11/5, booked on the 11/5 mirror) → chunk B. No live AAPL, APD or TBT line.*

## Fidelity — Event boxes (dated, mandatory-exit — NOT thesis positions)

> Distinct class: these carry a **pre-registered exit DATE** and die on the clock, not on a thesis. They must not be read as part of the standing book.

*No live event-box rows; terminal records → rotation 10/30 chunk D, byte-exact.*

## Fidelity — Off-thesis / day-trade class

> Will-direct, short-dated, owned by no agent unless separately recorded. **Will manages his own expiries** (`USER.md` § No expiry nagging, 10/20 11:32 ET; supersedes the 9/30 sell-or-roll rail as an instruction): no expiry reminders or sell pushes, and a collapsed line may expire. This mirror records holdings and evidence only; dispositions are read from his captures, never inferred. The capture establishes holdings, not fills, cards or approvals; grouping is navigation, not a thesis or scope ruling. Last marks are not executable bids. Receipt-day DTE is scheduling only.

*No live off-thesis rows at 12/02. GONE from the 12/02 view (and from the 12/01 view), disposition NOT SHOWN (sold, expired, liquidated or exercised not shown; nothing booked, D-109):* **NVDA Nov-18-2026 155P ×1** (basis $395.66) · **QQQ Nov-18-2026 655P ×1** ($572.66) · **QQQ Nov-19-2026 648P ×1** ($767.66) · **USO Nov-20-2026 170C ×1** ($627.66). Their 11/18 rows and the 11/18 GONE line (QQQ Nov-13 668P ×2, Nov-10 670P ×2, USO Nov-11 172C; D-104) → rotation 12/02 chunk B, byte-exact.

*Prior terminal records: 11/5→11/10 closes (QQQ Nov-09 650P +$522.65, Nov-09 655P −$523.66; −$1.01 booked 11/10) → rotation 11/18 chunk B; 10/30→11/5 closes (+$4,168.14) and the 10/23 exits (+$30.47) → chunk C; 10/30 closes +$4,634.95 and 10/23–10/26 outcomes −$698.90 → `git show 3064691ae:FORGE/STATUS.md`; 10/22 and earlier → rotation 10/30 chunk A, byte-exact — never add again.*

## Fidelity — Thesis Puts

*Instrument grouping is navigation, not approval: the Fidelity WAL/OZK rows below are Will-direct holdings (bought 10/7, Activity); thesis/desk ownership and management approval are NOT established by the broker view.*

### TLT — duration short (BOND/HENRY/TERRY) — TRY-FIRE-004 FILLED 7/20 (first live TERRY card)

*No live TLT line; terminal records → rotation 10/30 chunk B, byte-exact.*

### KRE — regional banks (REGINALD)

*All three rows `[12/02 intraday]`, MARK ONLY (qty and basis as 11/18). GONE from the 12/02 view, disposition NOT SHOWN, nothing booked (D-109): $66P Nov-20 ×3 · $70P Nov-27 ×2 · $68P Nov-27 ×10 (its buy UNSEEN, permanently unsupplied, D-90, WQ-548) · $67P Nov-27 ×4; their 11/18 rows → rotation 12/02 chunk C, byte-exact. Grouping is not approval/ownership (D-74). Prior Sep30 roll/exits remain historical in Git/rotation 10/01 chunk D.*

| Strike | Expiry | Qty | Cost | Mark | Value | P&L |
|--------|--------|-----|------|------|-------|-----|
| $60P | Dec-18-2026 | 2 | $2.57 | $0.05 | $10.00 | −$503.34 / −98.06%; basis $513.34; Today −$28.00; MARK ONLY |
| $60P | Dec-18-2026 | 3 (M) | $2.93 | $0.05 | $15.00 | −$863.02 / −98.30%; basis $878.02; Today −$42.00; MARK ONLY; broker "M" badge (PROME's transcription reads it as a margin lot; earlier mirrors read a multi-lot marker — UNVERIFIED); total 5 Dec-18 60P across 2 lots |
| $65P | Dec-31-2026 | 2 | $1.69 | $0.58 | $116.00 | −$221.33 / −65.62%; basis $337.33; Today −$24.00; MARK ONLY; `MGMT-KRE65P-DEC31`: hard stop Thu 12/31 15:00 ET (5ce609f80) — a time stop, not a price gate |

### WAL (REGINALD) — Sep-18 pair EXPIRED

*Sep-18 pair EXPIRED ⇒ −$1,519.34 → rotation 10/30 chunk C, byte-exact. RH WAL $77.5P Aug-21 sale P&L UNRECORDED (D-18).*

### Other puts

*QQQ Nov-20 690P: no live line since 11/5; history → chunk D; the second contract's close is D-94, permanently unsupplied (WQ-548). Card `IDEA-QQQ-PUTWALL-OCT22` CLOSED (TERRY `42b47b6b8`).*

| Ticker | Strike | Expiry | Qty | Cost | Mark | Value | P&L | Note |
|--------|--------|--------|-----|------|------|-------|-----|------|
| APO | $95P | Dec-18-2026 | 1 | $11.85 | $0.10 | $10.00 | −$1,174.67 / −99.16% | `[12/02 intraday]`; basis $1,184.67; Today $0.00. MARK ONLY; no badge recorded 12/02 (D-102); BROCK vehicle; HOLD ruled 8/13 (private-credit batch §②), vehicle-mismatch flag live. |
| WAL | $70P | Dec-18-2026 | 2 | $2.76 | $1.75 | $350.00 | −$201.33 / −36.52% | `[12/02 intraday]`; basis $551.33; Today −$120.00. MARK ONLY; buy fill/date unseen (D-84, permanently unsupplied). Will's own trade, no desk card; thesis desk WAL for information only (WQ-702 A). **Fidelity 2 is DISTINCT from Robinhood 1 (Nov-20); no inherited RH gate.** |
| WAL | $65P | Dec-18-2026 | 4 | $1.71 | $0.50 | $200.00 | −$482.65 / −70.71% | `[12/02 intraday]`; basis $682.65; Today −$60.00. MARK ONLY; bought 10/7 (Activity). WQ-429 SELL card windows passed, line rides, no order seen (DOCKET L709). Thesis ownership UNKNOWN (D-74). |
| VLY | $12P | Dec-18-2026 | 1 | $0.16 | $0.10 | $10.00 | −$5.66 / −36.15% | `[12/02 intraday]`; basis $15.66; Today $0.00. MARK ONLY; the 10/22 $0.15 limit order filled (basis consistent, DERIVED); fill date UNSEEN. Will's own trade, no desk card; thesis desk REGINALD for information only (WQ-702 A). |
| FLG | $10P | Mar-19-2027 | 1 | $0.71 | $0.45 | $45.00 | −$25.66 / −36.32% | `[12/02 intraday]`; basis $70.66; Today −$20.00. MARK ONLY; buy UNSEEN (D-90). Will's own trade, no desk card; thesis desk FLG for information only (WQ-702 A). |

*GONE from the 12/02 view, disposition NOT SHOWN, nothing booked (D-109):* **OZK Nov-20-2026 40P ×4** (basis $322.65; WQ-428 SELL card windows had passed, DOCKET L709) → rotation 12/02 chunk D · **ZION Nov-20-2026 62.5P ×2** ($435.33) → rotation 12/02 chunk E; both 11/18 rows byte-exact.


## Robinhood — satellite account (Individual)

*All cells `[RH 12/02 intraday, posted 13:25 ET]`, T excepted. Cost and value DERIVED from the shown P/L $ ÷ % (each line resolves to exactly one whole-dollar cost); no Mark column ⇒ machine class `unverified` by design.*

> ⚠️ **INTRADAY 12/02, NOT A CLOSE; DOES NOT TIE BY $1.00 (D-111).** One card Will posted 13:25 ET in TERRY's window, no words; cells from TERRY's transcription § A (ANVIL did not see the image; re-derived every cost). **Account value $1,391.20 · Today −$105.04 / −7.02% (the broker's figure; $1,496.24 at the prior close, DERIVED) · buying power $377.20.** Lines $1,013.00 DERIVED + buying power = $1,390.20. No cash line, stock list, Recent list or orders panel. Vs HEAD `38b00a2e8d` (the 11/27 card): **4 NEW / 0 QTY CHANGE / 0 GONE / 4 MARK ONLY / T UNKNOWN.** Since 11/27: account −$914.25, buying power −$1,383.25. The 11/27 section → rotation 12/02 chunk F, byte-exact.

| Position | Expiry | Qty | Cost | Value | State | Note |
|----------|--------|-----|------|-------|-------|------|
| **QQQ $657P** | Dec-02-2026 | 1 | $0.54 ($54.00 DERIVED) | ≈$3.00 *(DERIVED)* | 🆕 **NEW: −$51.00 / −94.44%** | Dated 12/2; year INFERRED. Fill and date NOT SHOWN. No card seen (D-108). |
| **USO $145C** | Dec-02-2026 | 1 | $0.32 ($32.00 DERIVED) | ≈$14.00 *(DERIVED)* | 🆕 **NEW: −$18.00 / −56.25%** | Dated 12/2; year INFERRED. Fill and date NOT SHOWN. No card seen (D-108). |
| **QQQ $655P** | Dec-03-2026 | 1 | $1.25 ($125.00 DERIVED) | ≈$56.00 *(DERIVED)* | 🆕 **NEW: −$69.00 / −55.20%** | Dated 12/3; year INFERRED. Fill and date NOT SHOWN. No card seen (D-108). |
| **CRWV $41P** | Dec-04-2026 | 1 | $2.92 ($292.00, 11/27 list r4) | ≈$4.00 *(DERIVED)* | ✅ **MARK ONLY: −$288.00 / −98.63%** | Bought 11/25. TERRY (`15d399b3e3`): Will's own trade, separate from WQ-745 (D-108). |
| **USO $139C** | Dec-04-2026 | 1 | $2.51 ($251.00, 11/27 list r2) | ≈$560.00 *(DERIVED)* | ✅ **MARK ONLY: +$309.00 / +123.11%** | Bought 11/27. TERRY (`15d399b3e3`): Will's own trade (D-108). No harvest or give-back line is registered for it (no row in PROME/GATES.tsv): the +123.11% is a mark, not a gate reading. |
| **DIA $509P** | Dec-11-2026 | 1 | $3.50 ($350.00 DERIVED; P/L ÷ % = $349.94, the only whole-dollar fit) | ≈$291.00 *(DERIVED)* | 🆕 **NEW: −$59.00 / −16.86%** | Dated 12/11; year INFERRED. Fill and date NOT SHOWN. No card seen (D-108). |
| **HYG $76P** | 1/15/2027 | 2 | $0.76 ($152.00, 11/27 list r8) | ≈$84.00 *(DERIVED)* | ✅ **MARK ONLY: −$68.00 / −44.74%** | Bought 11/25. TERRY's HYG card FILLED DIFFERENTLY, recorded on `GATE-TERRY-HYG-FOLLOW-01` (PROME, 11/27 17:19 ET); that is an entry gate, so the −44.74% is a mark, not a gate reading (D-108). |
| **KRE $25P** | 1/15/2027 | 1 | $0.53 ($53) | ≈$1.00 *(DERIVED)* | ✅ **MARK ONLY: −$52.00 / −98.11%**, as 9/29, 11/10 and 11/27 | "KRE $25 Put" as displayed. Entry never recorded — **D-54**, NOT PURSUED (Will 11/27). Will's own trade, no desk card; thesis desk REGINALD for information only (WQ-702 A). |
| T | stock | 1 | — | — | ⚠️ UNKNOWN: no stock list shown 12/02 (nor 11/5, 11/10, 11/27) | Hypothesis: sold before 9/01, unconfirmed — **D-20**, NOT PURSUED (Will 11/27). |

*Seen only on the intermediate 12/01 12:13 ET capture (TERRY's transcription, never reconciled here), gone by 12/02, disposition NOT SHOWN, nothing booked (D-112):* **QQQ $658P Dec-01-2026 ×1** (cost $392.00 DERIVED) · **QQQ $655P Dec-01-2026 ×1** ($281.00). The buying-power walk 12/01 → 12/02 (−$561.08 against −$561.00 of the four NEW lines' costs) is consistent with no cash returned from either; recorded as consistent, not as an outcome.

*Realized booked 12/02 (Robinhood): none. The 11/27 records — realized +$1,629.00 (ten round trips +$2,427.00, two Nov-27 expiries −$798.00), the five lines GONE since 11/10, the two sells not booked, orders and transfers — → rotation 12/02 chunk F, byte-exact; earlier GONE lines → rotation 11/27 chunk A and the 11/10 rotation's chunk E.*

## Account UNATTRIBUTED — receipted fills not yet attributed to an account

*No rows. Landing place for a receipt that names no account (the parser admits it — TERRY `cfd9b9115`); history → rotation 10/30 chunk E.*

---

## ⚠️ Reconcile discrepancies (received 2026-12-02 13:25 ET; December 2 INTRADAY captures of both accounts, no clock on either; positions views only: no Activity, no Orders, no Robinhood Recent list)

> Broker view > Will's word > desk record. Last prices are NOT settles and these are intraday. **Will manages his own expiries (`USER.md` § No expiry nagging, 10/20): DATED rows below are records, never prompts; this list carries no sell, roll or timing recommendation, and no disposition is inferred for a line that left a view.** Ranked by how soon the evidence ages, dated contracts first. All prior duties survive unless explicitly closed. The 11/27 section, every row verbatim → rotation 12/02 chunk G. **WQ-548 DECLINED by Will 2026-11-10 15:42 ET (no broker history export from 8/8): the rows it names are PERMANENTLY UNSUPPLIED and never asked for again; realized results before 11/2 stay DERIVED.** Permanently UNKNOWN WQ-167: 9/2 USO135C sale price, never ask.

### Will supplies / PROME re-reads — facts owed

| # | Item | Urgency | What is known | What is conjectured (labeled) | Decision owner |
|---|------|---------|---------------|-------------------------------|----------------|
| **D-112** 🆕 | RH QQQ $658P and $655P dated 12/1, seen only on the 12/01 capture | 🟡 record, nothing booked | TERRY's 12/01 12:13 ET transcription (never reconciled into this mirror): QQQ $658P 12/1 ×1, cost $392.00 DERIVED, value ≈$13; QQQ $655P 12/1 ×1, $281.00, ≈$7. Not on the 12/02 card; no Recent list. Buying power $938.28 [12/01] → $377.20 [12/02] = −$561.08 against −$561.00 of the four NEW lines' derived costs, leaving −$0.08. The 12/01 walk from the 11/27 card leaves −$149.17 NOT SHOWN (TERRY 12/01) | The 12/02 walk is CONSISTENT with no cash returned from either put; that is consistency, not a shown outcome (sold, lapsed or other NOT SHOWN). Nothing booked; the $673.00 is not booked as a loss | **Will** (Recent list) only if he wants it recorded; nobody prompts; **PROME** records |
| **D-109** 🆕 | Fidelity: 10 dated lines absent from the 12/02 view | 🟡 record, nothing booked | On the 11/18 view; absent from the 12/01 and 12/02 views; every contract dated on or before 11/27: NVDA Nov-18 155P ×1 · QQQ Nov-18 655P ×1 · QQQ Nov-19 648P ×1 · USO Nov-20 170C ×1 · KRE Nov-20 66P ×3 · KRE Nov-27 70P ×2 · KRE Nov-27 68P ×10 · KRE Nov-27 67P ×4 · OZK Nov-20 40P ×4 · ZION Nov-20 62.5P ×2. Displayed basis $4,774.22; 11/18 intraday value $1,179.00. 11/18 rows → rotation 12/02 chunks B to E | Sold, liquidated, lapsed or exercised: NOT SHOWN, none inferred (D-60 paths). No realized result booked | **Will** Fidelity Activity 11/18 → now, if wanted; **PROME** records |
| **D-110** 🆕 | Fidelity cash +$1,006.89 since 11/18 | 🟡 evidence | $32,243.61 [11/18] → $33,250.50 [12/01 and 12/02]. No pending line on any of the three views. DERIVED identity: total −$283.02 = mark change on the 11 held lines −$110.91 − the D-109 lines' 11/18 values $1,179.00 + cash +$1,006.89; the cash change less those values = −$172.11 | CONJECTURE: proceeds from some D-109 lines, a month-end money-market credit, a transfer; none shown, ANVIL picks none. Composition NOT SHOWN | **Will** Activity, if wanted; **PROME** records |
| **D-103 · D-104 · D-105** | Fidelity 11/18 asks, UNCHANGED 12/02 (no Activity view) | 🟠 nothing closed; DOCKET L1200 item 3 NOT REACHED | D-103: buys unseen of NVDA Nov-18 155P, QQQ Nov-19 648P, QQQ Nov-18 655P (basis $1,735.98), now also in D-109. D-104: QQQ Nov-13 668P ×2, Nov-10 670P ×2, USO Nov-11 172C left the 11/18 view ($1,889.32), disposition unseen. D-105: cash bridge +$1,272.47 unexplained. Verbatim → rotation 11/27 chunk B. DOCKET L1090 (HBAN Oct-16 16P) stands with them | As written there | **Will** Fidelity Activity 11/10 → now; **PROME** records |
| **D-111** 🆕 | RH card does not tie by $1.00 | ⚪ recorded, same class as D-107 (NOT PURSUED, Will 11/27) | Derived values $1,013.00 (cost = P/L ÷ %) + buying power $377.20 = $1,390.20 vs $1,391.20 shown (implied cash $378.20). Today −$105.04 / −7.02%, so $1,496.24 at the prior close (DERIVED). | CONJECTURE (TERRY): rounding in the displayed P/L figures; or buying power ≠ cash, or an unshown item. Not resolved | Nobody asks; **PROME** records |
| **D-108** | RH lines vs desk cards | 🟡 record | HYG $76P ×2: card FILLED DIFFERENTLY, recorded on `GATE-TERRY-HYG-FOLLOW-01` (PROME 11/27; ANVIL read the row). CRWV $41P and USO $139C: Will's own trades (TERRY `15d399b3e3`); CRWV is separate from WQ-745. NEW 12/02: QQQ $657P Dec-02, USO $145C Dec-02, QQQ $655P Dec-03, DIA $509P Dec-11: no card named in TERRY's 12/02 transcription | None by ANVIL; whose lines the four NEW ones are is not stated anywhere ANVIL read | **TERRY** (cards), **Will** |
| **D-83** | Clock / vintage | 🟡 standing, narrowed 12/02 | Both sections now ONE vintage: 12/02 intraday, posted 13:25 ET, no clock on either capture; not closes, not settles. `**Updated:**` 2026-12-02 dates both | No closure booked without a row showing it | **Will** captures if wanted; **PROME** records |
| **D-98 · D-54 · D-20 · D-107** | Robinhood older moves, KRE $25P entry, T share, the 11/27 $2.00 | ⚪ NOT PURSUED (Will 11/27 17:59 ET) | Rows verbatim → rotation 12/02 chunk G. 12/02: KRE $25P −$52.00 / −98.11% as before; no stock list, T still not shown | As written there | Nobody asks; **PROME** records only if seen incidentally |
| **D-102 · D-89 · D-60 · D-100 · D-101 · D-74 · D-77 · D-91 · D-79 · D-78** | **Carried 11/18 Fidelity rows (10); 11/18 text verbatim → rotation 11/27 chunk B** | 🟡 carried | 12/02 state: D-102 only the "M" badge recorded (KRE Dec-18 60P ×3); every "NE"-badged line has left the view; other badges not stated · D-89 no Orders panel on either account · D-60 no new path; the D-109 lines left with no row seen · D-100, D-101 unchanged · D-74 bank and credit put cluster now 8 lines / 16 contracts, basis $4,233.66, value $756.00 `[12/02 intraday]`; WAL 65P ×4 thesis ownership UNKNOWN; KRE 68P ×10, 66P, 70P left the view · D-77 every line it named has left the view, no card seen · D-91 no short row live · D-79 all 11 rows tie to the cent, GLD included (18 × $334.44 = $6,019.92) · D-78 VLO unchanged, 2 sh | As written there | As recorded per row: **Will** — D-102 · D-89 · D-60 · D-100 · D-101 · D-78; **PROME** — D-74 · D-77 (with Will/TERRY/REGINALD), D-79, D-91 (L870, with **TERRY**) |
| **D-87 · D-85 · D-81** | **Carried 11/5 rows (3), PROME-owned — still OPEN; verbatim → chunk F** | 🟡 carried | 14-row prior-day reference gap (D-87) · QQQ Oct-20 719P basis split (D-85) · 10/14 cash +$16.58 (D-81) | Returns when its state changes | **PROME** |
| **D-75 · D-62 · D-17 · D-1 · D-64 · D-65 · D-59 · D-28 · D-18 · D-37** | **Carried discrepancies (10), still OPEN, left open at DOCKET L1200 item 2; verbatim → rotation 10/08 chunk D1 (D-75) + D2** | 🟡 carried | OZK 40P basis 1¢ (D-75; the OZK line has left the view) · Fidelity ledger $0.45 (D-62) · STNG (D-17) · AAPL 5-sh sale pre-7/30 (D-1) · RH: card $5.00 at 9/29 (D-64), 9/14–9/15 labels (D-65), buying power −$0.48 (D-59), QQQ $715P Aug-31 (D-28), WAL $77.5P Aug-21 sale (D-18), ≈$360 inflow (D-37) | Why open: D-75, D-62, D-65 are record-only or an image re-read, not an export; D-17 may sit in another account and D-1 predates August; the six RH rows are pre-9/30 Robinhood, outside the Fidelity export WQ-548 declined, and in the class Will's 11/27 word covers (older RH moves NOT PURSUED); applying that word is PROME's reading | **Will** — D-17 · D-1 · D-64 · D-59 · D-18 · D-37; **RH history before 9/01** — D-28; **PROME** — D-62 · D-65 · D-75 |
| **D-76 · D-80 · D-84 · D-86 · D-88 · D-90 · D-94 · D-95 · D-96 · D-97 · D-66 · D-69 · D-63 · D-61 · D-45 · D-55** | **PERMANENTLY UNSUPPLIED (WQ-548 DECLINED, Will 2026-11-10 15:42 ET)** | ⚪ not owed | Never asked for again. D-76 and the next nine since 11/18 (rows → rotation 11/27 chunk B and the chunks named there). Added 12/02 at DOCKET L1200 item 2, each closable only by a Fidelity history export from before October: fill times and per-contract prices 9/30–10/7 (D-66), cash +$53.54 9/30→10/1 (D-69), cash +$2.27 9/29 (D-63), 9/28 fill times and the $0.02 (D-61), +$43.81 before 9/01 (D-45), VLO fill time 9/18 (D-55); their text → rotation 10/08 chunk D2 | — | **PROME** records only if seen incidentally |

*This pass: opened D-109 to D-112; updated D-108, D-83 and the carried-10 states; marked D-66, D-69, D-63, D-61, D-45, D-55 PERMANENTLY UNSUPPLIED (DOCKET L1200 item 2, WQ-548; D-76 so since 11/18); left ten carried rows open; D-103 to D-105 and DOCKET L1090 not reached (no Activity view). D-106 (CLOSED 11/27) left the table with the 11/27 section (rotation 12/02 chunk G). Nothing closed on evidence; nothing booked as realized.*

*Guards: GLD rails, KRE65P time stop, USO no-rule note sit beside their Fidelity rows. RH USO $139C +123.11%: no harvest or give-back line is registered for it — a mark, not a gate reading. `GATE-TERRY-HYG-FOLLOW-01` is an entry gate; the RH HYG −44.74% is a mark, not a gate reading. No gate adjudicated.*

---

## Immediate Actions (12/02 13:25 ET intraday receipt) — evidence and records only

| Item | State | Owner |
|---|---|---|
| 🟠 D-103 / D-104 / D-105, D-109, D-110 and DOCKET L1090: one Fidelity Activity view 11/10 → now answers all of them | record on receipt; not asked for here | **Will**; **PROME** |
| 🟡 D-112, D-111: Robinhood 12/1 puts, the $1.00 | record only | **PROME** |
| 🟡 D-108: four NEW Robinhood lines, no card seen | record | **TERRY**; **PROME** |
| ⚪ D-98, D-54, D-20, D-107 NOT PURSUED (Will 11/27); D-76 and 15 more permanently unsupplied (WQ-548) | not owed; record if seen incidentally | **PROME** |
| 🟡 all other D-rows and the carried duties remain | evidence / integration / scope | **Will** ledger; **PROME/TERRY** |

---

*History → `_archive/JOURNAL.md`, existing rotations and Git; immediately prior whole mirror = `git show 38b00a2e8d:FORGE/STATUS.md` (moved parts in the 12-02 rotation; earlier ones in the 11-27, 11-18 and 11-10 rotations) | `PORTFOLIO.md` FROZEN Feb snapshot, never live | Truth = Will/broker off-repo | Current evidence → `AGENTS/TERRY/research/2026-12-02_broker-captures/TRANSCRIPTION.md` § A (Robinhood card) and § B (11 Fidelity positions), positions views only, posted 13:25 ET 12/02, intraday, no clock on either capture; PROME's checks `PROME/data/2026-12-02_broker-capture-TRANSCRIPTION.md`; prior evidence/history survives in Git.*

> 🤖 **PARSED BY MACHINE — this file's format is an interface.** Known consumers: `AGENTS/TERRY/scripts/positions_from_forge.py` (sections `^## (Fidelity|Robinhood)` + `^## Account <NAME>`; table headers by prefix; cell text — emphasis and strikethrough visible) · `PROME/tools/desk_attention.py` `holdings()` (same sections; `Qty` + `Ticker|Strike|Position` headers; expiry year from `**Updated:**`) · `PROME/tools/will_brief.py` `parse_money()` (header before the first `## `: `account total:**`, `money market):** $X (Y%)`, `**Updated:** YYYY-MM-DD`, `marks = [Fri ]YYYY-MM-DD`) · `FORGE/position_management.tsv` `source_sha256` (any byte change here withholds every mapping sourced to this file until PROME re-reviews) · `AGENTS/BRENT/scripts/pending_receipts.py` (text-level closure candidates). **Any structural change (headers, sections, row conventions) = a breaking change: sweep consumers BEFORE committing** (PAT-069). New consumers: add yourself here in the same commit that starts parsing. *(Pass notes 9/27 → 10/8 → rotation 10/08 chunk G. Conventions they set, still binding: the header money line keeps the shape `will_brief.py` reads; option expiries carry the year; the `Mark <m/d>` header is prefix-bound; terminal records live in italic lines, which no parser reads as rows. 10/29: a SHORT option leg carries a signed Qty `−N` and a negative value — D-91.)*
