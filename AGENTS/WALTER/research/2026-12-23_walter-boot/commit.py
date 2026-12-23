# usage: commit.py DISPATCHED.json subject [extra paths...]
import json,subprocess,sys,os
d=json.load(open(sys.argv[1]));P=[]
for b,h in [x[:2] for x in d]: P+= [b]+list(h)
P+=['BOARD/INDEX.md','AGENTS/WALTER/routed/route_log.tsv','AGENTS/WALTER/routed/delivery_log.tsv']+sys.argv[3:]
P=[p for p in dict.fromkeys(P) if os.path.exists(p)]
m='/tmp/claude-1000/s/716605946211/scratchpad/msg.txt'
assert len(sys.argv[2])<=100
open(m,'w').write(sys.argv[2]+'\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\n')
subprocess.run(['git','add','--']+P,check=True)
subprocess.run(['git','commit','-q','-F',m,'--']+P,check=True)
print(subprocess.run(['git','show','--stat','--format=%h %s','HEAD'],capture_output=True,text=True).stdout[-300:],len(P))
