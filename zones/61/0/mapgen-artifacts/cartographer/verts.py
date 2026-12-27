import json
from shapely.geometry import shape
fs=json.load(open('walkable.geojson'))['features']
for f in fs:
    g=shape(f['geometry']); s=g.simplify(1.5)
    print('PIECE',f['properties']['piece'],'L',f['properties']['level'])
    print(' ext',' '.join(f'{x:.0f},{y:.0f}' for x,y in s.exterior.coords))
    for r in s.interiors:
        from shapely.geometry import Polygon
        if Polygon(r).area>15: print(' hole',round(Polygon(r).area),' '.join(f'{x:.0f},{y:.0f}' for x,y in r.coords))
