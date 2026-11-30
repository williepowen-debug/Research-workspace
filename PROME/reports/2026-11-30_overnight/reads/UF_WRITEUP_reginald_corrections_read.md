# Independent read: REGINALD corrections to the United Fidelity write-up (commit 6278b8dd8d)

**Reader:** independent, diff only, read-only on the repository except this file. 2026-11-30, from about 17:20 ET. Model: Claude Sonnet 5.5.
**Paths:** `W` = `PROME/reports/2026-11-30_united-fidelity-final/WRITEUP.md` · `M` = `PROME/inbox/processed/2026-11-30_from-REGINALD_leg8-monday-close-flood.md`

## Verdict: ACCEPT WITH RESIDUE (2 ❌, both leftovers in sentences the pass did not rewrite; 12 ⚠️)

No changed sentence carries a wrong number. REGINALD's § 4 requests are all applied on the lines it named. The defects are stale statements left elsewhere.

## Findings ❌

| Claim | Artifact | Comparison run | Observed | Proposed change |
|---|---|---|---|---|
| ❌ F1. "What would change our mind: a Monday test firing; **a purchase agreement showing** a single bidder or **loans left with the FDIC for a pool sale**" and "12/03 to 12/22 for the deal documents" (VERIFIED) | `W` line 95 | against `W` lines 72, 106, 107, 99 and `M` lines 41, 45, 56 | The agreement posted 11/30 with schedules omitted; First Citizens took "substantially all" loans; bidders "stay with the bid summary". Line 99 already says the condition names "the bid summary, not the purchase agreement". Line 95 still sends the reader to a posted document that cannot show bidders and treats the loan question as wholly open | "a Monday-to-12/02 test firing; an FDIC bid summary showing a single bidder" and note the 11/30 8-K shows substantially all loans went to First Citizens (put-backs to the receiver remain possible); re-date the deal-document horizon |
| ❌ F2. "**Its last read was late on 11/29**, before Monday's market" (outside the diff, pre-existing, now false) (VERIFIED) | `W` line 99; same basis at line 8 and "NO CARD on 11/12, 11/16, 11/27 and 11/29" | `git show 53d09e6a43 d3c91cccf4`; `AGENTS/TERRY/STATUS.md` line 6; `AGENTS/TERRY/research/2026-11-30_overnight/NOTE.md` | TERRY read on 11/30 overnight (line 99 itself cites that memo), at the close (16:18 ET: T1 not met) and the 8-K packet (17:19 ET): NO CARD each time. This source is TERRY's record, not `M` | "TERRY said NO CARD again on 11/30, after Monday's close and the First Citizens 8-K" with those two commits; fix line 8 the same way |

## Changed lines, one row each

| Claim (verdict) | Artifact | Comparison | Observed | Proposed change |
|---|---|---|---|---|
| Statute re-read at GPO 11/30, text matches: FAITHFUL. "closing release does not cite that capital ground": FAITHFUL. "likely inability to pay depositors": ⚠️ DISTORTED, narrowed (VERIFIED) | `W` line 8 | `M` lines 51, 52 | W: "likely inability to pay depositors". M quote: "unable to pay its obligations or meet its depositors' demands". The new sentence also sits before tag [C94], which does not carry it | "a likely inability to pay its obligations or meet depositors' demands" |
| $2.565B exact in the 8-K: FAITHFUL. "Upper ends recomputed by PROME": accurate (VERIFIED) | `W` line 44 | `M` lines 39, 53; arithmetic below | Upper ends 45, 62, 79 correct. ⚠️ Unchanged lower end "33%" is 33.54% on the sentence's own inputs, which rounds to 34% | "34% to 45%", or say the lower ends are truncated or use unrounded inputs (on $3.0594B loans: 33.4%) |
| NR 2026-106, dated 11/27, grounds quote, occ.gov 16:10 ET 11/30, 11/29 "not found" withdrawn, DEWEY right: all FAITHFUL (VERIFIED against memo; release not opened) | `W` line 59 | `M` line 51, character comparison of the quote | Quote matches word for word | none |
| "closing came 59 days later, and its stated ground was ... not the capital category (NR 2026-106, REGINALD 11/30)": FAITHFUL (VERIFIED) | `W` line 62 | `M` line 52 | Says what the memo says; "wrong on the facts" kept | none |
| $2.565B, no deposit premium, no loss-sharing, $0.390B, $2.175B, $1.83B, gap about $0.35B, agreement posted with schedules omitted, split waits on bid summary: all FAITHFUL (VERIFIED) | `W` line 72 | `M` lines 39 to 44, 53; 2.565 − 0.390 = 2.175; 2.175 − 1.83 = 0.345 | All match. ⚠️ See F8 on put-back rights beside "no loss-sharing" | see F8 |
| Added letters: "while high-yield spreads are still wide", regulator action, deposit outflows: FAITHFUL (VERIFIED) | `W` line 93 | `M` lines 15 to 18, 54 | Match. Older wording kept and narrower than the memo: ⚠️ "deposits named as the cause" (memo: "a deposit or funding cause"); "another bank ... names exposure" (memo: "a listed bank") | add "or funding"; add "listed" |
| Result: 1.78 points, $69.42, +0.18% day one of three, Wednesday verdict, one vendor: FAITHFUL. "none of those three tests is met": FAITHFUL in strength (VERIFIED) | `W` line 93 | `M` lines 11, 15 to 18; gap recomputed −1.781 | ⚠️ The fourth test's result states only "no second bank or regulator action"; its sponsor-naming and deposit-outflow arms are not reported (memo: Pedcor only in the buyer's 8-K, Birge & Held 0 hits, nine-name 8-K monitor clear) | "no second failure, no regulator action, no bank naming the sponsors, and none of nine monitored names disclosed outflows" |
| Filed 11/30, expected about 12/03, read same day, $2.565B, no loss-sharing, schedules omitted: FAITHFUL (VERIFIED) | `W` line 106 | `M` lines 37 to 44, 56 | Match. Result now sits in the "Owner" column; "PROME consumes" dropped, harmless | none |
| Bidders and split wait on bid summary; loss-share none: FAITHFUL. ⚠️ Date "About 12/22" DISTORTED: window start dropped (VERIFIED) | `W` line 107 | removed line in diff; `PROME/DOCKET.tsv` line 1309; `M` lines 45, 109 | Old: "About 12/09 to 12/22". Row 1309: "Look from 12/09; the row date is the end of the expected window". § 4 asked for no date change; memo writes "~12/22". Now disagrees with line 95 and claim C90 | restore "About 12/09 to 12/22" |
| Review-state line: DOCKET row dated 12/02 exists (line 1341); UNREVIEWED is correct (VERIFIED) | `W` line 2 | diff; `DOCKET.tsv` line 1341 | ⚠️ Its list omits the recomputed loss ranges (PROME's arithmetic, not REGINALD's check). ⚠️ "twelve blocking fixes are applied verbatim" is no longer true of the text: this pass rewrote some of that wording. ⚠️ It does not say `CLAIMS.md` was left stale. "Written before Monday's open" no longer covers lines 8 to 107 now carrying post-close facts | add "the recomputed loss ranges"; "applied, some since corrected"; "CLAIMS.md not yet updated" |

## Line 44 arithmetic (command: python3, (shortfall − 0.167 − stakes absorbed) / 3.05)

| Stakes | Absorbed | Low: shortfall 2.22 | High: shortfall 2.565 | Printed | Nearest whole percent |
|---|---|---|---|---|---|
| worthless | 1.030 | 1.023 / 3.05 = 33.54% | 1.368 / 3.05 = 44.85% | 33 to 45 | low ✗ (34), high ✓ |
| half | 0.515 | 1.538 / 3.05 = 50.43% | 1.883 / 3.05 = 61.74% | 50 to 62 | ✓ ✓ |
| all | 0 | 2.053 / 3.05 = 67.31% | 2.398 / 3.05 = 78.62% | 67 to 79 | ✓ ✓ |

## Other leftovers and omissions (⚠️)

| # | Artifact | Observed (VERIFIED unless marked) | Proposed change |
|---|---|---|---|
| F3 | `W` line 95 | "$2.6B purchase discount": correct rounding, but disagrees with lines 44, 72, 106 | "$2.565B" |
| F4 | `W` line 8 | "how bank shares trade from Monday 11/30, not yet known" contradicts line 93; the same paragraph now carries 17:19 ET facts. Line 2 only partly covers it | "Monday's first day showed no spreading on three tests; the preferred test closes 12/02" |
| F5 | `W` line 105 | "Monday market test ... Close 11/30" still listed as open; its neighbours at 106 and 107 were updated | mark 11/30 done, 12/02 open |
| F6 | `CLAIMS.md` rows C45, C52, C58, C59, C77, C82, C89, C90, C94, C95 | Still say $2.6B, "no such release", "about $0.4B", "both not in the text", "about 12/03", "recalled, not re-read". Line 4 sends the reader there | update those rows or banner the file |
| F7 | `W` lines 95, 99 | Not carried (memo §§ 1 and 3, outside § 4): REGINALD's new about 85% for the 11/27 to 12/02 window (unscored); the 8-K "narrows one arm" of TERRY's pool-sale condition | add one clause each |
| F8 | `W` lines 72, 107 | Not carried (memo § 3): First Citizens "holds put-back rights to the receiver for certain loans within set periods". "No loss-sharing" and "it loses money only if..." read as if no loan can come back to the FDIC (INFERRED reading risk) | add the put-back clause at line 72 |

**§ 4 coverage:** lines 59, 8, 62, 44, 72, 93, 106, 107 applied. Line 95 odds: confirmed by REGINALD, correctly unchanged (its second sentence, Monday's result, is at line 93). Line 75: unchanged, correct. The memo's INFERRED capital-gap mechanism (line 52, about $0.22B) is not carried; § 4 did not ask for it as an addition.
**Removed text:** nothing else that still mattered was dropped, apart from the 12/09 date (line 107).
**Stale-string search:** "$0.4B", "no such release", "not re-read", "recalled": none left in `W`. "$2.6B": line 95 only. "12/03": line 95, and line 106 correctly.

## Plain language (three)

1. Line 93 "none of those three tests is met": the sentence before lists about six conditions without numbers, so a reader cannot tell which three, or that the fourth is the preferred test.
2. Line 93 "while high-yield spreads are still wide": unexplained; say "while risky-company borrowing costs remain elevated" (no level is given in § 4).
3. Lines 72 and 106 "no loss-sharing": say "the FDIC does not agree to share later losses on these assets".

## Not checked

- The 8-K, NR 2026-106, the statute text and any price: no network; checked against the memo only.
- Unchanged sentences, except through the stale-string search and the lines named above.
- `CLAIMS.md` beyond a search of selected rows; the rendered page; TERRY's notes beyond the cited lines.
- REGINALD's T2 definition was spot-checked against its 11/29 report lines 107 to 109; the HY level that counts as "wide" was not traced (UNKNOWN).
