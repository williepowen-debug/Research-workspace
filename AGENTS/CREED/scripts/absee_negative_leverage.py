#!/usr/bin/env python3
"""ABS-EE negative-leverage screen: underwritten cap rate vs loan coupon, by property type.

Built 2026-12-21 (CREED, DOCKET L1753, WALTER cards SIG-W-20261215-033/-034) to test
CRED iQ's relayed "81% of 2026 conduit multifamily loans at negative leverage"
(KB-CREED-168) at the primary: the SEC Form ABS-EE loan tapes.

PERIMETER: registered CMBS trusts whose name carries 2026 and that filed ABS-EE in the
fetch window (run absee_office_screen.py fetch --only ' 2026-|2026-[0-9A-Z]' first).
Not seen: 144A SASB, CRE CLO (KB-CREED-171's perimeter), Freddie K / Fannie DUS, banks.
Implied cap rate = sum of property netOperatingIncomeSecuritizationAmount / sum of
valuationSecuritizationAmount (lender appraisal, mostly MAI); NCF variant beside it.
Coupon = originalInterestRatePercentage. Negative leverage = cap < coupon.
Counts de-duplicate pari-passu pieces by (property name, address); dollars sum pieces.
LTV is piece balance over the whole property value, so pari-passu loans read LOW (a floor).
Loans with no NOI, value or rate are excluded and counted per type.
Trust key is the filing header's conformed name; a depositor-named header can hold a trust.

Usage: absee_negative_leverage.py CACHE_DIR  (prints JSON, then an MF sample line)
"""
import sys, os, gzip, csv, collections, json
sys.path.insert(0, '/home/willi/Research-workspace/AGENTS/CREED/scripts')
import absee_office_screen as b
cache = sys.argv[1]
man = [r for r in csv.DictReader(open(os.path.join(cache,'manifest.tsv')), delimiter='\t') if r['status']=='OK']
fil = collections.defaultdict(list)
for r in man:
    t = gzip.open(os.path.join(cache, r['path'].replace('/','_')+'.gz')).read().decode('latin1')
    tr = b.header_value(t,'COMPANY CONFORMED NAME') or r['name']
    per = b.header_value(t,'CONFORMED PERIOD OF REPORT') or ''
    fil[tr].append((per, r['date'], r['path'], t))
loans=[]; excl=collections.Counter(); trusts=[]
for tr, items in fil.items():
    items.sort(key=lambda f:(f[0],f[1]), reverse=True)
    per,date,path,t = items[0]
    trusts.append((tr,per,date,path))
    for a in b.parse_assets(b.extract_ex102(t) or ''):
        props=a['properties']; 
        types={(p.get('propertyTypeCode') or '').upper() for p in props}
        typ = types.pop() if len(types)==1 else 'MIXED'
        rate=b.parse_num(a.get('originalInterestRatePercentage'))
        noi=sum(b.parse_num(p.get('netOperatingIncomeSecuritizationAmount')) or 0 for p in props)
        ncf=sum(b.parse_num(p.get('netCashFlowFlowSecuritizationAmount')) or 0 for p in props)
        val=sum(b.parse_num(p.get('valuationSecuritizationAmount')) or 0 for p in props)
        bal=b.parse_num(a.get('originalLoanAmount')) or 0
        if not rate or not val or not noi: excl[typ]+=1; continue
        if rate>1: rate=rate/100
        name=(props[0].get('propertyName','') if props else '')
        loans.append(dict(trust=tr,typ=typ,rate=rate,cap=noi/val,capncf=ncf/val if ncf else None,bal=bal,orig=a.get('originationDate',''),name=name,key=(name.lower(),(props[0].get('propertyAddress','') if props else '').lower()),noi=noi,val=val,dscr=b.parse_num(a.get('debtServiceCoverageNetCashFlowSecuritizationPercentage')) or b.parse_num((props[0] if props else {}).get('debtServiceCoverageNetCashFlowSecuritizationPercentage')),io=(a.get('interestOnlyIndicator') or ''),ltv=bal/val if val else None))
def summ(rows,label):
    # dedupe pari passu: one row per property key for counts; dollars summed across trusts
    seen={}; 
    for r in rows: seen.setdefault(r['key'],r)
    u=list(seen.values()); n=len(u)
    if not n: return None
    neg=[r for r in u if r['cap']<r['rate']]
    balT=sum(r['bal'] for r in rows); balN=sum(r['bal'] for r in rows if r['cap']<r['rate'])
    wcap=sum(r['noi'] for r in rows)/sum(r['val'] for r in rows)
    wrate=sum(r['rate']*r['bal'] for r in rows)/balT
    mcap=sorted(r['cap'] for r in u)[n//2]; mrate=sorted(r['rate'] for r in u)[n//2]
    negncf=[r for r in u if r['capncf'] and r['capncf']<r['rate']]
    ds=sorted(r['dscr'] for r in u if r['dscr']); lt=sorted(r['ltv'] for r in u if r['ltv'])
    under1=sum(1 for r in u if r['dscr'] and r['dscr']<1.0); under125=sum(1 for r in u if r['dscr'] and r['dscr']<1.25)
    return dict(median_dscr_ncf=ds[len(ds)//2] if ds else None,n_dscr=len(ds),dscr_under_1_00=under1,dscr_under_1_25=under125,median_ltv_piece=round(lt[len(lt)//2],3) if lt else None,label=label,loans_unique=n,neg_count=len(neg),neg_share_count=round(len(neg)/n,3),neg_share_bal=round(balN/balT,3),orig_bal_pieces_musd=round(balT/1e6,1),wavg_cap_noi=round(wcap*100,2),wavg_coupon=round(wrate*100,2),median_cap=round(mcap*100,2),median_coupon=round(mrate*100,2),neg_share_count_ncf=round(len(negncf)/n,3))
out={'trusts':len(trusts),'excluded_missing':dict(excl)}
res=[]
for typ in ['MF','OF','RT','IN','LO','MU','SS','MH','MIXED']:
    rs=[r for r in loans if r['typ']==typ]
    s=summ(rs,typ); 
    if s: res.append(s)
    rs26=[r for r in rs if r['orig'][-4:]=='2026' or r['orig'][:4]=='2026']
    s=summ(rs26,typ+' orig2026')
    if s: res.append(s)
res.append(summ(loans,'ALL'))
out['by_type']=res
out['trust_list']=[(t[0],t[1],t[2]) for t in sorted(trusts)]
print(json.dumps(out,indent=1))
mf=[r for r in loans if r['typ']=='MF']
print("MF sample:", [(r['name'][:30],round(r['cap']*100,2),round(r['rate']*100,2),r['orig']) for r in mf[:8]])

# exclusion diagnosis for MF
miss=collections.Counter(); 
for tr, items in fil.items():
    items.sort(key=lambda f:(f[0],f[1]), reverse=True)
    for a in b.parse_assets(b.extract_ex102(items[0][3]) or ''):
        props=a['properties']; types={(p.get('propertyTypeCode') or '').upper() for p in props}
        if types!={'MF'}: continue
        rate=b.parse_num(a.get('originalInterestRatePercentage'))
        noi=sum(b.parse_num(p.get('netOperatingIncomeSecuritizationAmount')) or 0 for p in props)
        val=sum(b.parse_num(p.get('valuationSecuritizationAmount')) or 0 for p in props)
        if rate and val and noi: continue
        miss[('rate' if not rate else '')+('val' if not val else '')+('noi' if not noi else '')+f" nprops={len(props)} bal>0={bool(b.parse_num(a.get('reportPeriodEndActualBalanceAmount')))}"]+=1
print("MF exclusions:",dict(miss))
vs=collections.Counter(p.get('valuationSourceSecuritizationCode') for tr,items in fil.items() for a in b.parse_assets(b.extract_ex102(sorted(items,key=lambda f:(f[0],f[1]),reverse=True)[0][3]) or '') for p in a['properties'] if (p.get('propertyTypeCode') or '').upper()=='MF')
print("MF valuation source codes:",dict(vs))
