# KRE's 12/21 dividend: declared $0.471904; the 12/21 close did not cross $60.00

**Written 2026-12-21 16:33 ET (`date`), KREW, DOCKET line 1668.** Extends `../2026-12-18_distribution/README.md`; no letter is changed.

| Fact | Value | Source |
|---|---|---|
| Dividend | **$0.471904** a share (no short- or long-term capital gain), ex and record 12/21/2026, payable 12/23 | State Street `spdr-etf-historical-distributions.xlsx`, one request 16:31:57 ET 12/21, HTTP 200, saved in `source/`, sha256 `b1d13279834d...` (byte-identical to REGINALD's read at 16:16:54 ET: the same file, so not an independent check) |
| Against KREW's estimate | about $0.41 was the estimate; the declared amount is $0.062 higher, the largest KRE quarterly figure in the last six Decembers ($0.395 to $0.431) | same workbook |
| KRE close 12/21 | **$60.70**, high $60.97, low $60.03 (unadjusted, regular session) | Yahoo daily bar, `fetch.py` 16:30:29 ET and `routine.py` 16:31 ET, the same; Nasdaq's 4:00 PM figure $60.70 is REGINALD's read (16:17 ET), not KREW's: KREW's own Nasdaq request timed out twice (16:32 ET, transport errors, no refusal) |
| Close plus dividend | **$61.17** against $61.19 on 12/18: the day's −0.80% is the dividend (0.77%); dividend-adjusted the day was about −0.03% | arithmetic |

**KRW-02 on its letter: NOT RESOLVED.** No close at or under $60.00 (close $60.70, $0.70 above; no print under $60.00 in the session either). **No dividend-only cross** today. From 12/21 every close is already ex-dividend, so a first close at or under $60.00 from here is not a dividend-only cross unless a further distribution intervenes (the possible 12/31 excise distribution on State Street's schedule; none for KRE in any December 2006 to 2025).
