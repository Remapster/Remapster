import json
from pathlib import Path
d=json.load(open('walkable.geojson'))
print(d.keys(), len(d['features'])); print(d['features'][0]['properties'], d['features'][0]['geometry']['type'])
def ins(x,y,r):
    c=False;j=len(r)-1
    for i in range(len(r)):
        a,b=r[i][:2],r[j][:2]
        if (a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]:c=not c
        j=i
    return c
P={'H-4':(1024,536),'E-7':(590,851),'F-11':(756,1360),'H-12':(1023,1505),'H-8':(1024,1077),'F-8':(770,1074),'G-6':(867,776),'E-8':(677,1003),'F-9':(736,1186),'F-6':(750,778),'G-5':(905,666),'G-9':(948,1108),'G-10':(950,1338)}
for n,(x,y) in P.items():
    print(n)
    for f in d['features']:
        g=f['geometry'];ps=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
        for p in ps:
            if ins(x,y,p[0]) and not any(ins(x,y,h) for h in p[1:]): print('  ',{k:v for k,v in f['properties'].items()},len(p[0]))
