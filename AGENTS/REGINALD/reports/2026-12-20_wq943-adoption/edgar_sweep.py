# EDGAR current 8-K feed (last pages), names matching bank words or items 1.05/1.03. Contact header comes from scripts/sec_contact.py; never printed.
import sys,re,time,urllib.request,datetime as dt
sys.path.insert(0,'/home/willi/Research-workspace/scripts')
from sec_contact import sec_ua
W=re.compile(r'\bBANC|BANK|FINANCIAL|TRUST CO|BANCSHARES|HUNTINGTON|KEYCORP|CITIZENS|TRUIST|REGIONS',re.I)
print(dt.datetime.now().strftime('%Y-%m-%d %H:%M:%S'),'ET'); n=0; old=None
for s in range(0,600,100):
    u=f'https://www.sec.gov/cgi-bin/browse-edgar?action=getcurrent&type=8-K&owner=include&count=100&start={s}&output=atom'
    t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':sec_ua()}),timeout=30).read().decode('latin-1')
    E=re.findall(r'<entry>(.*?)</entry>',t,re.S)
    if not E: break
    for e in E:
        n+=1; title=re.search(r'<title>(.*?)</title>',e).group(1); up=re.search(r'<updated>(.*?)</updated>',e).group(1)[:16]; old=up
        items=re.findall(r'Item (\d\.\d\d)',e); link=re.search(r'href="(.*?)"',e).group(1)
        if W.search(title) or {'1.05','1.03'}&set(items): print(up,title,items,link)
    time.sleep(.5)
print('entries',n,'oldest',old)
