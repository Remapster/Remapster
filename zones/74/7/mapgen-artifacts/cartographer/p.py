import json
w=json.load(open('walkable.geojson'))
def inside(p,r):
    c=False
    for a,b in zip(r,r[1:]+r[:1]):
        if (a[1]>p[1])!=(b[1]>p[1]) and p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0]: c=not c
    return c
for f in w['features']:
    rs=f['geometry']['coordinates']
    print(f['properties'],len(rs))
    for p in [(1024,1080),(1016,1080),(1008,1074),(1024,1062),(1002,1074),(1024,1090)]: print(p,[i for i,r in enumerate(rs) if inside(p,r)])
