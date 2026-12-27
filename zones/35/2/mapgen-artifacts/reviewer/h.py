import json
g=json.load(open('walkable.geojson'))
def inside(p,r):
    c=False
    for i in range(len(r)):
        a,b=r[i-1],r[i]
        if (a[1]>p[1])!=(b[1]>p[1]) and p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0]: c=not c
    return c
for p in [(1024,576),(512,960),(1536,960),(768,1536),(1280,1536),(890,576),(512,826),(1024,930),(1024,1250)]:
    o=[]
    for f in g['features']:
        G=f['geometry']; P=G['coordinates'] if G['type']=='MultiPolygon' else [G['coordinates']]
        for q in P:
            if inside(p,q[0]) and not any(inside(p,h) for h in q[1:]): o.append((f['properties'].get('piece'),f['properties'].get('level'),f['properties']['h']))
    print(p,o)
