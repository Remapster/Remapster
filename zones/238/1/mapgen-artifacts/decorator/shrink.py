import re, sys, json
from lxml import etree
from shapely.geometry import Polygon, LineString, box, Point
from shapely.ops import unary_union
from shapely import affinity
NS='{http://www.w3.org/2000/svg}'
def pts(d):
    return [tuple(map(float,p)) for p in re.findall(r'(-?[\d.]+)[, ](-?[\d.]+)', d)]
dr=etree.parse('drawing.svg')
walls=[]
for e in dr.iter(NS+'path', NS+'polyline', NS+'line'):
    if e.get('data-layer') in ('walls',) or (e.get('id') or '').startswith('wall'):
        if e.tag==NS+'line':
            p=[(float(e.get('x1')),float(e.get('y1'))),(float(e.get('x2')),float(e.get('y2')))]
        else:
            p=pts(e.get('d') or e.get('points'))
        if len(p)>1: walls.append(LineString(p))
W=unary_union(walls).buffer(2.5)
dc=etree.parse('out/decor.svg')
def geom(e):
    t=e.tag.replace(NS,'')
    if t=='rect':
        x,y,w,h=(float(e.get(k)) for k in 'x y width height'.split()); rx=float(e.get('rx') or 0)
        if rx: return box(x+rx,y+rx,x+w-rx,y+h-rx).buffer(rx, quad_segs=6)
        return box(x,y,x+w,y+h)
    if t=='ellipse':
        c=Point(float(e.get('cx')),float(e.get('cy'))).buffer(1,quad_segs=12)
        return affinity.scale(c,float(e.get('rx')),float(e.get('ry')))
    if t=='path': return Polygon(pts(e.get('d')))
for e in dc.iter():
    if e.get('data-layer')!='landmarks' or e.get('id') not in sys.argv[1:]: continue
    g=geom(e).difference(W)
    if g.geom_type=='MultiPolygon': g=max(g.geoms,key=lambda a:a.area)
    g=g.simplify(0.7)
    d='M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in list(g.exterior.coords)[:-1])+' Z'
    print(e.get('id'), d)
