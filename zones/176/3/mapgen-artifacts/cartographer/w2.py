import json
from shapely.geometry import shape,Point
fs=[(f['properties'],shape(f['geometry'])) for f in json.load(open('walkable.geojson'))['features']]
for name,xs,ys in (('SE',range(1318,1352,2),range(1116,1164,2)),('NW',range(1146,1180,2),range(756,804,2))):
    print(name,'x from',xs[0],'step 2')
    for y in ys: print(y,''.join(next((str(p['piece'])[-1] for p,g in fs if g.contains(Point(x+.3,y+.3))),'.') for x in xs))
