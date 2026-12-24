import json,re,subprocess,sys
T='AGENTS/WALTER/tools/batch_manifest.py'
def run(*a):
    r=subprocess.run([sys.executable,T,*map(str,a)],capture_output=True,text=True)
    if r.returncode: sys.exit(r.stdout+r.stderr)
    return r.stdout
R=json.load(open('AGENTS/WALTER/research/2026-12-24_walter-boot/x-review.json'))['items']
b=re.search(r'BM-\d+-\d+',run('--open',8,'--source','X bookmarks scan 2026-12-24T12:59Z, 8 items')).group()
for n,i in enumerate(R,1): run('--item',b,n,i['disposition'],i['follow_up'][:90])
print(run('--close',b)[-90:])
S='SIG-W-20261224-'
M=[('FOLD',S+'001 UKMTO 267 1a2a70e3ac689710'),('DISPATCH',S+'001 UKMTO 268 1a2a75278d2c7719'),('FOLD',S+'001 UKMTO 267 update 1a2a7852a6b05110'),('FOLD',S+'001 JMIC 125 1a2a7ed50241a85e'),
('FOLD',S+'004 rows 6 and 9 Trepp 1a2a810cbb7dbf6a'),('FOLD',S+'004 row 12 National Mortgage News 1a2a7bdff9d9d18d'),('NO-ACTION','Google Alert zion bank, Sugar House tower 1a2a4b4e5c4c6c32'),
('NO-ACTION','Sun Sentinel late mail ballots 1a2a815e9da36d7c'),('NO-ACTION','Sun Sentinel licence plate 1a2a4d8e16d221a4'),('NO-ACTION','Sun Sentinel death row 1a2a4b856da8f7c4')]
b=re.search(r'BM-\d+-\d+',run('--open',10,'--source','Gmail listed senders after 2026-12-23T21:00:10Z, 10 threads')).group()
for n,i in enumerate(M,1): run('--item',b,n,*i)
print(run('--close',b)[-90:])
