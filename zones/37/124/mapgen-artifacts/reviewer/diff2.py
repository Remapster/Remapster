import json,re
from shapely.geometry import shape,Polygon
from shapely.ops import unary_union
import xml.etree.ElementTree as ET
t=ET.parse('drawing.svg').getroot()
P=[]
for e in t.iter():
    if re.match(r'floor-\d',e.get('id','')) and e.get('d'):
        P.append(Polygon([tuple(map(float,a.split(','))) for a in re.findall(r'[-\d.]+,[-\d.]+',e.get('d'))]).buffer(0))
D=unary_union(P)
W=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('walkable.geojson'))['features']])
for n,a in (('data not drawn',W.difference(D)),('drawn not data',D.difference(W))):
    o=a.buffer(-2).buffer(2)
    print(n)
    for g in sorted(getattr(o,'geoms',[o]),key=lambda g:-g.area):
        if g.area>40: print([round(v) for v in g.bounds],round(g.area))
