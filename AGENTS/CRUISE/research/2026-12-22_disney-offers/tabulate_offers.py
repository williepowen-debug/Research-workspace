import sys,re,csv,collections as C,statistics as S,datetime as D
from bs4 import BeautifulSoup
s=BeautifulSoup(open(sys.argv[1],encoding='utf8').read(),'html.parser')
sec=ship=n=port=None;rows=[]
N={'Military':'MIL','Florida':'FLR','Southern':'SCAL','Canadian':'CAN'}
for e in s.find_all(['h2','h3','p','li']):
    t=e.get_text(' ',strip=True).replace('\xa0',' ')
    if e.name=='h2': sec=next((v for k,v in N.items() if k in t),None)
    elif e.name=='h3': ship=t.replace('Disney ','')
    elif e.name=='p' and re.match(r'\d+-Night',t):
        n=int(t.split('-')[0]); port=next((p for p in('Fort Lauderdale','Port Canaveral','San Diego','Galveston','Vancouver') if re.search(r'(from|on Disney Wonder) '+p,t)),'?'+t[:60])
    elif e.name=='li' and '@' in t:
        m=re.search(r'day ([A-Z][a-z]+ \d+, \d{4}).*?\((\w+) @ (CAD )?\$([\d,.]+)\)',t)
        rows.append([sec,ship,D.datetime.strptime(m[1],'%B %d, %Y').date().isoformat(),n,port,m[2],'UNSTATED' if sec=='CAN' else 'USD',float(m[4].replace(',','')),'Y' if e.find(['strong','b']) else 'N'])
w=csv.writer(open(sys.argv[2],'w'),delimiter='\t',lineterminator='\n');w.writerow('offer ship sail_date nights port lowest_category currency rate_pp_per_night new_this_week_bold'.split());w.writerows(sorted(rows,key=lambda r:(r[0],r[1],r[2])))
print(len(rows),'ports',C.Counter(r[4] for r in rows))
same='Dream Fantasy Wish Treasure'.split();F=('Fort Lauderdale','Port Canaveral')
fl=[r for r in rows if r[4] in F]
jm=[r for r in fl if '2027-01-01'<=r[2]<='2027-05-31']
u=lambda q:{(r[1],r[2]) for r in q}
f4=u(r for r in jm if r[1] in same); print('sign2',len(f4),C.Counter(x[0] for x in f4),'with Destiny',len(u(jm)))
print('by offer sailings four ships',{o:len(u(r for r in jm if r[1] in same and r[0]==o)) for o in N.values()}, 'Canadian only',len(f4-u(r for r in jm if r[0]!='CAN')))
new=u(r for r in jm if r[8]=='Y'); print('new',sorted((d,k,k2) for k,d in new for k2 in ['+'.join(r[0]+('*' if r[8]=='Y' else '') for r in jm if (r[1],r[2])==(k,d))]))
for k in same+['Destiny']:
    z=[r[7] for r in jm if r[0]=='FLR' and r[1]==k]; o=[r[7] for r in jm if r[0]=='FLR' and r[1]==k and r[8]=='N']
    print('FLR',k,len(z),'median',S.median(z),'| excluding new',len(o),S.median(o))
print('unique dates',len({r[2] for r in rows}),'unique ship-dates',len(u(rows)))
print('Florida Apr1-Sep30 by offer',{o:sorted((r[2],r[1],r[8]) for r in fl if r[0]==o and '2027-04-01'<=r[2]<='2027-09-30') for o in N.values()})
print('non-Florida Apr-Sep',sorted((r[2],r[1],r[0],r[8]) for r in rows if r[4] not in F and r[2]>='2027-04-01'))
print('min date',min(r[2] for r in rows))
