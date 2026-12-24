import json,re,subprocess,sys
T='AGENTS/WALTER/tools/batch_manifest.py'
def run(*a):
    r=subprocess.run([sys.executable,T,*map(str,a)],capture_output=True,text=True)
    if r.returncode: sys.exit(r.stdout+r.stderr)
    return r.stdout
S='SIG-W-20261224-';m={}
def put(ns,d,r):
    for n in ns: m[n]=(d,r)
put([106,112,114,115],'DISPATCH',S+'001');put([113,116],'DUP',S+'001');put([132,133,135,136],'FOLD',S+'001 Houthi claims')
put([117],'DUP','SIG-W-20261223-011');put([107],'FOLD',S+'004 row 14');put([109],'DUP','SIG-W-20261220-022 Jeddah');put([111],'DUP','SIG-W-20261222-003');put([118,30],'DUP','SIG-W-20261223-001 Trump no plan')
put([173],'DISPATCH',S+'002');put([82],'FOLD',S+'004 row 1');put([84],'NOTE','price chart title; mine halt is '+S+'004 row 1')
put([35,38],'FOLD',S+'004 row 2');put([169],'FOLD',S+'004 row 3');put([175],'FOLD',S+'004 row 4');put([101,102],'FOLD',S+'004 row 5')
put([68],'FOLD',S+'004 row 8');put([43],'FOLD',S+'004 row 10');put([19],'FOLD',S+'004 row 11');put([40],'FOLD',S+'004 row 13')
put([44],'NOTE','LABOR already carries the Connecticut outage (its 12/24 claims caveat file)')
put([100],'DUP','SIG-W-20261222-008 Greenville Mall');put([59,62,64,65],'DUP','SIG-W-20261223-019 TrendForce 2027 outlook')
put([66,60],'DUP','SIG-W-20261223-025 chip bill and rule');put([73],'NOTE','12/17 article, OpenAI-Nvidia exposure; closed at the GPU review');put([76],'DUP','SIG-W-20261220-021 Eisman');put([72],'DUP','stale item, 41 days old')
put([77,78,80,81],'DUP','SIG-W-20261223-012 and 028');put([79],'NOTE','title only: Shapiro claims 16.2B savings from the price cap; card 028 has the auction')
put([141,142,144],'DUP','SIG-W-20261222-017 KB Home');put([99],'DUP','SIG-W-20261216-021 Lennar');put([143],'NOTE','title only, Meritage down 31 pct');put([96],'DUP','SIG-W-20261223-004 new-home sales')
put([33,88,90,91,93,180],'DUP','SIG-W-20261223-020');put([21,22],'DUP','SIG-W-20261216-001 Walter insurers');put([170,176],'DUP','SIG-W-20261223-026 Starlink')
put([124],'DUP','SIG-W-20261223-020 China 10-year');put([5],'DUP','SIG-W-20261215-003 Icon ships');put([157],'DUP','SIG-W-20261218-009 FSOC');put([164],'DUP','SIG-W-20261222-023 buybacks')
put([8,10,12],'DUP','SIG-W-20261223-003 10-year over 5.00');put([48],'NOTE','title only, Citadel bullish on AI, a view');put([46],'NOTE','title only, junk-bond opinion; HY 358 on 12/22');put([152],'NOTE','title only, bank core-software opinion');put([147],'NOTE','title only, urea down and phosphate tight; FERT tracks both')
I=json.load(open('/home/willi/Research-Intake/data/2026-12-24/news.json'))['items'];assert len(I)==180
def batch(n,src,f):
    b=re.search(r'BM-\d+-\d+',run('--open',n,'--source',src)).group();c={}
    for i in range(1,n+1):
        a=f(i);run('--item',b,i,*a);c[a[0]]=c.get(a[0],0)+1
    print(b,n,c,run('--close',b).strip()[-120:])
batch(180,'Research-Intake data/2026-12-24/news.json at ea6c223, all 180 titles read (7e(h))',lambda i:m.get(i,('NO-ACTION','title read, no position, gate or watched theme: '+I[i-1]['title'][:70])))
