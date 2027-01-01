import json
d=json.load(open('reachable.geojson'))
for f in d['features']:
    g=f['geometry'];c=g['coordinates']
    P=[c] if g['type']=='Polygon' else c if g['type']=='MultiPolygon' else []
    for p in P:
        for r in p:
            q=[tuple(a[:2]) for a in r if 936<a[0]<1095 and 900<a[1]<1085]
            if q: print(f['properties'],len(r),q)
