import json
from shapely.geometry import shape,Polygon
d=json.load(open('walkable.geojson'))
g=[shape(f['geometry']) for f in d['features'] if f['properties']['level']==0][0]
for k,r in enumerate([g.exterior,*g.interiors]):
    s=r.simplify(1.3)
    print(k,round(Polygon(r).area),len(r.coords),len(s.coords)); print(' '.join(f'{round(x)},{round(y)}' for x,y in s.coords))
