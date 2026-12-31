import json
d=json.load(open('reachable.geojson'))
def inr(p,r):
    c=False;j=len(r)-1
    for i in range(len(r)):
        a,b=r[i],r[j]
        if (a[1]>p[1])!=(b[1]>p[1]) and p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0]: c=not c
        j=i
    return c
for n,p in {"J10in":(1251,1252),"J9in":(1310,1180),"NW":(1254,1155),"SE":(1306,1268),"mid":(1280,1215)}.items():
    o=[]
    for f in d['features']:
        g=f['geometry'];P=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
        if any(inr(p,q[0]) and not any(inr(p,h) for h in q[1:]) for q in P): o.append(f['properties'])
    print(n,o)
