"""Query an ArcGIS parcel layer for parcels intersecting a census tract polygon.
usage: python3 -I tract_parcels.py <tract_json> <layer_query_url> <where> <outFields> <out_json>
Client string research-bot/1.0; POST because the polygon is long."""
import json,sys,urllib.request,urllib.parse
tj,url,where,fields,out=sys.argv[1:6]
g=json.load(open(tj))['features'][0]['geometry']
g['spatialReference']={'wkid':4326}
data=urllib.parse.urlencode({'where':where,'geometry':json.dumps(g),'geometryType':'esriGeometryPolygon','inSR':'4326','spatialRel':'esriSpatialRelIntersects','outFields':fields,'returnGeometry':'false','f':'json'}).encode()
req=urllib.request.Request(url,data=data,headers={'User-Agent':'research-bot/1.0'})
j=json.load(urllib.request.urlopen(req,timeout=90))
json.dump(j,open(out,'w'),indent=1)
print(len(j.get('features',[])),'features',j.get('error'))
