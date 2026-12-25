import re,datetime,shutil,json,hashlib
W='AGENTS/WALTER/';D=W+'research/2026-12-25_closeout/'
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def sub(s,prs):
    for a,b in prs:
        assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
    return s
# consumed
p=W+'inbox/processed/.consumed.tsv';t=open(p,newline='').read();assert t.endswith('\n') and '\r' not in t[-300:]
for f,n in [('2026-12-24_from-CORAL_concord-raised-43.9.md','read whole; Concord forecast since lowered to 42.2 ft, carried on SIG-W-20261225-002; watch for observed 44.0 or a county order kept'),('2026-12-24_from-VULCAN_card-021-clock-settled.md','read whole; S. 6088 presented 12/21, ten days end Fri 1/01; ZHAO already told by VULCAN; watch line updated')]:
    t+=f'2026-12-25\t{f}\tWALTER\tconsumed in live session (WALTER d6262a, {now}): {n}\n'
open(p,'w',newline='').write(t)
# registry
U={'WALTER':('2026-12-25','Full closeout 12/25, laptop: cards 20261225-001 (Fujairah correction) and -002 (Florida rivers)'),
'CORAL':('2026-12-24','Owner STATUS 12/24 16:58 ET: Concord raised to 43.9 ft; Moody affirmed Jacksonville; no colour, gate or score moved'),
'VULCAN':('2026-12-24','Owner STATUS 12/24 16:46 ET: S. 6088 presented 12/21, ten days end 1/01; Broadcom guarantees read; composite 16/25'),
'ZHAO':('2026-12-24','Owner STATUS 12/24 16:46 ET: odds of a numbered Chinese answer by 1/10 about 25% (was 20%), unscored; total 30/60'),
'FALCON':('2026-12-24','Owner commits 12/24 16:44 and 17:01 ET: Iraq standoff live, clash about 25%; Fujairah halt about 14%; no mark or gate changed'),
'DAEDALUS':('2026-12-25','Owner STATUS 12/25 11:12 ET: weekly scorecard provisional; session active'),
'PROME':('2026-12-25','SCRATCH: prome-a29 CLOSED OUT 12/25 10:53 ET, laptop')}
p=W+'REGISTRY.tsv';raw=open(p,newline='').read();nl='\r\n' if '\r\n' in raw else '\n';L=raw.split(nl);n=0
for i,l in enumerate(L):
    k=l.split('\t')
    if k[0] in U: assert len(k)==11; k[9],k[10]=U[k[0]];L[i]='\t'.join(k);n+=1
assert n==len(U);open(p,'w',newline='').write(nl.join(L))
# STATUS
p=W+'STATUS.md';s=open(p).read()
i=s.index('**December 24 Thursday, whole day (LAPTOP');j=s.index('\n',i);old=s[i:j]
new=f"""**December 25 Friday, late morning (LAPTOP, Opus 5.6, same window as 12/24; {now}):** no new boot; markets closed. Cards 20261225-001 and -002 (PRIORITY 1, ROUTINE 1; 1 correction; 0 cluster_mediating; 0 kills). **001 corrects 20261224-019: the fall in Gulf of Oman oil transfers (6 to 4 mb/d) was earlier in December and had bounced back by 12/19; the Fujairah refusals stand** (BRENT, by 12/28). **002: the Withlacoochee near Pinetta is forecast at major flood stage Tuesday (83.6 ft); Chipola near Altha 28.6 ft Tuesday; no record forecast** (CORAL). Third boot of 12/24 (16:33 ET) added cards 20261224-018 to -021, 21 on that day. **News since 14:09 ET 12/24 has not been read**, apart from email, bookmarks and searches to 16:40 ET 12/24.

December 24 whole-day paragraph rotated verbatim to SESSION_LOG.md at {now}."""
s=s[:i]+new+s[j:]
i=s.index('**Updated:** ');j=s.index('\n',i)
s=s[:i]+f"**Updated:** {now} — WALTER (LAPTOP WilliePOwen; window [d6262a]; Claude Code, Opus 5.6 claude-opus-5-6) **Tier 2 FULL closeout**, Will's word 11:31 ET 12/25. Prior full: 2026-12-24T21:19:01Z. Duties: LAST_COMPLETION.md § RESUME."+s[j:]
i=s.index('Closeout 2026-12-24T21:19:01Z: REGISTRY');j=s.index('\n',i)
s=s[:i]+f"Closeout {now}: REGISTRY step 13 refreshed 7 rows from owner headers or commits (CORAL, DAEDALUS, FALCON, PROME, VULCAN, WALTER, ZHAO); Status cells unchanged. Windows open on this machine at 11:19 ET: PROME (closed out 10:53 ET), FALCON, TERRY, CORAL, DAEDALUS. Every other desk is UNKNOWN, not DARK. Unfiled ACTION handoffs: LAST_COMPLETION.md item 1."+s[j:]
open(p,'w').write(s)
# SESSION_LOG
p=W+'SESSION_LOG.md';g=open(p).read()
e=f"""## {now} TIER 2 FULL CLOSEOUT — WALTER LAPTOP, Opus 5.6, window [d6262a], Will's word ("Okay lets close out here WALTER", 11:31 ET 12/25)

Continues the 16:33 ET 12/24 boot (PARTIAL; cards 20261224-018 to -021; third section of research/2026-12-24_walter-boot/BOOT-RECEIPT.md). 12/25: an essay Will asked for (essays/2026-12-25_what-i-let-go-by.md, 47b8e8bd86); checking it showed that FALCON had answered card 019 in its own files at 16:44 ET 12/24 and WALTER had not looked. Correction 20261225-001 on Will's word. 28 flood warnings read, carded as 20261225-002. CORAL and VULCAN packets filed.

**Rotated verbatim from STATUS.md at {now}:**

{old}

"""
k=g.index('## 2026-12-24T21:19:01Z TIER 2');open(p,'w').write(g[:k]+e+g[k:])
# LAST_COMPLETION
p=W+'LAST_COMPLETION.md';c=open(p).read();shutil.copy(p,D+'LC-ROTATED.md')
i=c.index('**Tier 1 LIGHT closeout (checkpoint)');j=c.index('\n',i)
c=c[:i]+f"**Tier 2 FULL closeout of Fri 2026-12-25 (stamp {now} by `date`), LAPTOP (WilliePOwen), Claude Code Opus 5.6 (claude-opus-5-6), window [d6262a]. Will's word 11:31 ET: 'Okay lets close out here WALTER'. The record it replaces is kept verbatim in research/2026-12-25_closeout/LC-ROTATED.md.**"+c[j:]
def para(c,a,new):
    assert c.count(a)==1,a; i=c.index(a);j=c.index('\n',i);return c[:i]+new+c[j:]
c=para(c,'**Day closed Thu 12/24.**',"**Do first: the news gap.** Nothing in Research-Intake after the 19:09Z 12/24 batch has been read. One scheduled collection succeeded at 11:36Z 12/25 and is waiting unread; the 20:39Z 12/24 run failed (push refused). US markets closed 12/25, open Mon 12/28.\n\n**Then read the replies.** Before sending new cards, read what desks wrote back on the last ACTION cards, in their own files. WALTER's own trial, offered to Will 12/25, one week from the next boot, no new rule: on 12/25 a day-old FALCON answer showed card 019 was wrong.")
c=para(c,'**Sweep state:**',"**Sweep state:** last card **20261225-002**; stamp the next card from `date`. Research-Intake read and marked through data/2026-12-24/news.json (collected 19:09Z). X bookmarks marked (scan 21:35Z 12/24). Inbox 0; dropzone 0. Filing watch last run 12/24 evening. Floods read and marked 11:33 ET 12/25.")
c=para(c,'Gmail coverage cutoff:',"Gmail coverage cutoff: 2026-12-24T21:35:00Z. No email read on 12/25. Six Sun Sentinel items of 12/24 seen by snippet only and left in the inbox.")
c=para(c,'Calendar coverage cutoff:',"Calendar coverage cutoff: 2026-12-24T21:40:00Z (step 7i not run on 12/25; research/2026-12-24_walter-boot/CALENDAR-RECONCILIATION.tsv).")
c=para(c,'- **S. 6088, the chip bill (021):**',"- **S. 6088, the chip bill (021):** presented to the president 12/21 (VULCAN, govinfo); his ten days end **Fri 1/01** by VULCAN's count. Trump told NBC 12/24 he will sign. Last checked 12/24 16:40 ET: not signed. The signing, a veto message or a final adjournment goes to VULCAN the day it is seen, and to ZHAO.")
c=para(c,'- **Panhandle floods (003, 007, 011; CORAL owns):**',"- **Florida rivers (20261225-002; CORAL owns; read 11:31 ET 12/25):** Withlacoochee near Pinetta 83.6 ft Tue, major (83.0); Chipola near Altha 28.6 ft Tue, at Marianna 23.9 ft Sun (homes surrounded at 23); Concord 42.2 ft Sun (major 44.0; **observed 44.0 or any county order goes to CORAL**); Bruce 19.0 ft Sun. Crestview peaked 12.9 ft, 0.1 under the homes level. Mossy Head gauge still silent: a published crest (20 ft or more opens FL-FLOOD-2026-12), flooded-home count or emergency order goes to CORAL.")
c=para(c,'- **Jurf al-Sakhar (018):**',"- **Iraq (018; FALCON answered):** the 12/24 explosion is not counted as the clash. Standoff live; deadly clash about 25% to 12/29; Basra crude stop 20%, about 27% if a clash comes. An official finding on the blast goes to FALCON.")
c=para(c,'- **Fujairah (019):**',"- **Fujairah (019, corrected by 20261225-001):** some owners refusing calls (Lloyd's List). The 6 to 4 mb/d fall was earlier in December and had bounced back; no volume reading after 12/22 found. FALCON halt odds about 14% to 12/29. A NAMED large owner or insurer stopping calls, or transfers down after 12/22, goes to FALCON, BRENT and PROME.")
c=para(c,'- **Baghdad:**',"- **Baghdad:** Kataib Hezbollah convoy reported for Friday evening 12/25; outcome not read.")
c=para(c,'1. **ACTION handoffs still',"1. **ACTION handoffs still in the owner's inbox (11:33 ET 12/25):** BRENT 20261224-019 and 20261225-001 (window Mon 12/28, DOCKET 1802), CORAL 20261225-002 (by Sun 12/27), CARL 20261223-025 (China has since confirmed: 20261224-002), FLG 20261223-006. Moved is not proof of a grade. CATO 20261019-012 is Will's own.")
def sect(c,h,nh,body):
    i=c.index('\n'+h+'\n')+1;j=c.index('\n'+nh,i)+1;return c[:i]+h+'\n\n'+body+'\n\n'+c[j:]
c=sect(c,'## STATUS','## CHANGED',"Tier 2 full closeout. Since the 12/24 full closeout: 6 cards (20261224-018 to -021, 20261225-001 and -002; PRIORITY 4, ROUTINE 2; FLASH and IMMEDIATE 0), 1 correction, 0 cluster_mediating, 0 kills. Filter posture BALANCED.")
c=sect(c,'## CHANGED','## RESULT',"- The six cards above; banner on 20261224-019; register row COR-20261225-01.\n- An essay Will asked for (essays/2026-12-25_what-i-let-go-by.md); it states no rule.\n- REGISTRY 7 rows; CORAL and VULCAN packets filed.")
c=sect(c,'## RESULT','## GAPS',"- Card 019 weakened: only the refusals stand as a sign of strain at the transfer hubs.\n- The Florida flood risk moved east and later: Withlacoochee and Chipola, Sunday to Tuesday. No forecast record; no registered flood line reached.")
c=sect(c,'## GAPS','## WILL_NEEDS',"- **Not read since 12/24:** Research-Intake after 19:09Z, Gmail and X after 21:35Z, scheduled releases after 21:40Z (Japan's 12/25 budget among them), filings, UKMTO. Unread, not clear.\n- **No threshold scan on 12/25:** markets closed; last prices are the 12/24 closes in STATUS.\n- **Own error, corrected:** 019 printed an old, reversed fall in oil transfers beside this week's news. It did say the figure was untraced.\n- **Boot of 12/24 16:33 ET was PARTIAL** (BOOT-RECEIPT.md, third section).\n- One page FALCON used (byteseu.com) did not connect on one try; not a refusal, not retried.\n- **MCP servers down:** desktop-commander, discord, mtnewswire. None needed.")
# receipt
i=c.index('**Tier 2 FULL, laptop, 2026-12-24T21:19:01Z.**');j=c.index('\n',i)
c=c[:i]+f"**Tier 2 FULL, laptop, {now}.** RECEIPT_TEXT"+c[j:]
ev=[D+'flood-scan-at-mark.txt',D+'flood-warnings-1131ET.txt','AGENTS/WALTER/research/2026-12-25_fujairah-correction/cards1.json','AGENTS/WALTER/research/2026-12-24_walter-boot/BOOT-RECEIPT.md']
r={"schema":1,"as_of":now,"next_review":"2026-12-28","publication":[{"commit":"a7878b615d","state":"published","note":"cards 20261224-018 to -021"},{"commit":"CARDCOMMIT1","state":"pending","note":"card 20261225-001"},{"commit":"CARDCOMMIT2","state":"pending","note":"card 20261225-002"}],
"delivery":{"signal_date":"20261225","total":8,"delivered":0},"owner_review":{"scope":"manual evidence review; no automatic completion","evidence":[{"path":e,"sha256":hashlib.sha256(open(e,'rb').read()).hexdigest()} for e in ev]},
"procedure":{"tier":"full","boot":"laptop, 12/24 16:33 ET, PARTIAL, Opus 5.6","session":"12/24 16:33 ET to 12/25 closeout: cards 20261224-018 to -021, 20261225-001 and -002; essay"}}
i=c.index('<!-- CLOSEOUT_RECEIPT_JSON');k='END_CLOSEOUT_RECEIPT -->';j=c.index(k)
c=c[:i]+'<!-- CLOSEOUT_RECEIPT_JSON\n'+json.dumps(r,indent=1)+'\n'+c[j:]
open(p,'w').write(c);print(now)
