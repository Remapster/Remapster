import json
d=json.load(open('walkable.geojson'))
P=[]
for f in d['features']:
    p=f['properties'];g=f['geometry']
    if p.get('level',0)!=0: continue
    c=g['coordinates']
    P+= [c] if g['type']=='Polygon' else c if g['type']=='MultiPolygon' else []
print(len(P),d['features'][0]['properties'])
def span(ax,v,lo,hi):
    xs=[]
    for poly in P:
        for r in poly:
            for a,b in zip(r,r[1:]+r[:1]):
                if (a[ax]>v)!=(b[ax]>v):
                    t=(v-a[ax])/(b[ax]-a[ax]); xs.append(round(4*(a[1-ax]+t*(b[1-ax]-a[1-ax])),1))
    return [x for x in sorted(xs) if lo<=x<=hi]
for y in range(918,984,4): print('px row',y,span(1,y/4+.01,940,1060))
for x in range(1122,1204,4): print('px col',x,span(0,x/4+.01,840,956))
