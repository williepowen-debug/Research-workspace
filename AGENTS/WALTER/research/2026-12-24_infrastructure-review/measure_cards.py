import csv,collections,re,glob,os,datetime as D
csv.field_size_limit(10**9)
def rd(p): return list(csv.DictReader(open(p,encoding='utf-8',errors='replace'),delimiter='\t',quoting=csv.QUOTE_NONE))
r=[x for x in rd('AGENTS/WALTER/routed/route_log.tsv') if '2026-11-26'<=(x['Date'] or '')[:10]<='2026-12-24']
ids={x['Signal_ID'] for x in r}; print('28d cards',len(r),len(ids))
print('origin',collections.Counter(re.split(r'[-, /]',(x['Origin'] or '?').upper())[0] for x in r).most_common(25))
typ=collections.Counter(); act=0; rec=[]; cl=collections.Counter(); size=[]; corr=[]
idx=collections.defaultdict(str)
for f in glob.glob('BOARD/SIG-W-202611*.md')+glob.glob('BOARD/SIG-W-202612*.md'):
    i=re.match(r'BOARD/(SIG-W-\d+-\d+)',f).group(1)
    if i not in ids: continue
    t=open(f,errors='replace').read(); fm=t.split('\n---',1)[0]
    g=lambda k:(re.search(rf'^{k}:\s*(.*)$',fm,re.M) or [0,''])[1].strip().strip('"')
    typ[g('signal_type').split('#')[0].strip()]+=1; cl[g('cluster').split('#')[0].strip()]+=1; size.append(len(t))
    if g('signal_type').startswith('correction'): corr.append((i,g('corrects')[:90]))
print('type',typ.most_common()); print('cluster',cl.most_common(12)); size.sort(); print('card bytes median',size[len(size)//2],'max',size[-1])
print('with ACTION',sum(1 for x in r if (x['To'] or '').strip(' -—')), 'of',len(r))
d=[x for x in rd('AGENTS/WALTER/routed/delivery_log.tsv') if x['signal_id'] in ids]
print('delivery rows',len(d),collections.Counter(x['role'] for x in d)); print('per desk',collections.Counter(x['recipient'] for x in d).most_common(12))
print('corrections',len(corr))
days=collections.Counter(x['Date'][:10] for x in r); print('days with cards',len(days),'max',days.most_common(3))
h=collections.Counter((int(x['Date'][11:13])-5)%24 for x in r if len(x['Date'])>13); print('ET hour',sorted(h.items()))
b=rd('AGENTS/WALTER/registry/BATCH_MANIFEST.tsv') if 0 else [l.rstrip('\n').split('\t') for l in open('AGENTS/WALTER/registry/BATCH_MANIFEST.tsv') if l.startswith('BM-')]
b=[x for x in b if '2026-11-26'<=x[1][:10]<='2026-12-24']; S=collections.defaultdict(collections.Counter)
for x in b:
    s=x[2].lower(); k='X bookmarks' if 'bookmark' in s else 'Gmail' if ('gmail' in s or 'email' in s or 'newsletter' in s) else 'Intake titles' if ('intake' in s or 'news.json' in s or 'titles' in s) else 'other'
    S[k]['batches']+=1
    for y in re.findall(r'(?:^|;)\d+=([A-Z-]+)',x[6] if len(x)>6 else ''): S[k][y]+=1
for k in S: print(k,dict(S[k]))
