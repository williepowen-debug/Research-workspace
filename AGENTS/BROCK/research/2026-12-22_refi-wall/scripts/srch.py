from sec import get
import json,urllib.parse as U,sys,time
def fts(q,forms,a,b,ciks=''):
    u='https://efts.sec.gov/LATEST/search-index?q='+U.quote(q)+f'&forms={forms}&dateRange=custom&startdt={a}&enddt={b}'
    try: j=json.loads(get(u))
    except Exception as e: return 'ERR '+str(e)[:80],[]
    return j['hits']['total']['value'],[(h['_source']['display_names'][0][:40],h['_source']['form'],h['_source']['file_date'],h['_id'][:32]) for h in j['hits']['hits'][:12]]
F='10-Q,10-K,8-K,ABS-15G'
for q in('GPU','"GPU" "failure rate"','"GPU" "annualized failure"','"GPU" "failure rates"'):
    print('BRK18',q,*fts(q,F,'2026-11-01','2026-12-22')); time.sleep(.3)
for q in('"sold" "% of par" "business development company"','"below par" "sale of" loan "business development company"','"discount to par" "business development company" sold'):
    print('BRK25',q,*fts(q,'10-Q,10-K,8-K','2026-11-01','2026-12-22')); time.sleep(.3)
f=json.loads(get('https://data.sec.gov/submissions/CIK0001632127.json'))['filings']['recent']
print('CABO',[(f['form'][i],f['acceptanceDateTime'][i],f['items'][i]) for i in range(6)])
f=json.loads(get('https://data.sec.gov/submissions/CIK0000799850.json'))['filings']['recent']
print('CRMT',[(f['form'][i],f['acceptanceDateTime'][i],f['items'][i]) for i in range(4)])
import re
for u in('https://www.sec.gov/enforcement-litigation/litigation-releases','https://www.sec.gov/newsroom/press-releases','https://www.sec.gov/enforcement-litigation/administrative-proceedings'):
    try:
        t=get(u); t=t.decode('utf8','ignore') if isinstance(t,bytes) else t
        t=re.sub(r'<script.*?</script>|<style.*?</style>',' ',t,flags=re.S); t=re.sub(r'<[^>]+>',' ',t); t=re.sub(r'\s+',' ',t); i=t.find('2026'); print(u,t[max(0,i-200):i+6500],'\n')
    except Exception as e: print(u,'ERR',e)
