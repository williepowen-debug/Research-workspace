"""Read-only. Every sliced card on the log: does the live tool narrow, and do its holders equal the desks whose inbox copy has the row?
Then the five real row corrections, undeclared, 'does not carry it' and 'carries it'."""
import sys,re,collections
from pathlib import Path
R=Path.cwd(); sys.path.insert(0,'AGENTS/WALTER/tools')
import dispatch_card as d
ids=sorted({f[1] for f in (l.split('\t') for l in open('AGENTS/WALTER/routed/delivery_log.tsv',encoding='utf-8')) if len(f)>8 and 'small-items slice' in f[8].lower()})
rows=miss=extra=nocopy=0; wide=collections.Counter(); wc=collections.defaultdict(list)
for sid in ids:
    o=d._board_card(R,sid)
    if not o: wide['unreadable card']+=1; wc['unreadable'].append(sid); continue
    o['sid']=sid; lg=d._copies(R,sid); t=d._owner_table(o['body'])
    cp={}
    for r in lg:
        ps=list((R/'AGENTS'/r/'inbox').rglob(f'{sid}*.md')); 
        if ps: cp[r]=ps[0].read_text(encoding='utf-8')
        else: nocopy+=1
    for ln in t[1]:
        rows+=1; e,k,w=d._row_holders(o,lg,[d._cells(ln)[0].lstrip('#')],R)
        if w or e: wide[w or e[0]]+=1; wc[w or e[0]].append(sid); continue
        true={r for r,x in cp.items() if ln in x.split('\n')}
        k&=set(cp)
        miss+=len(true-k); extra+=len(k-true-set(o['action'])-{r for r in cp if not lg[r]})
print('sliced cards',len(ids),'rows',rows,'missed holders',miss,'extra desks',extra,'copies not found',nocopy)
for w,n in wide.items(): print('WIDE',n,w,sorted(set(wc[w]))[:6])
tot=0
for cid,sid,lab in [('20261219-009','20261219-004','14'),('20261220-009','20261214-006','9'),('20261220-013','20261220-011','1'),('20261220-014','20261220-011','7'),('20261222-020','20261220-017','10')]:
    sid='SIG-W-'+sid; o=d._board_card(R,sid); o['sid']=sid
    fm=next((R/'BOARD').glob(f'SIG-W-{cid}-*')).read_text(encoding='utf-8'); m=re.search(r'^kill_strings: (.*)$',fm,re.M)
    ks=d.json.loads(m.group(1)) if m else []
    print('\n',cid,'corrects',sid,'row',lab,'kill',ks)
    print('  undeclared:',[x[:330] for x in d.shared_text_problems(o,[lab],None,ks)])
    print('  declared absent:',d.shared_text_problems(o,[lab],'does not carry it',ks))
    print('  narrow list:',d._row_holders(o,d._copies(R,sid),[lab],R))
