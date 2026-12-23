import json,re,subprocess,sys
T='AGENTS/WALTER/tools/batch_manifest.py'
def run(*a):
    r=subprocess.run([sys.executable,T,*map(str,a)],capture_output=True,text=True)
    if r.returncode: sys.exit(r.stdout+r.stderr)
    return r.stdout
R=json.load(open('AGENTS/WALTER/research/2026-12-23_walter-evening-boot/x-review.json'))['items']
b=re.search(r'BM-\d+-\d+',run('--open',10,'--source','X bookmarks scan 2026-12-23T20:57Z, 10 items')).group()
for n,i in enumerate(R,1): run('--item',b,n,i['disposition'],i['follow_up'][:90])
print(run('--close',b)[-150:])
b=re.search(r'BM-\d+-\d+',run('--open',1,'--source','Gmail listed senders after 2026-12-23T15:16:06Z: 1 new thread, 1a2a4103b0885ffe Baker Hughes')).group()
run('--item',b,1,'FOLD','SIG-W-20261223-020 row 2');print(run('--close',b)[-150:])
