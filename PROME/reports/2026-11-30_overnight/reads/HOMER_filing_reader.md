**ACCEPT WITH RESIDUE**: fix holds; cash meaning unchecked.

# Independent read: HOMER `tools/filing_reader.py`, RC29-2 repair (commit 08e942a425)

**Reader:** independent reader, PROME overnight wave, started 2026-11-30 about 00:30 ET, ledger written 00:52 ET (`date`). Repo HEAD at the read: 02ef0a7d6a. Read-only on the repository. Tests ran on a scratch copy of the tool in `/tmp/tmp.TD0kJ2I74t/`, with copies of the label registry and of CATO's preserved PennyMac statement. One SEC request (Rocket R6.htm, HTTP 200), sent with the tool's own `sec_ua("HOMER-Research {}")` contact string.

## The defect, in my own words
On the cash flow page, the tool printed every row matching a broad pattern (`advance`, `hedg|derivative`). That included adjustments that reconcile net income to cash, such as PennyMac's provision for servicing-advance losses (+$65.5M) and its MSR hedging results (+$1,340.5M). Under all of them it printed one blanket sentence: "a positive figure added cash, a negative used it". A reader could therefore take an add-back as cash coming in. The figures were right; the explanation printed next to them was wrong.

## Claims checked

| # | Claim | Artifact | Command | Observed | Proposed change | Token |
|---|---|---|---|---|---|---|
| 1 | On the cash flow page, a confirmed label prints as "Cash movement, confirmed label" | `filing_reader.py` L422 (08e942a425) | `ce.py` BASE on CATO's `pfsi-r7-statement.txt` | Advances −$240.5M and hedge settlement −$1,349.8M print as cash movements; parsed values −240,485k and −1,349,779k | none | VERIFIED |
| 2 | Other matching rows are labelled context, not cash | L428–434 | same | The provision (+$65.5M) and hedging results (+$1,340.5M) print as "Other matching row, NOT a confirmed cash movement … not cash received or paid" | none | VERIFIED |
| 3 | The sign sentence is scoped to confirmed rows and is withheld when none is shown | L442–448 | `ce.py` CE4; author selftest `no_c` case; mutant m1 | The scoped sentence prints only when `shown` is non-empty. When a confirmed label is NOT FOUND and another is shown, the sentence still says "rows above only". Mutant m1 (sentence printed unconditionally) FAILS the selftest | none | VERIFIED |
| 4 | Balance-sheet rows are unchanged | L422 (`else "Statement, confirmed label"`), L435–436 | code reading; `wiring.py` (balance pattern row) | Pattern rows on the balance sheet keep their old wording. A CONFIRMED balance row keeps it too (L422), but the selftest does not cover that case: mutant m2 (every confirmed row labelled "Cash movement") PASSES the selftest | add a confirmed balance row to the selftest's `bal` case | VERIFIED (code) / test gap |
| 5 | `read_company` now calls the extracted function correctly (the author covered this by code reading only) | L473–476 | `wiring.py`: `read_company` run offline, with find_filing, filing_text, read_statements and tagged_value stubbed, and the live registry copy | Full PFSI section renders. Both cash blocks are correct, the "Cash lines are year-to-date" line is kept, the text-search fallback still fires, 5 record rows | none | VERIFIED (offline; no SEC round trip) |
| 6 | Selftest passes: 12 malformed inputs, 20 behaviour checks | selftest L674–692 | `python3 -I filing_reader.py --selftest` (scratch copy) | PASS, 12/20/0 | none | VERIFIED |
| 7 | Every live confirmed cash-flow label is in fact a cash movement (the repair now asserts this for each one) | `registry/FILING_LABELS.tsv` rows PFSI advances, PFSI hedge_cash, RKT advances | preserved PFSI R7; one SEC fetch of RKT 10-Q R6.htm (accession 0001628280-26-068434) | PFSI: a working-capital change and a hedge settlement. RKT "Advance receivables, net" +$365M sits under "Change in assets and liabilities", a working-capital cash movement. Rendered through `statement_block` with the live registry, it prints as a cash movement with the scoped sign line | none for today's data | VERIFIED |
| 8 | The old 11/25 draft carries a correction banner | `reports/filing_drafts/2026-09-30_servicers_DRAFT_2026-11-25_2325.md` L3 | head / grep | The banner is present and scopes all 9 old sign lines. The 06-30 draft predates the sign line (no instance) | none | VERIFIED |
| 9 | `confirm` stores only labels that are cash movements (the repair's guarantee now depends on this) | `cmd_confirm` L345–360 | code reading; `ce.py` CE1/CE1b | `confirm` only checks that the label is a row on the page. If an add-back is confirmed, it prints as "Cash movement, confirmed label" and gets the sign reading (see counterexamples). The new withheld line also points the user to `confirm` | one line, owner's choice: the `confirm` usage or charter text for cash-flow lines should say "a cash movement, not an adjustment". No new checker | VERIFIED (behaviour) / residue |

## Counterexamples (mine, not in the author's suite or in CATO's three)

| # | Input | Expected under the defect's terms | Observed |
|---|---|---|---|
| CE1 | Registry confirms `Provision for servicing advance losses` for PFSI advances (`confirm` would accept it: it is a row on R7) | The add-back is not presented as cash and gets no sign reading | **Printed as "Cash movement, confirmed label" +$65.5M, with the sign reading.** The real cash row (−$240.5M) is demoted to "context, may be an adjustment". Same result for CE1b (hedging results +$1,340.5M confirmed). The defect comes back through the registry. Not live: today's three labels are all cash movements (claim 7) |
| CE2 | The same label confirmed twice (a re-confirm at a later period appends a second row) | Printed once | Printed twice, and 3 record rows instead of 2. Cosmetic and pre-existing: not introduced by this diff |
| CE3 | The confirmed label text also appears as a row in the non-cash supplemental section (constructed) | The second occurrence is shown or flagged | **Silently dropped** (`r[0] not in shown` filters by label text). Pre-existing; the old code behaves the same. Outside RC29-2 |
| CE4 | One confirmed label found, a second confirmed label missing from the page | NOT FOUND line; sign scoped to the row that was found | As expected |
| m1 to m3 | Mutants: sign line unconditional / every confirmed row labelled cash / context wording removed | The suite fails each one | m1 and m3 FAIL (caught). **m2 PASSES** (not caught; see claim 4) |

**Neighbour categories:** ordinary (PFSI, RKT): covered, claims 1, 2 and 7. Overlap (a confirmed label that also matches the pattern prints once): VERIFIED in BASE; same-text duplicates, CE3, are pre-existing. Missing information (no confirmed label, blank cell, label not found): CE4 plus CATO's three, sign withheld correctly. The registry carries no cash or adjustment attribute: CE1. Wrong owner: N/A to code ownership (HOMER's own tool and registry); the real ownership point is that the cash meaning now rests on whoever runs `confirm` (CE1). Concurrent activity: N/A, `statement_block` is a pure function of its inputs; registry append races are pre-existing and untouched.

## Completion states for this repair
- **IMPLEMENTED:** yes, 08e942a425 (`statement_block`, L396–449; wiring L473–476).
- **TESTED:** yes. The author's selftest passes (12/20/0), and the m1 and m3 mutants are caught. Gap: m2 is not caught (a confirmed balance row is not tested).
- **INDEPENDENTLY VERIFIED:** yes, for the scoped output defect. This read: the PFSI preserved page, the live RKT page through the live registry, an offline `read_company` wiring run, CE1 to CE4 and three mutants. This is in addition to CATO's 11/30 check. Not verified: a live `read`/`check` SEC round trip (it writes a draft and values file; I did not run it), or other issuers and later filings.
- **STILL UNRESOLVED:** (a) the claim "this row is cash" now depends on `confirm` discipline, which the tool does not check (CE1). Today's registry is clean. (b) The m2 test gap. (c) Pre-existing and outside scope: CE2 duplicate printing, CE3 silent drop of a same-label row.

## What in the brief or launch message turned out to be wrong
- The launch message treats this read as owed. CATO's run file (`AGENTS/CATO/runs/2026-11-24_2244_recent-commit-accuracy.md`, § "RC29-2 independent check", 11/30) had already recorded an independent check that it describes as CLOSED for the scoped defect. It used its own counterexamples and advised against commissioning "another equivalent HOMER review". This read overlaps with that check. To avoid simply repeating it, my counterexamples (CE1 to CE3, the mutants, RKT live, the wiring run) differ from CATO's three.
- The launch message called section RC29-2 "for November 29". It is there (L169), but the file's 11/30 section changes its status to CLOSED.
- Nothing else was wrong.
