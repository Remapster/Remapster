import re,sys
from shapely.geometry import Polygon,MultiLineString,LineString
from shapely.ops import unary_union
s=open(sys.argv[1] if len(sys.argv)>1 else 'out/decor.svg').read()
def subs(d): return [[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',q)] for q in d.split('M')[1:]]
def d(i): return re.search(rf'<path id="{i}"[^>]* d="([^"]+)"',s).group(1)
road=None
for i in re.findall(r'<path id="([^"]+)" class="rm-f-road"',s):
    g=Polygon()
    for r in subs(d(i)): g=g.symmetric_difference(Polygon(r).buffer(0))
    road=g if road is None else road.union(g)
print(road.area,road.bounds)
for n in range(1,15):
    b=Polygon(subs(d(f'mill-{n}'))[0]); sl=MultiLineString([LineString(p) for p in subs(d(f'mill-{n}-sails'))])
    m=unary_union([b,sl]).buffer(1)  # 2 px line
    print(n,'gap',round(road.distance(unary_union([b,sl])),2),'inked overlap',round(road.intersection(m).area,2),
      {k:round(road.distance(__import__("shapely").affinity.translate(unary_union([b,sl]),0,k)),1) for k in range(1,11)} if n in(8,9,11) else '')
