exec(open('/tmp/claude-1000/s/299816574157/scratchpad/w970_probe.py').read().split("print('small cards'")[0])
STOP=set('The A An In On Of For To And Q1 Q2 Q3 Q4 US Bank Will Dec Nov Jan Oct Sep December November January New Not Row Rows Reuters Bloomberg'.split())
def toks(t):
    nums=set(re.findall(r'\d[\d,.]*\d|\d',t)); nums={n for n in nums if len(re.sub(r'\D','',n))>=2 and not re.fullmatch(r'20\d\d',n)}
    names={w for w in re.findall(r"\b[A-Z][A-Za-z]{2,}\b",t)}-STOP
    return nums,names
def outside(s,o):
    p=next((R/'BOARD').glob(s+'-*.md')); ls=o['body'].split('\n')
    hi=next(i for i,l in enumerate(ls) if l.lstrip().startswith('|') and any(x.lower()=='owner' for x in d._cells(l)))
    end=hi
    while end<len(ls) and ls[end].lstrip().startswith('|'): end+=1
    title=p.stem[19:].replace('-',' ')+' '+o['title']
    return title,'\n'.join(ls[:hi]+ls[end:]),ls[hi+2:end]
five=[('SIG-W-20261219-009','SIG-W-20261219-004','14'),('SIG-W-20261220-009','SIG-W-20261214-006','9'),('SIG-W-20261220-013','SIG-W-20261220-011','1'),('SIG-W-20261220-014','SIG-W-20261220-011','7'),('SIG-W-20261222-020','SIG-W-20261220-017','10')]
for c,s,lab in five:
    o=d._board_card(R,s);title,out,rows=outside(s,o)
    ks=json.loads(re.search(r'^kill_strings: (.*)$',next((R/'BOARD').glob(c+'-*.md')).read_text(),re.M).group(1))
    row=next(l for l in rows if d._cells(l)[0]==lab)
    kn,kw=toks(' '.join(ks)); rn,rw=toks(row); tn,tw=toks(title); on,ow=toks(out)
    print(c[6:],'row',lab,'| literal in title/out',any(k.lower() in (title+out).lower() for k in ks),'| kill∩title',kn&tn,kw&tw,'| kill∩out',kn&on,kw&ow,'| row∩title',rn&tn,rw&tw,'| row∩out',rn&on,rw&ow)
    print('   ROW:',row[:420]); 
C=collections.Counter()
for s in cards:
    if not any('small-items slice' in f[8].lower() for f in by[s]): continue
    o=d._board_card(R,s);title,out,rows=outside(s,o);tn,tw=toks(title);on,ow=toks(out)
    for r in rows:
        rn,rw=toks(r);C['rows']+=1;C['num in title']+=bool(rn&tn);C['name in title']+=bool(rw&tw);C['num or name in title']+=bool(rn&tn or rw&tw);C['any overlap outside']+=bool(rn&(tn|on) or rw&(tw|ow))
print(C)
