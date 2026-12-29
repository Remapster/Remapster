import json
g=json.load(open('walkable.geojson'))
for f in g['features']:
    c=f['geometry']; ps=c['coordinates'] if c['type']=='MultiPolygon' else [c['coordinates']]
    print(f.get('properties'),c['type'],[[len(r) for r in p] for p in ps])
    for p in ps:
        for r in p[1:]:
            a=abs(sum(r[i][0]*r[i+1][1]-r[i+1][0]*r[i][1] for i in range(len(r)-1)))/2
            xs=[q[0] for q in r]; ys=[q[1] for q in r]; print('hole',min(xs),min(ys),max(xs),max(ys),a)
