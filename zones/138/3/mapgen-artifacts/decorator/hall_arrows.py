# measures the eight hall arrows: heights across each edge, floor, stops, barriers
import json
A={'north-w':(980,938,1,0),'north-e':(1004,951,-1,0),'south-w':(980,1026,1,0),'south-e':(1004,1048,-1,0),'east-n':(1026,980,0,1),'east-s':(1046,1004,0,-1),'west-s':(968,1004,0,-1),'west-n':(940,980,0,1)}
def segs(g):
    t,c=g['type'],g['coordinates']
    if t=='MultiPoint': return [(a,a) for a in c]
    L=[c] if t=='LineString' else sum(c,[]) if t=='MultiPolygon' else c
    return [(a,b) for l in L for a,b in zip(l,l[1:])]
def dist(p,g):
    m=1e9
    for a,b in segs(g):
        dx,dy=b[0]-a[0],b[1]-a[1];t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/((dx*dx+dy*dy) or 1)))
        m=min(m,((p[0]-a[0]-t*dx)**2+(p[1]-a[1]-t*dy)**2)**.5)
    return m
F={n:json.load(open(n+'.geojson'))['features'] for n in('stops','barriers')}
print(set(f['geometry']['type'] for f in F['barriers']))
for k,(x,y,dx,dy) in A.items():
    print('==',k)
    for n in F:
        for f in F[n]:
            d=dist((x,y),f['geometry'])
            if d<6: print('  %s %.1f'%(n,d),{a:b for a,b in f['properties'].items() if a!='stops'})
