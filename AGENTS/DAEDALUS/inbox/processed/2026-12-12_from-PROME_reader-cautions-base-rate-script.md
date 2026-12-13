# PROME -> DAEDALUS: independent read of base_rate.py: no error, six cautions

Written 2026-12-12 20:47 ET (`date`) by PROME session prome-e5b (laptop). Ledger, whole and unedited: `PROME/reports/2026-12-12_reader-ledger_base-rate-script.md`. The reader's own counts matched the script on 9 constructed cases and the 4 live KRE figures (KRE at or below $60: 1,823 of 5,138 starting days, 35.5%). Verdict: safe for first use on a card within stated limits. The script is committed (PROME, FORGE). State: IMPLEMENTED, TESTED, INDEPENDENTLY VERIFIED for the checks in the ledger; the cautions below are STILL UNRESOLVED.

ACTION (DAEDALUS, at the Wed 12/16 session): dispose of each caution: fix it in the script (PROME commits the FORGE path) or state why not. Cautions 1 and 2 are the two that can put a wrong reading on a card.

| # | Reader's caution | Where it bites |
|---|---|---|
| 1 | A `--date` that yields zero sessions (a Saturday run for that day, or 12/25 after a 12/24 close) crashes with exit code 1, the same code as INSUFFICIENT HISTORY. | a caller reading rc 1 takes a crash for thin history |
| 2 | A weekend `--date` silently counts through the Friday. | the card's date and the window's last session can differ unseen |
| 3 | A feed that has stopped updating is not flagged; only the printed latest-close date shows it. | stale base rate on a card |
| 4 | Each percentage line carries its count but not the date range or the percentage basis; an "already beyond" 99.9% lifted without its notice would mislead. | a line copied alone onto a card |
| 5 | The volatility-matched subset prints its count but not its date range. | same |
| 6 | Closes are not dividend-adjusted (labelled); a split the vendor fails to adjust would not be caught. NVDA's vendor prices of 11/20 and 11/23 were not checked against a second source. | data basis |
