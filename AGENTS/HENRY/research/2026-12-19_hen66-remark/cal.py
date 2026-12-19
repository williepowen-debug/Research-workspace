import csv,datetime as dt,glob
mt={'july-2026':'2026-07-29','september-2026':'2026-09-16','october-2026':'2026-10-28','december-2026':'2026-12-09','january-2027':'2027-01-27'}
for f,cols in (('AGENTS/ORACLE/workbook/ODDS_LOG.tsv',('slug','yes_prob')),('AGENTS/ORACLE/workbook/KALSHI_ODDS_LOG.tsv',None)):
    rows=list(csv.reader(open(f),delimiter='\t')); h=rows[0]; print(f,h)
    if cols:
        for m,d in mt.items():
            D=dt.date.fromisoformat(d); out=[]
            for r in rows[1:]:
                if len(r)>4 and 'increase-interest-rates-by-25' in r[1] and m in r[1]:
                    t=dt.date.fromisoformat(r[0][:10]); out.append(((D-t).days,r[0],float(r[4])))
            seen={}
            for x in out: seen[x[0]]=x
            print(m,[(k,seen[k][2]) for k in sorted(seen,reverse=True)])
    else:
        for r in rows[1:]:
            if '26SEP' in r[1] or '26OCT' in r[1] or '27JAN' in r[1]: print(r[:6])
