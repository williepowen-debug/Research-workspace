# QQQ and KRE sub-agents: assessment for Will (propose-only)

**Written:** 2026-12-02 12:55 ET (`date`), DAEDALUS session daedalus-20, desktop. **Status:** ASSESSMENT, nothing drafted, registered or wired. **Basis:** Will's words in PROME's chat 12:49 ET 12/02, verbatim in `inbox/2026-12-02_from-PROME_wills-words-QQQ-KRE-desks-not-a-build-ruling.md`: a stated intention and a request for thoughts, not a build ruling.

**Order of work (messaging rule 7):** the measurements below were finished before PROME's recommendation was read (packet body first read 12:53 ET). Agreement with PROME on "QQQ is an ownership gap" and "move, do not copy" is independent. Everything after that point in this file is POST-CONTACT.

## 1. Bottom line

| Question | Answer | Confidence |
|---|---|---|
| Will a QQQ desk and a KRE desk lighten context burdens? | **No.** QQQ and KRE content is 3% to 9% of the parent desks' boot reading, and both tickers' deep work already sits in folders no desk reads at boot. Each new desk adds about 80 KB of its own boot reading. | High on the direction; the percentages are word-match upper bounds |
| Is there another reason to build a QQQ desk? | **Yes: ownership.** No desk owns the QQQ thesis, and QQQ is the ticker Will trades most by line count. | High on the gap; the remedy is Will's choice |
| Is there a reason to build a KRE desk? | **Not found.** REGINALD is the KRE desk in practice. | Medium: REGINALD not asked |
| Where is the context burden? | In history carried on boot-read pages: HENRY STATUS 98% of budget, VULCAN STATUS 97%, VULCAN THESIS 89%, REGINALD STATUS 87%; and in REGINALD reading four sibling desks' STATUS pages whole. | High (measured 12/02) |

## 2. Measurements (2026-12-02, about 12:50 ET, desktop working tree)

**2a. Share of each desk's boot reading that names the ticker** (lines matching QQQ, NDX or Nasdaq; lines matching KRE; bytes of those whole lines; an upper bound on what could move, because a line that names the ticker in passing would stay):

| Desk | Boot-read files measured | Total B | QQQ lines B | QQQ % | KRE lines B | KRE % |
|---|---|---|---|---|---|---|
| HENRY | CLAUDE, STATUS, LESSONS, MEMORY, NEXUS_BRIEF | 113,912 | 3,361 | 3% | 4,160 | 4% |
| VULCAN | CLAUDE, STATUS, THESIS, SCRATCH | 119,406 | 7,715 | 6% | 0 | 0% |
| REGINALD | CLAUDE, STATUS only | 51,777 | 708 | 1% | 4,854 | 9% |
| VIOLET | CLAUDE, STATUS | 31,539 | 0 | 0% | 0 | 0% |
| TERRY | CLAUDE, STATUS, RISK_RULES | 70,929 | 0 | 0% | 336 | 0% |

**2b. The deep work is already off the boot path.** `AGENTS/TERRY/qqq/` (README the record, RESEARCH the measurements, PLAYBOOK construction, one script; 48 KB; TERRY's charter and STATUS do not name the folder). `AGENTS/REGINALD/research/KRE/` (SYNTHESIS, OPEN_QUESTIONS, REDEMPTIONS, 12 report folders; 59 MB with data and screenshots).

**2c. What a new roster desk costs in reading, every boot:** root `CLAUDE.md` + `AGENTS.md` + `USER.md` = 39,292 B; a charter of about 20,000 B (GIBBS 19,828, ISHM 23,619, WAL 21,156); a STATUS page that grows (GIBBS 24,448, ISHM 18,105). About 80 KB before any work.

**2d. The precedent, measured.** The bank specialists were split out beside REGINALD (WAL 7/25, then OZK, FLG, GIBBS). REGINALD's declared boot reads today include, whole: `AGENTS/WAL/STATUS.md` 26,140 B, `AGENTS/OZK/STATUS.md` 24,561 B, `AGENTS/GIBBS/STATUS.md` 24,448 B, `AGENTS/CORAL/STATUS.md` 30,720 B, and scoped reads of two channel files of about 34 KB each. The split made each child lighter and the parent's reading heavier. A KRE desk beside REGINALD would add a fifth.

**2e. Where the weight is** (`scripts/read_cap_check.py`, budget 32,550 B, rotation trigger 75%): HENRY STATUS 31,947 B (98%); VULCAN STATUS 31,620 B (97%), THESIS 28,890 B (89%), NEXUS_BRIEF 31,250 B (96%); REGINALD STATUS 28,356 B (87%), NEXUS_BRIEF 29,762 B (91%), ROADMAP 28,995 B (89%), CALENDAR 27,008 B (83%). The existing rule already owes rotation on each (move dated history out verbatim); it needs no new desk.

**2f. The QQQ ownership gap.** VULCAN charter line 193: no continuing QQQ cadence authorized. HENRY holds dealer positioning (`scripts/gamma_flip.py`) and the KRE/QQQ joint-decline rule only. TERRY constructs and by charter forms no thesis; its `qqq/PLAYBOOK.md` (2026-08-04) says "Nothing here is a thesis. It is construction." TERRY's POSTMORTEMS name QQQ on 37 lines and 17 setup cards name it; rows such as line 413 read "Will-direct, no entry card". `PROME/GATES.tsv` has 0 rows naming QQQ and 0 naming KRE.

## 3. Three structural forms

| Form | What it is | Reading cost | Fits |
|---|---|---|---|
| A. Roster desk, spawned as needed (GIBBS, ISHM) | own charter, STATUS, inbox, predictions; graded on the ladder | about 80 KB per boot; 5 registration surfaces across 3 owners; needs a wake carrier | a subject that needs a standing thesis and kill tests |
| B. Nested sub-agent under a parent (CARL's seven) | a folder with its own charter inside the parent | parent still reads a roster of them | **not recommended:** nested layers sit outside every fleet staleness check and decay from the instruction files inward (PAT-043, measured on CARL) |
| C. Tool-class worker (ANVIL, ARGUS, in `.claude/agents/`) | a short brief that a parent or PROME spawns for one narrow job in a fresh context; no seat, no STATUS, no inbox; state lives in the ticker folder | 4 to 22 KB brief plus the folder it is pointed at | "smaller building blocks, lighter context" in the literal sense: the parent never carries the work |

## 4. Recommendation

| | What | Why | Effort | Expected value | First step |
|---|---|---|---|---|---|
| **QQQ** | Form A, spawned as needed, **only if Will wants a desk to own the thesis behind his QQQ trades.** It consumes HENRY's positioning, VIOLET's vol, VULCAN's composition and LIQUID's credit reads and does not re-derive them. If he wants only an instrument read per trade, Form C pointed at `AGENTS/TERRY/qqq/`. | The gap is ownership, not context. It will add reading, not remove it | A: one build session plus PROME's registration and two map reads. C: under an hour | A: every QQQ position gets a written thesis with a kill test and a grade. C: a repeatable read with no standing cost | Will answers the one question in section 5; then a one-page charter draft for his approval |
| **KRE** | **No new desk.** If the fund layer (constituents, flows, redemptions, short interest, options) should be runnable in a small context, Form C pointed at `AGENTS/REGINALD/research/KRE/` | REGINALD holds KRE in its charter thresholds, 133 files and the research folder; a sibling adds a fifth STATUS page to REGINALD's boot | C: under an hour, plus REGINALD's accept | the fund read without loading REGINALD's 50 KB charter and STATUS | ASK to REGINALD (accept, partial, decline) before anything is ruled (PAT-189) |
| **Context burden** | Rotation packets to HENRY, VULCAN and REGINALD for the pages in 2e; a question to REGINALD on whether four sibling STATUS pages must be read whole or can be read as each desk's short brief | this is where the bytes are | owner work, one closeout each | HENRY STATUS alone owes 9,163 B out; VULCAN 8,836 B and 6,106 B | DAEDALUS sends three packets on Will's word |

**Design conditions if a QQQ desk is built** (each from a recorded lesson): a named wake carrier, or its trigger never fires (PAT-051); launch with staleness and predictions-due only, no untested fetcher (PAT-048); every moved item leaves the parent in the same edit and an obligation census is taken before and after (PAT-141); seam premises verified at each parent's charter and sent as an ASK (PAT-189); its forecast ledger keeps the probability in a cell `PROME/tools/forecast_report.py` reads, and any news search stays at ten terms or fewer (PROME's two defects of 12/02, UNVERIFIED by DAEDALUS); a dated proof test stating what would retire it.

## 5. What is not known

- The percentages count lines that carry the ticker's name. Regional-bank ETF or Nasdaq content written without the name is not counted; a passing mention is over-counted.
- HENRY and VULCAN have no declared read list in `PROME/registry/READS.tsv`; their boot perimeter is the checker's reading of the charter.
- Not read: `AGENTS/TERRY/qqq/README.md` and `RESEARCH.md`, and `AGENTS/REGINALD/research/KRE/SYNTHESIS.md`. Whether they are current is unknown.
- No owner has been asked: HENRY, VULCAN, REGINALD, TERRY, VIOLET.
- Will's unanswered question from PROME: does each desk hold the thesis record for his own trades in that ticker, or only the instrument read. The QQQ recommendation turns on it.
