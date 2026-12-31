import json,re
g=json.load(open('walkable.geojson'));s=open('out/drawing.svg').read()
print({k:v for k,v in g.items() if k!='features'}, g['features'][0]['properties'])
for f in g['features']:
    c=f['geometry']['coordinates']
    for poly in (c if f['geometry']['type']=='MultiPolygon' else [c]):
        for r in poly[1:]:
            a=abs(sum(x[0]*y[1]-y[0]*x[1] for x,y in zip(r,r[1:]+r[:1])))/2
            xs=[p[0] for p in r];ys=[p[1] for p in r]
            w,h=max(xs)-min(xs),max(ys)-min(ys)
            if max(w,h)>=9: print(round(min(xs)),round(min(ys)),round(w,1),round(h,1),'area',round(a))
