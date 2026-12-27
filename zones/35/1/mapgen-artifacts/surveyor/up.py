import json
d=json.load(open('walkable.geojson'))
f=d['features']; print(f[0]['properties'], len(f))
for x in f:
    p=x['properties']; g=x['geometry']
    cs=g['coordinates'] if g['type']=='Polygon' else [r for q in g['coordinates'] for r in q]
    pts=[c for r in cs for c in r]
    u=[c[0] for c in pts]; v=[c[1] for c in pts]
    b=(min(u),min(v),max(u),max(v))
    if b[2]-b[0]<20 and max(b[2]-b[0],b[3]-b[1])>5:
        print({k:p[k] for k in p if k not in('id',)}, [round(z,1) for z in b])
