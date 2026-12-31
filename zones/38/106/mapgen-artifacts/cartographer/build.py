import re
from shapely.geometry import LineString,Polygon,shape
import json
A=[('area-west','West Area','wall-tb35cf',(640,736)),('area-north','North Area','wall-tb16e0',(1216,640)),
   ('area-south','South Area','wall-t9b1a9',(928,1216)),('area-east','East Area','wall-teb336',(1600,1024))]
src=open('walls.svg').read()
def pts(i):
    d=re.search(r'id="%s"[^>]* d="([^"]+)"'%i,src).group(1)
    return [tuple(map(int,p)) for p in re.findall(r'(-?\d+),(-?\d+)',d)]
def simp(p):
    q=Polygon(p).simplify(1.2).exterior.coords[:-1]
    return [(int(x),int(y)) for x,y in q]
def d(p): return 'M'+' L'.join('%d,%d'%t for t in p)+' Z'
w=[shape(f['geometry']) for f in json.load(open('walkable.geojson'))['features']]
hole=simp(pts('wall-tcf41d'))
g=''
for k,(a,n,i,(cx,cy)) in enumerate(A):
    p=simp(pts(i)); D=d(p)
    ext=max(w,key=lambda s:s.intersection(Polygon(p)).area); e=Polygon(ext.exterior)
    print(a,len(pts(i)),len(p),'outside line',round(e.difference(Polygon(p)).area/5.76),'no floor in line',round(Polygon(p).difference(e).area/5.76), 'max off',round(Polygon(p).exterior.hausdorff_distance(e.exterior),1))
    h=a.endswith('east')
    g+=f'<g id="{a}" data-name="{n}">\n<path id="floor-{2*k+1}" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="{D+(" "+d(hole) if h else "")}"/>\n'
    x0,y0,x1,y1=cx-9,cy-9,cx+9,cy+9
    g+=f'<path id="floor-{2*k+2}" class="rm-f-floor_built" data-layer="floor-L0" d="M{x0},{y0} L{x1},{y0} L{x1},{y1} L{x0},{y1} Z"/>\n'
    g+=f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{D}"/>\n'
    if h: g+=f'<path id="wall-tcf41d" class="rm-s-wall" data-layer="walls" d="{d(hole)}"/>\n'
    g+='</g>\n'
s=open('out/drawing.svg').read()
s=s[:s.index('</defs>')+7]+'\n'+g+'</svg>\n'
open('out/drawing.svg','w').write(s)
