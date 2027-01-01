import json
def pip(x,y,r):
    c=False
    for i in range(len(r)):
        (a,b),(p,q)=r[i-1],r[i]
        if (b>y)!=(q>y) and x<(p-a)*(y-b)/(q-b)+a:c=not c
    return c
d=json.load(open('reachable.geojson'))
for x,y in[(1056,928),(870,1185),(882,1172),(895,1160),(890,1195),(985,1190)]:
    for f in d['features']:
        g=f['geometry'];P=[g['coordinates']] if g['type']=='Polygon' else g['coordinates'] if g['type']=='MultiPolygon' else []
        for p in P:
            if pip(x,y,p[0]) and not any(pip(x,y,h) for h in p[1:]): print(x,y,f['properties'])
