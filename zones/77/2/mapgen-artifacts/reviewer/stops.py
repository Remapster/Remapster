import json,collections
d=json.load(open('stops.geojson'));print(len(d['features']))
for f in d['features']:
    p=f['properties'];g=f['geometry']['coordinates']
    fl=g if isinstance(g[0][0],(int,float)) else sum(g,[])
    xs=[a[0] for a in fl];ys=[a[1] for a in fl]
    print({k:v for k,v in p.items()},[round(min(xs)),round(min(ys)),round(max(xs)),round(max(ys))])
