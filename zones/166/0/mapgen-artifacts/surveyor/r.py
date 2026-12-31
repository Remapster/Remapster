import json,math
g=json.load(open('walkable.geojson'))
print(len(g['features']),[f['properties'] for f in g['features']][:3])
try:
    from shapely.geometry import shape,LineString,box
    from shapely.ops import unary_union
    u=unary_union([shape(f['geometry']).buffer(0) for f in g['features']])
    c=(152,120)
    for a in range(0,360,15):
        l=LineString([c,(152+12*math.cos(math.radians(a)),120+12*math.sin(math.radians(a)))])
        i=l.intersection(u); p=list(i.geoms) if hasattr(i,'geoms') else [i]
        print(a,[tuple(round(math.dist(c,q),2) for q in (s.coords[0],s.coords[-1])) for s in p if s.geom_type=='LineString'])
    for y in (126.5,127,127.5,128,129,130,131,132,133,133.25,133.5,134,135,140,145,150,152,154,155,156):
        i=LineString([(140,y),(162,y)]).intersection(u); print(y,i.bounds if not hasattr(i,'geoms') else [s.bounds for s in i.geoms])
    print(u.intersection(box(144,110,160,127)).bounds)
except ImportError as e: print(e)
