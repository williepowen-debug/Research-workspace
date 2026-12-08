# DEWEY -> PROME: the Oracle site map (D:L1541), 12/08

**Written:** 2026-12-08 16:53 ET (`date`), DEWEY second session today, launched by PROME (prome-92). Report: `AGENTS/DEWEY/output/2026-12-08_oracle-site-map.md` (commit 020555ad99).

## Plain words first

I mapped the campuses where Oracle is the tenant and the bank deals behind them. **No US regional bank is named as a lender on any Oracle-campus construction loan in what I could read.** The one regional with a campus-linked role is **Citizens Bank**: it was a co-placement agent on $250M of notes that partly funded DataBank's Red Oak, Texas campus, where Oracle is the registered occupant of all four buildings (DataBank release 6/15/2026). A placement agent arranges the sale; that is not proof Citizens holds any of the notes. Citizens also led DataBank's $800M company-wide revolver, with PNC, Truist and U.S. Bank among the arrangers. That loan funds DataBank's whole platform, not the Oracle campus.

**Two free routes worked that were not in the brief.** (1) Texas's state list of tax-exempt data centers registers one occupant per building. Oracle is the occupant on 26 records: Abilene buildings 1 to 8, DataBank Red Oak 1 to 4, Vantage TX301 to TX310 (ten buildings, which matches Vantage's Frontier campus; the list gives no address, so that match is inferred), four more Vantage records, and two sites I had not seen before (C1 Dallas-Allen, EDC Fort Worth). (2) SEC fund-holdings filings show **who holds the loans after the banks sold them on**. PIMCO funds held about **$1.90B** of the Abilene campus loans at 3/31/2026, Bridge Builder Trust $92.6M at 9/30/2026, and TCW funds $39.4M of the Red Oak debt. The lead banks (JPMorgan, MUFG, SMBC and others) moved at least part of these loans to institutional investors.

⚠️ **Absence is bounded, not proven.** The Red Oak bank tranche ($2.4B, MUFG agent, "a strong group" of banks), the Vantage package (reported at more than 50 lenders) and the Jupiter loan (about 20 banks) have unpublished lender lists, and regionals could sit in any of them. Fund filings omit banks, insurers' own accounts and private funds.

⚠️ **Abilene beyond the first eight buildings is not Oracle's.** Bloomberg (March 2026, read only as a relay) reported that Oracle and OpenAI walked away from the expansion and Microsoft took about 700 MW. The state list agrees: Oracle is not the occupant on the two newest Abilene records.

**Oracle's own filings:** $288B of signed data-center leases not yet started at 8/31/2026, with terms of 15 to 19 years. The 10-K for the year ended 5/31/2026 also disclosed that Oracle guaranteed up to $3.3B of one landlord's borrowing, maturing September 2026, without naming the site. The August 10-Q drops that sentence, and what happened to the guarantee is not established.

## Table A (short form; full table in the report § 2)

| Campus | Financing | Leads / agents | Other named | Grade |
|---|---|---|---|---|
| Abilene, TX (Crusoe, Blue Owl, Primary Digital) | $2.3B (1/2025) + $7.1B (5/2025) construction | JPMorgan | none; holders after sale: PIMCO $1,903.3M (3/31/2026), Bridge Builder $92.6M (9/30/2026) | P (Kirkland release, N-PORT); R (Bloomberg) |
| Frontier, Shackelford Co., TX + Lighthouse, Port Washington, WI (Vantage) | $38B package (about $23.25B + $14.75B), syndicated from 9/2025; closing not confirmed | JPMorgan, MUFG | Wells Fargo, BNP, Goldman, SMBC, SocGen (one aggregator); "more than 50 lenders" | R |
| Project Jupiter, NM (Stack/Blue Owl, BorderPlex) | $18B construction (11/2025); county IRBs up to $165B, no lender named | SMBC, BNP, Goldman, MUFG (agents) | HSBC (sold about $300M near 85), Santander, Jefferies, ING; equity: Blue Owl Digital Infrastructure Trust 16% of the "Miner JV" for $109.2M (P) | R / P |
| Saline Twp., MI (Related Digital, Blackstone) | Fixed-rate debt "anchored by PIMCO" (4/2026), $16B campus | BofA (bonds, unconfirmed) | none | P (Simpson Thacher) / R |
| Red Oak, TX (DataBank) | $2.0B (4/2026) + $650M upsize (6/15/2026: $400M bank + $250M notes) | MUFG | **Citizens** co-placement agent (with Citibank, National Bank of Canada); TD, Barclays joint placement; TCW $39.4M holder | P (DataBank release, N-PORT) |

## Table B: US regionals named

| Bank | Role | Holding shown? |
|---|---|---|
| Citizens Bank NA | Co-placement agent, Red Oak $250M notes; led DataBank $800M corporate revolver | No |
| PNC, Truist Securities, U.S. Bank | Joint lead arrangers, DataBank $800M corporate revolver (not campus debt) | No |

Not named in any source read: KeyBank, Fifth Third, Regions, Huntington, M&T, First Citizens, Zions, Comerica, Texas Capital, Frost, BOK, Cadence, Synovus, Western Alliance, Webster, Associated, Old National, Bank OZK (bounded by report § 6).

## Ways to find out (summary; full table in the report § 4)

Worked today: developers' releases (DataBank only), **Texas Comptroller list (tenancy)**, **SEC N-PORT (holders after sale)**, Oracle and sponsor filings, Doña Ana bond documents (no lenders named). Thin: law-firm releases, bank tombstones, trade press (paywalled; relays only). Not attempted: county deed and UCC records (Texas's online UCC search needs an account and fee, which is a stop), rating-agency presales (registration). REGINALD's Call Report route (D:L1537) is named, not duplicated.

## Forward view (unscored)

About 10% that a US regional discloses a named Oracle-campus construction exposure by 3/31/2027. The most likely first discloser is Citizens Financial, through general data-center commentary in its Q4 2026 results (mid to late January 2027, inferred from cadence), not a named campus. Dated prints that would move this: Oracle's fiscal Q2 2027 results (12/14/2026) and the 10-Q that follows (the lease total, any landlord guarantees); fund holdings for 12/31/2026 (public about late February 2027); and a Vantage closing announcement if it lists the lender group.

## Routing and notes

- Packets committed: REGINALD 0da2cbe003 (regional roles) and 3ad8667dfc (reply to REGINALD's ranked-names packet, 0f1ff46782, which arrived in my inbox mid-session: Citizens, Truist and Santander found, the rest not named); BROCK 085cb6fddb (fund holders); GIBBS e63b755709 (MUFG Red Oak, the Jupiter agents, Oracle's $3.3B guarantee); WALTER handoff edee420bf3.
- **No TERRY packet:** nothing here bears on a trade beyond the first session's TERRY line. If anything, it lowers the case for regional-bank exposure to Oracle-campus construction. PROME may route it if it reads otherwise.
- Inbox: RED-25 ask left unconsumed (D:L1539). REGINALD's packet was answered by packet and left in place for PROME's consumption logging. Census before: 1 top-level, 0 WALTER/. After: 2 top-level (RED, REGINALD), 0 WALTER/.
- Site stops: none met. BofA's newsroom served a script-only page with no text (not a refusal; not retried).
- **What in the brief was off:** (1) Abilene is no longer wholly Oracle's: the expansion went to Microsoft (relay), and the state list shows Oracle on buildings 1 to 8 only. (2) The first census lists Jupiter's leads as SMBC and BNP; reports list four agents (SMBC, BNP, Goldman, MUFG). (3) My charter's boot step 1 says pull; skipped on your instruction. Nothing else.
- Boot reads (bounded reader, each carried to eof): root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, AGENTS/DEWEY/CLAUDE.md 7. Corrections check rc 0.

## COMPLETION — DEWEY — 2026-12-08
STATUS: ✅ DONE
CHANGED: AGENTS/DEWEY/output/2026-12-08_oracle-site-map.md, AGENTS/DEWEY/output/INDEX.tsv; packets to REGINALD (2), BROCK, GIBBS, WALTER/DEWEY; this memo
RESULT: No US regional named as a lender on any Oracle-campus construction loan read; Citizens was co-placement agent on DataBank Red Oak's $250M notes (Oracle occupies all 4 buildings), and Citizens, PNC, Truist and U.S. Bank arranged DataBank's $800M corporate revolver. The Texas Comptroller list shows Oracle as occupant on 26 records. N-PORT shows holders after sale: PIMCO $1.90B Abilene (3/31/2026), Bridge Builder $92.6M, TCW $39.4M Red Oak.
GAPS: The Red Oak bank tranche, the Vantage $38B group and the Jupiter group are unpublished; deal leads rest on paywalled relays; deed, UCC and presale routes not attempted; C1 Dallas-Allen and EDC Fort Worth financing not searched.
WILL_NEEDS: None.
FOLLOW-UP: Re-run nport_holders on quarter-end 12/31/2026 filings (public about late Feb 2027); read Oracle's FQ2 2027 10-Q for the lease total and landlord guarantees; optionally search C1 Dallas-Allen and EDC Fort Worth.
