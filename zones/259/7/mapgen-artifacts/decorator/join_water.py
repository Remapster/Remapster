import re
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
from shapely.geometry.polygon import orient
p='out/decor.svg'; s=open(p).read()
pat=re.compile(r'<path id="water\.[^"]+" data-layer="water" class="rm-f-water" d="([^"]+)"/>\n')
polys=[Polygon([tuple(map(int,t.split(','))) for t in re.findall(r'-?\d+,-?\d+',d)]) for d in pat.findall(s)]
assert len(polys)==14
ns=[(800,960),(928,960),(1056,960),(1184,960),(928,1088),(800,1216),(1184,1216),(1056,1344)]
we=[(736,768),(992,896),(864,1152),(992,1152),(736,1280),(1120,1280)]
ch=[box(x-16,y-8,x+16,y+8) for x,y in ns]+[box(x-8,y-16,x+8,y+16) for x,y in we]
u=unary_union(polys+ch); print(u.geom_type,len(u.interiors),u.area)
u=orient(u.simplify(0))
d=' '.join('M'+' L'.join(f'{int(x)},{int(y)}' for x,y in list(r.coords)[:-1])+' Z' for r in [u.exterior,*u.interiors])
s=pat.sub('',s)
g='<g id="walkways" data-name="Walkways and halls">\n'; assert g in s
s=s.replace(g,g+f'<path id="water.basins" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="{d}"/>\n')
open(p,'w').write(s)
