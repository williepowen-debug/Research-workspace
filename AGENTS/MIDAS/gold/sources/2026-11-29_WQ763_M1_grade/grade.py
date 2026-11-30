import csv,sys,datetime
B=sys.argv[1]
bars={}
for r in csv.DictReader(open(B+'/vendor_bars_yahoo_reread.tsv'),delimiter='\t'):
    if r['ticker']=='GCZ26.CMX': bars[r['date']]=float(r['close'])
real={}
for r in csv.DictReader(open(B+'/treasury_real_2026.csv')):
    m,d,y=r['Date'].split('/'); real[f'{y}-{m}-{d}']=float(r['10 YR'])
hamm={'2026-10-22':4060.40,'2026-10-30':3898.90,'2026-11-10':4030.20,'2026-11-20':3515.40,'2026-11-25':3535.80}
out=open(B+'/grade_table.tsv','w')
out.write('session\tGCZ26_close\tvs_4050\treal10y_treasury\treal_date_used\thammerstone_settle\tagree\tboth_legs_fired\tnote\n')
last=None
for d in sorted(bars):
    if d<'2026-10-22': continue
    note=''
    if d=='2026-11-29':
        note='EXCLUDED: Sunday evening bar, belongs to the 11/30 session (read 21:15 ET 11/29)'
        out.write(f'{d}\t{bars[d]:.2f}\t\t\t\t\t\tEXCLUDED\t{note}\n'); continue
    rd=d if d in real else max(k for k in real if k<d)
    if rd!=d: note=f'no Treasury print {d}; last print {rd} used'
    r=real[rd]; g=bars[d]
    h=hamm.get(d,''); ag='' if h=='' else ('yes' if abs(h-g)<0.005 else 'NO')
    fired= g<4050 and r>=2.40
    out.write(f'{d}\t{g:.2f}\t{g-4050:+.2f}\t{r:.2f}\t{rd}\t{h}\t{ag}\t{"yes" if fired else "no"}\t{note}\n')
out.close()
print(open(B+'/grade_table.tsv').read())
