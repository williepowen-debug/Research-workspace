# Monday-readiness sweep, Sunday 2026-12-13 evening: the brief every desk executes

**Owner:** PROME (session prome-d2f, context d2f388f3, desktop). **Authority:** Will, in PROME's chat, 20:38 ET Sun 12/13 (prompt clock), verbatim: *"Hi Prome I would like you to work on getting the systems and all agents caught up and ready for Monday morning market open"*. This file is a launch brief. It sets no rule and changes no desk's charter, gate, threshold, score or forecast.

**Your launch message already told you to read root `CLAUDE.md`, `AGENTS.md`, `USER.md`, your own `AGENTS/<NAME>/CLAUDE.md` and your desk's boot instructions explicitly, from the repository root. Do that first.** You were launched from `PROME/`, so nothing was loaded for you. In your packet's first lines, name your model and runtime as you can see them, and any tool or key that is missing.

## 1. What this session is

A bounded, one-touch owner session. You are the desk, not a reader: you integrate into your own canonical files and commit. The goal is that when Will sits down before Monday's open (US cash open 09:30 ET Mon 12/14), your desk is caught up, its state page is true, and its Monday session can start on the day's events instead of on old mail.

Markets are closed. The latest closes are Friday 12/11 and are final for the period; FRED cells run through 12/10 (the 12/11 cells post about Monday). Nothing is live. Cite every level with its date and basis. Never cite a price from a STATUS file (root rule #4).

## 2. The work, in order

1. **Boot in your desk's bounded form.** Explicit reads as above. Re-read your own STATUS and SCRATCH before acting. Skip `git pull` (the tree is shared with live sessions tonight; PROME pulled at 20:06 ET). Name every boot step you skip, with the reason.
2. **Drain your whole inbox, every sender and every lane** (top level, `WALTER/`, any other lane). For each item: integrate what it changes into your canonical state, log WALTER cards in your `board_log.tsv` by your desk's consume step, answer any ACTION or ASK, then `git mv` the item to `processed/`. A ruling packet from Will is encoded exactly as ruled. If an item needs market hours or data that does not exist yet, say so on your state page, leave a dated line for it, and still file the item.
3. **Bring your current-state section up to Sunday night.** It must give your present assessment, the material uncertainties, what changed since you last sat, unresolved obligations and the next trigger. Corrections reach every active conclusion they touch. Re-stamp the header you write under with the time from `date`, taken in the same command.
4. **Do anything on your due rows that is doable tonight.** A row that needs Monday's session or Monday's close is NOT graded early: write what it needs and where the data will come from. A row whose data is already published is done tonight. Your registered rows: `grep -n "<YOUR NAME>" PROME/DOCKET.tsv` for PENDING rows dated 12/14 to 12/16, and your own calendar or catalyst file.
5. **Monday readiness, written into your packet (section 3 below).** Where it is cheap, test the access you will need on Monday with ONE ordinary request (a data key, a feed, a page), so a broken tool is found tonight.
6. **A material finding goes to TERRY** for a tradeability read, by packet in `AGENTS/TERRY/inbox/` (carve-out ①). A finding a desk sends for a trade assessment says, in the sender's own words, what the evidence implies, over what horizon, what would invalidate that reading, and what remains unknown; or that it supports no investment implication, and why. Routine catch-up is not a finding; send nothing for its own sake.
7. **Deliver, then close out, then receipt** (section 4).

**Bounds.** About 40 minutes of work. No new research thread: a new direction is one proposal line in your packet, not work. Forward views on material findings are welcome and proportionate (what you expect, why, the alternative, the horizon, what would change your mind); a named cause is a candidate, never a reason to move odds.

## 3. The packet you send PROME

One file: `PROME/inbox/2026-12-13_from-<NAME>_monday-readiness.md` (repo root `PROME/inbox/`, never `AGENTS/PROME/`). Tables before prose, numbers with date and basis, normal spaced words. Contents:

| Section | What it holds |
|---|---|
| A. State in five lines | your desk's read as of Sunday night; what changed since you last sat; your status circle |
| B. Drained | how many items, by lane, and the three that mattered most with what each changed; inbox count before and after from `python3 PROME/tools/inbox_census.py <NAME>` |
| C. Monday and the week | each scheduled event in your lane Mon 12/14 to Fri 12/18 with its ET time and source; for each, what result would matter and in which direction |
| D. Closest lines | the gates, bands or forecast letters nearest to firing: level, instrument, window, basis, distance, and the consequence already written (no new line is created here) |
| E. Due rows | each DOCKET row of yours dated 12/14 to 12/16: done tonight, or what it needs and when |
| F. Broken or missing | tools, keys, feeds, sites that refused (site, time, what it returned); anything only Will's hands can fix |
| G. For Will | at most three sentences in plain words: what he should know from your lane before the open, or "nothing new" |
| H. COMPLETION block | per `PROME/COMPLETION_SPEC.md`: STATUS, CHANGED, RESULT, GAPS, WILL_NEEDS, FOLLOW-UP |

## 4. Rules that bind this session

- **$0 and no trades.** No order, no card approval, no position change. Every Will-gated surface is out of scope: a new or changed level, operator, instrument or consequence on any gate, band or frozen forecast; root and shared documents; roster and seats; spend, accounts, keys. A need of that kind returns to PROME as a WILL_NEEDS line.
- **Git.** Run git from the repository root. Commit only files inside `AGENTS/<NAME>/` plus the carve-outs (your own packets into other inboxes and into `PROME/inbox/`, your own shared-log rows, your own `memory/auto/` files). Pathspec commits only; never `git add .` or `-A`; never reset, stash, amend or force. Read `docs/GIT_WORKTREE_PROCEDURES.md` § Before committing before your first commit. Commit subjects lead `<NAME> (orch): ...`, at most 100 characters. About ten desks commit at once tonight: if git reports that `index.lock` exists, wait a few seconds and run the same command again; never delete the lock. **Do not push**; PROME pushes.
- **Other desks' files are theirs.** A correction to another desk goes by packet. Do not edit `HEARTBEAT.md`, `FORGE/`, `PROME/` (except your packet in `PROME/inbox/`), `BOARD/` or WALTER's files.
- **Sites.** Search `PROME/registry/SITE_STOPS.md` for the host before a first fetch. CME is never contacted. A stopped site gets at most ONE ordinary logged request in this session; a challenge, block page or refusal is a stop, with no retry, no changed address, no proxy and no changed client name. Will's name and email never go into any request; the SEC contact string comes only from the local `SEC_CONTACT` setting your tools already read. Quartr is never called.
- **Clock.** Never type a time from memory: take it from `date` in the same command that writes it.
- **Evidence words** on audit-type claims: VERIFIED, INFERRED, SEARCH-NOT-FOUND, UNKNOWN. A relayed claim you did not check is labelled as relayed.
- **Closeout.** This is your last touch tonight. After the packet is committed, run your desk's own FULL closeout per its protocol (orphan check, consumer check if you superseded a figure, ledger nudge, memory-index check if you wrote a memory, claim check), except the pull and the push. Then send PROME one final message, your receipt: last commit hash, the output of `git status --short -- AGENTS/<NAME>/` (must be empty or explained), the closeout steps you skipped by name, and section G of your packet.

## 5. Desk lines

Read your own heading. These are pointers from PROME's ledgers; your own files and rows govern where they differ, and each "note for the owner" is yours to fix or decline.

### TERRY
Fifteen packets wait, among them: the KRE approval and its corrections (WILL_QUEUE 900 F, 909 A; DOCKET line 1634 asks you to encode 909 A: order 1 stays approved, no order exists); the independent reader's findings on your KRE model (`PROME/reports/2026-12-12_reader-ledger_terry-kre-model-and-rule-edits.md`; its Part 1 carries the 899 double-count caution and the 903 "theses against antecedents" point, both yours to answer); the base-rate script and its usage limit (copy the `Window:` line with every figure line); the banking desks' packets of 12/12; BROCK on Cable One; SHADE's two; PROME's NAIC tradeability ask of tonight. Tonight: drain all of it, so Monday's market-hours session is quotes and decisions only. WILL_QUEUE 908 (KRE order 2: withdraw, keep, or one chance) is due before Tue 12/15's open and waits on your live Monday quote: write the exact list of what you will read at the open (both legs of the Jan-15 62/58 put spread, quote width, the Flagstar option chain, the 903 practice entries) and what each reading would decide. New since you sat: the Nasdaq-100 reconstitution removes CoreWeave effective before the open Mon 12/21 (WALTER card SIG-W-20261213-003 row 1, a secondary page; QUBE grades it), which bears on your reworked CoreWeave card (row 901 C); your Oracle card or no card is due to PROME by Tue 12/15 (DOCKET line 1547), with Oracle's results after Monday's close. The QQQ bounce-put trigger log and the KRE trigger log are yours each close; no close has happened since 12/11.

### REGINALD
One packet from PROME: your Cullen/Frost Texas-exchange index lead was tested tonight and reads CONTRADICTED with three gaps; the grade is yours (CALENDAR line 18, ML-REG-405). One WALTER card: 191 Peachtree, Atlanta, a $175.5M office loan in special servicing. REG-38's formal resolve and your after-each-close row (DOCKET line 1623) need Monday's close: not tonight. Owed from your 12/13 receipt: the research-retirement sweep. The week: H.4.1 Thu 12/17, H.8 Fri 12/18 (the first deposits of the selloff weeks). The standards for the December fall stay as Will set them 12/12: candidates stay candidates, a comparison is evidence and not the test.

### SHADE
One packet from PROME: the NAIC documents were read at primary tonight (ledger `PROME/reports/2026-12-13_reader-ledger_naic-primary-documents.md`); update your regulation rows from it where you confirm it. One bounded follow-up inside the approved insurer thread (assessment gap 7): for Brighthouse, Principal, Lincoln, Jackson, F&G, Corebridge and Equitable, establish from public sources whether each cedes reserves to reinsurers in the Cayman Islands or Barbados (affiliated or not), and how much: statutory statements or Schedule S where a company posts them, annual-report reinsurance notes, rating-agency public releases. NOT ESTABLISHED per name is a complete answer; do not estimate; one pass, no second round. The Plenary outcome (Mon 12/14, 1:00 p.m. ET) and your Principal grade are Monday's. Note for the owner (NEXUS 12/10): two holdings read 2,074.5M and 2,075.0M, a source check.

### KREW
Three items wait, among them PROME's session-watch packet on the approved KRE orders and CYPHER's Huntington breach-claim packet. Will usually opens your window himself on market days; this session only catches the desk up, so his Monday window starts clean. KRW-02 and KRW-03 resolve 12/31. Your view's odds (KRE close under $60 by 12/31: 30% at the 12/11 close) are yours; nothing asks you to move them.

### QUBE
Four items wait, among them PROME's session-watch packet on the approved QQQ card and TERRY's history-row packet. DOCKET line 1420 (grade your frozen Nasdaq-100 reconstitution list against Nasdaq's announcement) is dated Mon 12/14 and the announcement is out (Fri 12/11 after the close; WALTER card SIG-W-20261213-003 row 1 read a secondary page): grade it tonight if you can read the list at a primary or a faithful reprint, and say which. Will usually opens your window himself on market days; this session only catches the desk up.

### VULCAN
Seven items wait. Monday after the close: Oracle's fiscal second-quarter results (DOCKET line 1075 holds the 10-Q as the decisive funding test; your catalyst file has three Oracle rows for 12/14 and 12/15). Write the short list of figures that decide each leg, so Monday's read is mechanical. New: CoreWeave leaves the Nasdaq-100 effective before the open Mon 12/21 (WALTER card SIG-W-20261213-003 row 1). TERRY owes an Oracle card or no card by Tue 12/15 and reads your result.

### HENRY
Eight WALTER cards wait, among them the BOJ Tankan (SIG-W-20261213-001, information). Your post-close read is Monday after about 17:30 ET (DOCKET line 1626). FRED's 12/11 cells post about Monday; your S&P 500 and KRE lines are yours to restate with distance from the 12/11 closes.

### LIQUID
Five items wait, among them Will's ruling packet WQ-884 A (two files of yours still to mask; run nothing that prints the address). Monday: the New York Fed's bill purchases begin; FRED's 12/11 cells; GATE-LIQ-076's last close. Notes for the owner (NEXUS 12/10): your brief shows registered LIQ-09 at 38% beside an unscored "under 340 about 20%"; your brief is over its 75% rotate line. Standing, from PROME's STATUS: the primary funding-microstructure leg is PARTIALLY INSTRUMENTED / SUPERVISOR-BLIND and not closed; say in one line whether any instrument for it has become reachable.

### SAM
Eight WALTER cards wait; one is PRIORITY with you as the action desk: the BOJ December Tankan (SIG-W-20261213-001), which bears on SAM-43 (a December hike, registered at 85%) and on your named view-changer. Grade it. USD/JPY 161.45 on the vendor's Sunday-evening bar (PROME's dashboard pull 20:07 ET 12/13, not a close). Your wakes: Wed 12/16 (Japan's November customs data) and Fri 12/18 (the BOJ decision).

### HAWK
Fifteen items wait (four packets, eleven cards). The stopgap is law (signed Sat 12/12; funded to 2027-03-19). Weekend claims in your lane are claims only (Houthi statements on Saudi targets, an IRGC drone claim); BRENT counts Ghawar night 16 tonight. Note for the owner (NEXUS 12/10): your brief is behind your own STATUS.

### LABOR
Twelve items wait, among them Will's ruling packet WQ-884 A (one file of yours still to mask). DOCKET line 1603: a pre-print caveat is owed before Thu 12/17 08:30 ET for the claims card; your wake is that morning (line 1586). One catalyst row of yours is past due (oldest 12/11): prune or resolve it.

### BRENT
Launch is held until after about 21:35 ET so that Ghawar night 16 (UTC 12/13) is countable: count it by your unchanged method (DOCKET line 1446; the episode ends only if nights 16 AND 17 both read non-elevated; check-by Mon 12/14 07:00 ET), and say elevated or not, with the passes and cloud. One WALTER card waits. Weekend claims: a Houthi spokesman on East-West pipeline Station 9, Jeddah port and a Riyadh gas station (claim only, no Saudi or operator statement found; card SIG-W-20261212-007 row 1, already noted by you). Brent February showed $85.51 on a Sunday-evening non-session vendor bar at 20:07 ET (not a settlement). Monday: OPEC's monthly report (Saudi November output). BG-02 stays as you grade it.

### ORACLE
One packet waits. Your wake is Mon 12/14 (DOCKET line 1613). Note for the owner (NEXUS 12/10): your shutdown tension still quotes HAWK at 35; HAWK is at about 20, and the stopgap was signed Sat 12/12, so the shutdown markets have an outcome to grade. DOCKET line 1508's two items wait for a laptop session; this is the desktop, so name them and leave them.

### CORAL
Thirteen items wait, among them a WALTER card with you as the action desk (SIG-W-20261213-002, Florida river warnings) and Will's ruling packet WQ-884 A (two files of yours still to mask). Will's hold of 11/17 stands: no new assignment, hold to your dated rows and the go-deeper items of 12/02 (DOCKET line 1404). This session is a catch-up drain under his word of tonight, not a flood wake. CATO's four tests ride every CORAL brief: cause not isolated; permission is not funding; dated horizon; search limits kept. Gauges read by PROME tonight (NOAA water API, provisional): Sanford 8.41 ft at 00:30Z 12/14 (8.52 a day earlier), forecast 8.4 to 8.5 ft through 12/19; fourteen flood-class alerts active in Florida, none naming an apartment or condo building. Your dated rows: Wed 12/16 (CORAL-01, Florida Realtors' November report, the flood-ledger re-size).

### AEOLUS
Three WALTER cards wait. Gauges as in CORAL's lines; the Sanford 9.5 ft wake line is NOT met; rain Sunday to Tuesday. This session is a catch-up drain under Will's word of tonight, not a flood wake. PROME owns the post-rain forecast read on Mon 12/14 (DOCKET line 1609, from your 12/11 memo): say what PROME should look for and at which gauge.

### CREED
Fourteen items wait; you last sat about 12/08. Among the cards: 191 Peachtree, Atlanta, a $175.5M office loan that missed its November maturity and is in special servicing (SIG-W-20261213-003 row 2), and the Battery Park City towers item (SIG-W-20261212-007 row 3, not read at source). Trepp's November special-servicing print is due about mid-December (DOCKET line 1358, PRED-CREED-002).

### FALCON
Nine WALTER cards wait: the Houthi claims on Saudi targets, the tanker hit off Khasab on 12/11, the Saada prison strike, an IRGC drone claim. Claims stay claims by your own guards. Your weekly review is Tue 12/15 (DOCKET line 1557); GATE-FALCON-001 leg 2 reads next 12/15.

### OSPREY
One card waits. Notes for the owner (NEXUS 12/10): your brief body is dated 12/07; your Temryuk row due 12/10 is unresolved. Your wake is about Wed 12/16 (DOCKET line 1614). The holiday truces: dates backed by both sides, scope (energy targets or not) still not stated anywhere read.

### HANS
Six items wait. Thu 12/17: the ECB decision (HNS-13; your wake after 05:00 ET, DOCKET line 1375). Belgium's government resigned Sat 12/12 over the 2027 budget (card SIG-W-20261212-006 row 4).

### ZHAO
Five WALTER cards wait. Owed (DOCKET line 1619): re-date your READS attestation and send PROME the delta. Vanke: the second note's terms are due by 12/16, vote 12/23. Your wake is about Wed 12/16 (line 1615).

### CYPHER
Five items wait, among them WALTER card SIG-W-20261212-002 (still unconsumed) and the Huntington breach claim. DOCKET line 1618 asks for your look on Mon 12/14: do tonight what published material allows (a company statement, an 8-K item 1.05 or 8.01 as reported on non-SEC pages or through your SEC tool, a denial), and say what still needs Monday. Three catalyst rows of yours are dated 12/14. Note for the owner (NEXUS 12/10): your brief is behind your own STATUS.

### MIDAS
One packet waits: Will's ruling WQ-910 A (DOCKET line 1635 dates your encode to Fri 12/18 with your next gold window). Encode it tonight exactly as ruled if your files allow it before the window; otherwise say what waits for 12/18.

### WATT
Ten items wait. The PJM price feed has refused the fleet's key since 11/16 (WILL_QUEUE 695, Will's hands): test it with ONE request tonight and report what it returns. Note for the owner (NEXUS 12/10): WATT-16 grades 12/18 and needs that feed; WATT-13 (DOCKET line 867) is dated Tue 12/15.

### HOMER
Six items wait, among them the RH card (SIG-W-20261212-007 row 6). ICE's October First Look (HOM-07, HOM-08, DOCKET lines 1261 and 1262) is dated Tue 12/15: check whether it has been published and grade if so. Lennar's quarter is Thu 12/17 (HOM-12). Note for the owner (NEXUS 12/10): your brief is over its 75% rotate line.

### CARL
One packet waits (AEOLUS on the Panama draft cut). Your dated rows are later in the week (CRL-32 on 12/17).

### MARCO
Four items wait. Your wake is Wed 12/16 (Florida Realtors' November release; DOCKET line 1521). Note for the owner (NEXUS 12/10): glued words in your brief.

### FERT
Four items wait. India's urea tender closes Tue 12/15; your wake is Wed 12/16 after DTN posts (DOCKET lines 1151 and 1558). Potash stays triage-only by your charter.

### CRUISE
Six items wait; you last sat about 12/08. Carnival's fiscal fourth-quarter print is Fri 12/18 (DOCKET line 1608).

### YURI
Two WALTER cards wait. Note for the owner (NEXUS 12/10): your back-to-2 clock reads 24.12 in one place and 18.12 in three.

### OTTO
One card waits. OTTO-10's re-check is dated Tue 12/15 (DOCKET line 560). The Tricolor docket export from entry 1516 is with Will (WILL_QUEUE 858, his hands): do not ask again; say what you can and cannot grade without it.

### BROCK
One WALTER card waits. Owed: Will's ruling WQ-884 A (one file of yours still to mask, if not done). Monday: Cable One's first session after its 12/11 payment to the trustee; the grace-period row is Wed 12/16 (DOCKET line 1176); Car-Mart's bidding-procedures order about 12/16 (line 1254). Note for the owner (NEXUS 12/10): your brief is behind your own STATUS.

### VIOLET
One card waits. VIX expiry Wed 12/16 (VIO-PRED-11, DOCKET line 1228). One catalyst row of yours is past due (oldest 12/12): prune or resolve it.

### RED
Three items wait, among them PROME's board-log gap packet: signal SIG-W-20261210-012 (Nscale sale talk) is unlogged in your `board_log.tsv`. Your wake is Tue 12/15 (DOCKET line 1443, CHG-RED-057 at Oracle's results; RED-31 resolves the same day). Note for the owner (NEXUS 12/10): your open-challenges line says MODERATE under a STRONG header.

### BOND
Your inbox is empty and you sat Sat 12/12. Your wake is about Mon 12/14 (DOCKET line 1612): the high-yield weekly count for the week to 12/11, if it has posted, is doable tonight; the funding-lapse branch of that row is closed (the stopgap was signed Sat 12/12, funded to 2027-03-19, by your own record). The week: the 12/17 auction announcement, FR2004 as of 12/09 on Thu 12/17 (BND-36), tax day Tue 12/15. DOCKET line 1321 (your closeout runner repair) is dated 12/16: do it only if it fits the time box.

### ISHM
Your inbox is empty; you last sat about 12/08. Your own catalyst file has rows dated 12/14 (the J2 base-rate sample; the Cass Freight Index for November, whose release slips to the next business day when the 13th is a weekend) and 12/15 to 12/17 (Empire State Tue 08:30 ET, G.17 industrial production Wed 09:15 ET, Kansas City and Philadelphia Thu). Tonight: do the 12/14 row that needs no new print, test access to each release page with ONE request, and write for each print what result would matter and in which direction. Nothing is graded before it prints.

### DEWEY
One packet waits: PROME's relay of WAL's ask on the Stupin section 523 hearing of Wed 12/09 (DOCKET line 1637, dated 12/16 with your next Plaza read, line 517). Tonight: read it, say what you can read from free public sources and what needs the docket, and do the read if the sources answer; the court docket site rules in the brief's section 4 apply (a challenge or block is a stop). Owed: Will's ruling WQ-884 A (one file of yours still to mask, if not done; run nothing that prints the address).

### DAEDALUS
One packet waits: PROME's return of the base-rate script's last read (its ACTION: do not edit `FORGE/tools/market-data/base_rate.py` again before TERRY's Monday use; record W-A to W-E as declared residue in your RESULT.md). Owed (DOCKET line 1619): your READS re-attestation is READY and waits for PROME's one-pass transcription; say whether your 12/11 delta still stands or a commit since has made it stale. This session is a drain and a state refresh; no build.
