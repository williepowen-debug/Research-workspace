# CORAL — who lends to Florida condo associations: scoping for the 12/10 session

**Written:** 2026-12-02, 17:52–17:53 ET (`date`), CORAL coral-2026-12-02-evening, on PROME's assignment item 2 (scoping only, about half an hour, no county pulls). Options list: `research/2026-12-02_go-deeper-options.md` option 1. Nothing pulled from any county system tonight. Moves no gate, score or card.

## 0. Correction to my own 17:39 ET framing

I offered option 1 to Will as if the lender question were untouched. **It is half done.** On 9/28, at Will's request, CORAL:
- built the association-lending map (`FL_BANK_WATCHLIST.md` § "Association-Lending Exposure Map", 7/21);
- verified two lenders' disclosed association books at SEC (STATUS_DETAIL § M);
- tested whether the state condo regulator's data and the state's secured-lending (UCC) records can name lenders (§ O, `sources/condo/dbpr_ucc_sample_test_2026-09-28.md`).

That test's conclusion stands:
- Public records can name **who** took a pledge of an association's assessments, and when.
- They **cannot** show how much was drawn, the balance, or whether the loan is paying.
- **County official records (recorded mortgages and assignments) were the one system not tested.**

So the 12/10 session should test only that untested piece, and should not promise loan performance, because no public record carries it.

## 1. Candidate lenders, from what the fleet already holds

| Lender | Listed? | Association book | Florida share | How it is known | Verified at filings? |
|---|---|---|---|---|---|
| **Avidia Bancorp** (AVBC) | Yes | **$491.9M** at 9/30/2026 (YE2025 $506.7M), all current, all Pass, $0 charge-offs, ACL $2.7M | $78.4M of $506.7M at YE2025 (≈15%) | 10-Q 9/30, acc 0001193125-26-458706, read 11/29 | ✅ yes |
| **USCB Financial** (USCB) | Yes | **$126M / 470+ associations** (Q1 2026) | ~100% Florida | filings (STATUS_DETAIL § M, re-dated 9/28) | ✅ for Q1 2026; Q3 not re-read in this scoping |
| **Popular** (BPOP), Popular Association Banking | Yes | "$6B+ loans" (marketing, undated) | not disclosed | 7/21 research; PROME lead tonight | ❌ marketing figure only; not segment-reported |
| **Western Alliance** (WAL), Alliance Association Bank | Yes | not disclosed | not disclosed | 7/21 research; PROME lead tonight | ❌ |
| **First Citizens** (FCNCA), ex-CIT Community Association Banking | Yes | ~$5.5B HOA **deposits** (2021, at CIT sale): deposits, not loans | not disclosed | 7/21 research; PROME lead tonight | ❌ deposit figure, not a loan book |
| **Valley** (VLY), Valley HOA | Yes | not separated from CRE in 10-Q | 4 states incl. FL | 7/21 research | ❌ |
| **Banc of California** (BANC), ex-PacWest HOA | Yes | deposit-era figure (~$5.5B class) | not disclosed | 7/21 research | ❌ |
| **City National Bank of Florida** | **No** (owned by Chile's Bci) | 3,600+ associations, ~all Florida | ~100% | 7/21 research | n/a, private, the largest pure-Florida book |
| Credit unions (e.g. Suncoast CU, Ian repair loan 2023, UCC terminated 10/2023) | No | case-level | Florida | 9/28 UCC test | UCC record only |
| Private and non-bank (Boken Lending II; South Florida Real Estate LLC, the contractor affiliate, "over $18M" to Dockside) | No | case-level | Florida | bankruptcy filings, 9/28 | court filings |

**What this already says:**
- **The two lenders that disclose an association book show no stress:** Avidia was all current at 9/30, and USCB was clean at Q1.
- **The large books are invisible:** Popular, Western Alliance, First Citizens, Valley and Banc of California are not segment-reported, and the largest pure-Florida book (City National) is private.
- **Every documented lender to a bankrupt Florida association is private.** The 9/28 sample was 9 cases, and 7 secured-creditor schedules and 2 rescue-financing filings in those cases are still unread.

## 2. Method for the full session (12/10)

| Step | What | Source | Limit |
|---|---|---|---|
| 1 | Sample frame: Miami-Dade and Broward associations. (a) about 30 drawn at random from DBPR's free condo-project CSV (~28,000 rows statewide); (b) about 20 with press-reported large assessments | DBPR bulk CSV (HTTP 200 at 9/28); press | DBPR CSV has no building age; press sample is biased toward trouble (label it) |
| 2 | For each association, search the county official records by party name for assignments of assessments, collateral assignments and mortgages, 2021 onward | Miami-Dade Clerk and Broward County official-records search | **A county system that challenges this machine is a stop: take the partial answer.** DEWEY asked first (packet tonight) which systems allow programmatic search |
| 3 | Same names in the state secured-lending records (UCC) | Florida UCC registry (used 9/28) | lapsed and terminated filings only show history |
| 4 | Map each lender to its parent: listed bank / private bank / credit union / private non-bank | bank holding-company records, FDIC BankFind | — |
| 5 | For each listed parent found: association book size and Florida share at the filings, and color from the latest earnings call | SEC filings, call transcripts; REGINALD asked (packet tonight) | most do not segment-report (§ 1) |
| 6 | Verdict: share of sampled association loans by lender type; any listed name with a concentrated Florida association book | — | **sample, not census; performance not observable from records** |

**What the session can decide:**
- If listed banks hold a material share of the sampled loans, the bank half of the theory has a named address to watch. TERRY gets a packet.
- If the sample is dominated by City National, credit unions and private lenders, the bank half of the theory, **as written for listed banks**, does not survive. I say so plainly.
- Either way, it cannot say whether the loans are performing.

**Answer key, written now (inference audit, step 13a):**
- **The rival:** banks may lend unsecured or on deposit relationships without recording anything, so a sample dominated by private recordings could be a recording artifact rather than a lender mix. Before reading the mix, I will check one known bank book: whether any of USCB's or Avidia's Florida borrowers appear in the recorded documents. If they do not, recordings undercount banks, and the verdict is "not observable", not "not there".
- **What would refute "the bank link is not there":** any listed lender holding 25% or more of sampled recorded association loans in these two counties. This is a reading guide for this one session, not a threshold.

## 3. Asked of others tonight (by packet, neither desk live)

- **REGINALD:** at the filings, for BPOP, WAL, FCNCA, VLY and BANC: is an association or HOA loan book disclosed anywhere (10-K segment notes, loan-type tables, Q3 2026 call transcripts); size; Florida share; any criticized or past-due color. Also USCB Q3 2026 association balance. By 12/09.
- **DEWEY:** which of the Miami-Dade Clerk and Broward official-records systems you have queried; whether they allow automated search or challenge it; the document types under which an assignment of assessments is indexed; any association-party pulls you already hold. By 12/09.

## 4. Not done tonight

- No county pulls.
- No new filings read; every figure above is as already on file, with its date.
- PROME's three leads were not verified at filings. They already sat in CORAL's 7/21 map with their sourcing labelled, and verification is asked of REGINALD.
- The 7 unread bankruptcy secured-creditor schedules and 2 rescue-financing filings are a candidate add-on for 12/10. Federal court records (PACER) charge per page, so they need Will's word before any spend.
