import json
from shapely.geometry import shape,Point,box,LineString
for f in('reachable.geojson','walkable.geojson'):
    d=json.load(open(f)); print(f,len(d['features']))
    for x,y in[(1390,1340),(1410,1360),(1380,1330),(1350,1320),(1392,1300),(1386,1283),(1374,1310),(1370,1350)]:
        print((x,y),[ {k:v for k,v in ft['properties'].items() if not isinstance(v,(list,dict))} for ft in d['features'] if ft['geometry'] and shape(ft['geometry']).contains(Point(x,y))])
d=json.load(open('stops.geojson'))
for ft in d['features']:
    g=shape(ft['geometry'])
    if g.intersects(box(1335,1270,1430,1395)): print(ft['properties'],[(round(a[0]),round(a[1])) for a in g.coords][:12] if g.geom_type=='LineString' else g.wkt[:300])
