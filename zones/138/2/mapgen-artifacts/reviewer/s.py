import json
for f in json.load(open('stops.geojson'))['features']:
    p=f['properties'];c=f['geometry']['coordinates']
    c=c if isinstance(c[0][0],(int,float)) else sum(c,[])
    xs=[a[0] for a in c];ys=[a[1] for a in c]
    print([round(v) for v in(min(xs),min(ys),max(xs),max(ys))],{k:v for k,v in p.items() if k!='id'})
