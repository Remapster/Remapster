import json,re
from shapely.geometry import shape,Polygon,LineString
from shapely.ops import unary_union
s=open('out/drawing.svg').read()
fl=[];lines=[]
for m in re.finditer(r'<(\w+) ([^>]*)/>',s):
    a=dict(re.findall(r'([\w-]+)="([^"]*)"',m[2]))
    if 'd' not in a: continue
    subs=[[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+)[ ,](-?[\d.]+)',x)] for x in a['d'].split('M')[1:]]
    if a.get('data-layer','').startswith('floor') or a.get('data-layer')=='context':
        g=None
        for r in subs:
            if len(r)<3: continue
            p=Polygon(r).buffer(0); g=p if g is None else g.symmetric_difference(p)
        fl.append(g)
    else: lines+= [LineString(r) for r in subs if len(r)>1]
F=unary_union(fl)
R=json.load(open('reachable.geojson'))['features']
W=json.load(open('walkable.geojson'))['features']
reach=unary_union([shape(x['geometry']).buffer(0) for x in R]); walk=unary_union([shape(x['geometry']).buffer(0) for x in W])
def rep(n,g,k):
    print('==',n)
    g=g.buffer(-1.2).buffer(1.2); ps=sorted(getattr(g,'geoms',[g]),key=lambda p:-p.area)
    for p in ps[:k]:
        c=p.representative_point(); print(round(p.area/.64),[round(v) for v in p.bounds],(round(c.x),round(c.y)))
rep('reached, not drawn',reach.difference(F),40)
rep('drawn, not reached',F.difference(reach),40)
if 'stops' in __import__('sys').argv:
    L=unary_union(lines).buffer(5); print('== stops with no line')
    o=[]
    for x in json.load(open('stops.geojson'))['features']:
        g=shape(x['geometry']); r=g.difference(L)
        if r.length>6: o.append((round(r.length),[round(v) for v in r.bounds],x['properties']))
    for q in sorted(o,key=lambda q:-q[0])[:60]: print(q)
    print(len(o))
