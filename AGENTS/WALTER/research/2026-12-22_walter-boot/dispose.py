# One-off: disposition the two title batches through batch_manifest.py's own CLI, one row per title.
import json,re,subprocess,sys
T='AGENTS/WALTER/tools/batch_manifest.py'
def run(*a):
    r=subprocess.run([sys.executable,T,*map(str,a)],capture_output=True,text=True)
    if r.returncode: sys.exit(r.stdout+r.stderr)
    return r.stdout
S='SIG-W-20261222-'
f008={21:[12,13,21,22,23,26,29,30,32,35,36,37,43,44,48,51,53,64,74,76,79,83,90,91,92,99,101,114,115,116,121,127],
      22:[1,2,11,19,27,37,38,39,40,51,56,60,61,63,76,77,78,80,118,121,123,128,134,136,140,141,142,143]}
c={21:{**{i:('DISPATCH',S+'001') for i in ()},137:('DISPATCH',S+'006'),143:('DISPATCH',S+'006'),107:('DISPATCH',S+'003')},
   22:{**{i:('DISPATCH',S+'001') for i in(96,97,99,102,103,104,105,106,109)},**{i:('DISPATCH',S+'002') for i in(100,108)},**{i:('DISPATCH',S+'003') for i in(83,84,87,94,95)},**{i:('DISPATCH',S+'006') for i in(44,54,55,130,131,132)},24:('DISPATCH',S+'005')}}
dup={21:{**{i:'SIG-W-20261221-009 10-year over 5%' for i in(14,15,16,17,18,19,20)},39:'SIG-W-20261221-004 Russia output low',82:'SIG-W-20261215-003 CoreWeave loan',100:'SIG-W-20261218-009 Saguaro',**{i:'SIG-W-20261221-001 and SIG-W-20261222-001 tanker hits off Oman' for i in range(108,114)},118:'SIG-W-20261221-004 HIBOR',105:'SIG-W-20261218-007 Djibouti'},
     22:{**{i:'SIG-W-20261222-009 10-year over 5%' for i in(5,6,7,8)},79:'SIG-W-20261219-004 Northern Village',92:'SIG-W-20261220-019 LILAC did not sink',**{i:'SIG-W-20261221-007 and 008 Jazan' for i in(98,101,107)},111:'SIG-W-20261221-004 LPR held',112:'SIG-W-20261221-004 HIBOR',113:'SIG-W-20261221-004 HIBOR'}}
later={21:[27,47,60,65,104,136],22:[18,36,41,48,86,90,117,120]}
for d in(21,22):
    items=json.load(open(f'/home/willi/Research-Intake/data/2026-12-{d}/news.json'))['items']
    src=f'Research-Intake data/2026-12-{d}/news.json as of commit a317454, all {len(items)} titles read (7e(h))'
    b=re.search(r'BM-\d+-\d+',run('--open',len(items),'--source',src)).group()
    n={}
    for i in range(1,len(items)+1):
        if i in later[d]: n['left']=n.get('left',0)+1; continue
        if i in c[d]: a=c[d][i]
        elif i in dup[d]: a=('DUP',dup[d][i])
        elif i in f008[d]: a=('FOLD',S+'008')
        else: a=('NO-ACTION','title read, no position, gate or watched theme')
        run('--item',b,i,*a); n[a[0]]=n.get(a[0],0)+1
    print(b,len(items),n)
