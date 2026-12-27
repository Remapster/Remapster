import json
from shapely.geometry import shape,Point
fs=[f for f in json.load(open('walkable.geojson'))['features']]
for p in [(850,1208),(854,1202),(845,1202),(872,1240),(858,1240),(885,1240),(909,1229),(904,1236),(1254,1174),(1251,1195),(1293,1164),(1287,1172),(1058,741),(1062,738),(984,1055),(987,1053),(672,750),(672,782)]:
    print(p,[(f['properties']['level'],f['properties']['piece']) for f in fs if shape(f['geometry']).contains(Point(p))])
