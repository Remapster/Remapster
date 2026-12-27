import json
from shapely.geometry import shape
from lxml import etree
g=json.load(open('walkable.geojson'))
for f in g['features']:
  s=shape(f['geometry']); print(f['properties'], s.bounds, s.area, 'holes', [(round(__import__('shapely').Polygon(r).area,1),tuple(round(c) for c in r.coords[0])) for p in getattr(s,'geoms',[s]) for r in p.interiors])
t=etree.parse('walls.svg')
from collections import Counter
print(Counter((e.get('class'),e.get('data-trace'),e.get('data-kind'),e.get('data-also')) for e in t.iter('{*}path')))
g=json.load(open('features.geojson'))
for f in g['features']: print(f['properties'], str(f['geometry'])[:160])
