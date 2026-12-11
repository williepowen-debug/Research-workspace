"""12/08 COT percentiles against the FROZEN references (never re-fit). Run from AGENTS/MIDAS."""
import csv
def load(p, metal=None):
    rows=[l for l in open(p) if not l.startswith('#')]
    r=list(csv.DictReader(rows, delimiter='\t'))
    if metal: r=[x for x in r if x['metal']==metal]
    return r
new={'gold':45.4606,'silver':11.0234,'platinum':3.1009,'palladium':-44.7545}
g=load('sources/cot_gold_history_2010_2026.tsv'); k=[c for c in g[0] if 'oi' in c.lower() and 'pct' in c.lower() or c=='net_over_oi_pct']
key=k[0] if k else list(g[0])[-1]
vals=[float(x[key]) for x in g if x[key]]
print('gold key',key,'n',len(vals),'pct',round(100*sum(v<=new['gold'] for v in vals)/len(vals),2))
for m in ['silver','platinum','palladium']:
    v=[float(x['net_over_oi_pct']) for x in load('sources/cot_metals_history_2010_2026.tsv',m)]
    v22=[float(x['net_over_oi_pct']) for x in load('sources/cot_metals_history_2010_2026.tsv',m) if x['report_date']>='2022-01-01']
    print(m,'n',len(v),'pct',round(100*sum(a<=new[m] for a in v)/len(v),2),'| 2022+ n',len(v22),'pct',round(100*sum(a<=new[m] for a in v22)/len(v22),2))
