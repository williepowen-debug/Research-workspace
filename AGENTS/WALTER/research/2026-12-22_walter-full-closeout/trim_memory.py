import re,datetime
Z=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
p='AGENTS/WALTER/MEMORY.md';t=open(p,encoding='utf-8',newline='').read()
m=re.findall(r'^December 20 Sunday evening \(Opus 5\.5.*\n',t,re.M);assert len(m)==1
t=t.replace(m[0],'').replace('the 12/19 note rotated','the 12/19 and 12/20 evening notes rotated')
open(p,'w',encoding='utf-8',newline='').write(t)
q='AGENTS/WALTER/MEMORY_PROMOTED.md';s=open(q,encoding='utf-8',newline='').read()
open(q,'w',encoding='utf-8',newline='').write(s.rstrip('\n')+f"\n\n## Rotation {Z} — December 20 Sunday evening session note, VERBATIM\n\n{m[0]}")
print(len(t.encode()))
