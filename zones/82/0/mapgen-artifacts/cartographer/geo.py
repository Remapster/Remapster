import json
from shapely.geometry import shape,box,Polygon
from shapely.ops import unary_union
g=json.load(open('walkable.geojson'))
print(g['features'][0]['properties'])
fs=[(f['properties'],shape(f['geometry'])) for f in g['features']]
# coordinates sanity
print(unary_union([s for _,s in fs]).bounds)
L=[(p,s) for p,s in fs]
big=max(L,key=lambda t:t[1].area)
print(big[0],big[1].bounds)
polys=big[1].geoms if hasattr(big[1],'geoms') else [big[1]]
sc=1
for p in polys:
  for r in p.interiors:
    q=Polygon(r); m=q.minimum_rotated_rectangle
    c=list(m.exterior.coords); a=((c[0][0]-c[1][0])**2+(c[0][1]-c[1][1])**2)**.5; b=((c[2][0]-c[1][0])**2+(c[2][1]-c[1][1])**2)**.5
    if max(a,b)>14 and q.area<900: print([round(v) for v in q.bounds],'len',round(max(a,b),1),'w',round(min(a,b),1),'area',round(q.area))
