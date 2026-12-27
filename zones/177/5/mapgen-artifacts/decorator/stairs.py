import math,re,subprocess
from shapely.geometry import Polygon,LineString
d=re.search(r'id="floor-1"[^>]* d="([^"]+)"',open('drawing.svg').read()).group(1)
P=Polygon([tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',d)])
rays=[]
# west leg up to y 800, bend round (932,800), middle, bend round (988,800), east leg
for y in (828,822,816,810,804): rays.append(((932,y),(860,y)))
def fan(cx,a0,a1,n):
    for i in range(n+1):
        a=math.radians(a0+(a1-a0)*i/n); rays.append(((cx,800),(cx+90*math.cos(a),800-90*math.sin(a))))
fan(932,180,90,10)
for x in (938,944,949,955,960,965,971,976,982): rays.append(((x,800),(x,730)))
fan(988,90,0,10)
for y in (804,810,816,822,828): rays.append(((988,y),(1060,y)))
out=[]
for i,(a,b) in enumerate(rays,1):
    g=LineString([a,b]).intersection(P)
    if g.geom_type!='LineString': g=max(g.geoms,key=lambda s:s.length)
    (x1,y1),(x2,y2)=[tuple(round(v) for v in c) for c in (g.coords[0],g.coords[-1])]
    out.append(f'<path id="stairs-{i:02d}" class="rm-s-stair" data-layer="stairs" d="M{x1},{y1} L{x2},{y2}"/>')
s=open('out/decor.svg').read()
s=re.sub(r'(<g id="stairway"[^>]*>\n).*?(</g>)',lambda m:m[1]+'\n'.join(out)+'\n'+m[2],s,flags=re.S)
open('out/decor.svg','w').write(s); print(len(out)); print('\n'.join(out))
