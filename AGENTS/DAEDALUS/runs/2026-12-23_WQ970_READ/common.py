import sys,re,json,collections
from pathlib import Path
sys.path.insert(0,'/tmp/claude-1000/s/299816574157/scratchpad/w970')
import dispatch_card as d
R=Path('/home/willi/Research-workspace')
log=[l.split('\t') for l in (R/'AGENTS/WALTER/routed/delivery_log.tsv').read_text().splitlines()]
by=collections.defaultdict(list)
for f in log:
    if len(f)>8: by[f[1]].append(f)
cards=sorted({s for s,fs in by.items() if any('small-items slice' in f[8].lower() for f in fs)}|{p.name[:18] for p in (R/'BOARD').glob('SIG-W-*mall-items*')})
print('small cards',len(cards))
st=collections.Counter()
for s in cards:
    o=d._board_card(R,s)
    if not o: print(s,'unreadable');st['unread']+=1;continue
    fs=by[s]; names=[f[2] for f in fs]
    dup=[n for n,c in collections.Counter(names).items() if c>1]
    kinds={n:{'small-items slice' in f[8].lower() for f in fs if f[2]==n} for n in names}
    mixed=[n for n in kinds if len(kinds[n])>1]
    extra=set(names)-set(o['action'])-set(o['info'])
    e,sl=d.small_items_slices(o,R,'BOARD/x')
    diff=[];gone=0
    for r in sl:
        hits=[p for p in (R/'AGENTS'/r).rglob(s+'*.md') if 'inbox' in str(p)] if r!='PROME' else []
        if not hits: gone+=1;continue
        for h in hits:
            hr={l for l in h.read_text().split('\n') if l.lstrip().startswith('|')}
            nr={l for l in sl[r].split('\n') if l.lstrip().startswith('|')}
            key=lambda L:{d._cells(l)[0] for l in L}
            if key(hr)!=key(nr): diff.append((r,str(h.relative_to(R)),sorted(key(hr)^key(nr))))
    if e: st['tableerr']+=1
    st['ok' if not e else 'err']+=1
    if dup or extra or diff or mixed: print(s,'dup',dup,'mixed',mixed,'extra',sorted(extra),'labeldiff',diff,'gone',gone,'err',e[:1])
print(st)
