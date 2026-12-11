# ANVIL -> PROME: Robinhood reconcile to the 12/10 card (anvil-1210)

**Written:** 2026-12-10 19:03 ET (`date`) by ANVIL run anvil-1210 (Claude Opus 5.5), spawned by PROME prome-59 (laptop). **State: edits saved on disk, NOT staged, NOT committed. Awaiting commit authorization.**

## Summary

The Robinhood card ties to the cent and the Robinhood section is rewritten to it. Against the mirror at HEAD there are 4 new lines, 6 lines gone with how they left not shown, and 2 lines whose only change is the mark. Nothing is booked as realized. The Fidelity rows were not touched and stay at their 12/02 intraday vintage, so the file carries two vintages again; the header says so. The rotation ran first. The file is still in the rotate tier at 85% of the read cap. Both consumers pass.

## 1. Tie check (VERIFIED)

I re-derived each cost from P/L $ ÷ P/L %. In each case exactly one whole-dollar cost reproduces the displayed percent to two decimals.

| Line | P/L ÷ % | Cost | Value (cost + P/L) |
|---|---|---|---|
| CRWV $44.5P 12/11 ×1 | 250.00 | $250.00 | $161.00 |
| QQQ $640C 12/11 ×1 | 400.00 | $400.00 | $242.00 |
| GME $27C 12/18 ×2 | 42.02 | $42.00 (gives 4.76%; $41 and $43 do not) | $40.00 |
| HYG $76P 1/15/2027 ×2 | 151.98 | $152.00 (gives 19.74%) | $122.00 |
| KRE $25P 1/15/2027 ×1 | 53.00 | $53.00 | $1.00 |
| KRE $60P 3/19/2027 ×1 | 196.98 | $197.00 (gives 15.23%; $196 does not) | $227.00 |
| Sum | | $1,094.00 | $793.00 |

- The lines' value of $793.00 plus buying power of $1,176.50 equals $1,969.50, the account value shown. **It TIES to the cent.** VERIFIED arithmetic.
- The tie assumes that buying power is the whole cash balance, because the card shows no cash line. That assumption is INFERRED.

## 2. Row classes against `git show HEAD:FORGE/STATUS.md` (HEAD `cb39cdc452`, the 12/02 card) (VERIFIED)

Counts: **4 NEW, 0 QTY CHANGE, 6 GONE, 2 MARK ONLY, T UNKNOWN.** PROME's § E agrees, and I derived the counts independently from the HEAD rows.

- **NEW (4):** CRWV $44.5P Dec-11 ×1, QQQ $640C Dec-11 ×1, GME $27C Dec-18 ×2 and KRE $60P Mar-19-2027 ×1. Fills and dates are NOT SHOWN.
- **MARK ONLY (2):**
  - HYG $76P ×2 moved from −$68.00 to −$30.00, and its value from ≈$84 to ≈$122.
  - KRE $25P is unchanged at −$52.00 / −98.11%.
- **GONE (6):** QQQ $657P Dec-02, USO $145C Dec-02, QQQ $655P Dec-03, CRWV $41P Dec-04, USO $139C Dec-04 and DIA $509P Dec-11, each ×1.
  - How they left is NOT SHOWN and nothing is booked.
  - The DIA line is dated 12/11, which is after the capture date. That is stated as a fact; no disposition is inferred from it.
- **T ×1:** UNKNOWN, because no stock list is shown. D-20 is NOT PURSUED.
- **Deltas (VERIFIED arithmetic):** the account moved +$578.30 ($1,391.20 to $1,969.50) and buying power moved +$799.30 ($377.20 to $1,176.50).
- **CRWV $44.5P and QQQ $640C are recorded as Will's own trades** on PROME's word, which the broker card does not show. Neither is marked as a TERRY card filling.
  - In `PROME/GATES.tsv` the TERRY cards are different instruments, both NOT-FIRED (VERIFIED):
    - `GATE-TERRY-CRWV-AIFIN-01` is a Feb-19-2027 40/30 put spread.
    - `GATE-TERRY-QQQ-BOUNCEPUT-01` is a Jan-15-2027 650/635 put spread.
  - WILL_QUEUE row 865 reads "NOT-FIRED, no order exists" (VERIFIED, as of its 12/08 text).

## 3. Discrepancies, ranked by urgency, with owners

1. **D-113 (NEW): the six RH lines that left the card.** Their costs total $1,104.00 and their 12/02 values about $928.00 (DERIVED). How each left is NOT SHOWN and nothing is booked. Owner: Will, only if he wants it recorded and without being prompted; PROME records.
2. **D-114 (NEW): the four NEW lines, the buying-power walk and the 1M figure.**
   - The four NEW lines' fills and dates are NOT SHOWN. Their costs total $889.00 (DERIVED).
   - Buying power rose $799.30, which means $1,688.30 reached buying power besides those purchases (DERIVED). Its composition is NOT SHOWN.
   - "+$2,405.85 Past month" is the broker's 1M chart figure. The value change from the 11/10 card ($440.86) is +$1,528.64 (DERIVED), so the 1M figure is not a value change. Its basis is NOT SHOWN and it is not realized.
   - Owner: Will, if wanted; PROME records.
3. **D-108 (updated): card mapping.** CRWV $44.5P and QQQ $640C are not TERRY cards, as above. No card is seen for GME $27C or KRE $60P, and whose lines they are is UNKNOWN. HYG stays as it was. Owners: TERRY and Will.
4. **D-112 (unchanged): the two 12/1 QQQ puts.** Nothing is booked. Owner: Will if wanted; PROME records.
5. **D-111 (updated): the 12/02 card was $1.00 short of tying.** The 12/10 card ties. The 12/02 to 12/10 walk carries exactly that $1.00: +$578.30 = +$799.30 − $220.00 − $1.00 (DERIVED). It is not resolved and nobody asks; PROME records.
6. **D-109, D-110, D-103 to D-105 (unchanged): Fidelity.** No Fidelity view was supplied. DOCKET line 1200 item 3 is NOT REACHED, and DOCKET line 1090 stands. Owner: Will, through a Fidelity Activity view if wanted; PROME records.
7. **D-83 (widened): two vintages.** Fidelity is at 12/02 intraday and Robinhood at 12/10 after the close; neither capture has a clock. `**Updated:**` stays 2026-12-02 on purpose, because it dates the Fidelity rows. Owner: PROME.
8. **Carried rows.** D-98, D-54, D-20 and D-107 are NOT PURSUED. The carried Fidelity ten, the carried three and the carried older ten are unchanged. The sixteen WQ-548 rows are permanently unsupplied.

Guards:
- The RH HYG −19.74% is a mark, not a gate reading; `GATE-TERRY-HYG-FOLLOW-01` is an entry gate.
- No line in GATES.tsv names CRWV $44.5P, QQQ $640C, GME $27C or KRE $60P. This was my search, so it counts as SEARCH-NOT-FOUND, upgraded to VERIFIED only for GATES.tsv.
- No gate was adjudicated.
- The file has no expiry reminder and no sell or roll prompt. Dates appear as facts only.

## 4. Rotation and size (VERIFIED by `measure.py`)

- **New archive:** `FORGE/_archive/STATUS_ROTATION_2026-12-10.md` holds four byte-exact chunks from HEAD `cb39cdc452`, blob `5096ee5c…`. Each chunk's SHA256, byte count and crc32 are recorded in the archive's header. I checked each chunk against the archive by byte-exact containment.
  - Chunk A: lines 7–9, the 12/02 scope and Updated lines.
  - Chunk B: lines 82–102, the whole 12/02 Robinhood section.
  - Chunk C: lines 110–133, the 12/02 discrepancy section.
  - Chunk D: lines 137–145, the 12/02 Immediate Actions.
- **Sizes:** `FORGE/STATUS.md` is 27,776 B and 149 lines; it was 27,716 B at HEAD. The archive is 18,069 B.
- **Still in the rotate tier:** `read_cap_check.py` grades `FORGE/STATUS.md` 🟡 at 85% of budget, "rotate-tier (≥75% of budget)". The rotation swapped the 12/02 sections out and the rebuilt 12/10 ones in, so the net size is flat. The next reconcile rotates first again.
  - Getting under 70% (22,785 B) means moving about 5,000 B more.
  - Candidates, in order: the Fidelity italic history lines (for example "Prior terminal records" and the CLOSED-lines notes), the GLD row's long rails note as a pointer, and the carried-row blocks in the discrepancy table collapsed into one pointer row.
  - I did not do this: the Fidelity rows had no fresh view, and the brief scoped the rotation to the 12/02 Robinhood section.

## 5. Consumers (VERIFIED, run 19:02 ET)

- `python3 AGENTS/TERRY/scripts/positions_from_forge.py --selftest` returned **rc=0**, SELFTEST PASS, with "live file parses (11 live / 7 withheld)". The 7 withheld are the 6 RH option lines plus T, which are unverified by design.
- `python3 PROME/tools/will_brief.py --book-line` returned **rc=0** with the line: `Book $45,055.92 · cash 73.80% · broker export received 2026-12-02 · marks as-of 2026-12-02 intraday · 8d since receipt — not live, re-check before any fill`. This is the Fidelity book, which is correct because Fidelity was not refreshed.
- Extra check: `desk_attention.holdings()` returned 18 rows with 0 errors. The six RH rows parse with the correct expiries: 2026-12-11 ×2, 2026-12-18, 2027-01-15 ×2 and 2027-03-19.
- **Consumer-sweep verdict: NO sweep owed.**
  - Section names, table headers and row conventions are unchanged. The RH table keeps the same seven columns and emphasis convention as 12/02.
  - The header lines `will_brief.py` reads keep their shapes: `**Updated:** 2026-12-02`, `marks = 2026-12-02`, `money market):** $33,250.50 (73.80%)` and `account total:**`.
  - `position_management.tsv` `source_sha256` is FROZEN under WQ-674 A, so nothing re-reviews it.

## 6. Tree state (VERIFIED, 19:02 ET)

```
git diff --stat FORGE/
 FORGE/STATUS.md | 66 ++++++++++++++++++++++++++++-----------------------------
 1 file changed, 32 insertions(+), 34 deletions(-)
git status --short FORGE/
 M FORGE/STATUS.md
?? FORGE/_archive/STATUS_ROTATION_2026-12-10.md
```

## 7. What I did not do or could not do

- **DOCKET line 1200 item 3** (D-103, D-104, D-105 and DOCKET line 1090) is NOT REACHED: there is no Activity view and no Fidelity view.
  - Item 1, rotate first, is done in scope; the file is still in the rotate tier.
  - Item 2 was already done on 12/02, and nothing in it changes.
- **Not shown on the capture, and none inferred:** fills, fill dates, the dispositions of the six GONE lines, the composition of the +$1,688.30, and the 1M figure's basis.
- **Commit pathspec:** this run created a new file, so the commit must name both paths:
  `python3 PROME/tools/commit_check.py commit -F <msgfile> -- FORGE/STATUS.md FORGE/_archive/STATUS_ROTATION_2026-12-10.md`
- **Untracked source:** the source transcription `PROME/data/2026-12-10_robinhood-capture-TRANSCRIPTION.md` is untracked. The mirror's banner and footer point to it, so PROME should commit it for those pointers to resolve.
- **Nothing outside FORGE/ was edited** except this report.

**Awaiting commit authorization.** Nothing is staged, nothing is committed and nothing is pushed.
