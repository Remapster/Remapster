import json
from shapely.geometry import shape,Polygon
from shapely.ops import unary_union
g=json.load(open('walkable.geojson'))
L0=unary_union([shape(f['geometry']).buffer(0) for f in g['features'] if f['properties']['level']==0])
big=max(L0.geoms,key=lambda p:p.area)
s=big.simplify(1.3)
print('EXT',len(s.exterior.coords),' '.join('%d,%d'%(round(x),round(y)) for x,y in s.exterior.coords))
for r in s.interiors: print('INT',len(r.coords),' '.join('%d,%d'%(round(x),round(y)) for x,y in r.coords))
