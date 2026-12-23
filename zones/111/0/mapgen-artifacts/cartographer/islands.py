import re,sys
from lxml import etree
import shapely
from shapely.geometry import LineString,Polygon,Point
t=etree.parse('out/drawing.svg')
P=[];L=[]
for e in t.iter('{*}path'):
    subs=[[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d]+,[-\d]+',s)] for s in e.get('d').split('M')[1:]]
    if e.get('data-layer')=='floor-L0':
        P.append(Polygon(subs[0],subs[1:]))
    elif e.get('data-layer')=='walls': L+= [LineString(s+(s[:1] if 'Z' in e.get('d') else [])) for s in subs]
F=shapely.union_all(P); G=F.difference(shapely.union_all(L).buffer(.3))
for g in G.geoms:
    if g.area>5: print(round(g.area/.64),[round(v) for v in g.bounds])
