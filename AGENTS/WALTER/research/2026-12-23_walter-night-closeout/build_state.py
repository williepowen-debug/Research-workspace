# One-off: steps 13, 12, 14 for the 2026-12-23 night full closeout. Asserts anchors before writing.
import re,datetime
Z=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
W='AGENTS/WALTER/'
rd=lambda p:open(p,encoding='utf-8',newline='').read()
def wr(p,s): open(p,'w',encoding='utf-8',newline='').write(s)
foc={
'TERRY':'Owner STATUS 12/23 16:47 ET: no order exists, no card with Will; DHI card REJECTED (WQ-958 B); QQQ and KRE no card',
'DAEDALUS':'Owner STATUS 12/23 17:06 ET, Will window: WQ-970 read and checker exception done; Staleness Sweep 9 and Gate Basis Sweep 5 done; LIQUID and FERT gate wording needs owners',
'QUBE':'Owner STATUS 12/23 16:39 ET: QQQ 677.26, close routine done; card watch over',
'HENRY':'Owner STATUS 12/23 16:37 ET: 10-year 5.03, RED stands; core PCE +0.2% not fired; KRE red not fired; VIX 15.68 provisional',
'KREW':'Owner STATUS 12/23 16:38 ET: KRE 61.01, KRW-02 not resolved, odds 40% at or under 60 by 12/31 (was 55%)',
'VIOLET':'Owner STATUS 12/23 after the close: official levels are the 12/22 Cboe close; January index step in HY is arithmetic, not relief; no letter changed',
'REGINALD':'Owner STATUS 12/23 16:22 ET (D:L1623): close graded, nothing fired; inbox 4 to 0; no score or trigger moved',
'ZHAO':'Owner STATUS 12/23 16:12 ET (D:L1514): Vanke second-note vote not found, expect 12/24; weak local-government spread 115.1 bp, V4 goes to 3 on a 12/24 close over 100',
'PROME':'SCRATCH 12/23 15:57 ET: prome-ffc OPEN on the laptop (Fable 5.2) after the machine switch',
'WALTER':'Full closeout 12/23 night, laptop, Will window: cards 20261223-018 to -029'}
p=W+'REGISTRY.tsv';L=rd(p).split('\n');n=0
for i,l in enumerate(L):
    c=l.split('\t')
    if c[0] in foc: assert len(c)==11,c; c[9]='2026-12-23'; c[10]=foc[c[0]]; L[i]='\t'.join(c); n+=1
assert n==len(foc),n
s=rd(W+'STATUS.md')
h=re.search(r'^\*\*Updated:\*\* .*$',s,re.M).group()
s=s.replace(h,f"**Updated:** {Z} — WALTER (LAPTOP WilliePOwen; Will's own window [2611b4]; Claude Code, Opus 5.6 claude-opus-5-6) **Tier 2 FULL closeout** on Will's 'close out, and yes keep the Trepp and rig-count emails' (19:31 ET 12/23). Prior full: 2026-12-23T20:37:19Z (desktop). Duties: LAST_COMPLETION.md § RESUME.")
p23=re.search(r'\*\*December 23 Wednesday, boot to Tier 2.*?\n\n',s,re.S).group()
p22=re.search(r'\*\*December 22 Tuesday, boot to Tier 2.*?\n\n',s,re.S).group()
new=f"""**December 23 Wednesday, whole day (DESKTOP to 15:37 ET, then LAPTOP from about 16:00 ET, Will's windows, Opus 5.6; {Z}):** evening boot PARTIAL (research/2026-12-23_walter-evening-boot/BOOT-RECEIPT.md). Cards 20261223-001 to -029 (29: IMMEDIATE 1, PRIORITY 10, ROUTINE 18; 0 cluster_mediating; 0 kills; **2 corrections, 021 and 027, both of WALTER's own cards**). **028 PRIORITY, Will's request: under PJM's DRAFT, data centers powered before June 1, 2027 keep firm service and later ones are cut first unless they bring new, running generation; Keel, TeraWulf, Bitdeer and Iron Mountain rank most exposed; draft not filed or approved** (WATT, VULCAN, TERRY). **025 IMMEDIATE: US says the China trade truce runs to July 10, 2027; China had not confirmed** (CARL). **016, 022, 029: Florida Panhandle floods, up to 9 inches fallen, warnings to about 20:45 ET; Chipola 25.8 ft Friday against houses from 23.0; no flash flood emergency.** **023, 024, 027: storm costs on top of the Amendment 3 tax cut; Santa Rosa County the clearest case; state disaster fund $163.1M at Sept 1, not $6.5M** (CORAL). **011, 013, 015: three tankers hit south of Basra; exports officially running, volume unknown** (FALCON, BRENT). **021: Anthropic pays SpaceX up to $120.5B, about $3.1B a month** (VULCAN, BROCK). 012: PJM's monitor urges a halt to data-center hookups. **WQ-970 row corrections LIVE (spec v0.39), first live use not yet seen.** **WQ-967 A: Trepp and rig-count mail is kept.** **No WALTER-registered line fired at the 12/23 close; HENRY's 10-year RED stands at 5.03.** REGISTRY refreshed twice (18 rows, then 10).

"""
s=s.replace(p23,new).replace(p22,f"December 22 Tuesday paragraph, the December 23 desktop paragraph and the December 22 and December 23 15:30 ET observation rows rotated verbatim to SESSION_LOG.md at {Z}.\n\n")
rows=re.findall(r'^\| December 2[23] (?:Wednesday, 15:30|Tuesday close).*\n',s,re.M);assert len(rows)==2,len(rows)
row="| December 23 Wednesday close (vendor yfinance daily bars read 16:15 and 19:32 ET; Treasury par CSV 12/23; FRED 12/22; flood gauges 23:15 to 23:30Z) | **KRE 61.01 (low 60.555; REG-T-01 needs a close under 60.00: NOT fired, 1.7% away)**, S&P 500 7,378.44, VIX 15.68 at 19:32 ET (15.80 at 16:15; high 17.50; provisional), QQQ 677.26, SMH 451.68, Nvidia 140.81. **Treasury par 10-year 5.03, third close over 5.00; HENRY's RED stands; clears at 5.00 or lower.** HY 358 bp, CCC 1,341 [12/22]; SOFR less IORB 2 bp [12/22]. Brent February BZG27 90.70 and WTI February CLG27 81.36 at 16:15 ET, not settles. EURUSD 1.068. Cushing 25.452M [w/e 12/18]. The vendor lacks a 12/22 stock bar: compute no one-day change from it. No WALTER-registered line fired. Flood: Sanford 8.18 ft (line 9.5), Astor 4.02 (4.5), Cocoa 16.53 (17.2): all under. |\n"
s=s.replace(rows[0],row).replace(rows[1],'')
i=s.index('## NETWORK AWARENESS');j=s.index('## Active LIAISON')
s=s[:i]+f"""## NETWORK AWARENESS

Closeout {Z}: REGISTRY step 13 refreshed 10 rows from owner headers dated 12/23 (DAEDALUS, HENRY, KREW, PROME, QUBE, REGINALD, TERRY, VIOLET, WALTER, ZHAO); Status cells unchanged. BRENT's and the morning desks' rows were refreshed at the 15:37 ET closeout. PROME, CATO, DAEDALUS and TERRY committed on this machine during the evening; Remote Control is off, so every desk not seen working is UNKNOWN, not DARK. Unfiled ACTION handoffs: LAST_COMPLETION.md item 1.

"""+s[j:]
e=f"""## {Z} TIER 2 FULL CLOSEOUT — WALTER LAPTOP, Opus 5.6, Will's own window [2611b4], Will's word ('close out, and yes keep the Trepp and rig-count emails', 19:31 ET 12/23)

**Session:** late-afternoon boot (PARTIAL) to night. 12 cards, 018 to 029: IMMEDIATE 1 (025), PRIORITY 4 (018, 019, 021, 028), ROUTINE 7. 0 kills, 0 cluster_mediating, 2 corrections of WALTER's own cards (021, 027). **Will's requests:** Nvidia and SpaceX (Opus helper, 021); Panhandle flood stress and the storm-plus-Amendment-3 overlap (three helpers, 023, 024, 027); the PJM exposure map (three helpers, 028). **Rulings:** WQ-970 went live (spec v0.39); WQ-967 A, charter step 7k and GMAIL-FEED-PLAN.md updated, Dec 23 Trepp email restored. **Own slips:** told Will the disaster fund held $6.5M with a $1.5B projected deficit when the primary shows $163.1M at Sept 1 and $1.5B as a worst case (corrected, 027); told Will a November report said no Palm Coast homes flooded, its date unverifiable (corrected in chat); the morning card 007 carried only the budget half of his Palm Coast bookmark; the WQ-970 saving was overstated to him (65 to 10; really 19 to 27); a helper opened ctol.digital though it was on the stop list. Step 13: 10 rows. 12(c) BALANCED, no flag change. Session-end threshold read: the evening boot's after-close scan (16:15 ET) stands; vendor levels re-read 19:32 ET, unchanged but VIX 15.68.

**Rotated verbatim from STATUS.md at {Z}:**

"""+p23+p22+''.join(rows)+'\n'
m=rd(W+'MEMORY.md')
note=f"December 23 Wednesday night (Opus 5.6, LAPTOP, Will's own window [2611b4]): (1) **Open the primary before giving Will a balance or a deficit.** A press figure for the state disaster fund was six months old and its deficit was the worst case; the state's own page reversed the picture (027). (2) **Read the whole bookmark, not only the half that fits a desk:** the Palm Coast post tied budget cuts to flooding and card 007 carried only the cuts; Will had to ask. (3) **For a rule that sorts winners from losers, read the draft's own table before ranking anyone:** PJM's test is the date power flows, not the contract date, and it changed the list (028). (4) Give helpers the stop list as a check they run BEFORE each open; one opened a listed site first.\n"
if not m.endswith('\n'): m+='\n'
m+=note
wr(p,'\n'.join(L));wr(W+'STATUS.md',s);wr(W+'MEMORY.md',m)
sl=rd(W+'SESSION_LOG.md');wr(W+'SESSION_LOG.md',e+sl)
print(Z,len(s.encode()),len(m.encode()),m.count('\n'))
