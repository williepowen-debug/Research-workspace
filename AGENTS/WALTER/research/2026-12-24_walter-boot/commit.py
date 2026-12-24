import json,subprocess,sys,os,tempfile
d=json.load(open(sys.argv[1]));P=[]
def add(x):
    if isinstance(x,str) and os.path.isfile(x) and (x.startswith('BOARD/') or '/inbox/' in x): P.append(x)
    elif isinstance(x,(list,tuple)): [add(y) for y in x]
    elif isinstance(x,dict): [add(y) for y in x.values()]
add(d);P=list(dict.fromkeys(P+sys.argv[3:]))
assert len(sys.argv[2])<=100
m=tempfile.mktemp(dir='/tmp/claude-1000/s/718502715172/scratchpad')
open(m,'w').write(sys.argv[2]+'\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\n')
subprocess.run(['git','add','--']+[p for p in P if os.path.exists(p)],check=True);subprocess.run(['git','commit','-q','-F',m,'--']+P,check=True)
print(subprocess.run(['git','show','--stat','--format=%h %s','HEAD'],capture_output=True,text=True).stdout[-250:],len(P))
