import sys,glob; sys.path.insert(0,'<dir with pyshp>')
import shapefile
def inside(s,x,y):
    b=s.bbox
    if not(b[0]<=x<=b[2] and b[1]<=y<=b[3]): return False
    P=s.points;pt=list(s.parts)+[len(P)];c=False
    for a,z in zip(pt,pt[1:]):
        j=z-1
        for i in range(a,z):
            xi,yi=P[i][:2];xj,yj=P[j][:2]
            if (yi>y)!=(yj>y) and x<(xj-xi)*(y-yi)/(yj-yi)+xi: c=not c
            j=i
    return c
C={'New York':(-74.0,40.7),'Philadelphia':(-75.16,39.95),'Pittsburgh':(-80,40.44),'Richmond':(-77.44,37.54),'Chicago':(-87.63,41.88),'Detroit':(-83.05,42.33),'Columbus':(-83,39.96),'Indianapolis':(-86.16,39.77),'Boston':(-71.06,42.36),'Atlanta':(-84.39,33.75),'Dallas':(-96.8,32.78),'Miami':(-80.2,25.77),'Orlando':(-81.38,28.54),'Tampa':(-82.46,27.95),'Jacksonville':(-81.66,30.33),'Tallahassee':(-84.28,30.44),'Los Angeles':(-118.24,34.05),'San Diego':(-117.16,32.72),'San Francisco':(-122.42,37.77),'Phoenix':(-112.07,33.45),'Las Vegas':(-115.14,36.17),'Salt Lake City':(-111.89,40.76),'Grand Junction':(-108.55,39.06),'Denver':(-104.99,39.74)}
L=[('t11/lead2_JFM_temp','Nov JFM T'),('t12/lead1_JFM_temp','Dec JFM T'),('p11/lead2_JFM_prcp','Nov JFM P'),('p12/lead1_JFM_prcp','Dec JFM P'),('t12/lead14_Jan_temp','Jan T'),('p12/lead14_Jan_prcp','Jan P')]
res={}
for f,n in L:
    try: r=shapefile.Reader(f)
    except Exception as e: print(n,e); continue
    flds=[x[0] for x in r.fields[1:]]; recs=r.shapeRecords()
    print(n,flds,recs[0].record[:],(r.bbox))
    polys=[(s.shape,dict(zip(flds,s.record))) for s in recs]
    for c,(x,y) in C.items():
        hit=[(p['Prob'],p['Cat']) for s_,p in polys if inside(s_,x,y)]
        res.setdefault(c,[]).append(max(hit,default=None))
for c,v in res.items(): print(f'{c:15}',v)
