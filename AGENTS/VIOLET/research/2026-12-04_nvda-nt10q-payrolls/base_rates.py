import csv, sys
rows=list(csv.DictReader(open(sys.argv[1])))
d=[(r['DATE'],float(r['CLOSE'])) for r in rows]
v=[x[1] for x in d]
for lo,hi in ((19.5,24),(20.5,23)):
  res=[]
  for i in range(1,len(v)-5):
    ch=v[i]/v[i-1]-1
    if lo<=v[i]<=hi and ch>=0.12:
        res.append((d[i][0], max(v[i+1:i+6])>=25, v[i+4]<20))
  post=[r for r in res if r[0][-4:]>='2018']
  print(f'[{lo},{hi}] n={len(res)} max5>=25 {sum(r[1] for r in res)} d4<20 {sum(r[2] for r in res)} | since2018 n={len(post)} {sum(r[1] for r in post)} {sum(r[2] for r in post)}')
