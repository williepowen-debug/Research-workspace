"""Build AGENTS/QUBE/collection/events/sources/event_dates.tsv from the saved raw files (no network)."""
import json, re, html, csv, datetime, collections, pathlib
from zoneinfo import ZoneInfo
SRC=pathlib.Path('/home/willi/Research-workspace/AGENTS/QUBE/collection/events/sources')
RAW=SRC/'raw'
A1=pathlib.Path('/home/willi/Research-workspace/AGENTS/QUBE/collection/2026-12-02_A1_price-history/sources/yahoo_QQQ.csv')
ET=ZoneInfo('America/New_York')
D=datetime.date.fromisoformat
# ---------- trading calendar ----------
yahoo=[l.split(',')[0] for l in open(A1).read().splitlines()[1:] if l]
yahoo=sorted(set(yahoo)); last_obs=yahoo[-1]
t=open(RAW/'nyse_hours_calendars.html',encoding='utf-8',errors='replace').read()
txt=' '.join(html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'(?is)<(script|style).*?</\1>',' ',t))).split())
seg=txt[txt.index('Holiday 2026 2027 2028'):]
seg=seg[:seg.index('Christmas Day')+200]
toks=re.findall(r'(?:Monday|Tuesday|Wednesday|Thursday|Friday), (?:January|February|March|April|May|June|July|August|September|October|November|December) \d{1,2}|—\*',seg)
assert len(toks)==30, (len(toks),toks)
hol=set()
for k,tok in enumerate(toks):
    if tok.startswith('—'): continue
    yr=[2026,2027,2028][k%3]
    hol.add(datetime.datetime.strptime(tok.split(', ',1)[1]+f' {yr}','%B %d %Y').date())
assert len(hol)==29, len(hol)
# NYSE 2028 New Year falls on Saturday (not observed): fine
y26=[d for d in yahoo if d.startswith('2026')]
chk=[]
d=D('2026-01-01')
while d<=D(last_obs):
    if d.weekday()<5:
        exp=d not in hol; got=d.isoformat() in y26
        if exp!=got: chk.append(d.isoformat())
    d+=datetime.timedelta(1)
assert not chk, ('yahoo vs NYSE 2026 mismatch', chk)
sessions=set(yahoo)
d=D(last_obs)+datetime.timedelta(1)
while d<=D('2027-12-31'):
    if d.weekday()<5 and d not in hol: sessions.add(d.isoformat())
    d+=datetime.timedelta(1)
S=sorted(sessions)
def same_or_next(ds):
    for s in S:
        if s>=ds: return s
def next_after(ds):
    for s in S:
        if s>ds: return s
def cal_note(ds):
    return 'reaction date from NYSE holiday list (nyse.com, future)' if ds>last_obs else ''
rows=[]
def add(cls,date,time_et,react,source,url,conf,notes):
    n=[x for x in [notes,cal_note(react)] if x]
    rows.append(dict(cls=cls,date=date,time_et=time_et,reaction_session=react,source=source,source_url=url,confirmed=conf,notes='; '.join(n)))
# ---------- payrolls / CPI ----------
def fred_times(rid):
    m={}
    for y in range(2015,2027):
        fn=RAW/(f'fred_releases_calendar_rid{rid}_y{y}.html' if y>=2025 else f'alfred_releases_calendar_rid{rid}_y{y}.html')
        t=open(fn,encoding='utf-8',errors='replace').read()
        tx=' '.join(html.unescape(re.sub(r'<[^>]+>',' ',t)).split())
        if y>=2025: assert 'All times are US Central Time' in tx
        for mo,dd,yy,hh,mm,ap in re.findall(r'(?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday) ([A-Z][a-z]+) (\d{2}), (\d{4})(?: Updated)? (\d{1,2}):(\d{2}) ([ap])m',tx):
            ds=datetime.datetime.strptime(f'{mo} {dd} {yy}','%B %d %Y').date().isoformat()
            ct=datetime.datetime(int(yy),datetime.datetime.strptime(mo,'%B').month,int(dd),int(hh)%12+(12 if ap=='p' else 0),int(mm),tzinfo=ZoneInfo('America/Chicago'))
            m[ds]=ct.astimezone(ET).strftime('%H:%M')
    return m
def initial(s):
    j=json.load(open(RAW/f'fred_initial_release_{s}.json'))
    m=collections.defaultdict(list)
    for o in j['observations']:
        m[o['realtime_start']].append((o['date'][:7],o['value']))
    return m
def vint(s): return set(json.load(open(RAW/f'fred_vintagedates_{s}.json'))['vintage_dates'])
excluded_macro=[]
for cls,rid,need,initser in [('payrolls',50,['PAYEMS','UNRATE'],'PAYEMS'),('cpi',10,['CPIAUCNS'],'CPIAUCNS')]:
    rd=[x['date'] for x in json.load(open(RAW/f'fred_release_dates_{rid}.json'))['release_dates']]
    tm=fred_times(rid); ini=initial(initser); vs=[vint(s) for s in need]
    for ds in rd:
        if not ('2015-01-01'<=ds<='2026-12-31'): continue
        future=ds>'2026-12-02'
        if not future and not all(ds in v for v in vs):
            excluded_macro.append((cls,ds,'FRED lists the release date but '+'/'.join(s for s,v in zip(need,vs) if ds not in v)+' has no vintage that day'))
            continue
        refs=ini.get(ds,[])
        notes=[]
        if refs:
            notes.append('reference month '+' + '.join(r for r,_ in refs)+(' (FRED initial-release value missing for '+','.join(r for r,v in refs if v=='.')+': not published)' if any(v=='.' for _,v in refs) else ''))
        elif future: notes.append('SCHEDULED, not yet released (FRED calendar, read 2026-12-02)')
        else: notes.append('no initial-release observation dated this day')
        if len(refs)>1: notes.append('two reference months first published together: off-schedule')
        time_et=tm.get(ds,'UNKNOWN')
        alf=ds<'2025-01-01'
        if time_et=='UNKNOWN': notes.append('time UNKNOWN: the ALFRED calendar for this year shows no time and BLS refused; reaction_session assumes a release before 16:00 ET')
        elif alf: notes.append(f'ALFRED calendar shows 7:30 am with no zone; read as US Central (the FRED calendar states all its times are Central) = {time_et} ET')
        else: notes.append(f'FRED calendar 7:30 am US Central = {time_et} ET')
        react=same_or_next(ds)
        if react!=ds: notes.append(f'{ds} is not an NYSE session (holiday); first session {react}')
        rows.append(None) if False else None
        add(cls,ds,time_et,react,'St. Louis Fed FRED/ALFRED release dates (BLS blocked)',
            (f'https://fred.stlouisfed.org/releases/calendar?rid={rid}&y={ds[:4]}' if ds>='2025' else f'https://alfred.stlouisfed.org/releases/calendar?rid={rid}&y={ds[:4]}'),'OFFICIAL-SECONDARY','; '.join(notes))
# off-schedule annotation: payroll month with no release
# ---------- FOMC ----------
st=json.load(open(RAW/'fed_statements/_parsed.json'))
exclude_fomc={'20200319a':'Board press release (Money Market Liquidity Facility rule), not an FOMC statement; listed on the 2020 page beside the March 19 notation vote',
              '20200331a':'FOMC notation vote establishing the FIMA repo facility: facility announcement, not a policy statement',
              '20200827a':'Statement on Longer-Run Goals and Monetary Policy Strategy (framework), not a meeting decision',
              '20250822a':'Statement on Longer-Run Goals and Monetary Policy Strategy (framework, notation vote), not a meeting decision'}
special={'20191011a':'UNSCHEDULED: follows the Oct 4 2019 unscheduled meeting; steps approved by notation vote completed Oct 11 2019 (Treasury bill purchases and repo operations, which the statement calls purely technical measures); not a rate decision',
         '20200303a':'UNSCHEDULED (emergency) meeting March 2 2020, statement March 3',
         '20200315a':'UNSCHEDULED (emergency) meeting Sunday March 15 2020, statement 17:00 ET; scheduled March 17-18 meeting cancelled',
         '20200323a':'UNSCHEDULED: notation vote, statement March 23 2020 at 08:00 ET (pre-open)'}
fomc_excl=[]
for sid,v in sorted(st.items()):
    ds=f'{sid[:4]}-{sid[4:6]}-{sid[6:8]}'
    if sid in exclude_fomc: fomc_excl.append((ds,exclude_fomc[sid],v['rel'])); continue
    m=re.search(r'release at (\d{1,2}):(\d{2}) ([ap])\.m\.',v['rel'])
    notes=[]
    if m:
        h=int(m.group(1))%12+(12 if m.group(3)=='p' else 0); time_et=f'{h:02d}:{m.group(2)}'
        notes.append(f'page: "{v["rel"]}"')
    else:
        time_et='14:00'; notes.append(f'page says "{v["rel"]}" with no time; 14:00 is the brief\'s default, NOT read at source')
    if sid in special: notes.insert(0,special[sid])
    hm=int(time_et[:2])*60+int(time_et[3:])
    react=same_or_next(ds) if hm<16*60 else next_after(ds)
    if react!=ds: notes.append(f'released outside a session; first session {react}')
    url=f'https://www.federalreserve.gov/newsevents/pressreleases/monetary{sid}.htm'
    add('fomc',ds,time_et,react,'federalreserve.gov FOMC statement page + FOMC calendar',url,'PRIMARY','; '.join(notes))
# future Dec 2026
add('fomc','2026-12-09','14:00',same_or_next('2026-12-09'),'federalreserve.gov FOMC calendar (meeting Dec 8-9, SEP meeting)',
    'https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm','PRIMARY',
    'SCHEDULED, not yet held: meeting "December 8-9*" on the calendar (Last Update November 18, 2026); date tentative until confirmed at the preceding meeting per the page; 14:00 is the brief\'s default (every scheduled statement 2016-2026 on its page says 2:00 p.m.)')
# ---------- earnings ----------
it=list(csv.DictReader(open(RAW/'sec/item202_text.tsv'),delimiter='\t'))
excl_earn={('AAPL','2019-01-02'):'letter to investors revising Q1 FY2019 guidance, not results',
           ('NVDA','2019-01-28'):'press release and shareholder letter updating Q4 FY2019 guidance, not results',
           ('NVDA','2022-08-08'):'selected preliminary Q2 FY2023 results, not the quarterly report'}
earn_excl=[]; earn_after={}
for r in it:
    tk=r['ticker']; ds=r['filingDate']
    if ds<'2015-01-01': continue
    acc=datetime.datetime.fromisoformat(r['acceptanceDateTime_utc'].replace('Z','+00:00')).astimezone(ET)
    if (tk,ds) in excl_earn:
        earn_excl.append((tk,ds,acc.strftime('%H:%M'),excl_earn[(tk,ds)],r['primary_url'])); continue
    assert r['item202_date']==ds, r
    accd=acc.date().isoformat(); hm=acc.hour*60+acc.minute
    notes=[f'8-K Item 2.02 says the press release was issued {r["item202_date"]}; 8-K accepted {accd} {acc.strftime("%H:%M")} ET (EDGAR acceptance time; the release itself may precede the filing)']
    if accd!=ds: notes.append('acceptance date differs from filing date')
    if hm>=16*60: time_et='after-close'; react=next_after(ds)
    elif hm<9*60+30: time_et='pre-open'; react=same_or_next(ds)
    else: time_et='UNKNOWN'; react=same_or_next(ds); notes.append('accepted during the session: release time not established')
    earn_after.setdefault(tk,[]).append(time_et)
    if r['reportDate']!=ds: notes.append(f'8-K cover date of report {r["reportDate"]} (an earlier event in the same 8-K); Item 2.02 release date is the filing date')
    if 'Item' in r['items'] or True:
        other=[i for i in r['items'].split(',') if i not in ('2.02','9.01')]
        if other: notes.append('8-K also carries Item(s) '+','.join(other))
    add(f'earn_{tk}',ds,time_et,react,'SEC EDGAR 8-K Item 2.02',r['primary_url'],'PRIMARY','; '.join(notes))
for tk,v in earn_after.items(): print(tk, collections.Counter(v))
# next dates
add('earn_MU','2026-12-17','after-close',next_after('2026-12-17'),'Micron announcement 2026-11-19 (GlobeNewswire) as republished by finviz; Micron IR site blocked',
    'https://finviz.com/news/425476/micron-technology-to-report-fiscal-first-quarter-results-on-december-17-2026','UNCONFIRMED',
    'NEXT, announced by the issuer but read only on a third-party republication: "conference call on Thursday, Dec. 17, 2026, at 2:30 p.m. Mountain time" (16:30 ET); after-close inferred from the call time and from every MU results 8-K 2015-2026 being accepted after 16:00 ET')
A7='AGENTS/QUBE/collection/2026-12-02_A7_event-box/README.md (Yahoo calendar, read 2026-12-02)'
for tk,ds,extra in [('AAPL','2027-01-28','; a second third-party calendar seen by web search 2026-12-02 (financecalendar.com) estimates 2027-01-27: the estimates disagree'),
                    ('MSFT','2027-01-27','; Microsoft had not announced the date in a web search 2026-12-02 (its last notice, 2026-10-07, covered FY27 Q1)'),
                    ('NVDA','2027-02-24','; NVIDIA announced last year\'s Q4 date on 2026-01-28, so no announcement is expected yet'),
                    ('AMZN','2027-02-04','; Amazon announced last year\'s Q4 date on 2026-01-22, so no announcement is expected yet')]:
    add(f'earn_{tk}',ds,'UNKNOWN',next_after(ds),'vendor estimate: '+A7,'https://finance.yahoo.com/calendar/earnings','UNCONFIRMED',
        'NEXT, ESTIMATE ONLY: the issuer has not announced it; reaction_session ASSUMES after-close (every 2015-2026 results 8-K of this company was accepted after 16:00 ET)'+extra+'; outside the 2015-2026 window, included as the next date')
import calendar
M1="FOMC minutes Oct 28-29 2025 (federalreserve.gov/monetarypolicy/fomcminutes20251029.htm): 'Information on the labor market was limited by the federal government shutdown'"
M2="FOMC minutes Jan 27-28 2026 (fomcminutes20260128.htm): 'data collection issues related to the government shutdown had likely pushed down the levels of the CPI and the PCE price index in November and December'"
maxlag={}
for cls in ('payrolls','cpi'):
    L=[]
    for x in rows:
        if x['cls']!=cls or not x['notes'].startswith('reference month'): continue
        ref=x['notes'].split(';')[0].replace('reference month ','').split(' + ')[-1].split(' ')[0]
        y,m=map(int,ref.split('-')); end=datetime.date(y,m,calendar.monthrange(y,m)[1])
        x['_lag']=(D(x['date'])-end).days; L.append(x)
    mx=max(x['_lag'] for x in L if x['date']<'2025-10-01'); maxlag[cls]=mx
    for x in L:
        if x['_lag']>mx: x['notes']=f"LATE: published {x['_lag']} days after the reference month ended (2015 to Sep 2025 maximum {mx}); "+x['notes']
extra={('payrolls','2025-11-20'):'no Employment Situation release dated in October 2025 on FRED; '+M1,
       ('payrolls','2025-12-16'):M1,
       ('cpi','2025-10-24'):'the only CPI release dated in October or November 2025 on FRED',
       ('cpi','2025-12-18'):M2,
       ('payrolls','2026-02-11'):'cause of the delay not read at a source in this run'}
for x in rows:
    k=(x['cls'],x['date'])
    if k in extra: x['notes']+='; '+extra[k]
    x.pop('_lag',None)
order={'payrolls':0,'cpi':1,'fomc':2}
rows.sort(key=lambda r:(order.get(r['cls'],3),r['cls'],r['date']))
with open(SRC/'event_dates.tsv','w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n',quoting=csv.QUOTE_MINIMAL)
    w.writerow(['class','date','time_et','reaction_session','source','source_url','confirmed','notes'])
    for r in rows:
        assert '\t' not in r['notes']
        w.writerow([r['cls'],r['date'],r['time_et'],r['reaction_session'],r['source'],r['source_url'],r['confirmed'],r['notes']])
json.dump(dict(excluded_macro=excluded_macro,fomc_excl=fomc_excl,earn_excl=earn_excl,last_obs=last_obs,n_hol=len(hol)),open('/tmp/claude-1000/-home-willi-Research-workspace-AGENTS-QUBE/92a329d4-710a-462b-b3f6-ef89819f43b5/scratchpad/build_meta.json','w'),indent=1)
print('rows',len(rows)); print(json.dumps(dict(excluded_macro=excluded_macro,fomc_excl=fomc_excl,earn_excl=earn_excl),indent=1))
