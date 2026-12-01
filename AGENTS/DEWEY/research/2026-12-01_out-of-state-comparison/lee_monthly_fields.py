import zipfile, csv, io, sys, collections
z = zipfile.ZipFile(sys.argv[1]); c = collections.Counter(); st = collections.Counter(); s1 = collections.Counter(); n = 0
for r in csv.DictReader(io.TextIOWrapper(z.open('LCPA2610.txt'), encoding='latin-1', newline=''), delimiter='\t'):
    if r['DORcode'].strip() not in ('01','02','03','04','05','06','07','08'): continue
    n += 1; co = r['OwnerCountry'].strip().upper(); c[co] += 1
    if not co: st['FL' if r['OwnerState'].strip()=='FL' else ('blank' if not r['OwnerState'].strip() else 'other US')] += 1
    d = r['Sale1Date'].strip()
    if d[:6] >= '202609': s1[d[:6]] += 1
print('residential parcels', n); print('OwnerCountry top', c.most_common(8)); print('blank-country by state', dict(st)); print('latest Sale1 months', sorted(s1.items()))
