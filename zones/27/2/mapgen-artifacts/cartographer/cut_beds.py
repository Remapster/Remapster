import re,json
from shapely.geometry import Polygon,LineString,Point,shape
from shapely.ops import unary_union,polygonize
from shapely.geometry.polygon import orient
p='out/drawing.svg';s=open(p).read()
def el(i): return re.search(r'<path id="%s"[^>]*? d="([^"]*)"'%i,s)
def rings(d): return [[tuple(map(int,q.split(','))) for q in re.findall(r'-?\d+,-?\d+',r)] for r in d.split('M')[1:]]
def poly(i):
    r=rings(el(i).group(1)); g=Polygon(r[0])
    for h in r[1:]: g=g.symmetric_difference(Polygon(h))
    return g
ids=['floor-5','floor-16','floor-20','floor-21','floor-22']
F={i:poly(i) for i in ids}
L=[LineString(rings(el('ledge-%d'%k).group(1))[0]) for k in range(1,28)]
# water ends where the steps begin
C=[LineString(c) for c in ([(1146,1094),(1158,1094)],[(1402,442),(1414,442)],[(1350,762),(1350,774)],
   [(1606,1018),(1606,1030)],[(1683,653),(1696,653)],[(873,1155),(893,1175)])]
U=unary_union(list(F.values()))
P=list(polygonize(unary_union([U.boundary]+L+C)))
seeds=[(1280,256),(1408,420),(1024,896),(1024,1024),(1280,1152),(1152,1120),(900,1030),(896,1100),(883,1163),(1408,730),(1380,768),(1536,720),(1580,1024),(1664,640),(1690,660),(1664,720),(1470,896),(1220,384),(1470,384),(1024,1200),(1536,1080)]
bed=unary_union([q for q in P if any(q.contains(Point(z)) for z in seeds)])
bs=list(getattr(bed,'geoms',[bed]))
for b in bs: print('bed',b.bounds,round(b.area/10.24,1),'yalm2')
W=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('walkable.geojson'))['features']])
print('walked floor inside beds',round(W.intersection(bed).area/10.24,1))
for q in sorted(getattr(W.intersection(bed),'geoms',[]),key=lambda q:-q.area)[:14]: print('  ',[round(v) for v in q.bounds],round(q.area/10.24,1))
for i in ids:
    g=F[i].difference(bed); out=[]
    for q in sorted(getattr(g,'geoms',[g]),key=lambda q:q.bounds):
        q=orient(q.simplify(0))
        for r in [q.exterior,*q.interiors]:
            c=[(883,1153) if z==(883.5,1153.5) else z for z in r.coords[:-1]]  # where ledge-1 meets the arch, on whole px
            assert all(x==int(x) and y==int(y) for x,y in c),(i,c)
            out.append('M'+' L'.join('%d,%d'%z for z in c)+' Z')
    print(i,round(F[i].area/10.24),'->',round(g.area/10.24),len(getattr(g,'geoms',[g])),'pieces')
    m=el(i); s=s[:m.start(1)]+' '.join(out)+s[m.end(1):]
open(p,'w').write(s)
d=lambda q:'M'+' L'.join('%d,%d'%z for z in orient(q.simplify(0)).exterior.coords[:-1])+' Z'
json.dump([d(b) for b in bs],open('scratch/beds.json','w'),indent=1)
print([len(b.interiors) for b in bs]); print(open('scratch/beds.json').read())
