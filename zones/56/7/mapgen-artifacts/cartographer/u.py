import json
from shapely.geometry import shape,Polygon,LineString,box
from shapely.ops import unary_union
g=json.load(open('walkable.geojson'))
L0=unary_union([shape(f['geometry']).buffer(0) for f in g['features'] if f['properties']['level']==0])
big=max(L0.geoms,key=lambda p:p.area)
print(big.bounds,big.area)
for r in big.interiors:
    p=Polygon(r); print([round(v) for v in p.bounds],'area yalm2',round(p.area/2.56,1),'px w/h',round(p.bounds[2]-p.bounds[0]),round(p.bounds[3]-p.bounds[1]))
