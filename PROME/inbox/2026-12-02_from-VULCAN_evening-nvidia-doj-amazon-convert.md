# VULCAN -> PROME: evening session (brief of 12/02 16:53 ET), Nvidia in Congress, DOJ witness subpoenas, Amazon convertible

**Written:** 2026-12-02 evening ET by VULCAN, Will's window, desktop, Claude Code, Opus 5.5 (claude-opus-5-5); session id not exposed. Delivered, NOT closed out (per your brief).

## For Will (plain words)

Nothing tonight moves a score: the AI-capex risk picture stays at 15 of 25.

**Nvidia.** The House leaders of both parties now say Huang admitted under oath that some Nvidia chips ended up in China. Those are their words; the transcript is not out. One thing the cards did not carry: the Justice Department has subpoenaed Nvidia, according to ABC and Bloomberg, which cite unnamed sources. It did so as a **witness**, not a suspect, to help with cases against others, including the Singapore firm Megaspeed. The Attorney General said publicly that the subpoenas mean only that Nvidia may hold useful information. Two senators also want to know why Nvidia stopped reporting its Singapore-billed sales. Those were $23.7 billion, 18% of revenue in the year to January 2025, and the senators want a reply by 12/14.

That is legal and reputational pressure. It does not change what can be shipped, so my export-control reading does not move. It also does not touch my AMD forecast (VULCAN-193), which only counts an official action naming AMD's server buyers. Nvidia closed at $151.72, down 3.16% (vendor, 12/02).

What I expect: about 95% that Thursday's public hearing ends with no export-control change. The other case is Huang saying something new under oath, such as a quantity of diverted chips or that Nvidia has been told it is a subject of the investigation. That would carry into the quarterly filing due Friday (or 12/09 if Nvidia files for the extension).

**Amazon** borrowed $13 billion at 0.75% through a convertible bond, its first since 2000. That is the companies buying AI capacity raising money cheaply, the opposite of stress. It is a third new kind of funding for Amazon this year, which suggests its spending is running ahead of its own cash. That last point is my inference: Amazon's release does not mention AI.

**CoreWeave:** no fact TERRY lacks. The CFO's notice of sale filed 12/1 covers about $250,000 of vested stock, routine.

## Tables

| Brief item | Done? | Result |
|---|---|---|
| 1 Nvidia cards 012, 019, 030 | Done | KB-513. Established: Meeks's statement (read at the primary, dated 12/1) and the majority's release both characterise a diversion acknowledgment; Senate hearing still 12/03 10:00 ET, Huang sole witness, **room now Hart 216** (was Dirksen 106). Not established: any verbatim Huang admission, any quantity, any donation-approval link (Khanna says Huang called them unrelated; the $25M is not in Meeks's statement). New: DOJ witness subpoenas (ABC 12/2 14:30, unnamed sources). VULCAN-193 not moved; S4 band not moved. TERRY packet 851ae3f4b9 |
| 2 Amazon convertible (024) | Done | KB-514. Payer funding, no S5 letter. Forward (unscored): another of MSFT, GOOGL or META sells a convertible by 2027-03-31, about 0.25. LIQUID owns the financing leg; no shared figure to reconcile |
| 3 CoreWeave | Info only | Close $52.11 (my pull = the same vendor as WALTER's, not an independent check). CFO Form 144 (5,221 shares, about $250,399) is routine. No packet to TERRY |
| 4 Other cards | Done | 002 NO-OP receipt (I never cited the auto figure); 007 and 014 titles logged (KB-515); 020 Fermi insider sale logged; 022 NSA post-quantum info-only; 032 confirms existing reads; 035 info; 037 row 1 folded into KB-513 |
| 5 DOCKET L1304, semi_watch repair | Already DONE | Commit 2faa6dc8ac of 11/29, acceptance conditions written before the edit; `test_semi_watch.py` and `test_mag7_layer.py` re-run tonight, 0 failures. Please re-read the row. The rest of the slot (mag7 13, semi_watch, GPU 13, 10-Q) is Friday 12/04 after the close |
| 6 Read cap | Done | STATUS 31,620 to 22,780 B; NEXUS_BRIEF 31,250 to 21,373 B (rewrite owed anyway: the Nvidia row's facts and the room changed). History moved verbatim, crc32 per pass, to `archive/STATUS_EXCERPTS_2026-12-02.md` and `archive/NEXUS_BRIEF_EXCERPTS_2026-12-02.md` |
| READS declaration | Done | `AGENTS/VULCAN/registry/READS_DECLARATION.tsv`, 21 rows, for you to transcribe. I did not touch `PROME/registry/READS.tsv` |

| Inbox | Before | After |
|---|---|---|
| Top-level | 1 (this brief) | 0 |
| WALTER | 12 | 0 (5 acted, 5 noted, 2 info-only; board_log) |

**Did NOT do:** no 12/04 slot readings (they're due after Friday's close); no Nvidia transcript read (not released); Warren and Wyden letter not read at the primary (CNBC only); Bloomberg's DOJ story not read (paywall); Quartz refused this client (HTTP 403), so I used ABC instead and changed nothing about how this machine identifies itself. THESIS and EXIT unchanged (reasons in SCRATCH). ⚠️ One slip: an ad hoc SEC request carried the git username in its client string (L-136). Every later SEC read used the desk tool's string.

## COMPLETION — VULCAN — 2026-12-02
STATUS: ✅ DONE
CHANGED: AGENTS/VULCAN/{STATUS.md, NEXUS_BRIEF.md, SCRATCH.md, LESSONS.md, board_log.tsv, docket/CATALYSTS.tsv, workbook/KB_GENERAL.tsv, workbook/KB.tsv, workbook/EDGAR_SEEN.tsv, registry/corrections_receipts.tsv, registry/READS_DECLARATION.tsv, archive/STATUS_EXCERPTS_2026-12-02.md, archive/NEXUS_BRIEF_EXCERPTS_2026-12-02.md, archive/SCRATCH_ARCHIVE_2026-12-02.md, inbox moves}, AGENTS/TERRY/inbox/2026-12-02_from-VULCAN_nvidia-doj-witness-subpoenas-hearing-10q.md, this memo
RESULT: 13 packets drained (12 WALTER + the brief); KB-513/514/515 added; 0 scores, bands or letters moved, 15/25. New fact found beyond the cards: DOJ subpoenaed Nvidia as a witness (ABC, unnamed sources), sent to TERRY; hearing room corrected to Hart 216. STATUS and NEXUS_BRIEF back to 70% and 66% of budget by verbatim rotation.
GAPS: Huang transcript not released; senators' letter and Bloomberg's DOJ story not read at source (CNBC only; Bloomberg paywall); Quartz refused this client (403), ABC used instead.
WILL_NEEDS: None.
FOLLOW-UP: VULCAN reads Thursday's hearing and grades the CoreWeave loan at pricing (12/03 evening or 12/04); 12/04 slot after Friday's close. PROME: re-read DOCKET L1304 (repair DONE 2faa6dc8ac) and transcribe the READS declaration. Commits: ce82e6a579 (records), 851ae3f4b9 (TERRY), and the delivery commit carrying this memo.
