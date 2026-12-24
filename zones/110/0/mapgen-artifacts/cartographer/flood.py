import re
from lxml import etree
from shapely.geometry import Polygon,LineString
from shapely import union_all
W=[];F=None
for e in etree.parse('out/drawing.svg').iter('{*}path'):
    d=e.get('d');s=[[tuple(map(int,q.split(','))) for q in re.findall(r'-?\d+,-?\d+',x)] for x in d.split('Z') if x.strip()]
    if e.get('id')=='floor-1':F=Polygon(s[0],s[1:])
    elif e.get('data-layer')=='walls':W+=[LineString(p+([p[0]] if 'Z' in d else [])) for p in s]
W=union_all(W)
for w in (1.5,3,4,5,6,7):
    r=F.difference(W.buffer(w))
    print('half width',w,[(round(g.area),[round(b) for b in g.bounds]) for g in getattr(r,'geoms',[r]) if g.area>60])
