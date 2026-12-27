import re,sys
layer="decorations"; inset=float(sys.argv[1])
d=dict(re.findall(r'<path id="(floor-\d+)"[^>]* d="([^"]+)"',open('drawing.svg').read()))
s=open('out/decor.svg').read()
s=re.sub(r'<path id="mud\.[^>]*/>\n','',s)
def pts(r): return [tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',r)]
from shapely.geometry import Polygon
from shapely.ops import unary_union
def poly(i):
    rs=[pts(r) for r in d[i].split('Z') if r.strip()]
    return Polygon(rs[0],rs[1:])
bridges=unary_union([poly(f'floor-{k}') for k in range(5,13)])
def dstr(g):
    return ' '.join('M'+' L'.join(f'{round(x,1):g},{round(y,1):g}' for x,y in r.coords[:-1])+'Z'
      for p in getattr(g,'geoms',[g]) if p.area>12 for r in [p.exterior,*p.interiors])
for g,fs in[('mud-north-west',('floor-2','floor-39')),('mud-east',('floor-3',)),('mud-south',('floor-4',))]:
    isl=unary_union([poly(f'floor-{k}') for k in range(41,47)]) if fs==('floor-4',) else Polygon()
    a=unary_union([poly(f) for f in fs]+[isl.buffer(.1)]).difference(bridges).buffer(-inset,quad_segs=3).simplify(.1).difference(isl.buffer(.8,quad_segs=3))
    print(g,a.is_valid,a.geom_type,sum(len(p.interiors) for p in getattr(a,'geoms',[a])))
    m=re.search(r'<g id="%s"[^>]*>\n'%g,s)
    s=s[:m.end()]+f'<path id="mud.{g[4:]}" data-layer="{layer}" class="rm-f-pond" fill-rule="evenodd" d="{dstr(a)}"/>\n'+s[m.end():]
open('out/decor.svg','w').write(s)
