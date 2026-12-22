# One-off: disposition the evening title batch, one row per title.
import json,re,subprocess,sys
T='AGENTS/WALTER/tools/batch_manifest.py'
def run(*a):
    r=subprocess.run([sys.executable,T,*map(str,a)],capture_output=True,text=True)
    if r.returncode: sys.exit(r.stdout+r.stderr)
    return r.stdout
S='SIG-W-20261222-'
fold=[20,22,38,54,55,56,72,75,87,96,114,117,119,130,134,137,139]
dup={**{i:S+'008 Port Everglades' for i in(2,5,6)},**{i:S+'009 10-year over 5%' for i in(8,10,11)},33:S+'023 Japan budget',73:S+'019 PJM 2027 outages',74:S+'019 PJM 2027 outages',93:'SIG-W-20261220-024 Saudi gas plants',**{i:S+'003 Iraq strike' for i in(98,99,100,101,140)},**{i:S+'001 LNG carrier and tanker hits' for i in(104,106,107,116)},**{i:S+'002 Basra tankers' for i in(102,105,108)},103:'SIG-W-20261221-001 Gulf of Oman',120:'SIG-W-20261029-038 Jack Henry Aug 31'}
items=json.load(open('/home/willi/Research-Intake/data/2026-12-22/news.json'))['items'];assert len(items)==142
b=re.search(r'BM-\d+-\d+',run('--open',142,'--source','Research-Intake data/2026-12-22/news.json as of commit 7a8dab8, all 142 titles read (7e(h))')).group()
n={}
for i in range(1,143):
    a=('DISPATCH',S+'024') if i==61 else ('FOLD',S+'026') if i in fold else ('DUP',dup[i]) if i in dup else ('NO-ACTION','title read, no position, gate or watched theme')
    run('--item',b,i,*a);n[a[0]]=n.get(a[0],0)+1
print(b,n);print(run('--close',b))
