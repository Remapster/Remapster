import json
g=json.load(open('walkable.geojson'))
print({k:v for k,v in g.items() if k!='features'})
for f in g['features']:
    c=f['geometry']['coordinates']; polys=c if f['geometry']['type']=='MultiPolygon' else [c]
    for p in polys:
        r=p[0]; us=[q[0] for q in r]; vs=[q[1] for q in r]
        if len(r)>40 or f['properties'].get('level')==0: print({k:(v if len(str(v))<80 else '..') for k,v in f['properties'].items()}, len(p)-1,'holes',len(r),'pts',min(us),min(vs),max(us),max(vs))
        if f['properties'].get('level')==0:
            for v0 in range(100,420,20):
                xs=[]
                for a,b in zip(r,r[1:]):
                    if (a[1]-v0)*(b[1]-v0)<0: xs.append(round(a[0]+(v0-a[1])*(b[0]-a[0])/(b[1]-a[1]),1))
                print(v0,sorted(xs),end='; ')
