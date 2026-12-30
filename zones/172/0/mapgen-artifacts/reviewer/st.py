import json
f=json.load(open('stops.geojson'))
print({k:v for k,v in f.items() if k!='features'})
for x in f['features']:
    g=x['geometry'];c=g['coordinates']
    pts=c if g['type']=='LineString' else [p for l in c for p in l]
    if any(1040<=p[0]<=1200 and 1045<=p[1]<=1196 for p in pts): print(x['properties'],pts[:8])
r=json.load(open('reachable.geojson'))
for x in r['features'][:12]: print(x['properties'])
