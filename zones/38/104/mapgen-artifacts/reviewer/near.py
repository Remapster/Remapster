import json
for f in ('barriers.geojson','stops.geojson'):
    d=json.load(open(f)); print(f,d.get('about') or [k for k in d if k!='features'])
    for x in d['features']:
        def pts(c):
            if isinstance(c[0],(int,float)): yield c
            else:
                for i in c: yield from pts(i)
        P=list(pts(x['geometry']['coordinates']))
        if any(915<p[0]<1012 and 1408<p[1]<1562 for p in P): print(x['properties'],P[:12])
