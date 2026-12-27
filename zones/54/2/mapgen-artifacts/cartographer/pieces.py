import json
d=json.load(open('walkable.geojson'))
print({k:v for k,v in d.items() if k!='features'})
for f in d['features']:
    g=f['geometry'];ps=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    for p in ps:
        xs=[c[0] for c in p[0]];ys=[c[1] for c in p[0]]
        a=abs(sum(p[0][i][0]*p[0][i+1][1]-p[0][i+1][0]*p[0][i][1] for i in range(len(p[0])-1)))/2/2.56
        print(f.get('id'),{k:v for k,v in f['properties'].items() if k!='id'},round(a),[round(v) for v in(min(xs),min(ys),max(xs),max(ys))],len(p[0]),'holes',len(p)-1)
