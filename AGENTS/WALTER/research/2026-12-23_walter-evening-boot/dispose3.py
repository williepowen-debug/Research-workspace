import json,re,subprocess,sys
T='AGENTS/WALTER/tools/batch_manifest.py'
def run(*a):
    r=subprocess.run([sys.executable,T,*map(str,a)],capture_output=True,text=True)
    if r.returncode: sys.exit(r.stdout+r.stderr)
    return r.stdout
R=json.load(open('AGENTS/WALTER/research/2026-12-23_walter-evening-boot/x-review2.json'))['items']
b=re.search(r'BM-\d+-\d+',run('--open',8,'--source','X bookmarks scan 2026-12-23T22:55Z, 8 items')).group()
for n,i in enumerate(R,1): run('--item',b,n,i['disposition'],(i['follow_up'] or 'read, no market or watched-theme link')[:90])
print(run('--close',b)[-150:])
