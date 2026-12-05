# Independent companion re-review after a correction banner: SIG-W-20260619-008

- Date: 2026-12-05 18:03:54 UTC (from `date -u` in the same command as the checks).
- Reviewer: independent Sonnet reader, read-only except this file.
- SOURCE now: 40,323 bytes, sha256 ad00d90c004232d9d2e85bd202747afcab721131658ff7ffbff193c149e8554d.
- COMPANION now: 21,889 bytes, sha256 5d0b19d81e41aaa5e99672cdc95c4e747e91732a394b09b5713dcf5e7ed30d2d (matches the expected hash).
- Old SOURCE (da022adb69~1) sha256 17e64d21e944e628139719841335f18e059bb3d1c652a7d93b3998d90274ddd9: confirmed.

| Check | Evidence quoted | Result |
|---|---|---|
| 1. Byte identity | `git show da022adb69~1:<path> | sha256sum` gave 17e64d21…ddd9; companion sha256sum gave 5d0b19d8…0d2d. | SUPPORTED |
| 2. Scope of change | `git diff --numstat` shows 2 added, 0 deleted. The diff is one hunk after the closing `---` of the front matter (old line 20): a blank line plus the banner line. I copied the current file to a scratch copy with `sed '22,23d'` (the banner line and the blank line after it) and its sha256 was 17e64d21…ddd9, the old hash. | SUPPORTED: banner only, no other byte changed |
| 3a. "9–11 bps" for five banks | Line 42 (wrapper to REGINALD): "Five FL-exposed regionals (SSB/SBCF/BKU/VLY/AMTB) Q1 2026: NCOs **9–11 bps**". Line 70 (summary): "…Amerant show benign-to-improving net charge-offs (9–11 bps)". Line 78 (finding 3): "net charge-offs 9–11 bps". Line 127 (verdict): "net charge-offs remain at multi-decade lows (9–11 bps)". | SUPPORTED: all four places exist |
| 3b. SouthState 9, Seacoast 11 | Line 117: "net charge-offs just **9 bps**". Line 119: "net charge-offs **11 bps**". | SUPPORTED |
| 3c. BankUnited | Line 121: "net charge-offs ($36.1M, an elevated ~37 bps trailing 12-month)". | SUPPORTED |
| 3d. Amerant | Line 125: "(net charge-offs 0.45% of average loans)". | SUPPORTED |
| 3e. Valley | Line 123 has no charge-off, NCO or bps figure (only NIM, ACL/loans, non-accrual, CRE concentration). | SUPPORTED |
| 3f. VERIFIED-PRIMARY scope | Line 168: "the three source-pass discrepancies, now resolved against primary sources". Line 176: "the remaining claims should still be mapped to primary sources (AOUSC F-2 tables, the other bank releases, OIR/FHCF filings, BLS CPI release, EIA STEO)". The front matter (line 16) still carries VERIFIED-PRIMARY for the whole packet. | SUPPORTED (see overstatement note: line 176 also says the bank and Citizens figures are "now tied to primary sources", so the open items are the rest of the document, not every claim) |
| 3g. Does the banner overstate? | It gives no replacement figure and says "no filing was re-read". One soft step: "the 'not yet in the prints' judgement loses that support". The source also rests that judgement on other evidence (BankUnited NPLs −26%, stable deposits, etc.), so only the NCO-range support is lost, not all of it. It does hand the re-grade to the owners, which limits the harm. | PARTLY: nothing false, one phrase reads slightly wider than the NCO range it concerns |
| 4. Companion carries both points | Line 13: "**Do not reproduce the wrapper's five-bank “9–11bp NCO” all-clear.** Its own bank paragraphs give SSB9bp and SBCF11bp, but BKU about37bp trailing12months and AMTB0.45% of average loans; VLY has no corresponding NCO rate in its paragraph… flags an internal inconsistency, not a newly verified replacement series." Line 15: "Despite frontmatter VERIFIED-PRIMARY… claims beyond the three specifically resolved discrepancies still need primary mapping… No blanket primary-verification claim follows." | SUPPORTED: both points present, in the same terms as the banner |
| 5a. Opening sentence | Companion line 3: "Original BOARD remains canonical and unchanged." The original is no longer unchanged: it has a 2-line banner (commit da022adb69). Line 5 says line references "apply only to the exact hash registered by the check", which is the correct safeguard. | The word "unchanged" is now wrong. The hash caveat is still right. |
| 5b. Line shift | The banner sits at new lines 22–23, so every source line from old 22 onward is 2 lines later. The companion's references ("source 1–30", "33–53", "64–142", "119–125", "166–174", "143–174") are old numbering. Lines 1–21 (front matter) are unshifted. Reading the new file at those numbers lands 2 lines early (e.g. old 166–174 is new 168–176). | Shifted by 2 for all references past the front matter |

Conditions:
- The companion's opening sentence should drop or qualify "unchanged" (for example: "carries a correction banner added 2026-12-05; the text below is of the pre-banner bytes"), and the line references should either be noted as pre-banner numbering (+2 in the current file) or be renumbered.
- A reader using the companion alone loses nothing: both banner points already appear in it, so no obligation or caveat is missing.

VERDICT: PASS — companion may substitute for the bannered source

---

WALTER approval (2026-12-05T18:05:20Z, walter-97, on the independent Sonnet reader's PASS above; bounded re-review after the correction banner of commit da022adb69, `SIG-W-20261205-005`). The source changed by the two banner lines only (reader's checks 1 and 2); the companion is byte-identical to the one bound on 2026-11-17. The reader's two conditions are recorded here and NOT applied to the companion, by WALTER's choice: (a) the companion's opening words "remains canonical and unchanged" predate the banner; the card's substance is unchanged and it now carries a 2-line correction banner after its front matter; (b) the companion's source line references are pre-banner numbers; add 2 for every line after the front matter in the current file. Reason for not editing: the companion is slated for archive under WILL_QUEUE row 850 (ruled A 2026-12-05) once the read-cap script no longer needs it, a companion edit would need its own review, and both banner points are already in the companion (its lines 13 and 15). The next re-review date stays **2027-05-17**: a bounded review does not extend it. Any further byte change to the source or the companion invalidates this approval; the checker enforces that.

Verdict: APPROVED
