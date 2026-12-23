exec(open('/tmp/claude-1000/s/299816574157/scratchpad/w970_probe.py').read().split("print('small cards'")[0])
rows=miss=wide=0; T=collections.Counter()
for s in cards:
    fs=by[s]
    if not any('small-items slice' in f[8].lower() for f in fs): T['presliced']+=1; continue
    T['sliced']+=1
    o=d._board_card(R,s)
    if not o: print(s,'BOARD unreadable'); T['unreadable']+=1; continue
    names=[f[2] for f in fs]
    c=collections.Counter(names)
    if max(c.values())>1: print(s,'DUP LOG',[ (f[2],f[3],f[8][-60:]) for f in fs if c[f[2]]>1])
    ex=set(names)-set(o['action'])-set(o['info'])
    if ex: print(s,'LOGGED, NOT ON CARD',ex)
    # ground truth from actual copies
    lines=o['body'].split('\n')
    e,sl=d.small_items_slices(o,R,'x')
    if e: print(s,'table err now',e[0][:120]); T['tableerr']+=1
    files={}
    for n in {p.parts[len(R.parts)+1] for p in (R/'AGENTS').glob(f'*/inbox/**/{s}*.md')}:
        fsx=[p for p in (R/'AGENTS'/n/'inbox').rglob(s+'*.md')]
        files[n]=set()
        for p in fsx: files[n]|={d._cells(l)[0].lstrip('#') for l in p.read_text().split('\n') if l.lstrip().startswith('|')}
    ghost=set(files)-set(names)
    if ghost: print(s,'INBOX COPY, NOT LOGGED',ghost)
    hi=next((i for i,l in enumerate(lines) if l.lstrip().startswith('|') and any(x.lower()=='owner' for x in d._cells(l))),None)
    if hi is None: continue
    for l in lines[hi+2:]:
        if not l.lstrip().startswith('|'): break
        lab=d._cells(l)[0].lstrip('#'); rows+=1
        er,desks,why=d._row_holders(o,d._copies(R,s),[lab],R)
        if er: print(s,lab,er);continue
        if desks is None: wide+=1; T[why]+=1; continue
        truth={n for n,L in files.items() if lab in L}
        m=truth-desks
        if m: miss+=1; print(s,'MISS row',lab,m,'list',desks)
print(T,'rows',rows,'wide',wide,'miss',miss)
