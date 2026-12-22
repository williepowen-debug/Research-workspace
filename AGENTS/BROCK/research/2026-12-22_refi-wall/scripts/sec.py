import sys,urllib.request,gzip,time
sys.path.insert(0,'/home/willi/Research-workspace/scripts')
from sec_contact import sec_ua
def get(u):
    time.sleep(0.15)
    r=urllib.request.Request(u,headers={'User-Agent':sec_ua("BROCK-Research {}"),'Accept-Encoding':'gzip'})
    b=urllib.request.urlopen(r,timeout=120).read()
    return gzip.decompress(b) if b[:2]==b'\x1f\x8b' and not u.endswith('.gz') else b
