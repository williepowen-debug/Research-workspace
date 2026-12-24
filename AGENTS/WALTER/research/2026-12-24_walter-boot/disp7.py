import json,re,subprocess,sys,glob
T='AGENTS/WALTER/tools/';SP=sys.argv[1]
def run(*a):
    r=subprocess.run([sys.executable,*map(str,a)],capture_output=True,text=True)
    if r.returncode: sys.exit(' '.join(map(str,a))+'\n'+r.stdout+r.stderr)
    return r.stdout
c=lambda s:glob.glob('BOARD/SIG-W-'+s+'-*')[0]
A,B,C=(c('20261224-0'+n) for n in ('18','19','20'))
R=[('FOLD',B),('DISPATCH',B),('DISPATCH',A),('DUP',c('20261222-004')),('FOLD',C),('DUP',c('20261224-001')),('FOLD',C),('DUP',c('20261224-001')),('FOLD',C),('FOLD',C),('DUP',c('20261223-013')),('FOLD',C),('FOLD',C),('DUP',c('20261224-008')),('FOLD',C)]
d=json.load(open(SP+'/xr.json'));assert len(d['items'])==15
for i,(x,f) in zip(d['items'],R): i.update(disposition=x,read_state='fully_read',follow_up=f)
p='AGENTS/WALTER/research/2026-12-24_walter-boot/x-review3.json';json.dump(d,open(p,'w'),indent=1)
def batch(M,src):
    b=re.search(r'BM-\d+-\d+',run(T+'batch_manifest.py','--open',len(M),'--source',src)).group()
    for n,(x,f) in enumerate(M,1): run(T+'batch_manifest.py','--item',b,n,x,f[:110])
    print(run(T+'batch_manifest.py','--close',b)[-110:])
batch([(x,f[6:26]+' '+i['id']) for i,(x,f) in zip(d['items'],R)],'X bookmarks scan 2026-12-24T21:35Z, 15 items')
batch([('DUP','SIG-W-20261224-010 UKMTO 269 1a2a927b7deff9f9'),('FOLD','SIG-W-20261224-020 row 6 Lighthouse 1a2a98b669ecced7'),('NO-ACTION','HOA failure alert, Vietnam 1a2a99dd05a734d5'),('NO-ACTION','Nevada HOA alert 1a2a8c83ab52b539'),('FOLD','SIG-W-20261224-020 row 7 Universal, subject and snippet 1a2a90d9754e9070'),
('NO-ACTION','Sun Sentinel Gretzky rink, snippet 1a2a9ae0faa82d66'),('NO-ACTION','Sun Sentinel ICE threat arrest, snippet 1a2a97150dfd0548'),('NO-ACTION','Sun Sentinel toy drive, snippet 1a2a93621699df3c'),('NO-ACTION','Sun Sentinel restaurants shut, snippet 1a2a8e38028a3146'),('NO-ACTION','Sun Sentinel Rumba Cubana, snippet 1a2a8c036d351b3d')],'Gmail listed senders after 2026-12-24T15:02:12Z, 10 threads')
print(run(T+'x_bookmarks_scan.py','--mark','--review',p)[-350:])
U={'MIDAS':'Owner STATUS 12/24 16:18 ET: gold three-week test NOT MET; copper $5.51 ORANGE, I1 3 to 2; total 12 of 20',
'BOND':'Owner STATUS 12/24 16:35 ET: VX-BND-04 2 to 3 on dealer long bonds 160.531B; composite 19/35; H.4.1 custody pending',
'REGINALD':'Owner STATUS 12/24 16:21 ET: half-day close graded, nothing fired; inbox 9 to 0; close-check script repaired',
'KREW':'Owner STATUS 12/24 16:33 ET: KRE 61.54, KRW-02 open, odds 25% at or under 60 by 12/31 (was 40%); short interest a record',
'QUBE':'Owner STATUS 12/24 16:35 ET: QQQ 680.84, close routine done; QUB-06 re-marked 45 to 5; no fire',
'OTTO':'Owner STATUS 12/24 10:42 ET (s068): Tricolor auction finished, 9,705 vehicles for $65.21M net; no score moved',
'WATT':'Owner STATUS 12/24 08:06 ET: PJM draft interruption rule and company ranking read at primaries; no score moved',
'PROME':'SCRATCH 12/24: prome-a29 OPEN on the laptop (Fable 5.2); WILL_QUEUE 981 and 985 ruled this afternoon'}
p='AGENTS/WALTER/REGISTRY.tsv';raw=open(p,newline='').read();nl='\r\n' if '\r\n' in raw else '\n';L=raw.split(nl);n=0
for i,l in enumerate(L):
    k=l.split('\t')
    if k[0] in U: assert len(k)==11,k[0]; k[9]='2026-12-24';k[10]=U[k[0]];L[i]='\t'.join(k);n+=1
assert n==8;open(p,'w',newline='').write(nl.join(L));print('registry',n)
