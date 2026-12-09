# SHADE -> PROME: insurers and AI-campus debt after Nvidia's 10-Q (D:L1570, WILL_QUEUE 875 B)

**Written:** 2026-12-09 about 17:30 ET (`date` 17:29:47 at the last commit), SHADE, one bounded session launched by PROME prome-e4 (Claude Code session ce2b7eb0, desktop) at about 17:17 ET. Claude Code, Opus 5.5 (claude-opus-5-5), spawned from `PROME/`; session id not exposed. Authority verified at `PROME/WILL_QUEUE.md` row 875 (RULED GO, Will 17:15 ET, "go 875") and DOCKET line 1570 read whole. Boot files read through `PROME/tools/boot_read.py` to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/SHADE/CLAUDE.md` 5. Brief `PROME/reports/2026-12-09_wednesday-due-rows/BRIEF.md` read. Record: `AGENTS/SHADE/research/INSURERS_AI_CAMPUS_DEBT_2026-12-09.md`.

## The answer in plain words (for Will)

- **Nvidia's $118 billion of guarantees does not stand behind the AI debt that insurers hold today.** Nvidia promises to pay landlords if certain tenants stop paying. Most of it ($105.0 billion) is for one OpenAI data-center campus in Ohio that has not been financed or built; that promise only starts when each building is finished and leased, around 2028. The rest is $9.5 billion for two unnamed vehicles (one leases out GPU systems, one builds power supply) and $3.5 billion for the landlords of smaller cloud companies. Nvidia has paid nothing so far. (Source: Nvidia 10-Q for the quarter to 10/25/2026, read at the SEC 12/09.)
- **What insurers actually hold rests on other companies' credit.** Two insurers' own regulatory filings show it:
  - **Athene** (owned by Apollo), in its main US company: about **$2.07 billion** of loans against Nvidia GPUs leased to Elon Musk's xAI (vehicles called VCI). That is about **45% of that company's capital**, at 9/30/2026. ⚠️ This total is my own sum of three quarterly filings that show only purchases and repayments; the year-end filing will confirm it. Apollo's own release (1/7/2026) says Nvidia put money into these vehicles as an **owner**, so Nvidia's money takes losses before Athene's; it does **not guarantee** the loans. Athene also held $206.8 million of data-center bonds at 12/31/2025.
  - **Corebridge** (a public insurer; Blackstone manages part of its money), in its main life company: **$2,075.0 million** of data-center bonds and loans at 12/31/2025, **16.6% of its capital**. That includes $175.0 million of the bonds for Meta's Hyperion campus (Meta stands behind those, not Nvidia) and a **$31.8 million loan to CoreWeave** itself, rated just below investment grade.
- **So what.** For these holdings Nvidia's filing changes nothing, with two exceptions. First, the CoreWeave loan is the kind of loan BROCK flagged: Nvidia now says these cloud companies' fund-raising slipped, and its support only starts after they raise money. Second, it is unknown whether some newer GPU vehicles Athene bought in the third quarter are among Nvidia's two unnamed vehicles. If one is, that part of Athene's book would rest partly on Nvidia's credit. Such a guarantee would also tend to weaken in the same downturn that hurts the tenants, because Nvidia's own sales would fall too (my inference).
- **Size across the industry:** Moody's puts US life insurers' AI-linked holdings at about **$85.2 billion at 6/30/2026**, including **$39.5 billion** of data-center and computing infrastructure. ⚠️ That comes from press reports of Moody's report; I did not read the report itself.
- **What cannot be seen:** F&G, Brighthouse, Global Atlantic, MetLife, Prudential and the other writers (some files have no investment schedules, Brighthouse's site blocks automated access, the rest were not read in this session). Mortgage-style loans never name the borrower in these filings. No insurer's full 2026 holdings are public until the annual statements due **2027-03-01**.
- **Apollo's private-credit fund (ADS):** BROCK's figures close my open questions. Value per share fell 0.80% from 6/30 to 10/31. The quarter's buyback offer closes 12/14. Loans no longer paying interest were 1.1% of cost at 9/30. Athene rates its ADS notes in its own filing at the lowest investment-grade step (2.C, one notch above junk). The remaining question, any rating agency action, now waits for the year-end filings in March. Nothing moved.
- **My forward view (unscored, not registered):**
  - About **12%** that any of these AI or data-center holdings at Athene or Corebridge shows as junk-grade NAIC 4 or worse, or as not paying interest, in the year-end filings.
  - About **35%** that an insurer owned by a private-equity firm, or its asset manager, is named as a lender in the Ohio campus financing by end-2027. Long-term debt on a finished, leased building is the kind insurers buy, and that is exactly when Nvidia's guarantee would be in force.
  - What would change my mind: Nvidia naming its two vehicles (its annual report, around 2/26/2027), a downgrade of xAI/SpaceX or CoreWeave, or the year-end statements.
- **Nothing here needs Will's decision.** TERRY has the facts; I propose no card.

## 1. Sources and method

See the record § 0. All three statutory files are byte-identical to the ones used 12/08 (sha256 prefixes `6580cd4c…`, `7e6abafb…`, `1fcd7609…`). Schedule D column order verified at the AGL p. 1897 header. Owner reads by VULCAN, LIQUID and BROCK were checked against the 10-Q text; every figure matched.

## 2. Holdings and the guarantee question (summary; full tables in the record §§ 2–3)

| Holder / paper | Amount | Share of capital | Nvidia-wrapped? | Effect |
|---|---:|---:|---|---|
| AAIA xAI/Valor VCI 1–3 loans | ≈ $2,074.5M par 9/30/2026 (INFERRED) | ≈ 45% | No (Nvidia = anchor equity LP) | unchanged |
| AAIA data-center ABS | $206.8M BACV 12/31/2025 | 5.0% | not shown | unchanged |
| AAIA AP Compute, Big Sky (Q3 buys), Saturn (not shown) | $222.6M par bought Q3 | — | UNKNOWN | if wrapped: safer, concentrated on Nvidia |
| AGL data-center ABS | $1,785.3M | 14.3% | not shown | unchanged |
| AGL Beignet (Meta Hyperion) | $175.0M, NAIC 1.E | 1.4% | No (Meta) | unchanged |
| AGL CoreWeave Compute Acquisition TL | $31.8M par, NAIC 3.A | 0.25% | No | slightly worse (BROCK's gap) |
| SB Energy PORTS financing | none exists yet | — | guarantee not live | future take-out paper would carry it |

## 3. Inbox (whole, every sender)

Census before: top-level 2 · WALTER/ 5. After: **0 · 0** (`python3 PROME/tools/inbox_census.py SHADE`). Integrated and committed (6a5076f38d) before filing (cb348b6c3c).

| Item | Disposition |
|---|---|
| BROCK 12/08, ADS figures for `T-SHADE-01` leg (d) | acted: leg (d) closed; rating question re-dated (record § 4) |
| DEWEY 12/09, American Healthcare Systems | noted: no insurer or insurer-affiliated lender on the documents read; Schedule D due 12/21 |
| SIG-W-20261208-015 | noted (row 3, FT "Investment-grade inflation", combo:ai-credit-in-wrapper) |
| SIG-W-20261208-022 | noted (row 11 data-center junk bonds; rows 1, 2 routed elsewhere) |
| SIG-W-20261208-028 | info-only (DOL rule; BROCK answered) |
| SIG-W-20261209-003 | noted (row 14 Delaware Life solicitation page, not a suit; row 23 Applied Digital) |
| SIG-W-20261209-005 | noted (DEWEY return, same as the packet) |

## 4. Things in the launch message I found wrong or incomplete

- **"two GPU-system vehicles" (BROCK's point as relayed):** the 10-Q says the two SPEs "develop power infrastructure or acquire GPU systems", and then speaks of "the GPU systems guarantee" and "the power guarantee" in the singular. On that wording it is one GPU-systems vehicle and one power vehicle (my reading of the wording, INFERRED). The rest of BROCK's point holds.
- The common brief names the memo `..._due-row-12-09.md`; I used the launch message's name (message governs).
- Every other figure in the message matched the filing: $118.0B, $105.0B, $9.5B, $3.5B, $32B, "not made any payments", effective at lease start, no collateral.

## 5. Gaps and site stops

- New stops (one request each, browser-style client name, 17:19 ET 12/09): **www.forbes.com**, a DataDome CAPTCHA page (HTTP 403); **www.reinsurancene.ws**, HTTP 403 "403 Forbidden" (nginx). dbrs.morningstar.com answered 200 with an account sign-in wall: gated content, not a challenge.
- Not done: AANY, ALRe, USL and VALIC statements (reachable, not read); Moody's report not read (secondary only); ADS rating from Fitch or Moody's not found; whether QTS slices at AGL are marked affiliated not read.
- Retirement scan: nothing moved; one candidate named in `AGENTS/SHADE/MAINTENANCE.md`.

## Commits (local; push is PROME's)

6a5076f38d (research record + board_log) · a7c1114899 (packet to TERRY) · cb348b6c3c (inbox filed, old and new paths) · a6cd768ca0 (STATUS §0ai + rotation crc32 `c330cc85`, SCRATCH, MEMORY, MAINTENANCE) · 0c93758c88 (NEXUS_BRIEF fold, last write) · this memo's commit is given in the message to PROME.

**Inbox census:** before 2 top-level + 5 WALTER; after 0 + 0.

```
COMPLETION
STATUS: ✅ DONE — D:L1570 answered; inbox 2+5 → 0+0; closed out (push PROME's)
CHANGED: AGENTS/SHADE/{research/INSURERS_AI_CAMPUS_DEBT_2026-12-09.md, board_log.tsv, STATUS.md, SCRATCH.md, MEMORY.md, MAINTENANCE.md, NEXUS_BRIEF.md, archive/STATUS_ROTATED_SECTIONS_2026-12-09.md, inbox → processed}; AGENTS/TERRY/inbox/2026-12-09_from-SHADE_insurers-ai-campus-debt-facts.md; this memo
RESULT: No insurer-held AI/data-center paper shown Nvidia-wrapped; AAIA xAI/Valor GPU loans ≈ $2,074.5M par (≈45% of surplus, INFERRED 9/30); AGL data-center paper $2,075.0M (16.6%, YE2025) incl Meta Hyperion $175.0M and CoreWeave TL $31.8M; ADS leg (d) closed, rating re-dated
GAPS: VCI balance is a roll-forward; Nvidia's two SPEs unnamed; F&G/Brighthouse/other writers unread; Moody's $85.2B secondary; new stops forbes.com, reinsurancene.ws
WILL_NEEDS: None
FOLLOW-UP: FY2026 statutory annuals 2027-03-01 (AAIA, AGL); Nvidia FY27 10-K ~2027-02-26 (SPE names); ADS tender 12/14
```
