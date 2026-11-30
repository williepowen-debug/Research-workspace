"""Pull current Palm Beach open-data records for the 2026F Canadian parcel IDs. Usage: python3 -I pb_pull.py BASELINE.tsv.gz OUT.json"""
import gzip, json, sys, urllib.request, urllib.parse, time
U = 'https://services1.arcgis.com/ZWOoUZbtaYePLlPw/arcgis/rest/services/Parcels_and_Property_Details_WebMercator/FeatureServer/0/query'
ids = [l.split('\t')[1] for l in gzip.open(sys.argv[1],'rt') if l.startswith('60\t')]
out = {}
for i in range(0, len(ids), 150):
    b = ids[i:i+150]
    data = urllib.parse.urlencode({'where': "PARID IN (%s)" % ','.join("'%s'" % x for x in b), 'outFields': 'PARID,OWNER_NAME1,OWNER_NAME2,PADDR1,PADDR2,PADDR3,CITYNAME,STATE,SALE_DATE,PRICE,INSTRUMENT,PROPERTY_USE,TOTAL_MARKET,DT_CHG', 'returnGeometry': 'false', 'f': 'json'}).encode()
    r = json.load(urllib.request.urlopen(urllib.request.Request(U, data=data), timeout=120))
    if 'error' in r: print('ERR', r['error'], file=sys.stderr); break
    for f in r['features']: out[f['attributes']['PARID']] = f['attributes']
    time.sleep(0.3)
print(len(ids), len(out), file=sys.stderr)
json.dump(out, open(sys.argv[2],'w'))
