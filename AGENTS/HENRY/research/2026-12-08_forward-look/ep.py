import csv,bisect
D='./fred/'
def load(s):
    out=[]
    for r in list(csv.reader(open(D+s+'.csv')))[1:]:
        if r[1] in ('','.'): continue
        out.append((r[0],float(r[1])))
    return out
S={k:load(k) for k in ['DGS2','DGS10','T10Y2Y','DTWEXM','DTWEXBGS','BAA10Y','NASDAQCOM','DGS3MO']}
def at(s,d,off):
    ser=S[s]; ds=[x[0] for x in ser]
    i=bisect.bisect_left(ds,d)-1  # prior-day close base when off=0
    j=i+off
    if i<0 or j>=len(ser): return None
    return ser[j]
eps=[('1984-08-09','last hike 1984 (after Continental Illinois)'),('2000-05-16','last hike 2000 (Nasdaq -26%)'),
     ('2018-12-19','last hike 2018 (equity fall)'),('2022-06-15','75bp 2022 (Nasdaq -34%)'),('2023-03-22','hike into bank stress 2023'),('2026-09-16','first hike this cycle')]
for d,lab in eps:
    print('##',d,lab)
    for s in ['DGS3MO','DGS2','DGS10','T10Y2Y','DTWEXM','DTWEXBGS','BAA10Y','NASDAQCOM']:
        b=at(s,d,0)
        if not b: continue
        row=[s,b[0],b[1]]
        for off in (5,21,63):
            x=at(s,d,off)
            if not x: row.append('na'); continue
            if s in ('NASDAQCOM','DTWEXM','DTWEXBGS'): row.append('%+.1f%%'%((x[1]/b[1]-1)*100))
            else: row.append('%+dbp'%round((x[1]-b[1])*100))
        print('  ',*row)
