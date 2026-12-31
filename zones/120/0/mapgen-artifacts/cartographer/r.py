import json
from shapely.geometry import shape,Point
for f in('walkable','reachable'):
    F=json.load(open(f+'.geojson'))['features']
    for p in[(1115,1190),(1125,1222),(1181,1259),(1160,1245),(1090,1200),(1130,1190),(1250,1200),(1267,1310)]:
        print(f,p,[{k:v for k,v in x['properties'].items() if k in('doubtful','reach','level','kind')} for x in F if shape(x['geometry']).contains(Point(p))])
