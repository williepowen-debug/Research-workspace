import sys,urllib.request,gzip,re
sys.path.insert(0,"/home/willi/Research-workspace/scripts"); from sec_contact import sec_ua
def g(u):
    r=urllib.request.Request(u,headers={"User-Agent":sec_ua("Research {}"),"Accept-Encoding":"gzip"})
    b=urllib.request.urlopen(r,timeout=40).read()
    return (gzip.decompress(b) if b[:2]==b"\x1f\x8b" else b).decode("utf8","replace")
