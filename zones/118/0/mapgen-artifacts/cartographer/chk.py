# walked floor that the drawn floor misses, and walls lying inside the walked floor
import json,re
from shapely.geometry import shape,Polygon,LineString
from shapely.ops import unary_union
from lxml import etree
W=unary_union([shape(x['geometry']).buffer(0) for x in json.load(open('walkable.geojson'))['features']])
fl=[];wl=[]
for e in etree.parse('out/drawing.svg').iter('{*}path'):
    ps=[[tuple(map(float,q.split(','))) for q in re.findall(r'-?[\d.]+,-?[\d.]+',s)] for s in e.get('d').split('M')[1:]]
    l=e.get('data-layer')
    if 'floor' in l or l=='context':
        for i,p in enumerate(ps[:1]):fl.append(Polygon(p,ps[1:]).buffer(0))
    elif l=='walls' and 'trail' not in e.get('class') and 'ledge' not in e.get('id'): wl+= [(e.get('id'),LineString(p)) for p in ps]
m=W.difference(unary_union(fl))
for g in m.geoms:
    if g.area>8:print('missed',round(g.area,1),[round(v) for v in g.bounds])
w2=W.buffer(-2)
for i,l in wl:
    q=l.intersection(w2)
    if q.length>4:print('inside walked',i,round(q.length),[round(v) for v in q.bounds])
