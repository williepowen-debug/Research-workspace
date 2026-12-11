# OTTO s060 readout, Fri 2026-12-11: Chu final pretrial conference, James and McHenry outcomes, the OTTO-33 plaintiff list

**Session:** s060, Claude Code, Opus 5.5, spawned by PROME (prome-5b) for due row D:L76 (class C6). Network actions are in `RUN_LOG.md` beside this file, one line each. Raw feed and API pulls are in `raw/`. Hosts contacted: www.courtlistener.com (7 RSS feeds; the REST API with the existing token: docket-entries, parties and search), storage.courtlistener.com (RECAP PDFs) and the web search tool (3 queries). Not contacted: veritaglobal.net, PACER, CME, NYSCEF, Law360, Kroll, sec.gov, and no CourtListener HTML page. No host refused or challenged.

## 1. US v. Chu, 1:25-cr-00579 (S.D.N.Y., Castel): final pretrial conference

| Fact | Source |
|---|---|
| A minute entry **dated 2026-12-10**, typed "Pretrial Conference AND ~Util - Set/Reset Hearings AND ~Util - Terminate Motions" | CourtListener feed 72046760, fetched 11:14 ET 12/11 |
| Its text is **not public**: the API returns an empty description and those labels only; feeds 72046761 and 72046805 do not carry it | API docket-entries, dockets 72046760/61/805, `date_filed >= 2026-12-02` |
| ECF 215, filed 12/09, Castel: protective order, on Chu's application with the Government's consent, covering third-party material Chu obtains under Rule 17 subpoenas and will disclose to the Government (4 pp, rendered and read) | RECAP, sha256 ca88a98668bdfd1a |
| No press report of the conference | 2 web searches, 11:2x ET, Inner City Press among the results (its last Chu item found is the July adjournment) |

**Whether the 2027-01-25 trial date stands:** still only **as last set**. The conference was held: the minute entry shows that. The labels show that some hearing date was set or reset and some motions were terminated. The public record does not say which. "Set/Reset Hearings" is the label a clerk uses both to confirm a trial or jury-selection date and to move one, so it does not tell us whether the trial moved. Nothing is inferred from silence.

**Forward view (unscored; not registered):**

| Outcome by 2027-01-29 | 12/09 view | Now | Why it moved |
|---|---|---|---|
| Trial starts the week of 1/25 | ~60% | **~55%** | The conference was held and the defence obtained a protective order for its trial subpoenas the same day, both signs of trial preparation. Against that, the conference entry carries "Set/Reset Hearings" with no public text, which leaves an adjournment as live as before. |
| Adjourned past that week | ~25% | **~30%** | The other S.D.N.Y. auto-fraud case (US v. James) moved three months on 12/08, on a defence motion, over Government opposition, in a "complex case". Different judge and different defendant, so it raises the adjournment branch only a little. |
| Plea before trial | ~15% | **~15%** | No change-of-plea entry. The 11/20 ruling (ECF 204) suppressed some family text chains but denied blanket suppression, so the Government's core evidence stands; that was known on 12/09. |

- **What I expect:** trial on or about 1/25 with jury selection that week; a written scheduling entry or order (jury questionnaire, exhibit-list dates, trial confirmation) on the feeds before the end of December.
- **The meaningful alternative:** a short adjournment set at the conference (the "Set/Reset" label), most plausibly into February or March, which would show as a memo endorsement or order in the next entries.
- **Horizon:** to 2027-01-29 for the trial start; the record should settle it by about 12/31.
- **What would change my mind:** a docket text or order with a new trial date (adjournment branch to ~90%); a "Change of Plea Hearing" entry or a plea-agreement letter (plea branch to ~80%); a trial-confirmation order or jury questionnaire set for January (trial branch to ~85%).
- **Investment implication:** none on its own. Tricolor is a private company in Chapter 7. The trial date changes when testimony could name new counterparties (OTTO-33, V3), not any listed instrument. TERRY gets the finding for a tradeability read anyway.

## 2. US v. Patrick James and Edward James, 1:26-cr-00029 (S.D.N.Y., Caproni): 12/08 status conference

| Fact | Source |
|---|---|
| Status conference held Tue 12/08; Patrick James's adjournment motion (ECF 160) **GRANTED**; Edward James did not oppose; the Government opposed (ECF 167, 169); the parties agreed the new date at the conference | ECF 187, Scheduling Order dated 12/08, header "Doc 187 Filed 12/08/26", sha256 a48468ae52413fb5 |
| **Trial ADJOURNED from 2/9/2027 to Mon 5/3/2027, 9:30 AM**; final pretrial conference 4/29/2027 2:30 PM; Speedy Trial time excluded 2/9 to 5/3/2027 | same |
| New pretrial dates: advice-of-counsel notice 1/28/2027; 3500/Giglio, exhibit and witness lists 3/19; motions in limine 3/25; jury documents and in-limine oppositions 4/8; defence Rule 16 4/15; defence exhibits 4/26 | same, p. 2 |
| The parties must propose a briefing schedule on the Government's motion to quash Patrick James's Rule 17(c) subpoena on non-party First Brands Group (ECF 184) | same |
| Expert and Daubert schedule adopted: defence experts 12/11, defence rebuttal 1/8, Government rebuttal 1/29, Daubert motions 2/12, oppositions 2/26, replies 3/12 (2027) | ECF 188, memo endorsed 12/09 |
| The 2/1/2027 pretrial conference (ECF 104) is not mentioned in ECF 187 | UNKNOWN whether it holds |

So what: public testimony on how First Brands' invoice fraud worked, and on who financed it, moves from February to May 2027. That is three months later, and earlier than the 6/21 the defence asked for.

## 3. First Brands Ch.7 (25-90399, S.D. Tex., Lopez): McHenry and the 12/11 deadline

| Fact | Source |
|---|---|
| Notice of Successful Bidder: **JessCo Brakes Inc.**, Tariff Assumption Bid of 12/07, chosen by both trustees; objection deadline 12/08 11:59 PM CT; Sale Hearing 12/09 1:00 PM CT | Dkt 4217, filed 12/08, text read |
| Proposed sale order: **$27,000,000** Tariff Assumption Bid; purchaser bears tariffs and customs duties; $210,336.26 cure payment to the landlord | Dkt 4222, filed 12/09 |
| No entered sale order and no minute entry for the 12/09 hearing through Dkt 4231 (12/10) and the 12/11 minute entry | feed 71483359 (window 12/07 onward, complete for those dates) |
| The Trustee's motion to extend the 12/11 administrative-claim objection deadline (Dkt 4162) is set for a virtual hearing **12/28 10:00 AM CT** | Dkt 4230 (12/10); minute entry 12/11 |
| The hearing on the Dkt 3699 administrative-expense application moved 12/15 to 1/22/2027 1:00 PM CT | minute entry 12/09 |

The $27M is a sale price for one facility's inventory and equipment. It is not a creditor recovery figure and moves no V2 rung.

## 4. OTTO-33: the plaintiff list of One William Street v. JPMorgan, 1:26-cv-01622-JSR

**Free sources tried and what each returned:**

| Source | Result |
|---|---|
| Web search (one query) | Caption and press only (Bloomberg, Law360, Banking Dive): dismissal 6/10, opinion 7/17; no plaintiff list |
| CourtListener search API (token), `docketNumber:"1:26-cv-01622"` | docket 72338587; party names for the whole docket, roles not given |
| CourtListener parties API (token) | each party's role: the Frost funds, St. Bernard and Guardian are **Plaintiffs**, not terminated |
| CourtListener docket-entries API (token), all 146 entries | entry 3 (2/26/2026), the summons request, lists the **30 original plaintiffs**: no Frost fund, no St. Bernard. ECF 86 (4/16/2026), the **First Amended Complaint**, adds them; Rule 7.1 statements ECF 87 to 92 (4/16 to 4/17) |
| RECAP PDF of ECF 86 (185 pp) | caption (p. 1) and paras 34 to 36 (p. 8) rendered and read: St. Bernard Opportunity Fund I, Ltd. (para 34), Advisors' Inner Circle Fund II - Frost Total Return Bond Fund (para 35), Frost Credit Fund (para 36); the complaint pleads the double-pledging scheme throughout (pp. 26 to 53) |
| Not used | PACER (paid, ask-first); NYSCEF (stopped); Law360 (stopped) |

**Result:** both live candidates were publicly named as plaintiffs alleging the Tricolor fraud on **2026-04-16**, before OTTO-33's 7/25 window. Under the row's own 12/01 branch ("if both were, no in-window candidate remains from this case"), **neither counts.** OTTO-33 stays OPEN to 12/31 with no live candidate. The current estimate is 70% → 15%; the scored probability is still the as-made 60%. The plaintiff-list half of WILL_QUEUE 858 is answered and can be dropped. The docket-export half still stands (Tricolor Ch.7 from Dkt 1516, and the PDF of Dkt 1408).

**Consequence to watch, not taken now:** if OTTO-33 resolves FALSIFIED at 12/31, V3's registered downgrade trigger ("no new counterparty named by 12/31 ⇒ this leg joins the two dead transmission legs") fires, and its score is re-read from its source cell then. No score moves today.

**Context, not graded:** the suit was dismissed (ECF 98, 6/10; opinion ECF 101, 7/16: the banks were "themselves victims of Tricolor's fraud"); an appeal was noticed 8/18 (ECF 103); a USCA mandate entered 11/30 (ECF 104), content not read.
