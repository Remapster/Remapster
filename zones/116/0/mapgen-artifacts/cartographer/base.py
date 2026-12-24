import json,re,numpy as np
from shapely.geometry import shape,Polygon,LineString,Point,box,MultiPolygon
from shapely.ops import unary_union,linemerge
from shapely import prepare
from lxml import etree
d=json.load(open('walkable.geojson'))
g=max((shape(f['geometry']) for f in d['features']),key=lambda g:g.area)
big=[Polygon(i) for i in g.interiors if Polygon(i).area>3000]
main=Polygon(g.exterior,[list(b.exterior.coords) for b in big])
def traced():
  for p in etree.parse('walls.svg').iter('{*}path'):
    if p.get('data-trace')!='field': continue
    c=[tuple(map(float,m)) for m in re.findall(r'(-?[\d.]+),(-?[\d.]+)',p.get('d'))]
    if len(c)>1: yield p,c,LineString(c)
