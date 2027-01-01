import json
d=json.load(open('walkable.geojson'))
for f in d['features']:
    g=f['geometry']; ps=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']] if g['type']=='Polygon' else []
    for p in ps:
        for r in p[1:]:
            a=abs(sum(x[0]*y[1]-y[0]*x[1] for x,y in zip(r,r[1:]+r[:1])))/2/2.56
            if a>4: print(round(a,1),[round(min(q[i] for q in r)) for i in(0,1)],[round(max(q[i] for q in r)) for i in(0,1)],f['properties'].get('layer') or list(f['properties'].items())[:3])
