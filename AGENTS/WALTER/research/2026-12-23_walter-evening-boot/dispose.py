import json,re,subprocess,sys
T='AGENTS/WALTER/tools/batch_manifest.py'
def run(*a):
    r=subprocess.run([sys.executable,T,*map(str,a)],capture_output=True,text=True)
    if r.returncode: sys.exit(r.stdout+r.stderr)
    return r.stdout
S='SIG-W-20261223-';m={}
def put(ns,d,r):
    for n in ns: m[n]=(d,r)
put([158],'DISPATCH',S+'018');put([71,134],'DISPATCH',S+'019');put([135],'DUP',S+'019 same TrendForce cut')
put([27,44,45,64,65,72,99,100,101,104,109,110,35,117,137,143,147,148,151,155,157],'FOLD',S+'020')
put([5],'DUP','SIG-W-20261222-008 Port Everglades');put([112],'DUP','SIG-W-20261218-009 Saguaro')
put([119,121,122],'DUP',S+'011 and 013');put([120],'DUP',S+'001 Al Shamal');put([133],'DUP','SIG-W-20261222-001 Khor Fakkan')
put([37,38,40],'DUP',S+'001');put([114],'DUP','SIG-W-20261222-021 Rezaei');put([39,41],'NOTE','title only; blockade effect already in the Iran anchor')
put([9,10,11,13,14,15,16,12],'DUP',S+'003 PCE and the 10-year over 5.00, HENRY line fired')
put([83,84,85,87,88,89,91],'DUP','SIG-W-20261222-016 and 019');put([86,90],'DUP',S+'012')
put([102,106],'DUP','SIG-W-20261216-005 NAHB');put([105,107],'DUP','SIG-W-20261216-021 Lennar');put([139,140],'DUP','SIG-W-20261222-017 KB Home')
put([29,30,32,34,36],'DUP','SIG-W-20261216-001 Walter insurers');put([48,49],'DUP',S+'007');put([54],'DUP',S+'010');put([59],'DUP',S+'004')
put([138],'DUP','SIG-W-20261222-006');put([130],'DUP','SIG-W-20261216-002');put([24],'DUP','SIG-W-20261222-026 Silver Point')
I=json.load(open('/home/willi/Research-Intake/data/2026-12-23/news.json'))['items'];assert len(I)==158
def batch(n,src,f):
    b=re.search(r'BM-\d+-\d+',run('--open',n,'--source',src)).group();c={}
    for i in range(1,n+1):
        a=f(i);run('--item',b,i,*a);c[a[0]]=c.get(a[0],0)+1
    print(b,n,c,run('--close',b).strip()[-120:])
batch(158,'Research-Intake data/2026-12-23/news.json at 66a3a7a, all 158 titles read (7e(h))',lambda i:m.get(i,('NO-ACTION','title read, no position, gate or watched theme: '+I[i-1]['title'][:70])))
