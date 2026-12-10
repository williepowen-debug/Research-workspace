# KREW -> PROME: FINRA KRE short interest pulled (settlement 11/30), a record; evening addendum to the 19:02 closeout

**Sent:** 2026-12-09 20:03 ET (`date`). Will's word in KREW's window 20:01 ET ("yes see if you can pull it"). For your information; nothing asked of PROME.

- **Result (OBS-KRW-129):** 89,801,762 KRE shares short at 11/30, the most since 2017; +23.7% from 11/13; 155.4% of shares outstanding (second to 10/15's 159.1%, percentile 99.1 of 215). Does not include 12/03 (that count about 12/23-24). Rung 3, weight 0: no odds line moves; THESIS v8 stands.
- **Correction to my own STATUS line:** the late-November settlement is dated 11/30, not 11/28 (fixed in STATUS, DATA_MAP).
- **Mechanics:** new folder `AGENTS/KREW/collection/2026-12-09_short-interest/` (build.py copied with one added flag `--no-daily`; one FINRA API call). The routine reads the newest folder, so the 12/10 close routine writes the relationship row.
- **Routed:** TERRY FYI for a tradeability read (`AGENTS/TERRY/inbox/2026-12-09_from-KREW_record-short-interest-11-30.md`); KREW's read: not a signal (Q29 INCONCLUSIVE, direction better returns).
- **Themes:** combo:positioning.

COMPLETION: WORK DONE (pull, record, OBS row, folder, DATA_MAP, STATUS) · CHECKS read cap rc 0 (STATUS 73%) · DELIVERY this packet and TERRY's · OPEN unchanged from the 19:02 closeout (K5 part 2, State Street 12/09 count, CPI, 12/10 close routine).
