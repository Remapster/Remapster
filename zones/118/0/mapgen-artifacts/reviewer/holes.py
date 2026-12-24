import json,re
d=json.load(open('walkable.geojson'))
print(len(d['features']))
from collections import Counter
print(Counter((f['geometry']['type'],str(f['properties'].get('level')),str(f['properties'].get('kind'))) for f in d['features']))
def area(r): return sum(r[i][0]*r[i-1][1]-r[i-1][0]*r[i][1] for i in range(len(r)))/2
s=open('drawing.svg').read()
pts=[]
for m in re.finditer(r'<path id="((?:wall|ledge)[^"]*)"[^>]* d="([^"]*)"',s):
    n=[tuple(map(float,x)) for x in re.findall(r'(-?[\d.]+),(-?[\d.]+)',m[2])]
    for a,b in zip(n,n[1:]):
        for k in range(11): pts.append((a[0]+(b[0]-a[0])*k/10,a[1]+(b[1]-a[1])*k/10,m[1]))
print(len(pts))
for f in d['features']:
    g=f['geometry']; ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates'] if g['type']=='MultiPolygon' else []
    for p in ps:
        for r in p[1:]:
            a=abs(area(r))*1.5625
            if a>9:
                cx=sum(q[0] for q in r)/len(r);cy=sum(q[1] for q in r)/len(r)
                dd=min((((x-cx)**2+(y-cy)**2)**.5,i) for x,y,i in pts)
                xs=[q[0] for q in r];ys=[q[1] for q in r]
                print(round(a),[round(v) for v in(min(xs),min(ys),max(xs),max(ys))],round(dd[0],1),dd[1])
