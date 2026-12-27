import math,re
from shapely.geometry import Polygon,LineString
from shapely.ops import unary_union
src=open('drawing.svg').read()
d=re.search(r'id="floor-1".*?d="([^"]+)"',src).group(1)
P=Polygon([tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',d)]).buffer(-1.5)
W=(1058,803);E=(1118,803);R=140
L=[]
def add(a,b):
    g=LineString([a,b]).intersection(P)
    g=max(getattr(g,'geoms',[g]),key=lambda s:s.length)
    L.append([tuple(round(c) for c in q) for q in (g.coords[0],g.coords[-1])])
for y in (828,823,818,813,808): add((980,y),(1070,y))
n=11
for i in range(n):
    a=math.radians(180+90*i/(n-1)); add(W,(W[0]+R*math.cos(a),W[1]+R*math.sin(a)))
for x in range(1063,1118,5): add((x,730),(x,800))
for i in range(n):
    a=math.radians(270+90*i/(n-1)); add(E,(E[0]+R*math.cos(a),E[1]+R*math.sin(a)))
for y in (808,813,818,823,828): add((1105,y),(1190,y))
f='out/decor.svg';s=open(f).read()
s=re.sub(r'(<g id="ramp" data-name="Ramp">\n).*?(</g>)',lambda m:m[1]+''.join(f'<path id="stair-{i+1}" class="rm-s-stair" data-layer="stairs" d="M{a[0]},{a[1]} L{b[0]},{b[1]}"/>\n' for i,(a,b) in enumerate(L))+m[2],s,flags=re.S)
open(f,'w').write(s);print(L)
