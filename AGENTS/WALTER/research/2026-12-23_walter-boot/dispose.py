import json,re,subprocess,sys
T='AGENTS/WALTER/tools/batch_manifest.py'
def run(*a):
    r=subprocess.run([sys.executable,T,*map(str,a)],capture_output=True,text=True)
    if r.returncode: sys.exit(r.stdout+r.stderr)
    return r.stdout
S='SIG-W-20261223-'
m={}
for i in(23,107,130,153,162,102): m[i]=('DISPATCH',S+'001')
m[13]=('DISPATCH',S+'006')
for i in(18,29,30,47,48,51,52,79,82,83,85,89,90,91,93,95,97,98,99,131,134,147,154): m[i]=('FOLD',S+'007')
for i in(17,26,43,50,62): m[i]=('FOLD',S+'008')
m[18]=('NO-ACTION','title read, survey piece with no named finance firm')
for i in(100,101): m[i]=('DUP','SIG-W-20261222-003 Dhi Qar strike')
for i in(103,104,105,106,108): m[i]=('DUP','SIG-W-20261222-021 UKMTO 264 Basra')
for i in(124,125,126,128,129): m[i]=('DUP','SIG-W-20261222-017 KB Home')
for i in(66,67,68,69,70,72,75,76,77): m[i]=('DUP','SIG-W-20261222-016 and 019 PJM auction')
for i in(123,127): m[i]=('DUP','SIG-W-20261216-021 Lennar Q4')
for i,r in {1:'SIG-W-20261222-008 row 20',16:'SIG-W-20261221-004 Bumble',45:'SIG-W-20261222-012 tokenized auto bonds',54:'SIG-W-20261222-026 Barclays survey',57:'SIG-W-20261210-016 Dell Oro',60:'SIG-W-20261222-008 row 4 Hyundai',92:'SIG-W-20261216-005 NAHB',118:'SIG-W-20261218-013 47 firms',149:'SIG-W-20261222-006 export controls act',135:'SIG-W-20261221-004 DEUTZ'}.items(): m[i]=('DUP',r)
N=len(json.load(open('/home/willi/Research-Intake/data/2026-12-23/news.json'))['items']);assert N==162
def batch(n,src,f):
    b=re.search(r'BM-\d+-\d+',run('--open',n,'--source',src)).group();c={}
    for i in range(1,n+1):
        a=f(i);run('--item',b,i,*a);c[a[0]]=c.get(a[0],0)+1
    print(b,n,c,run('--close',b).strip()[-160:])
batch(162,'Research-Intake data/2026-12-23/news.json at 2b1dae8, all 162 titles read (7e(h))',lambda i:m.get(i,('NO-ACTION','title read, no position, gate or watched theme')))
batch(6,'X bookmarks scan 2026-12-23T15:30Z, 6 items',lambda i:[('FOLD',S+'007'),('FOLD',S+'007'),('FOLD',S+'007'),('FOLD',S+'007'),('DUP','SIG-W-20261222-016'),('FOLD',S+'007')][i-1])
g=['1a2a2ebb87784ba2 Trepp','1a2a291436c2e5f2 NMN','1a2a34b38535c931 CRE','1a2a34b34b19172a JGB','1a2a2ffde2b68359 OZK','1a29e51af0c16d2d regional bank','1a29e24d0a4d4f53 CRE 12/22','1a29e24cc2f88a2e commercial RE 12/22']
batch(36,'Gmail listed senders after 2026-12-22T13:11Z: 35 threads plus UKMTO 265 (1a2a2d72d56d84f3); 25 read by a helper, 10 Sun Sentinel by subject and snippet',lambda i:('DISPATCH',S+'001 UKMTO 1a2a2d72d56d84f3') if i==1 else (('FOLD',S+'007 '+g[i-2]) if i-2<len(g) else ('NO-ACTION','read; nothing new for a position, gate or theme')))
