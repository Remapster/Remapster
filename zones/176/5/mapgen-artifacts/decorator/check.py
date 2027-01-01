import re
from shapely.geometry import Polygon,LineString
from shapely.ops import unary_union,polygonize
D=open('drawing.svg').read(); O=open('out/decor.svg').read()
def subs(d): return [[tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',x)] for x in d.split('M') if x.strip()]
fl=[]
for m in re.finditer(r'<path id="(floor[^"]*)"[^>]* d="([^"]*)"',D):
    r=subs(m[2]); fl.append(Polygon(r[0],r[1:]).buffer(0))
F=unary_union(fl)
# the water gap = holes of walls+floor: polygonize all lines, take faces not in floor
W=[LineString(r) for m in re.finditer(r'<path id="(?:wall|ledge)[^"]*"[^>]* d="([^"]*)"',D) for r in subs(m[1].replace('Z',''))]
faces=list(polygonize(unary_union(W+[LineString([(750,1152),(786,1152)]),LineString([(1006,640),(1042,640)]),F.boundary])))
gap=unary_union([f for f in faces if not F.contains(f.representative_point())])
P=unary_union([Polygon(subs(m[1])[0]) for m in re.finditer(r'class="rm-f-pond" d="([^"]*)"',O)])
for n,g in(('gap not filled',gap.difference(P)),('pond outside floor+gap',P.difference(unary_union([F,gap])))):
    print(n,round(g.area,1),[(tuple(map(round,q.bounds)),round(q.area,1)) for q in getattr(g,'geoms',[g]) if q.area>1])
print('gap areas yalm2',[ (round(g.area/3.2**2),tuple(map(round,g.bounds))) for g in getattr(gap,'geoms',[gap]) if g.area>10])
