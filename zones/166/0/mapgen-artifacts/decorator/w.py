import json
d=json.load(open('walkable.geojson'))
print({k:v for k,v in d.items() if k!='features'}, len(d['features']))
def rings(g):
    for p in ([g['coordinates']] if g['type']=='Polygon' else g['coordinates'] if g['type']=='MultiPolygon' else []):
        yield from p
for i,f in enumerate(d['features']):
    r=list(rings(f['geometry']))
    n=[p for q in r for p in q if 655<p[0]<690 and 1300<p[1]<1332]
    print(i,f.get('properties'),f['geometry']['type'],len(r),n[:60])
