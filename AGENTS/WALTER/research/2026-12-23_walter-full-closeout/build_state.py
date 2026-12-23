# One-off: steps 13, 12, 14 for the 2026-12-23 full closeout. Asserts every anchor before writing.
import re,datetime
Z=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
W='AGENTS/WALTER/'
rd=lambda p:open(p,encoding='utf-8',newline='').read()
def wr(p,s): open(p,'w',encoding='utf-8',newline='').write(s)
foc={
'BOND':'Owner STATUS 12/23 13:07 ET: 5-year TIPS reopening registered clean; property refinancing fail share corrected to 36.2%; no score moved',
'BRENT':'Owner STATUS 12/23 15:31 ET: WAIT, nothing armed; Basra exports officially running, barrels unmeasured; BG-02 not met',
'CARL':'Owner STATUS 12/23 10:43 ET (D:L1275): November saving rate 4.2%, October revised to 4.3%; no score change, 52/70',
'CORAL':'Owner STATUS 12/23 13:04 ET: Panhandle flood re-read; no colour, gate or score moved',
'CREED':'Owner STATUS 12/23 12:49 ET, Will-directed: Starwood dividend cut 31%, 7 of 11 commercial mortgage lenders have cut; refinancing fail share 36.2%; no trigger fired; 30/45',
'FALCON':'Owner STATUS block 12/23 12:15 ET: three tankers hit south of Basra 12/23; no mark, registered odds or gate changed',
'FERT':'Owner STATUS 12/23 11:04 ET (D:L1269): India tender lowest offers $360.10 and $364.50, FERT-15 MISS; China fifth export round began 12/22',
'HAWK':"Owner STATUS 12/22 22:34 ET, Will window: CUBA-01 installed YELLOW on Will's word; no other mark, band or gate moved",
'ISHM':'Owner STATUS 12/23 10:39 ET (D:L1724): November durables, Q3 GDP third estimate, Richmond read at the issuers; no score moved',
'LABOR':'Owner STATUS 12/23 10:49 ET (D:L1723): claims 181,000 w/e 12/19, band A; Kill B rule installed, count 0 of 5; 24/80',
'OSPREY':'Owner STATUS 12/22 20:56 ET: marks 5/4/1 unchanged; Ilsky 12/19 anchor, leg A 3/14, earliest 1/02/2027; no newer strike found',
'REGINALD':'Owner STATUS 12/23 10:58 ET (D:L1838): bank half of the bank-against-securitized comparison added; market state still the 12/22 close; no trigger moved',
'SAM':'Owner STATUS 12/22 18:24 ET, Will window: 15 completed closes above 160, leg LIVE not FIRED; view unchanged',
'TERRY':'Owner STATUS 12/23 morning (D:L1835): no order exists; no QQQ or KRE card. Its one card, WILL_QUEUE 958, was rejected by Will 12/23 11:52 ET, after this header',
'VULCAN':'Owner STATUS 12/23 10:43 ET (D:L1836): no filed term found that a Nvidia rating cut triggers; S. 6088 not signed at 10:40 ET; composite 16/25',
'YURI':'Owner STATUS 12/23 late morning: ceasefire window 16:01 ET 12/23 to 16:01 ET 12/25 by Russian order; no signed two-party text located',
'PROME':'SCRATCH 12/23 15:28 ET: prome-ebe OPEN, checkpointed on the desktop; end-of-day closeout still owed; BRENT window open',
'WALTER':'Full closeout 12/23 desktop, Will window: cards 20261223-001 to -017'}
d22={'HAWK','OSPREY','SAM'}
p=W+'REGISTRY.tsv';L=rd(p).split('\n');n=0
for i,l in enumerate(L):
    c=l.split('\t')
    if c[0] in foc: assert len(c)==11; c[9]='2026-12-22' if c[0] in d22 else '2026-12-23'; c[10]=foc[c[0]]; L[i]='\t'.join(c); n+=1
assert n==len(foc),n
p13='\n'.join(L)
s=rd(W+'STATUS.md')
h=re.search(r'^\*\*Updated:\*\* .*$',s,re.M).group()
s=s.replace(h,f"**Updated:** {Z} — WALTER (DESKTOP DESKTOP-BC6EF81; Will's own window [26907e]; Claude Code, Opus 5.6 claude-opus-5-6) **Tier 2 FULL closeout** on Will's 'please close out and push to github' (15:32 ET 12/23), before the 16:00 ET close. Prior full: 2026-12-22T23:22:34Z (laptop). Duties: LAST_COMPLETION.md § RESUME.")
paras=[m.group() for m in re.finditer(r'\*\*December 21 Monday, (?:afternoon|morning).*?\n\n',s,re.S)];assert len(paras)==2,len(paras)
s=s.replace(paras[0],'').replace(paras[1],f"December 21 Monday paragraphs (two) and the December 18 and 21 observation rows rotated verbatim to SESSION_LOG.md at {Z}.\n\n")
new=f"""**December 23 Wednesday, boot to Tier 2 full closeout (DESKTOP, Will's own window, Opus 5.6; {Z}):** boot PARTIAL (research/2026-12-23_walter-boot/BOOT-RECEIPT.md). Cards 20261223-001 to -017 (17: PRIORITY 6, ROUTINE 11; 0 cluster_mediating; 0 kills; 0 corrections). **011 and 013 PRIORITY: three tankers hit south of Basra on 12/23; 015: Iraq's Oil Ministry denies on record that exports stopped, one unnamed source says none was exported, nobody gives a volume** (FALCON, BRENT). **001: Qatari gas carrier Al Shamal hit 12/22.** **002, 009, 014, 016: Florida Panhandle floods; the Chipola near Altha is forecast to crest at 25.8 ft Friday, above the 23.0 ft at which houses start to flood; no flash flood emergency, no major-stage forecast in the Panhandle** (CORAL). 003: core PCE and GDP. 004: new-home sales 562K. 012: PJM's monitor urges a halt to data-center hookups. 017: California coastal flood warnings to 12/26 (AEOLUS). **WQ-970 (Will 14:57 ET): the row-correction rule is drafted and tested but NOT live; it waits on a DAEDALUS checker change** (research/2026-12-23_wq970-row-corrections/). INFO-copy sample: 69% of read copies left a record (research/2026-12-23_info-copy-sample/). **No WALTER-registered line fired through 15:30 ET; the 12/23 closes were NOT read.** REGISTRY 18 rows refreshed.

"""
assert s.count('## BOTTOM LINE\n\n')==1
s=s.replace('## BOTTOM LINE\n\n','## BOTTOM LINE\n\n'+new,1)
rows=re.findall(r'^\| December (?:21 Monday|18 Friday).*\n',s,re.M);assert len(rows)==3,len(rows)
for r in rows: s=s.replace(r,'')
row="| December 23 Wednesday, 15:30 ET, **before the close** (vendor yfinance; VIX last bar 14:15 ET, 10-year 13:55 ET, oil 15:20 ET; flood gauges 19:15 to 19:30Z) | S&P 500 7,361.25 (7,301.82 to 7,364.93), VIX 15.83 (high 17.50, low 15.78), **KRE 60.91 (low 60.56; REG-T-01 needs a close under 60.00, 1.5% away; the 12/23 close is UNREAD)**, QQQ 675.31, SMH 448.23, Nvidia 139.61, WAL 62.53, OZK 43.67. 10-year 5.028 vendor; HENRY's RED clears at 5.00 or lower on the Treasury par read, UNREAD for 12/23. Brent February BZG27 90.72, WTI February CLG27 81.51. EURUSD 1.0681. USDJPY 161.81. HY 357 bp, CCC 1,342 [12/21]. Cushing about 25.4M [w/e 12/18, Reuters summary, page not read; BRENT holds the primary read]. Flood: Sanford 8.18 ft (line 9.5), Astor 4.00 (4.5), Cocoa 16.54 (17.2): all under. The full registry scan ran at the boot only. |\n"
a='| December 22 Tuesday close and evening';assert s.count(a)==1
s=s.replace(a,row+a)
i=s.index('## NETWORK AWARENESS');j=s.index('## Active LIAISON')
s=s[:i]+f"""## NETWORK AWARENESS

Closeout {Z}: REGISTRY step 13 refreshed 18 rows from owner headers (12/23: BOND, BRENT, CARL, CORAL, CREED, FALCON, FERT, ISHM, LABOR, REGINALD, TERRY, VULCAN, YURI, PROME, WALTER; 12/22 evening: HAWK, OSPREY, SAM); Status cells unchanged. HOMER, LIQUID and VIOLET rows already carry their latest header or were not re-read. ListAgents at 15:32 ET showed no other session on this machine; PROME's page says prome-ebe is checkpointed and a BRENT window is open, and BRENT's files changed during this closeout. Cloud sessions and the laptop are not visible here, so every other desk is UNKNOWN, not DARK. Unfiled ACTION handoffs: LAST_COMPLETION.md item 1.

"""+s[j:]
sl=rd(W+'SESSION_LOG.md')
e=f"""## {Z} TIER 2 FULL CLOSEOUT — WALTER DESKTOP, Opus 5.6, Will's own window [26907e], Will's word ('please close out and push to github', 15:32 ET 12/23)

No light closeout preceded it. **Day:** 17 cards (PRIORITY 6, ROUTINE 11), 0 cluster_mediating, 0 kills, 0 corrections. Cards 001 to 008 at the boot; 009 to 014 midday (floods, small items, UKMTO 266, PJM monitor, three Basra tankers); 015 (Iraq Oil Ministry, from BRENT), 016 (Chipola and Choctawhatchee), 017 (California coastal, Apalachicola) in the afternoon. **For PROME:** one-week INFO-copy sample (678 copies, 577 read, 396 with a record; 78a3bada60). WALTER first recommended trimming cards at 7 or more desks; PROME's re-cut by card type showed the weak group was corrections, and WALTER withdrew the trim. **WQ-970:** row-correction rule drafted, 67 of 67 tests, replay 65 inbox copies to 10; not live, because scripts/corrections_boot_check.py --write-compliance (DAEDALUS) would fail every narrowed row. Live specs and tools unchanged (v0.38). News lane marked through 2026-12-23 11:37Z; bookmarks 6, live reader test 10:52 ET rc 0. Step 13: 18 REGISTRY rows. 12(c) BALANCED, no flag change. **Own slips:** told Will claims would come 12/24 when they printed today; told Will the Horton card was still open after he had ruled it; card 003 stamps the 10-year 9:15 ET for 10:15; card 017's source line gives a read time (20:37Z) later than its dispatch (20:34:59Z), typed not taken from a command; the flood list was marked with one alert (Apalachicola, 15:33 ET) not yet read, read minutes later and carded in 017.

**Rotated verbatim from STATUS.md at {Z}:**

"""+''.join(paras)+''.join(rows)+'\n'
m=rd(W+'MEMORY.md')
notes=re.findall(r'^December 2[01] (?:Sunday|Monday) \(Opus 5\.5, DESKTOP.*\n',m,re.M);assert len(notes)==2,len(notes)
for x in notes: m=m.replace(x,'')
if not m.endswith('\n'): m+='\n'
m+=f"December 23 Wednesday (Opus 5.6, DESKTOP, Will's own window [26907e]; the 12/20 and 12/21 notes rotated verbatim to MEMORY_PROMOTED.md § Rotation {Z}): (1) **Split a count by card type before recommending from it.** The width table pointed at cards sent to 7 or more desks; the cause was correction cards (PROME's re-cut). (2) **Before a rule change goes live, run its output through every checker that reads it,** another desk's included: DAEDALUS's write-compliance would have failed each correct narrowed row (WQ-970). (3) In a holiday week, check each weekly release for a moved date: claims printed Wednesday. (4) Read the flood list, then mark; a new alert can arrive between, so compare the marked count with the read count.\n"
a='latest § Rotation 2026-12-21T01:05:14Z';assert m.count(a)==1
m=m.replace(a,f'latest § Rotation {Z} (the 12/20 desktop and 12/21 notes); prior 2026-12-21T01:05:14Z')
mp=rd(W+'MEMORY_PROMOTED.md').rstrip('\n')+f"\n\n## Rotation {Z} — December 20 (DESKTOP) and December 21 session notes, VERBATIM\n\n"+''.join(notes)
wr(W+'REGISTRY.tsv',p13);wr(W+'STATUS.md',s);wr(W+'SESSION_LOG.md',e+sl);wr(W+'MEMORY.md',m);wr(W+'MEMORY_PROMOTED.md',mp)
print(Z,len(s.encode()),len(m.encode()))
