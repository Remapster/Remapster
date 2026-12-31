import json
for f in ('reachable.geojson','walkable.geojson','barriers.geojson'):
    for x in json.load(open(f))['features']:
        g=x['geometry']
        def pts(c):
            if isinstance(c[0],(int,float)): yield c
            else:
                for d in c: yield from pts(d)
        p=[q for q in pts(g['coordinates']) if 1244<q[0]<1290 and 1040<q[1]<1072]
        if p: print(f,x.get('id'),x['properties'],p[:14])
