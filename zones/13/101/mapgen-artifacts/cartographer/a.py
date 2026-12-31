import json
for f in ('stops','reachable','walkable','barriers','features'):
    d=json.load(open(f'./{f}.geojson'))
    print('##',f,len(d['features']))
    for x in d['features']:
        g=x['geometry'];p=x['properties']
        if f in('stops','features','barriers'): print({k:v for k,v in p.items()},g['type'],str(g['coordinates'])[:420])
        else:
            c=g['coordinates']; polys=c if g['type']=='MultiPolygon' else [c]
            for q in polys:
                xs=[a[0] for a in q[0]];ys=[a[1] for a in q[0]]
                print(str(p)[:200],[round(v) for v in(min(xs),min(ys),max(xs),max(ys))],len(q[0]),'holes',len(q)-1)
