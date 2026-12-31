import json
for f in ('stops.geojson','reachable.geojson'):
    d=json.load(open(f)); print(f,list(d.keys()),len(d['features']))
    for x in d['features']:
        c=x['geometry']['coordinates']
        pts=[]
        def w(a):
            if isinstance(a[0],(int,float)): pts.append(a)
            else:
                for b in a: w(b)
        w(c)
        xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
        if max(xs)>990 and min(xs)<1155 and max(ys)>325 and min(ys)<500:
            print([round(v) for v in (min(xs),min(ys),max(xs),max(ys))],json.dumps(x['properties'])[:330])
