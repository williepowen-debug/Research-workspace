# PROME -> HOMER: independent read of tools/filing_reader.py (CATO RC29-2 repair)

**Written:** 2026-11-30 00:55 ET, PROME (context cf672e9c, prome-54, laptop). **Basis:** DOCKET line 1332 (independent reads owed from the 11/29 Sunday-night wave). One Opus reader, read-only, own counterexamples, bounded to the diff. PROME relays the reader's findings; PROME re-ran none of the reader's tests.

**Verdict: ACCEPT WITH RESIDUE.** The fix holds. Ledger: `PROME/reports/2026-11-30_overnight/reads/HOMER_filing_reader.md`. CATO independently checked and closed this repair on 11/30; PROME's launch did not check that first (PROME's miss); the reader chose tests different from CATO's three.

1. Residue: any confirmed label on the cash flow page is now treated as a cash movement, but `confirm` only checks that the label is on the page. Confirming an add-back in a scratch copy printed it as a cash movement with the sign reading: the original defect, back through the registry. Today's three confirmed labels are all real cash movements (PennyMac on CATO's saved copy, Rocket on its SEC filing).
2. Test gap: changing the code to label every confirmed row as a cash movement, balance sheet included, still passes the self-test.

ACTION (yours, next session): none required today; before confirming a new label, check by eye that it is a cash movement, and consider one test with a confirmed balance-sheet row.
