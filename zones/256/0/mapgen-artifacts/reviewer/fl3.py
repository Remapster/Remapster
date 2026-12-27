import json
g=json.load(open('walkable.geojson'))
for f in g['features']:
    geo=f['geometry']; ps=geo['coordinates'] if geo['type']=='MultiPolygon' else [geo['coordinates']]
    for p in ps:
        xs=[c[0] for c in p[0]];ys=[c[1] for c in p[0]]
        A=abs(sum(p[0][i-1][0]*p[0][i][1]-p[0][i][0]*p[0][i-1][1] for i in range(len(p[0]))))/2/10.24
        print(f['properties'].get('piece'),f['properties'].get('level'),f['properties'].get('h'),round(A,1),[round(v) for v in(min(xs),min(ys),max(xs),max(ys))])
