import json,re
from collections import Counter
g=json.load(open('walkable.geojson'))
print(g.keys(),len(g['features']))
for f in g['features'][:3]: print(f['properties'],f['geometry']['type'])
try:
    from shapely.geometry import shape,Polygon
    from shapely.ops import unary_union
except Exception as e:
    print(e); raise SystemExit
s=open('drawing.svg').read()
P=[]
for i in('floor-1','floor-2'):
    d=re.search(r'id="%s".*? d="([^"]+)"'%i,s).group(1)
    r=[[tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',x)] for x in d.split('M')[1:]]
    P.append(Polygon(r[0],r[1:]))
D=unary_union(P)
lv={}
for f in g['features']:
    p=f['properties']; lv.setdefault(p.get('level'),[]).append(shape(f['geometry']).buffer(0))
for k,v in sorted(lv.items(),key=lambda x:str(x[0])):
    W=unary_union(v)
    print('level',k,'walk not drawn',round(W.difference(D).area))
    ps=W.difference(D.buffer(1.5)); 
    for q in sorted(getattr(ps,'geoms',[ps]),key=lambda q:-q.area)[:7]:
        if q.area>15: print('   ',round(q.area),[round(b) for b in q.bounds])
W=unary_union([x for v in lv.values() for x in v])
q=D.difference(W.buffer(1.5))
print('drawn not walk')
for r in sorted(getattr(q,'geoms',[q]),key=lambda q:-q.area)[:25]:
    if r.area>10: print('   ',round(r.area),[round(b) for b in r.bounds])
