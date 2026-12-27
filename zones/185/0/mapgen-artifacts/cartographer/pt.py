import json,re
from shapely.geometry import shape,Point
g=json.load(open('walkable.geojson'))
print({k:(v if len(str(v))<300 else '...') for k,v in g.items() if k!='features'}); print({k:(v if len(str(v))<200 else '..') for k,v in g['features'][0]['properties'].items()})
for p in [(546,1027),(548,1026),(541,1023),(545,1018),(552,1020),(556,1022),(530,1020),(512,1022),(528,1000),(560,1005),(520,1032)]:
    print(p,[(f['properties'].get('id'),f['properties'].get('level'),f['properties'].get('height') or f['properties'].get('z')) for f in g['features'] if shape(f['geometry']).buffer(0).contains(Point(p))])
