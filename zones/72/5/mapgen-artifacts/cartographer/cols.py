import json
from shapely.geometry import shape, Point, Polygon
P=[(936,790),(984,790),(936,810),(984,810),(936,1366),(984,1366),(936,1386),(984,1386),(960,896),(934,762),(986,762),(935,1415),(986,1415),(1350,1060),(1350,1116)]
for f in ('walkable.geojson','reachable.geojson'):
    fs=json.load(open(f))['features']; print(f,len(fs),fs[0]['properties'])
    hs=[]
    for x in fs:
        g=shape(x['geometry'])
        for p in getattr(g,'geoms',[g]):
            hs+= [Polygon(r) for r in p.interiors]
    for p in P:
        for h in hs:
            if h.distance(Point(p))<4 and h.area<200: print(p,[round(v,1) for v in h.bounds],'centre',round(h.centroid.x,1),round(h.centroid.y,1),'yalm2',round(h.area/2.56,1))
