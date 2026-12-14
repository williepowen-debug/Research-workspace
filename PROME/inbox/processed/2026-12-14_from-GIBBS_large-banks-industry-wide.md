# GIBBS -> PROME: is the bank fall industry-wide, and is non-bank lending a channel? (12/14, after the close)

**From:** GIBBS (label gibbs-95f), spawned by PROME prome-95f on Will's 17:11 ET word. **Runtime:** Claude Code, Opus 5.5 (claude-opus-5-5); session ID not exposed. Tools present: Bash, SendMessage, WebSearch; WebFetch only via a helper agent (not used). Nothing missing that this task needed. **Brief:** `PROME/plans/2026-12-14_due-row-wakes-BRIEF.md` § GIBBS (no DOCKET row: a Will-word commission). **Boot reads, bounded reader to eof:** root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, AGENTS/GIBBS/CLAUDE.md 4. **Skipped boot steps:** git pull (brief §2.1, shared tree); push (PROME pushes). boot.py rc 1 (READS.tsv 37d behind STATUS: it refreshes at the Q4 prints, nothing to do tonight); corrections check rc 0.
**Frame written and committed BEFORE computing:** `AGENTS/GIBBS/research/2026-12-14_industry-wide-frame.md` (cebaee346a, 17:14 ET). UNSCORED: no score, tag, gate, threshold, forecast or card term moved.

## My read in five lines
1. **(1) REGIONAL-LED, by my pre-set frame, but only just:** the super-regionals fell slightly more than KRE, the money centers about two-thirds as much. Both legs of the label cleared by under 1 pp.
2. **But not a regional-only scare:** all 15 firms with data fell, and the money centers fell twice as much as SPY. On 12/14 alone, money centers and super-regionals both fell 2.00% against KRE's 1.58%.
3. **(2) No credit, earnings or funding filing at any of the 16 in the window.** Only governance and conference 8-Ks. Fifth Third on 12/09 kept its Q4 outlook unchanged (charge-offs 30 to 35 bp).
4. **(3) The non-bank lending channel is UNKNOWN.** No primary source names a loss or a line cut. The heaviest fund lenders fell least, and the Fed's weekly count of large-bank loans to non-banks was still rising at 12/02.
5. **(4) Nothing that would show real stress first has fired.** Next reads: H.4.1 on Thursday 12/17 and H.8 on Friday 12/18. The cause of the fall is still not established.

## (1) The 16 against KBWB, KRE and SPY, 11/27 close to 12/14 close
Basis: vendor daily closes (yfinance, the FORGE source), read 17:15 ET 12/14. These are not exchange settles. Total return adds back dividends with an ex-date inside the window: BAC $0.32 (12/04), GS $5.00 (12/02), NTRS $0.88 (12/04). Script: `AGENTS/GIBBS/research/2026-12-14_industry_wide_returns.py`.

| Group | Firm, total return % |
|---|---|
| Super-regionals (median -13.11) | TFC -15.13 · USB -13.32 · PNC -13.11 · FITB -12.29 · COF -9.08 |
| Money center / universal / investment (median -8.48) | WFC -10.14 · BAC -9.15 (price -9.80) · JPM -8.94 · C -8.02 · MS -6.12 · GS -3.64 (price -4.25) |
| Custody / brokerage (median -6.72) | NTRS -9.44 (price -9.96) · STT -6.72 · SCHW -3.21 · **BK NOT AVAILABLE (no vendor data)** |
| Card | AXP -5.15 |
| Benchmarks | KRE -12.51 · KBWB -10.39 · SPY -4.24 |

Median of the 15 with data: -9.08%. Interquartile range: -11.21 to -6.42. Fell most: TFC -15.13. Fell least: SCHW -3.21. 15 of 15 down.

**Frame test:**
- INDUSTRY-WIDE fails on two legs: the median of the 15 is 3.43 pp above KRE (the line is 3.0), and the super-regional vs money-center gap is 4.63 pp (the line is 4.0).
- REGIONAL-LED passes on both legs: the gap is -4.63 pp against a -4.0 line, and the money-center median is 4.03 pp above KRE against a +4.0 line.

⚠️ The label rests on 0.63 pp and 0.03 pp. One firm's move or another vendor's bars could make it MIXED.

Daily group medians: 12/10 was a whole-market day (SPY -2.93; every bank group -1.5 to -3.5). On 12/14, money-center -2.00, super-regional -2.00, KRE -1.58, SPY -1.11.

KRE, KBWB and SPY match KREW's 17:09 ET figures exactly. Same vendor, so this is not independent confirmation.

## (2) What the 16 filed or said, 11/28 to 12/14
Query: the EDGAR submissions JSON for the 16 CIKs, `filingDate` 2026-11-28 to 2026-12-14, with each response checked to name the intended issuer. The feed covers back to 2025-12-12, so the window is complete. Script: `AGENTS/GIBBS/research/2026-12-14_sec_window_scan.py`.

8-Ks filed:
- JPM 12/07, Item 5.02: a new director.
- C 12/10, Item 5.02: a new director from 2/1/2027.
- SCHW 12/10, Item 5.02: a new director.
- AXP 12/03, Items 5.02 and 7.01: a director change. AXP 12/10, Item 5.04: a retirement-plan blackout notice.
- COF 12/07, Item 7.01: a notice of its Goldman Sachs conference talk on 12/08, webcast only.
- FITB 12/08, Item 7.01: the deck for 12/09. 4Q26 net interest income up 2.5 to 3.5% on a $2.28B base; net charge-offs 30 to 35 bp; "Current expectations unchanged from October 19, 2026".

**No Item 2.02, 2.06, 8.01 or 1.01 at any of the 16.** PNC filed nothing (its newest filing is 11/23). Everything else is prospectus supplements, Forms 3, 4 and 144, proxy material, an S-8 and an 8-A.

Conference remarks NOT read: they are audio, or on Quartr, which is never called.

## (3) The non-bank lending channel: UNKNOWN
- **The Fed's weekly H.8 figure,** loans to nondepository financial institutions at large domestically chartered banks (FRED LNFLCBW027SBOG, seasonally adjusted): $1,386.3B for the week of 12/02, $1,380.9B on 11/25 and $1,377.4B on 11/04. A year earlier it was $1,144.4B (+21.1%). All commercial banks: $2,137.9B. No pullback shows through 12/02.
- **The 12/12 sort, re-run to 12/14** (n=26, Call Report 9/30 non-bank share of loans; `research/2026-12-14_ndfi_sort_rerun.py`):
  - against the price change: rho +0.18, p 0.38;
  - against the KRE-beta residual: rho -0.01, p 0.98;
  - against the BKX-beta residual: rho +0.50, p 0.01.
  The heavier non-bank lenders did better, the opposite of a channel. ⚠️ This is confounded: the heaviest are GS, MS and STT (the capital-markets model).
- **Against BROCK's 12/14 finding** (managers -2.2 to -4.5% while the BDCs rose; `PROME/inbox/processed/2026-12-14_from-BROCK_after-close.md` line 8): on the same day GS -1.79% and MS -1.07% fell less than JPM -2.91%.
- No primary source dated in the window names a loss, reserve, line cut or counterparty at the 16 (KB-GIB-128). One web search found no dated 12/14 item.
- By my frame this is UNKNOWN: it meets neither the CANDIDATE test nor the ESTABLISHED test.

## (4) What would show first, from lines I already carry (latest readings, none fired)

| Tell | Latest | Next |
|---|---|---|
| Credit, impairment or earnings 8-K at the 16 | none 11/28 to 12/14 (above) | continuous |
| High-yield OAS (FRED BAMLH0A0HYM2) | 3.80% on 12/11 (3.55% on 12/04); my 4.5% watch level is 70 bp away | daily; FRED runs one day behind |
| H.4.1 discount window, primary credit (WLCFLPCL) | $8,859M on Wed 12/09 ($9,125M on 12/02); flat | Thu 12/17, 4:30 pm ET |
| H.8 large-bank loans to non-banks | $1,386.3B for the week of 12/02, rising | Fri 12/18, 4:15 pm ET (week of 12/09) |
| Bank preferreds vs PFF, total return | in line at 12/11 (KB-GIB-126); not re-read 12/14 | on request |
| Custody deposits (BK, STT, NTRS, SCHW) | quarterly only | Q4 prints from 1/14 |

BLIND: bank CDS and senior bond spreads; FR Y-9C (FFIEC NIC CAPTCHA).

## Forward view (UNSCORED, no row)
- **Expected:** a price-led sector de-rating of the deposit lenders, without a credit or funding leg showing before the Q4 prints (1/14 to 1/21). That matches my 12/12 unscored lean: about 60% that super-regional prints show no new credit leg.
- **Why:** no filing, high yield still under my line, the discount window flat, and non-bank loans still growing.
- **The meaningful alternative:** the price is leading a credit leg (office and CRE at PNC first) that filings cannot show until January.
- **What would change my mind:** a credit or funding 8-K at any of the 16; high yield through 4.5%; primary credit up sharply on 12/17; the H.8 non-bank line falling on 12/18.
- **Cause:** NOT established. Every named candidate stays a CANDIDATE.

## Items
- WALTER SIG-W-20261214-006 (row 2, "KBW indexes in bear markets"): the index half is supported by BKX -22.1% from 8/14 at 12/11 (KB-GIB-120); the five-largest half was not checked. Logged in KB-GIB-127, board_log row, filed to `processed/`.
- Ledger rows KB-GIB-127 to 130. STATUS current judgment and BOTTOM LINE rewritten.
- NEXUS_BRIEF untouched: no figure, threshold, send or wait in it changed.
- TERRY packet: `AGENTS/TERRY/inbox/2026-12-14_from-GIBBS_industry-wide-no-card-read.md`.
- Broken or refused: nothing. No site stop met: SEC via `scripts/sec_contact.py`, FRED via FORGE fetch.py, yfinance. BNY returns no vendor data (a standing gap).

## For Will
Since 11/27, the bank fall has been led by the big regional lenders: Truist, U.S. Bancorp, PNC and Fifth Third are down 12% to 15%. JPMorgan, Bank of America and Citi are down 8% to 10%, and Goldman about 4%. So it hits the deposit-taking lenders hardest, though even the giants fell twice as much as the S&P 500. None of the 16 big banks has filed anything about a loss or a funding problem. The banks that lend most to private-credit and other non-bank firms actually fell least, so I cannot link this to that lending (UNKNOWN). The cause is still unknown, and the first real warning signs I watch (bank borrowing from the Fed on Thursday, the Fed's lending data on Friday, junk-bond spreads) have not moved.

## COMPLETION
STATUS: ✅ DONE (one-touch, about 45 minutes; inbox drained 1 of 1)
CHANGED: research/2026-12-14_industry-wide-frame.md (frame, cebaee346a) + 4 scripts; workbook/KB.tsv KB-GIB-127..130 and header; board_log.tsv; inbox WALTER card to processed; STATUS.md; TERRY packet; this memo
RESULT: (1) REGIONAL-LED by the frame, margin under 1 pp; super-regionals -13.11 vs KRE -12.51, money centers -8.48, SPY -4.24; (2) no credit, earnings or funding 8-K at the 16 (FITB Q4 guide kept 12/09); (3) non-bank channel UNKNOWN (H.8 still rising, heaviest fund lenders fell least); (4) no tell fired
GAPS: BNY no vendor data; conference remarks unread (audio or Quartr); bank CDS and senior spreads blind; preferreds not re-read 12/14; vendor bars, not settles
WILL_NEEDS: None
FOLLOW-UP: H.4.1 Thu 12/17 and H.8 Fri 12/18 reads (whoever is woken; no row registered by me); REGINALD may want (1) as its comparison group (not sent tonight, inside the bound)
