import json
from shapely.geometry import shape,Point
g=json.load(open('reachable.geojson'));w=json.load(open('walkable.geojson'))
for n,G in(('reach',g),('walk',w)):
    print(n,len(G['features']),G['features'][0]['properties'])
    fs=[(shape(f['geometry']),f['properties']) for f in G['features']]
    for s,p in sorted(fs,key=lambda t:-t[0].area)[:12]: print(round(s.area/31.4),[round(v) for v in s.bounds],p)
    for name,x,y in [('arena',1014,850),('NEway',1330,700),('NEch',1430,640),('SEstand',1160,1050),('Sway',1190,1220),('Sch',1140,1570),('Nstand',1100,650),('ledge',1014,585),('slope',1170,883),('rubble',1090,1000),('Estand',1250,883),('gateE',1370,883)]:
        print(name,[i for i,(s,p) in enumerate(fs) if s.buffer(0).contains(Point(x,y))],end=' ')
    print()
