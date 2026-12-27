import json
d=json.load(open('walkable.geojson'))
f=d['features'][0];g=f['geometry'];ps=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
for h in ps[0][1:]:
    xs=[c[0] for c in h];ys=[c[1] for c in h]
    a=abs(sum(h[i][0]*h[i+1][1]-h[i+1][0]*h[i][1] for i in range(len(h)-1)))/2/2.56
    print(round(a,1),[round(v) for v in(min(xs),min(ys),max(xs),max(ys))])
