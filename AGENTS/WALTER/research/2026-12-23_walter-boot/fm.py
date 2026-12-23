import sys,json,urllib.request
sys.path.insert(0,'/home/willi/Research-workspace/scripts')
import sec_contact as s
def g(u): return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':s.sec_ua()}),timeout=30))
r=g('https://data.sec.gov/submissions/CIK0002071778.json');f=r['filings']['recent'];print(r['name'])
for i in range(6): print(f['filingDate'][i],f['form'][i],f['items'][i],f['primaryDocDescription'][i])
