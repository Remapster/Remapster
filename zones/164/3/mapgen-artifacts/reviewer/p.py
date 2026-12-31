import json
def inside(p,r):
    c=False
    for i in range(len(r)):
        a,b=r[i],r[i-1]
        if (a[1]>p[1])!=(b[1]>p[1]) and p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0]: c=not c
    return c
for n in ('walkable','reachable'):
    for f in json.load(open(n+'.geojson'))['features']:
        g=f['geometry']
        if 'Polygon' not in g['type']: continue
        for q in (g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]):
            for name,p in {'planks':(1044,874),'behind':(1055,868),'tunnel':(1061,858),'rock':(948,990)}.items():
                if inside(p,q[0]) and not any(inside(p,h) for h in q[1:]): print(n,name,{k:v for k,v in f['properties'].items()})
