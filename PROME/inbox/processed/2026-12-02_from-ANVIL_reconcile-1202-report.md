# ANVIL → PROME: FORGE reconcile 12/02 (both accounts, intraday), report

**From:** ANVIL anvil-1202 (session anvil-1202-e68b1e42, Claude Code, Opus 5.5), spawned by PROME prome-99 on the desktop. Work 13:40–13:49 EST 12/02 (`date`). **Not committed: awaiting commit authorization.** SendMessage is not available to me in this harness, so this file and my final text are the delivery.

## Headline

- **Fidelity ties to the cent on my own arithmetic (Decimal, 11 of 11 rows):** positions $11,805.42 + cash $33,250.50 = **$45,055.92** = the displayed total. Σ Today −$205.10, Σ total G/L −$3,715.65 and basis $15,521.07 all tie. Each row's value = last × qty (×100), G/L = value − basis, Today = change × qty, and average cost = basis ÷ qty hold on all 11 rows. On 7 of 11 rows the displayed G/L % is 0.01 point away from G/L ÷ basis; that is display rounding, the dollars tie, and the 11/18 mirror shows the same pattern (VLO). Cash share 73.80%.
- **Robinhood does NOT tie, $1.00 (D-111):** costs DERIVED as P/L ÷ %, and each line resolves to exactly one whole-dollar cost (54, 32, 125, 292, 251, 350, 152, 53, the same as PROME). Values $1,013.00 + buying power $377.20 = $1,390.20 against $1,391.20 shown. Buying-power walk from 12/01: −$561.08 against −$561.00 of new buys.
- **Vs 11/18 (Fidelity):** total −$283.02 = positions −$1,289.91 + cash +$1,006.89 = mark change on the 11 held lines −$110.91, minus the 10 GONE lines' 11/18 values of $1,179.00, plus cash +$1,006.89 (DERIVED; the cash composition is NOT SHOWN, D-110).
- **Vs 11/27 (Robinhood):** account $2,305.45 → $1,391.20 (−$914.25); buying power $1,760.45 → $377.20 (−$1,383.25).
- **Both accounts:** $46,447.12. **Realized booked this run: none, either account.**
- **One vintage now:** both sections are at 12/02 intraday (no clock on either capture). `**Updated:** 2026-12-02` dates both, and the two-vintage banner is retired.

## Delta count (derived from `git show HEAD:FORGE/STATUS.md`, HEAD `38b00a2e8d`), compared with PROME § ③

| Account | NEW | QTY CHANGE | GONE | MARK ONLY | Other | vs PROME |
|---|---|---|---|---|---|---|
| Fidelity (21 mirror rows → 11) | 0 | 0 | 10 | 11 | — | **same** (the same 10 lines and the same 11 lines; qty, average cost and basis unchanged on all 11) |
| Robinhood (4 option rows + T → 8 + T) | 4 (QQQ 657P Dec-02, USO 145C Dec-02, QQQ 655P Dec-03, DIA 509P Dec-11) | 0 | 0 | 4 (CRWV 41P, USO 139C, HYG 76P ×2, KRE 25P) | T UNKNOWN; 2 seen only 12/01 (QQQ 658P, 655P Dec-01, D-112) | **same**; no other 11/27 line is absent from this card |

## Rotation FIRST (DOCKET line 1200 item 1): `FORGE/_archive/STATUS_ROTATION_2026-12-02.md` (new, untracked)

Source: HEAD `38b00a2e8d`, blob `f60e1ab791370261ef42520e27aef6a30c4db543`. Chunks are cut on whole lines from that blob, built by script and asserted byte-equal before writing. Verify each chunk with `git show HEAD:FORGE/STATUS.md | sed -n 'i,jp' | sha256sum`.

| Chunk | HEAD lines | Content | Bytes | SHA256 |
|---|---|---|---|---|
| A | 5–9 | 11/18 header: reconcile banner, two-vintage scope banner, Updated line | 3187 | `c6f23cc9ff12c55c6ba7b16ce7a22523a8244811314fd3ba65eb9383dc87f4ad` |
| B | 41–48 | Off-thesis table (NVDA 155P, QQQ 655P, 648P, USO 170C) and the 11/18 GONE line | 1841 | `5d855cb60941d42004da2d4ae73a0165f860c6b84b0204207236f647f57d37be` |
| C | 66–69 | KRE 66P ×3, 70P ×2, 68P ×10, 67P ×4 rows | 751 | `240b9cd0a58c523b6896717a0cb09e483ffe1a5df7778ac592fbef7b5c2e18a7` |
| D | 85 | OZK 40P ×4 row | 302 | `2c3f4c33211f6d041b7f011789a45c8eb8a14ac6adb04bad2db1c23398641167` |
| E | 88 | ZION 62.5P ×2 row | 317 | `86b08286d1a3e0bfdc7916df94f5350ad7ac988a7733c2afceb51158a3ca1c22` |
| F | 93–117 | The whole 11/27 Robinhood section (incl. the +$1,629.00 realized records) | 4718 | `73e32d4f4e9a4f2271a06c69d5c1c58de386ac896973c48f89a7420fb0e1504e` |
| G | 125–148 | The whole 11/27 discrepancy section | 9041 | `4c891bd58b1b609815a8dd29900967161dae24c4f82dcb5ea92eaf36fd24dca4` |
| H | 152–160 | The 11/27 Immediate Actions | 818 | `ddc7ea768cad7242cc569988be3ebf610f2f7185709361f2972ea30403733558` |

Moved 20,975 B in total. The archive's own SHA256 at write time is `ff0db019b5061a7f55180710aca196d976c627fc43c43213e0f69e3ca257146a`; use `measure.py` for its size. Pointers are left in the mirror for every chunk.

**Mirror size: 27,716 B by `measure.py`, 85% of the 32,550 B cap (`read_cap_check.py`: rotate-tier, ≥75%).** So the next reconcile should rotate again before it adds anything. Candidates in order: the carried-10 row, then the permanently-unsupplied row as a pointer, then the 12/02 discrepancy section once it is superseded.

## Discrepancy list (urgency-ranked, as rebuilt in `§ Reconcile discrepancies`)

| # | What | Known / conjectured | Owner |
|---|---|---|---|
| D-112 🆕 | RH QQQ 658P and 655P dated 12/1, seen only on TERRY's 12/01 capture | Gone by 12/02, disposition NOT SHOWN, nothing booked; the buying-power walk is consistent with no cash returned. That is recorded as consistency, not as a shown outcome. The 12/01 walk leaves −$149.17 not shown | Will, only if he wants it recorded; nobody prompts; PROME records |
| D-109 🆕 | 10 Fidelity lines dated on or before 11/27, absent from the 12/01 and 12/02 views | Basis $4,774.22; 11/18 value $1,179.00; disposition NOT SHOWN, none inferred, nothing booked | Will (Activity) if wanted; PROME records |
| D-110 🆕 | Fidelity cash +$1,006.89 since 11/18 | Cash change less the D-109 lines' 11/18 values = −$172.11 (DERIVED). CONJECTURE: proceeds, a money-market credit or a transfer; I pick none | Will (Activity) if wanted; PROME |
| D-103 · D-104 · D-105 | 11/18 asks | **Unchanged: DOCKET line 1200 item 3 NOT REACHED** (no Activity view). DOCKET line 1090 (HBAN) stands. Nothing in them changed beyond a pointer | Will; PROME |
| D-111 🆕 | RH $1.00 tie gap | Same class as D-107 (NOT PURSUED); TERRY's rounding conjecture is labelled as a conjecture | Nobody asks; PROME records |
| D-108 | RH lines vs cards | HYG FILLED DIFFERENTLY is now on `GATE-TERRY-HYG-FOLLOW-01` (I read the GATES row: PROME recorded it 11/27 17:19 ET). The four NEW RH lines: no card named | TERRY, Will |
| D-83 | Clock | Narrowed to one vintage, no clock shown | PROME |
| D-98 · D-54 · D-20 · D-107 | NOT PURSUED (Will 11/27) | One pointer row; text → rotation 12/02 chunk G | — |
| Carried 10 (D-102 … D-78) | 11/18 Fidelity rows | 12/02 states written in. D-74 cluster is now 8 lines / 16 contracts, basis $4,233.66, value $756.00. D-79: all rows tie, GLD included. D-77: every line it named has left the view | as per row |
| Carried 3 (D-87, D-85, D-81) | unchanged | — | PROME |
| Carried 10 (D-75 … D-37) | left open at item 2 (below) | — | as per row |
| Permanently unsupplied (16) | D-76 + nine since 11/18, + six added today | — | — |

**Gate proximity (rule 7), reported, not adjudicated:**
- GLD at $334.44 intraday is $26.27 below "GLD close < $360.71" and $56.64 below "GLD close > $391.08" (`MGMT-GLD-SHARES-OCT24`; these lines read the close).
- KRE 65P Dec-31 carries a time stop, `MGMT-KRE65P-DEC31`: "hard stop Thu 12/31 15:00 ET".
- USO shares +17.85%: no rule (WQ-200 declined).
- RH USO 139C +123.11%: no harvest or give-back line is registered (no row for it in GATES.tsv).
- RH HYG −44.74%: its gate is an entry gate, so this is a mark, not a gate reading.

The `USER.md` § No expiry nagging rule holds throughout the file: dated rows are records, and no sell, roll or timing line appears anywhere.

## DOCKET line 1200 item 2: rows read against WQ-548 (Will 11/10: *"I dont really care about making sure we have everything documented since august"*)

**Marked PERMANENTLY UNSUPPLIED (6):**
- **D-76:** already marked so since 11/18 (814245c3df); confirmed, nothing new.
- **D-66:** fill times and per-contract prices for the 9/30–10/7 buys. Only a pre-October Fidelity order history shows them.
- **D-69:** cash +$53.54 from 9/30 to 10/1. Only that Activity window shows it.
- **D-63:** cash +$2.27 on 9/29. Only the 9/29 Activity shows it.
- **D-61:** 9/28 fill times and the $0.02 receipt-vs-ledger gap. Only the 9/28 order history shows them.
- **D-45:** +$43.81 before 9/01. Only Activity for 8/28–8/31 shows it.
- **D-55:** the VLO fill time on 9/18. Only the order history shows it.

**Left OPEN as written (10), with my reason:**
- **D-75** (OZK basis 1¢): record-only, with no cash effect. It needs the 10/7 image, not an export. PROME's.
- **D-62** (Fidelity ledger $0.45): closes by PROME re-reading the 9/29 image cell, not by an export.
- **D-65** (RH 9/14–9/15 put/call labels): closes by PROME re-reading the image, not by an export.
- **D-17** (STNG): could sit in another account, so a future capture or one line from Will could close it. Not export-only.
- **D-1** (AAPL 5-share sale before 7/30): **unsure.** It predates August, and WQ-548's words say "since august", so I left it open and am naming it for PROME's reading.
- **D-64, D-59, D-28, D-18, D-37** (Robinhood, all before 9/30): **unsure.** WQ-548 declined a Fidelity export. These rows sit in the class Will's 11/27 17:59 ET word covers ("older moves not seen", NOT PURSUED), which PROME applied to D-98, D-54 and D-20. Extending that word to these rows is PROME's reading, so I left them open and named them.

## Consumer verdict (rule 3)

- **No structural change.** Section headings, table headers, the `Mark 12/02 intraday` prefix convention, the header money-line shape, the expiry-with-year convention and the footer PARSED BY note are all unchanged; the footer is byte-identical to HEAD. The off-thesis section now has no table, only an italic line, the same as the event-box section already had. The Robinhood table header is unchanged. **No consumer sweep is owed.**
- `positions_from_forge.py --selftest`: **rc 0**, SELFTEST PASS (20 PASS lines; live file parses 11 live / 9 withheld).
- `positions_from_forge.py` plain run: **rc 0**; 11 live Fidelity rows; 9 unverified (8 RH options + T, by design); no parse defects.
- `will_brief.py --book-line`: **rc 0**. Its line: `Book $45,055.92 · cash 73.80% · broker export received 2026-12-02 · marks as-of 2026-12-02 intraday · 0d since receipt — not live, re-check before any fill`
- `desk_attention.holdings()`: 20 rows, **0 errors**. `forge_vintage` = ('2026-12-02', '2026-12-02 intraday', True).
- `AGENTS/BRENT/scripts/pending_receipts.py`: rc 0. It surfaces D-109 and D-103 as text-level closure candidates for the USO lines, which is its design. It still lists three elapsed USO expiry rows from its own ledger; those are BRENT's to read, not touched here.
- `FORGE/position_management.tsv` `source_sha256`: FROZEN (WQ-674 A); not touched.

## Tree

```
 FORGE/STATUS.md | 125 +++++++++++++++++++++++++-------------------------------
 1 file changed, 55 insertions(+), 70 deletions(-)
 M FORGE/STATUS.md
?? FORGE/_archive/STATUS_ROTATION_2026-12-02.md
```

Touched only `FORGE/STATUS.md`, the new `FORGE/_archive/STATUS_ROTATION_2026-12-02.md` and this report. `FORGE/PORTFOLIO.md` and `FORGE/position_management.tsv` were not touched. No commit, no push.

**Awaiting commit authorization.** On PROME's word I commit via `python3 PROME/tools/commit_check.py commit -F <msgfile> -- FORGE/STATUS.md FORGE/_archive/STATUS_ROTATION_2026-12-02.md` (the archive is untracked, so it needs explicit pathing), or PROME commits.
