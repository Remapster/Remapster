import json
def ar(p): return abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1])))/2
for fn in ('reachable.geojson',):
    for f in json.load(open(fn))['features']:
        g=f['geometry']; ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
        for p in ps:
            for h in p[1:]:
                if 60<ar(h)<5000:
                    xs=[a[0] for a in h];ys=[a[1] for a in h];print(f['properties'],'hole',round(ar(h)),*map(round,(min(xs),min(ys),max(xs),max(ys))),len(h))
C=[(1116,908),(1228,1116),(984,1140),(1148,884),(1076,880),(952,1160),(1188,1164),(1200,1060),(652,884),(1084,1008)]
for f in json.load(open('walkable.geojson'))['features']:
    if f['properties']['level']!=1: continue
    g=f['geometry'];ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    p=ps[0][0]; cx=sum(a[0] for a in p)/len(p);cy=sum(a[1] for a in p)/len(p)
    for c in C:
        if abs(cx-c[0])<18 and abs(cy-c[1])<18: print(c,f['properties'],round(cx),round(cy),[(round(a[0]),round(a[1])) for a in p])
