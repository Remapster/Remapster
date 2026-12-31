import json
from shapely.geometry import shape,Point
from shapely.ops import unary_union
for fn in('walkable.geojson','reachable.geojson'):
    g=json.load(open(fn)); w=unary_union([shape(f['geometry']).buffer(0) for f in g['features'] if f['properties'].get('level',0)==0])
    for q in ((824,824),(590,1221),(614,1198),(1115,1197),(1088,1219),(1021,1426),(851,821),(812,851),(622,1175),(1181,1178),(1075,1193),(612,1230),(1090,1245),(1024,1469),(903,1170),(1393,993),(1397,1075),(1004,403)):
        print(fn[:5],q,w.contains(Point(q)),round(w.intersection(Point(q).buffer(4)).area))
