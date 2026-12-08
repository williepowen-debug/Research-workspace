"""Month-end / quarter-end record of the Standing Repo Facility and SOFR tail, 12/2025-11/2026.
Inputs: repo_ops.json (NY Fed /api/rp/results/search.json), secured_sofr.json, unsecured_effr.json
(NY Fed rates API), IORB, RPONTTLD from FRED (latest-revised, fetch.fred_fetch). Run with .venv from repo root."""
import json, sys, datetime as dt, statistics as st
sys.path.insert(0, 'FORGE/tools/market-data'); import fetch
D='AGENTS/LIQUID/research/2026-12-08_forward-look/'
ops=[o for o in json.load(open(D+'repo_ops.json'))['repo']['operations'] if o['operationType']=='Repo' and o.get('auctionStatus')=='Results']
srf={}  # date -> dict
for o in ops:
    d=o['operationDate']; r=srf.setdefault(d,{'tot':0,'T':0,'A':0,'M':0,'rate':set(),'n':0,'terms':set()})
    r['tot']+=o.get('totalAmtAccepted',0)/1e9; r['n']+=1; r['terms'].add(o.get('term'))
    for x in o.get('details',[]):
        k={'Treasury':'T','Agency':'A','Mortgage-Backed':'M'}[x['securityType']]; r[k]+=x.get('amtAccepted',0)/1e9
        if x.get('percentOfferingRate') is not None: r['rate'].add(x['percentOfferingRate'])
sofr={r['effectiveDate']:r for r in json.load(open(D+'secured_sofr.json'))['refRates']}
effr={r['effectiveDate']:r for r in json.load(open(D+'unsecured_effr.json'))['refRates']}
iorb={o['date']:float(o['value']) for o in fetch.fred_fetch('IORB',limit=500)}
def iorb_on(d):
    ks=sorted(k for k in iorb if k<=d); return iorb[ks[-1]] if ks else None
days=sorted(sofr)
def gap(d): s=sofr[d]; return round((s['percentPercentile99']-iorb_on(d))*100)
def med_gap(d): s=sofr[d]; return round((s['percentRate']-iorb_on(d))*100)
MES=['2025-12-31','2026-01-30','2026-02-27','2026-03-31','2026-04-30','2026-05-29','2026-06-30','2026-07-31','2026-08-31','2026-09-30','2026-10-30','2026-11-30']
print('month_end|QE|SRF_day_$B(T/MBS/Agy)|SRF_peak_window_$B@date|SOFR|SOFR-IORB|p99-IORB|peak p99-IORB@date|quiet base p99-IORB|days to fade|SRF rate|EFFR-IORB|SOFR vol $B')
rows=[]
for me in MES:
    if me not in sofr: print(me,'no SOFR'); continue
    i=days.index(me)
    base=st.median(gap(d) for d in days[max(0,i-15):i-5])
    win=days[i-2:i+4]
    pk=max(win,key=gap); 
    swin=[d for d in days[i-3:i+4] if d in srf]
    spk=max(swin,key=lambda d:srf[d]['tot']) if swin else None
    fade=None
    for k,d in enumerate(days[i+1:i+12],1):
        if gap(d)<=base+2 and srf.get(d,{'tot':0})['tot']<1.0: fade=k; break
    s=srf.get(me,{'tot':0,'T':0,'M':0,'A':0,'rate':set()})
    qe=me[5:7] in('03','06','09','12')
    ef=effr.get(me); efg=round((ef['percentRate']-iorb_on(me))*100) if ef else None
    print(f"{me}|{'QE' if qe else ''}|{s['tot']:.2f} ({s['T']:.2f}/{s['M']:.2f}/{s['A']:.2f})|{srf[spk]['tot']:.2f}@{spk}|{sofr[me]['percentRate']}|{med_gap(me):+d}|{gap(me):+d}|{gap(pk):+d}@{pk}|{base:+.0f}|{fade}|{sorted(s['rate'])}|{efg}|{sofr[me]['volumeInBillions']}")
print()
print('daily since 11/20: date|SOFR|p1|p25|p75|p99|IORB|p99-IORB|vol|SRF day (T/M/A)|EFFR|EFFR p99')
for d in days:
    if d>='2026-11-18':
        s=sofr[d]; r=srf.get(d,{'tot':0,'T':0,'M':0,'A':0}); e=effr.get(d,{})
        print(d,s['percentRate'],s['percentPercentile1'],s['percentPercentile25'],s['percentPercentile75'],s['percentPercentile99'],iorb_on(d),gap(d),s['volumeInBillions'],f"{r['tot']:.3f} ({r['T']:.3f}/{r['M']:.3f}/{r['A']:.3f})",e.get('percentRate'),e.get('percentPercentile99'),sep='|')
for d in sorted(srf):
    if d>'2026-12-07': print('SRF',d,f"{srf[d]['tot']:.3f}",sorted(srf[d]['rate']))
print('IORB changes:',[(k,v) for k,v in sorted(iorb.items()) if k>='2025-11-01' and iorb_on((dt.date.fromisoformat(k)-dt.timedelta(days=1)).isoformat())!=v])
# SOFR volume trend
for d in ['2025-12-01','2026-01-15','2026-03-16','2026-06-15','2026-09-15','2026-10-06','2026-10-15','2026-11-16','2026-12-04','2026-12-07']:
    dd=[x for x in days if x>=d][:1]
    if dd: print('vol',dd[0],sofr[dd[0]]['volumeInBillions'])
