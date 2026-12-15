import urllib.request,csv,io,collections
st="PHL EWR BWI DCA RIC PIT CMH CLE DAY ORD ORF CRW".split()
u="https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py?"+"&".join("station="+s for s in st)+"&data=tmpf&data=sknt&year1=2026&month1=11&day1=15&year2=2026&month2=11&day2=27&tz=America/New_York&format=onlycomma&latlon=no&missing=empty&report_type=3"
t=urllib.request.urlopen(u,timeout=90).read().decode(); open('asos.csv','w').write(t)
d={}
for r in csv.DictReader(io.StringIO(t)):
    if r['tmpf']:
        day,hm=r['valid'].split(); h=int(hm[:2]); m=int(hm[3:])
        if m>=45: h+=1
        d[(r['station'],day,h)]=float(r['tmpf'])
for day in ["2026-11-%02d"%x for x in (16,17,18,19,20,23,24,25)]:
    print(day,end=' ')
    for h in range(3,12):
        v=[d[(s,day,h)] for s in st if (s,day,h) in d]
        print(f"{h:02d}h {sum(v)/len(v):5.1f}({len(v)})" if v else '--',end=' ')
    print()
print('station 07h by day')
for s in st: print(s,[d.get((s,"2026-11-%02d"%x,7)) for x in (16,17,18,19,24,25)], 'min3-8h',[min([d[(s,"2026-11-%02d"%x,h)] for h in range(3,9) if (s,"2026-11-%02d"%x,h) in d] or [None]) for x in (16,17,18,19,24,25)])
