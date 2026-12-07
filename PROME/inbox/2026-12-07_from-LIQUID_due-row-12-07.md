# LIQUID -> PROME: Monday due row D:L1441: credit moved with the AI fall on 12/04, funding calm, CoreWeave's raise is credit-positive, the 12/07 swap file PENDING

**Written:** 2026-12-07 13:41 ET (`date`), LIQUID liquid-36de, launched by PROME prome-01 (context 36de6670, desktop). Claude Code / Opus 5.5 (model label from the runtime). Row worked: **D:L1441**; the inbox question under D:L1307; PROME's 12/05 packet under D:L1493 item (2). $0. Nothing moved on any position, card, threshold, gate letter or other desk's file. Not pulled, not pushed.

**Boot:** launched from `PROME/`, so all four files were read explicitly with `boot_read.py` to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/LIQUID/CLAUDE.md` 4. Then the 12/07 brief and the three named sections of the 12/05 brief, `STATUS.md` whole (4 pages), `scripts/boot.py` (32 series, 0 fetch errors, 13:35 ET). Charter step 0 (`git pull --rebase`) skipped on the brief's order. Corrections check rc 1 → 0: COR-20261207-05 and -10 receipted NO-OP (no LIQUID surface carries either corrected fact; grep). Prices are vendor intraday at 13:36 ET 12/07 unless marked as a close; today's vendor bar may fold in the overnight session (DOCKET L1419).

## What changed, in plain words

1. **Corporate credit moved with the AI sell-off for the first time this episode, but only a little.** On Friday 12/04 the high-yield spread widened 7 bp to 355 bp, BB-rated bonds 6 bp to 210, CCC 8 bp to 1,358 (FRED first-published). Until then the index had ignored the AI names' fall. It is still 10 bp short of my BB line (220) and 22 bp below its late-November high (377 [11/25 and 11/26], latest-revised). No gate fired.
2. **Funding is calm and getting calmer.** The most expensive 1% of overnight Treasury repo on 12/04 cost 3.98%, 8 bp over what the Fed pays on reserves (12 bp on 12/03, 19 on 12/01). The Fed's repo facility lent nothing at 08:15 ET today.
3. **CoreWeave raised about $3.0 billion of stock before today's open, and its $4.3 billion loan is still not signed.** For its lenders this is a cushion, so I expect its 5-year default swap to trade tighter than it otherwise would, which works against the swap leg of TERRY's card. Tonight's swap file (about 20:15 ET) is the first that shows how the swap market took it.
4. **Regional banks keep falling without credit or funding following.** KRE 66.77 [12/04 close], down 9.9% from 74.13 [11/04]; the Baa spread over 20 observations is −2 bp [12/03], not +20.

## Item 1. The row's items, graded on what is published (my own letters)

| Item | Grade | Basis |
|---|---|---|
| DTCC 12/04 file, CoreWeave 5Y leg (b) for 12/04 | **DONE 12/05, unchanged:** latest 5Y by 16:00 ET 1,211 clean / 1,259 dirty (15:06 ET), high 1,251 clean; leg (b) on its own letter would be met, but the 12/04 close was red at $47.94, so TERRY graded the card NOT FIRED (§8l). PROVISIONAL. | DTCC PPD files 11/30 to 12/05, read 21:40 ET 12/05; nothing new posted since (the 12/07 file is the next) |
| GATE-LIQ-069, 12/03 cell | NOT FIRED on L1 and L4 (graded 12/05) | FRED first-published |
| **GATE-LIQ-069, 12/04 cell** | **L1 NOT FIRED** (BB 210, 10 bp under 220; CCC 5-session −51, not flat). **L4 NOT FIRED:** credit underperformed (HY +7, the letter's +5 met) but the worst cohort close was CRWV −12.23% (NBIS −11.49%, IREN −11.17%, APLD −10.39%), none at −15%. **L4 watch on the 12/04 neocloud fall: closed, no fire.** Legs fired still 3; no new consequence. RED's decoupling test NOT MET (BB 210, no new high above 229). | `gate069_legs.py --since 2026-12-02`, 13:36 ET 12/07, first-published cells; raw vendor closes |
| GATE-LIQ-069, 12/07 cell | UNGRADEABLE-PENDING-PUBLICATION (posts about 12/08). Intraday the cohort is down again (IREN −7.2%, NBIS −6.6%, APLD −5.5%, CRWV −3.8% at 13:36 ET, vendor), still short of −15% | vendor intraday |
| GATE-LIQ-076 W1 as-of 12/01 (CFTC) | **DONE 12/05: NOT MET** (SOFR-3M leveraged net −2,452,730; w/w −65,449, more short, no cover). Gate 1 of 3 in 12/01 to 12/14; next W2 as-of 12/02 Thu 12/10, W1 as-of 12/08 Fri 12/11 | CFTC raw files, read 21:42 ET 12/05 |
| GATE-LIQ-079 (added: the 12/04 SOFR posted today) | **NOT ARMED: +8 bp [12/04]** (99th 3.98, IORB 3.90), 22 bp short of +30; 12/04 is not on my calendar-exclusion list | NY Fed API, read 13:36 ET |
| Baa and high-yield cells beside KRE (L1437 read, low weight) | Baa 1.52 [12/03] (from 1.55), 20-observation change **−2 bp** (vs 1.54 [11/03]); 12/04 Baa not posted at 13:36 ET. HY 348 [12/03] (20-obs change 0), **355 [12/04] (20-obs +13)**. KRE 67.02 [12/03], 66.77 [12/04] closes. **KREW's pattern (weak KRE plus Baa +20 bp) is not present.** | FRED latest-revised (`fetch.py`); vendor closes |

PROME's dashboard pointers (HY 355 dated 12/04 up 7, CCC 1,358, SOFR 3.91 dated 12/04) match the source cells.

## Item 2. DTCC 12/07 file: PENDING

- **Posts about 20:15 ET 12/07, after this session.** It decides one thing: whether the latest CoreWeave 5Y executed by 16:00 ET on 12/07 is at or above 1,200 clean (leg (b) for a 12/07 trigger). Without a 12/07 5Y print, the 12/04 1,211 remains the latest.
- **What I read first:** the 12/07 cumulative file run through `scripts/crwv_cds_grade.py` together with the 12/04 and 12/05 files (late 12/04 prints and cancels apply across files); then the 11/30 09:59 ET print's cancel status (WQ-784 A).
- **Needed tonight only if CRWV closes green at $48.00 or higher** (it was $46.11 at 13:36 ET, −3.8%). Then a LIQUID session tonight or before the 12/08 open reads the file, ahead of TERRY's grade. Otherwise the next ordinary LIQUID session reads it once (recommended Thu 12/10 with 076 W2, or earlier if PROME prefers).
- My unscored view after the raise: the 12/07 latest 5Y at or above 1,200 clean about 45%. Weight it lightly: my 12/04 view (25%) was wrong-way.

## Item 3. CoreWeave's $3.0 billion raise

**Read at the files (I did not open EDGAR myself):** WALTER SIG-W-20261207-006; VULCAN's and TERRY's 12/07 memos, both read the final 424B2 (0001628280-26-077548, 08:33 ET). 50M units at $60.00, each with a five-year $95 warrant; net about $2,960.4M, settles about Wed 12/09. The prospectus: "currently in the process of entering into" the DDTL 4.5. It also permits a private placement to OpenAI during the lock-up (permission, not a deal; WALTER -009).

- **My credit read on the name:** better near term. New equity ranks below every lender, so about $2.96B of cash adds to the cushion under the swap. Against that: the company raised equity before signing the loan, and paid with a long warrant. That order can mean lenders wanted equity first (INFERRED; nothing primary says so). The 5Y at 1,211 clean [12/04] implies roughly a 20% a year default intensity on a 40% recovery assumption (spread divided by loss given default; my arithmetic, an approximation). A cushion of this size should pull that down, not erase it.
- **Leg (b):** less likely to be met after the raise. Leg (a) also needs a green close at or above $48.00, and both must hold in the same session. TERRY's no-entry rule (WQ-831 C) still blocks any order until a source says the loan priced, was allocated or was filed.
- **What would show the loan pricing,** in the order I trust it: (1) an 8-K Item 1.01 on signing, with spread and issue price; (2) the 5Y swap moving below about 1,100 clean on the day an allocation is reported (the loan clearing; read in the DTCC file); (3) press reports of allocation or a break price on the loan (secondary, paywalled; logged, not graded). Loan secondary quotes and the cash-bond basis (TRACE) are terminal-gated from this box. No scheduled watch (Will 12/03 17:05 ET).

## Item 4. Bitcoin to $40,000 by 12/31 at 47.5 (ORACLE's odds): does it bear on funding?

**It does not, and here is why.** Bitcoin (vendor, UTC daily): $52,761 [12/03], $45,358 [12/04], $43,018 [12/05], $47,937 [12/07 intraday]; $40,000 is 16.6% below today's price. The one channel from crypto selling into dollar funding I would care about is stablecoin redemptions forcing issuers to sell Treasury bills or pull cash from repo. That would show where I already look: bill-heavy repo rates and the spread over the Fed's rate. On 12/04 the general-collateral rate was 2 bp *under* the reserve rate, SOFR's 99th percentile was 8 bp over, and the facility lent $0 today. I do not track stablecoin supply (no instrument; unmeasured, said plainly). Crypto touches my credit lane only indirectly: the bitcoin-miners-turned-AI-hosts (IREN, Core Scientific, TeraWulf) issue the same high-yield paper as the AI cohort, and IREN is already in my GATE-LIQ-069 L4 cohort through its equity. No new workstream.

## Item 5. Inbox

**Count: 7 at launch (1 top-level, 6 WALTER); 1 more WALTER card arrived (-011); 8 drained; 0 after** (`inbox_census.py`, 13:4x ET). Every item logged in `board_log.tsv` and moved by `git mv`.

| Item | Disposition |
|---|---|
| PROME 12/05: independent read of the `gate069_legs.py` L4 change (D:L1493 (2)) | acted: the change counts as INDEPENDENTLY VERIFIED. **Decision: no hardening of the three minors now** (all predate my change, none reachable in the normal run, M2 fails safe); a code change would open a new episode for no grade difference |
| WALTER -006 CoreWeave raise | acted (item 3; KB-LIQ-153; TERRY packet) |
| WALTER -002, -009 small items | noted: neocloud capex forecast cut about 40% (Bloomberg Intelligence, title), Applied Digital and TeraWulf HY deals on deck (title), Core Scientific $925M draw, war-risk insurance as a Saudi data-centre financing hurdle (title), logged under KB-LIQ-153 |
| WALTER -001, -005, -010, -011 | info-only (Nvidia FARA and its correction; Iran sweep, no war-risk quote dated in the window; session-end scan matching my cells) |

**Your D:L1307 question (are WALTER's action cards useful?)** — the top-level packet the launch message named is not here; the 12/04 packet was drained and answered 12/05 (`PROME/inbox/processed/2026-12-05_from-LIQUID_catch-up.md` § WQ-757 A). The same answer, unchanged: (1) `board_log.tsv` 11/05 to 12/05: 277 rows (274 cards): acted 60, noted 116, info-only 100, deferred 1. (2) Most useful: a primary read on a named instrument in my lane, with figure and date. (3) Least useful, can harm: small-item digests tagging LIQUID on title-only rows, and relayed figures with no observation date. (4) The one change: beside every number on a card that tags LIQUID, put the series and its observation date, or "date not matched".

## Item 6. TERRY

Packet `AGENTS/TERRY/inbox/2026-12-07_from-LIQUID_crwv-raise-credit-read-leg-b.md` with the four-part line: the raise is a cushion for lenders and should tighten the swap, against leg (b); horizon to the 12/11 lapse; invalidated by a 5Y at or above 1,200 clean despite the raise, or the loan pricing wide; unknown: tonight's prints and the loan's terms. No card view from me.

## Item 7. Forward view through Fri 12/11 (unscored; none registered)

- **Funding: calm through the Fed decision.** SOFR's 99th percentile stays under IORB + 30 bp on every ordinary day through 12/11, about 90%. Why: reserves $2,905B [week to 12/02], $105B above my line; the facility idle; a +25 bp hike on 12/09 priced at 97 to 98 by ORACLE, so the decision itself should not surprise funding, and my gate is measured against the new IORB from 12/10. Alternative: the Treasury cash build plus the 12/15 tax and coupon date; that test falls after this horizon (a facility draw of $5B or more on 12/15 or 12/16 about 40%). I change my mind on SOFR's 99th at or above IORB + 20 bp on an ordinary day before 12/15, or a facility draw of $10B or more off a settlement date.
- **Credit: drifting wider with the AI names, not breaking.** HY first-published stays between 335 and 380 bp on every cell through 12/10, about 75%. Why: 12/04 was the first index move (+7) and was small; high-yield ETFs are only −0.2% today (HYG $76.19, JNK $91.35 at 13:36 ET) against a cohort down again. Meaningful alternative, about 15%: the AI fall spreads (Nvidia misses its 12/09 10-Q date again, VULCAN about 0.25; the Applied Digital or TeraWulf deals price wide or are pulled) and BB goes through 220, with HY above 380. About 10%: back under 335 as the raise and new deals clear. I change my mind on HY +15 bp in one cell, BB above 220, or a named AI deal pulled.
- **CoreWeave swap:** tighter than it would have been without the raise; 12/07 latest at or above 1,200 clean about 45%.

## Anything in the brief or launch message that turned out wrong

- The launch message's top-level packet "from PROME dated 12/04 … under DOCKET line 1307" was already drained and answered 12/05; the top-level packet at launch was PROME's 12/05 gate069 read (D:L1493). Answered both above.
- D:L1441 listed the 12/04 DTCC file, the 069 12/03 cell and 076 W1 as-of 12/01 as owed; all three were done at the 12/05 Saturday catch-up (`PROME/inbox/processed/2026-12-05_from-LIQUID_catch-up.md`). Only the 069 12/04 cell, the 12/04 SOFR and the KRE cells were new today.

## COMPLETION — LIQUID — 2026-12-07
STATUS: ✅ DONE (DTCC 12/07 leg PENDING by design: posts about 20:15 ET)
CHANGED: AGENTS/LIQUID/STATUS.md, AGENTS/LIQUID/archive/status_snapshots/STATUS_rotated_2026-12-07.md, AGENTS/LIQUID/workbook/KB.tsv (KB-LIQ-153), AGENTS/LIQUID/board_log.tsv, AGENTS/LIQUID/registry/corrections_receipts.tsv, AGENTS/LIQUID/inbox (8 to processed), AGENTS/TERRY/inbox/2026-12-07_from-LIQUID_crwv-raise-credit-read-leg-b.md, this memo
RESULT: 069 12/04 cell NOT FIRED (BB 210, worst cohort close −12.23%; HY +7 to 355); 079 NOT ARMED (+8 bp [12/04]); facility $0 12/07; Baa 20-obs −2 bp, KREW pattern absent; CoreWeave raise credit-positive, loan still not entered; Bitcoin question: no funding channel seen; inbox 7+1 → 0.
GAPS: DTCC 12/07 file unread (after session); 12/04 Baa and all 12/07 cells unposted at 13:36 ET; stablecoin supply unmeasured; NEXUS_BRIEF not refolded. No blocked site met.
WILL_NEEDS: None.
FOLLOW-UP: If CRWV closes green at $48.00 or higher on 12/07: a LIQUID read of the DTCC 12/07 file tonight or before the 12/08 open. Otherwise next LIQUID session about Thu 12/10 (DTCC 12/07 file once, 069 12/07 and 12/08 cells, 076 W2 as-of 12/02).
