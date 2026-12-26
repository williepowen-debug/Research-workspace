import datetime,shutil,json,hashlib
W='AGENTS/WALTER/';D=W+'research/2026-12-25_night-closeout/';B=W+'research/2026-12-25_evening-boot/'
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def line(c,a,new):
    assert c.count(a)==1,(c.count(a),a); i=c.index(a); j=c.index('\n',i); return c[:i]+new+c[j:]
def sect(c,h,nh,body):
    i=c.index('\n'+h+'\n')+1;j=c.index('\n'+nh,i)+1;return c[:i]+h+'\n\n'+body+'\n\n'+c[j:]
# registry
U={'WALTER':'Full closeout 12/25 night, laptop: cards 20261225-003 to -011; two corrections',
'FALCON':'Owner STATUS 12/25 22:44 ET: Jubail hit and Kpler page move no odds; Basra stop 20%, Fujairah halt 14%',
'BRENT':'Owner STATUS 12/25 22:37 ET: December Saudi and Iraqi exports UNKNOWN; BG-02 NOT MET; stance WAIT',
'DAEDALUS':'Owner STATUS 12/25 11:46 ET: session closed; weekly scorecard provisional',
'PROME':'SCRATCH: prome-688 CLOSED OUT 12/25 23:06 ET, laptop'}
p=W+'REGISTRY.tsv';raw=open(p,newline='').read();nl='\r\n' if '\r\n' in raw else '\n';L=raw.split(nl);n=0
for i,l in enumerate(L):
    k=l.split('\t')
    if k[0] in U: assert len(k)==11; k[9],k[10]='2026-12-25',U[k[0]];L[i]='\t'.join(k);n+=1
assert n==len(U);open(p,'w',newline='').write(nl.join(L))
# STATUS
p=W+'STATUS.md';s=open(p).read()
i=s.index('**December 25 Friday, late morning');j=s.index('\n',i);old=s[i:j]
new=f"""**December 25 Friday, evening boot to night (LAPTOP, Opus 5.6; {now}):** boot PARTIAL (research/2026-12-25_evening-boot/BOOT-RECEIPT.md). Markets closed; no new line fired on the 12/24 closes. Cards 20261225-003 to -011; the whole day is 11 (PRIORITY 7, ROUTINE 4; 3 corrections; 0 cluster_mediating; 0 kills). **008 and 011: Saudi crude loadings read lower in early December on Kpler's own page (about 5.18 mb/d against 6.36 in November); the full month and Iraq's direction are UNKNOWN; BG-02 NOT MET (BRENT).** **003, 005, 009: a tanker was hit off Jubail, in water already hit four times since October; Kataib Hezbollah claims an attack on a US base in Kuwait, unconfirmed. FALCON moved no odds.** **006: Trump gives "the next couple of weeks" to decide on Cuba (HAWK).** **010: river crests raised, Withlacoochee near Pinetta 84.3 ft Tuesday, major (CORAL).**

December 25 late-morning paragraph rotated verbatim to SESSION_LOG.md at {now}."""
s=s[:i]+new+s[j:]
s=line(s,'**Updated:** ',f"**Updated:** {now} — WALTER (LAPTOP WilliePOwen; window [f1f314]; Claude Code, Opus 5.6 claude-opus-5-6) **Tier 2 FULL closeout**, Will's word 23:48 ET 12/25. Prior full: 2026-12-25T16:33:33Z. Duties: LAST_COMPLETION.md § RESUME.")
s=line(s,'Closeout 2026-12-25T16:33:33Z: REGISTRY',f"Closeout {now}: REGISTRY step 13 refreshed 5 rows from owner headers (BRENT, DAEDALUS, FALCON, PROME, WALTER); RED, CORAL and TERRY were refreshed at the evening boot; Status cells unchanged. Windows listed on this machine about 22:25 ET: PROME (closed out 23:06 ET), NEXUS, HORATIO, RED. BRENT and FALCON answered cards after that. Every other desk is UNKNOWN, not DARK. Unfiled ACTION handoffs: LAST_COMPLETION.md item 1.")
open(p,'w').write(s)
# SESSION_LOG
p=W+'SESSION_LOG.md';g=open(p).read();k=g.index('## 2026-12-25T22:58:51Z light-closeout')
e=f"""## {now} TIER 2 FULL CLOSEOUT — WALTER LAPTOP, Opus 5.6, window [f1f314], Will's word ("lets close out here", 23:48 ET 12/25)

Will-launched evening boot (PARTIAL), then "see what else you can find": cards 20261225-003 to -011. FALCON and BRENT both answered the same night through PROME. Corrections of WALTER's own cards: 009 (of 003, which called the Jubail hit a spread to new water; four earlier hits were in FALCON's ledger) and 011 (of 008, which carried a relayed Kpler rise that Kpler's own page does not show). Both errors were also said to Will in chat and corrected there.

**Rotated verbatim from STATUS.md at {now}:**

{old}

"""
open(p,'w').write(g[:k]+e+g[k:])
# LAST_COMPLETION
p=W+'LAST_COMPLETION.md';c=open(p).read();shutil.copy(p,D+'LC-ROTATED.md')
c=line(c,'**Tier 2 FULL closeout of Fri 2026-12-25',f"**Tier 2 FULL closeout of Fri 2026-12-25, night (stamp {now} by `date`), LAPTOP (WilliePOwen), Claude Code Opus 5.6 (claude-opus-5-6), window [f1f314]. Will's word 23:48 ET: 'lets close out here'. The record it replaces is kept verbatim in research/2026-12-25_night-closeout/LC-ROTATED.md.**")
c=line(c,'**Updated by the evening boot',"**News position:** Research-Intake is read and marked through data/2026-12-25/news.json (collected 20:35Z). Nothing collected after that has been read. US markets reopen Mon 12/28; oil futures Sunday evening 12/27.")
c=line(c,'**Owed answers (2026-12-25 late evening):**',"**Owed answers:** HAWK on 20261225-006 (Cuba) and CORAL on -010 (crests; Concord peaks Sat 12/26, before CORAL's Monday read). BRENT answered -008 and FALCON answered -003, -005 and -011: no odds moved, BG-02 NOT MET. TERRY has -011 on the BOARD only; PROME names it in TERRY's Monday brief (DOCKET line 1895). Watch for FALCON: a name, cargo or destination for the UKMTO 270 ship.")
c=line(c,'**Sweep state:**',"**Sweep state:** last card **20261225-011**; stamp the next card from `date`. X bookmarks marked (scan 22:53Z 12/25). Inbox 0; dropzone 0. Filing watch run 12/25 evening, 0 open. Floods read and marked about 22:50 ET 12/25; 0 new at 23:49 ET.")
c=line(c,'Gmail coverage cutoff:',"Gmail coverage cutoff: 2026-12-25T22:50:00Z (UKMTO only: searched again about 04:55Z 12/26, nothing after warning 270). Six Sun Sentinel items of 12/25 and six of 12/24 seen by snippet only and left in the inbox.")
c=line(c,'Calendar coverage cutoff:',"Calendar coverage cutoff: 2026-12-25T22:53:00Z (research/2026-12-25_evening-boot/CALENDAR-RECONCILIATION.tsv; H.4.1 custody as of 12/23 still owed to BOND, the Fed page still showed the 12/17 release about 23:55 ET).")
c=line(c,'- **UKMTO 270 seen',"- **UKMTO 270 seen; 271 or later:** tell PROME; also tell it if a death is officially confirmed or an owner or Oman halts the Sohar or Shinas anchorages. A sinking, a mine on a hull or an attack on a US ship goes FLASH. FALCON: one tanker and one tug hit; AL TARF probably 268, not settled; halt odds off Sohar or Shinas about 8%.\n- **December Gulf exports (008, 011):** a statement naming lost barrels goes to BRENT at once (it tests BG-02); so does a tracker figure past 12/20 with scope stated, or Ras Tanura berths reported empty or full. A reported loading stop there because of an attack goes to FALCON too.\n- **Kuwait base claim (005):** a US confirmation, casualty or denial, or a US strike in Iraq, goes to FALCON and HAWK. **Cuba (006):** a decision, date or troop order goes to HAWK, and CORAL for Florida.")
c=line(c,'- **Florida rivers (20261225-002',"- **Florida rivers (20261225-010; CORAL owns; read about 22:40 ET 12/25, forecasts):** Withlacoochee near Pinetta 84.3 ft Tue (major 83); Concord 43.1 ft Sat afternoon (major 44; **observed 44.0 or any county order goes to CORAL**); Marianna 24.6 ft Sun (homes surrounded at 23, major 26); Altha 28.7 ft Tue (major 30); Bloxham 22.6 ft Mon; Bruce 19.0 ft Sun. Mossy Head gauge still silent: a published crest (20 ft or more opens FL-FLOOD-2026-12), flooded-home count or emergency order goes to CORAL.")
c=c.replace('two searches found no report that it ran: UNKNOWN','three searches found no report that it ran: UNKNOWN')
c=c.replace("**Dated ahead:** Russia-Ukraine truce window ends 16:01 ET 12/25. **Fri 12/25:** Japan's budget and bond plan (SAM). **Sun 12/27:**","**Dated ahead:** Russia-Ukraine truce windows 12/31 to 1/02 and 1/06 to 1/08. **Sat 12/26:** Iraqi delegation to Tehran (reported). **Sun 12/27:**")
c=line(c,"1. **ACTION handoffs still","1. **ACTION handoffs still in the owner's inbox (23:50 ET 12/25):** HAWK 20261225-006, CORAL 20261225-010, CARL 20261223-025 (China has since confirmed: 20261224-002), FLG 20261223-006. Moved is not proof of a grade. CATO 20261019-012 is Will's own.")
c=line(c,'Run `hostname` at boot.',c[c.index('Run `hostname` at boot.'):c.index('\n',c.index('Run `hostname` at boot.'))]+" Before writing that an event is new or has spread, search the owner's ledger for earlier ones. Before carding a data firm's figure from a relay, look for the firm's own page.")
c=sect(c,'## STATUS','## CHANGED',"Tier 2 full closeout. Since the 16:33Z full closeout: 9 cards (20261225-003 to -011; PRIORITY 6, ROUTINE 3; FLASH and IMMEDIATE 0), 2 corrections, 0 cluster_mediating, 0 kills. Filter posture BALANCED.")
c=sect(c,'## CHANGED','## RESULT',"- The nine cards above; banners on 20261225-003 and -008; register rows COR-20261225-02 and -03.\n- Four batches closed at the boot (280 items). Help text of dispatch_card.py names the four confidence words.\n- REGISTRY 8 rows today; packets from FALCON and PROME filed.")
c=sect(c,'## RESULT','## GAPS',"- Saudi crude loadings look lower in early December. No lost supply is shown; cause not established; nothing dated after 12/22 measures this week's attacks.\n- The Jubail hit and the Kuwait claim moved none of FALCON's odds.\n- Three north Florida crests rose; Pinetta on Tuesday is the largest. No registered flood line reached.")
c=sect(c,'## GAPS','## WILL_NEEDS',"- **Boot was PARTIAL:** Nebius and Bank OZK are outside the filing watch (Nebius read by hand, latest 6-K 11/12; Bank OZK one web search only); BOARD, 48-hour ledgers and some reference files read in part.\n- **Not read:** Research-Intake after 20:35Z, email other than UKMTO after 22:50Z, bookmarks after 22:53Z 12/25. Unread, not clear.\n- **Own errors, corrected with Will and on the BOARD:** 003 read a repeat hit off Jubail as a spread; 008 carried a relayed Kpler figure without looking for Kpler's own page.\n- **Unknown:** the Baghdad convoy, the UKMTO 270 ship's name, the 12/23 Fed custody figure.\n- **MCP servers down:** desktop-commander, discord, mtnewswire. None needed.")
c=sect(c,'## WILL_NEEDS','## FOLLOW-UP',"- **WILL_QUEUE 941 (his hands):** PJM login refused since 12/18; needed before about 12/30.\n- **WILL_QUEUE 986 (his hands):** two EIA downloads, before about 1/12.\n- **WILL_QUEUE 966 (his hands):** Gmail labels and filters; the rig-count filter must match the subject too.\n- **WILL_QUEUE 728 (his hands):** laptop memory setting.\n- **Gmail trial decision on Sun 2027-01-03:** keep, trim or drop.")
rows=[l.split('\t') for l in open(W+'routed/delivery_log.tsv') if '\tSIG-W-20261225-' in l]
tot=len(rows);dl=sum(r[7]=='delivered' for r in rows)
c=line(c,'**Tier 2 FULL, laptop, 2026-12-25T16:33:33Z.**',f"**Tier 2 FULL, laptop, {now}.** Covers the evening boot (PARTIAL) and the session after it. Delivery rows for 12/25: {tot}, {dl} delivered; delivered is not consumed. **Gmail trial counts (7k), since the last full closeout:** 18 threads, 12 read, 6 by snippet; two UKMTO kept, ten Google Alerts trashed. RECEIPT_TEXT")
ev=[B+'BOOT-RECEIPT.md',B+'cards2.json',B+'cards3.json',B+'cards4.json',B+'cards5.json','AGENTS/BRENT/research/2026-12-25_december-exports-bg02/NOTE.md']
r={"schema":1,"as_of":now,"next_review":"2026-12-28","publication":[{"commit":h,"state":"published","note":t} for h,t in [("6fd3d8d5b2","cards 20261225-003, -004"),("443f34d58e","cards 20261225-005 to -007"),("b72254f7bc","cards 20261225-008, -009"),("3b888e3e40","card 20261225-010"),("355087a17d","card 20261225-011")]],
"delivery":{"signal_date":"20261225","total":tot,"delivered":dl},"owner_review":{"scope":"manual evidence review; no automatic completion","evidence":[{"path":e,"sha256":hashlib.sha256(open(e,'rb').read()).hexdigest()} for e in ev]},
"procedure":{"tier":"full","boot":"laptop, 12/25 evening, PARTIAL, Opus 5.6","session":"cards 20261225-003 to -011"}}
i=c.index('<!-- CLOSEOUT_RECEIPT_JSON');j=c.index('END_CLOSEOUT_RECEIPT -->')
c=c[:i]+'<!-- CLOSEOUT_RECEIPT_JSON\n'+json.dumps(r,indent=1)+'\n'+c[j:]
open(p,'w').write(c);print(now,tot,dl)
