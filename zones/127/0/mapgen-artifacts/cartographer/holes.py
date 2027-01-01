import json
d=json.load(open('walkable.geojson'))
print(d['features'][0]['properties'], d['features'][0]['geometry']['coordinates'][0][0] if d['features'][0]['geometry']['type']=='Polygon' else d['features'][0]['geometry']['coordinates'][0][0][0])
for f in d['features']:
    g=f['geometry']
    ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    for p in ps:
        for r in p[1:]:
            a=abs(sum(r[i][0]*r[i+1][1]-r[i+1][0]*r[i][1] for i in range(len(r)-1)))/2
            xs=[q[0] for q in r]; ys=[q[1] for q in r]
            if max(xs)-min(xs)<30: print(f['properties'].get('level'),round(a,1),[round(v,1) for v in (min(xs),min(ys),max(xs),max(ys))], [[round(c,1) for c in q[:2]] for q in r] if 715<min(xs)<735 and 930<min(ys)<950 else '')
