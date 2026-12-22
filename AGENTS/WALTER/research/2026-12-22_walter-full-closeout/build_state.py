# One-off: step 13, 12, 14 edits for the 2026-12-22 full closeout. Asserts every anchor before writing.
import re,sys,datetime
Z=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
W='AGENTS/WALTER/'
rd=lambda p:open(p,encoding='utf-8',newline='').read()
# 13 registry
foc={
'GIBBS':'Owner STATUS 12/22 08:21 ET: catch-up, inbox 18 to 1, KB-GIB-131 to 138, calendar rebuilt',
'OTTO':'Owner STATUS 12/22 08:20 ET (s067): 0 of 32 Carvana-linked trusts filed November reports, not late in law; Chu asks for a second trial delay; no score moved',
'HOMER':'Owner STATUS 12/22 16:20 ET: KB Home read at the SEC, whole homebuilding group weak, HOM-11 HIT; Fannie and Freddie November read',
'SAM':'Owner STATUS 12/22 14:45 ET: 15 closes above 160, intervention leg LIVE not FIRED; no Japan-led carry unwind; budget reported over 150T yen',
'WATT':'Owner STATUS 12/22 16:08 ET: PJM 2029/30 auction read, WATT-14 and WATT-15 HIT; no score moved',
'SHADE':"Owner STATUS 12/22 08:21 ET (D:L1643): Lincoln Schedule S read, T-SHADE-01 MET at the 12/21 close; no score moved",
'BOND':'Owner STATUS 12/22 16:11 ET, Will window: 20-year sale clean, 10-year 5.02 twice, HY 357; composite 18/35; leads the refinancing thread',
'FALCON':'Owner STATUS 12/22 08:22 ET (D:L1661): weekly review, ship losses 7, GATE-FALCON-001 leg 2 not met',
'NEXUS':'Owner STATUS 12/22 16:08 ET: weekly pass over 31 briefs, oil check graded against; no letter or threshold moved',
'CYPHER':'Owner STATUS 12/22 08:24 ET (D:L1736): incident ledger 150 rows, PSE and Kansas filed',
'BRENT':'Owner STATUS 12/22 14:45 ET: Basra loading status UNKNOWN, Basra Oil Company denial found; Ras Tanura read',
'REGINALD':'Owner STATUS 12/22 18:11 ET (D:L1833): KRE 60.61, REG-T-01 not fired, REG-39 window 7 +0.52%; refinancing leg filed',
'QUBE':'Owner STATUS 12/22 16:33 ET: QQQ 669.19, repair test complete, weak repair lean, no trade',
'KREW':'Owner STATUS 12/22 16:35 ET: KRE 60.61, KRW-02 not resolved, odds ON 55% at or under 60 by 12/31',
'TERRY':'Owner STATUS 12/22 16:26 ET, Will window: no order exists; one unapproved card with Will (WILL_QUEUE 958)',
'VIOLET':'Owner STATUS 12/22 after the close, Will window: thesis v4.2, coiled spring has no measured edge',
'VULCAN':'Owner STATUS 12/22 16:47 ET: export bill S. 6088 read, not signed, material hit CANNOT SAY YET; composite 16/25',
'CREED':'Owner STATUS 12/22 18:13 ET (D:L1833): 35.3% of tested 2027-28 CMBS loans fail 1.25x at today rates; no trigger fired; 30/45',
'BROCK':'Owner STATUS 12/22 18:16 ET (D:L1833): refinancing leg filed, KB-BRK-652 to 658, inbox drained; no score moved',
'HENRY':'Owner STATUS 12/22 16:34 ET: 10-year 5.02 second close, RED stands; next core PCE 12/23',
'PROME':'SCRATCH 12/22 15:57 ET: prome-fc5 OPEN on the laptop; refinancing thread under BOND (DOCKET line 1833)'}
p=W+'REGISTRY.tsv';L=rd(p).split('\n');n=0
for i,l in enumerate(L):
    c=l.split('\t')
    if c[0] in foc: assert len(c)==11; c[9]='2026-12-22'; c[10]=foc[c[0]]; L[i]='\t'.join(c); n+=1
assert n==len(foc),n
open(p,'w',encoding='utf-8',newline='').write('\n'.join(L))
# 12 STATUS
p=W+'STATUS.md';s=rd(p)
h=re.search(r'^\*\*Updated:\*\* .*$',s,re.M).group()
s=s.replace(h,f"**Updated:** {Z} — WALTER (LAPTOP; window started by PROME prome-fc5; Claude Code, Opus 5.6 claude-opus-5-6) **Tier 2 FULL closeout** on Will's 'okay lets close out here WALTER' (18:15 ET 12/22); clears the light-closeout deferral of 2026-12-22T13:33:38Z. Prior full: 2026-12-21T22:18:14Z (desktop). Duties: LAST_COMPLETION.md § RESUME.")
m=re.search(r'\*\*December 20 Sunday evening, Will\'s housekeeping ruling.*?\n\n',s,re.S);oldp=m.group();assert oldp.count('\n')==2
s=s.replace(oldp,f"December 20 Sunday evening housekeeping-ruling paragraph and four December 20 observation rows rotated verbatim to SESSION_LOG.md at {Z}.\n\n")
new=f"""**December 22 Tuesday, boot to Tier 2 full closeout (LAPTOP, started by PROME, Opus 5.6; {Z}):** boot PARTIAL (research/2026-12-22_walter-boot/BOOT-RECEIPT.md). Cards 20261222-001 to -026 (26: PRIORITY 15, ROUTINE 11; 0 cluster_mediating; 0 kills; **1 correction**, of WALTER's own card). **024 PRIORITY: S&P cut Nvidia to AA- from AA, outlook negative; support for partners is a named trigger for another cut** (VULCAN; found about 5.5 hours late). **016 and 019 PRIORITY/ROUTINE: PJM's 2029/30 auction cleared at the $337.83 cap, 16,313 MW short against 6,831; PJM warns of controlled outages in some areas as early as summer 2027** (WATT-14 and -15 HIT). **017: KB Home orders -24.3%, cancellations 25%; HOMER reads the whole homebuilding group as weak.** **018: Treasury 10-year 5.02% a second day, HENRY's RED stands; KRE 60.61, REG-T-01 not fired.** **022: the US is reported to be speeding up strike planning on Cuba, no final decision** (NYT through relays). **021 and 001 to 003: Gulf ships, Basra, Kuwait; the Guards' four-tanker claim is a claim only** (FALCON). **006: Congress passed the AI chip export bill, not reported signed.** 020 CORRECTION: Fitch affirmed all nine mortgage companies (WALTER had repeated 'downgraded'). 007 and 025: Florida Panhandle flood watch and warning. No WALTER-registered line fired. REGISTRY 21 rows refreshed.

"""
s=s.replace('## BOTTOM LINE\n\n','## BOTTOM LINE\n\n'+new,1)
row="| December 22 Tuesday close and evening (vendor yfinance closes, read 16:03 to 18:17 ET; Treasury par CSV 12/22; FRED 12/21; flood gauges 22:15 to 22:30Z) | **KRE 60.61 (-0.15%; REG-T-01 under 60.00 NOT fired, REGINALD graded)**, S&P 500 7,318.07, VIX 17.3, QQQ 669.19 (-1.30%), SMH 443.85 (-4.74%), Nvidia 134.93 (-4.60%). **Treasury par 10-year 5.02, second close over 5.0; HENRY's RED stands; clears at 5.00 or lower.** Brent February BZG27 93.87 at 18:00 ET, S&P futures 7,392.25 at 18:05 ET. FRED: HY OAS 357 bp, VIXCLS 17.00 [12/21]. Cushing 24.234M [w/e 12/11]. EURUSD 1.0693 at the boot, not re-pulled. No WALTER-registered line fired; the full registry scan ran at the boot only. Flood: Sanford 8.26 ft (line 9.5), Astor 4.07 (4.5), Cocoa 16.6 (17.2): all under. |\n"
a='| December 21 Monday close (vendor';assert s.count(a)==1
s=s.replace(a,row+a)
rows=re.findall(r'^\| December 20 Sunday,.*\n',s,re.M);assert len(rows)==4,len(rows)
for r in rows: s=s.replace(r,'')
i=s.index('## NETWORK AWARENESS');j=s.index('## Active LIAISON')
s=s[:i]+f"""## NETWORK AWARENESS

Closeout {Z}: REGISTRY step 13 refreshed 21 rows from owner headers, all dated 12/22 ({', '.join(foc)}); Status cells unchanged. HAWK, CRUISE and OSPREY were refreshed at the boot. Live windows (ListAgents 18:16 ET): PROME, TERRY and SAM busy; BOND, VIOLET, HOMER and NEXUS idle. PROME's own spawned desks, cloud sessions and the other machine are not visible there, so every other desk is UNKNOWN, not DARK. Will is handling CORAL and BROCK himself (evening 12/22); BROCK has since drained its inbox. Unfiled ACTION handoffs: LAST_COMPLETION.md item 1.

"""+s[j:]
assert len(re.findall(r'^## BOTTOM LINE$',s,re.M))==1
open(p,'w',encoding='utf-8',newline='').write(s)
# session log
p=W+'SESSION_LOG.md';g=rd(p)
e=f"""## {Z} TIER 2 FULL CLOSEOUT — WALTER LAPTOP, Opus 5.6, window started by PROME prome-fc5, Will's word ('okay lets close out here WALTER', 18:15 ET 12/22)

Clears the light-closeout deferral of 2026-12-22T13:33:38Z. **After the morning boot:** cards 014 (consumer confidence, Richmond), 015 (20-year sale, HY 357), 016 (PJM auction), 017 (KB Home), 018 (closes), 019 (PJM release, Will's paste), 020 (CORRECTION of 20261220-017 row 10), 021 (Gulf evening), 022 (Cuba), 023 (bookmarks small items), 024 (S&P cuts Nvidia), 025 (Florida floods), 026 (small items 2). Day: 26 cards (PRIORITY 15, ROUTINE 11), 0 cluster_mediating, 0 kills, 1 correction. Charter steps 7e(h) and 10.5 reworded on Will's word (1cc12fefd6; WQ-954 B). HENRY added three missing releases to the calendar on WALTER's packet (f3154ed93c). Bookmarks 7 plus 26, reviewed and marked. News lane marked through the 20:53Z collection (BM-20261222-06, 142 of 142). Step 13: 21 REGISTRY rows. 12(c) BALANCED, no flag change. **Own slips:** the Nvidia cut was public before 12:52 ET and found at 18:17 ET, because the news lane was not re-run between the boot and the closeout; this morning's 'no Basra statement found' missed the Basra Oil Company denial already on card 20261221-007; two QUBE handoffs missed the card commit (git status had collapsed a new folder) and went out minutes later (bf8e5c7341).

**Rotated verbatim from STATUS.md at {Z}:**

{oldp.rstrip()}

{''.join(rows)}
"""
open(p,'w',encoding='utf-8',newline='').write(e+g)
# 14 memory
p=W+'MEMORY.md';t=rd(p)
m=re.search(r'^December 19 Saturday night \(Opus 5\.5.*\n',t,re.M);o=m.group()
t=t.replace(o,'')
if not t.endswith('\n'): t+='\n'
t+="December 22 Tuesday (Opus 5.6, LAPTOP; the 12/19 note rotated verbatim to MEMORY_PROMOTED.md § Rotation "+Z+"): (1) **Pull the news lane again before telling Will where things stand in the afternoon.** S&P's Nvidia cut was public before 12:52 ET and sat unseen until the 18:17 ET scan. (2) **Take a card's commit list from the dispatcher's output, not from `git status`:** status shows a new folder as one line, and two QUBE handoffs were left out. (3) A relay's headline verb on a rating ('downgraded') is checked against the owner's record before it goes on a card (correction 20261222-020).\n"
open(p,'w',encoding='utf-8',newline='').write(t)
p=W+'MEMORY_PROMOTED.md';q=rd(p)
open(p,'w',encoding='utf-8',newline='').write(q.rstrip('\n')+f"\n\n## Rotation {Z} — December 19 Saturday night session note, VERBATIM\n\n{o}")
print(Z,len(s.encode()),len(t.encode()))
