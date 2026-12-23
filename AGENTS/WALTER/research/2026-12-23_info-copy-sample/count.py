"""What desks did with INFO copies, cards dated 12/17 to 12/23. Read-only. Classes, first match wins:
UNREAD copy still in the live lane, no log row | LOGGED-RECORD log row that cites a desk record or says acted/integrated
LOGGED-ONLY log row, nothing durable named | CITED-NO-LOG no log row, id cited in another desk file | FILED-NO-TRACE"""
import glob,os,re,collections,csv,random
O='AGENTS/WALTER/research/2026-12-23_info-copy-sample/'
R=[l.rstrip('\r\n').split('\t') for l in open('AGENTS/WALTER/routed/delivery_log.tsv') if not l.startswith('#')][1:]
R=[c for c in R if len(c)>7 and re.match(r'SIG-W-202612(1[7-9]|2[0-3])-',c[1])]
n_desks=collections.Counter(c[1] for c in R)
REC=re.compile(r'\b(KB|ML|VX|FLOW|VI|CAL|CASE|INC|EV|T|FT|GATE|HEN|BRT|HOM|WATT|LIQ|PB)-?[A-Z]*-?\d+|\bKB[- ]?[A-Z-]*\d|\bKB-[A-Z]+-\d+|\bML-\d+|CYB-INC|STATUS|GATE-|combo:|scored|packet',re.I)
NEG=re.compile(r'no (KB|row|record|ledger)|not (carried|mine|my lane)|NO-OP',re.I)
cache={}
def files(a):
    if a in cache: return cache[a]
    logs=[];oth=[]
    base='PROME' if a=='PROME' else 'AGENTS/'+a
    for d,ds,fs in os.walk(base):
        if '/inbox' in d or '/.git' in d: continue
        for f in fs:
            if not f.endswith(('.md','.tsv','.txt','.json','.jsonl')): continue
            p=os.path.join(d,f)
            if os.path.getmtime(p)<1797000000-6*86400: continue
            t=open(p,errors='ignore').read()
            if '202612' not in t: continue
            (logs if re.search(r'(board|consum|mail|inbox|walter)[_-]?.*log|CONSUM|disposition',f,re.I) else oth).append((p,t.splitlines() if re.search('log|CONSUM|dispos',f,re.I) else t))
    cache[a]=(logs,oth);return cache[a]
rows=[]
for c in R:
    if c[3]!='INFO': continue
    sid=c[1];a=c[2];short=sid.replace('SIG-W-','')
    live=os.path.exists(c[6]);logs,oth=files(a)
    hit=[(p,l) for p,L in logs for l in (L if isinstance(L,list) else L.splitlines()) if short in l]
    cited=[p for p,t in oth if short in (t if isinstance(t,str) else '\n'.join(t))]
    if hit:
        txt=' '.join(l for _,l in hit); txt2=txt.replace(sid,'').replace(short,'')
        act=re.search(r'\t(acted|integrated|applied)',txt,re.I)
        k='LOGGED-RECORD' if act or (REC.search(re.sub(r'INBOX_WALTER|WALTER','',txt2)) and not NEG.search(txt2)) else 'LOGGED-ONLY'
        ev=hit[0][1][:400]
    elif cited: k='CITED-NO-LOG';ev=';'.join(cited)[:300]
    elif live: k='UNREAD';ev=''
    else: k='FILED-NO-TRACE';ev=''
    small='mall-items' in ' '.join(glob.glob('BOARD/'+sid+'-*'))
    rows.append([sid,a,n_desks[sid],'small' if small else 'single',k,ev.replace('\t',' | ')])
w=csv.writer(open(O+'copies.tsv','w'),delimiter='\t',lineterminator='\n');w.writerow('signal desk desks_on_card kind class evidence'.split());w.writerows(rows)
C=collections.Counter
print(len(rows),C(r[4] for r in rows))
b=lambda n:'1-3' if n<=3 else '4-6' if n<=6 else '7-9' if n<=9 else '10+'
for name,f in(('desks',lambda r:b(r[2])),('kind',lambda r:r[3]),('desk',lambda r:r[1]),('day',lambda r:r[0][6:14])):
    print('--',name)
    for g in sorted(set(map(f,rows))): 
        x=[r for r in rows if f(r)==g];print(g,len(x),dict(C(r[4] for r in x)))
random.seed(23)
for k in('LOGGED-RECORD','LOGGED-ONLY','CITED-NO-LOG'):
    x=[r for r in rows if r[4]==k]
    print('== sample',k)
    for r in random.sample(x,min(12,len(x))): print(r[0][-12:],r[1],'|',re.sub(r'^.*?INBOX_WALTER','',r[5])[:230])
