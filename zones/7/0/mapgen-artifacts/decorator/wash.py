"""Remark ways-darker: one shape of ground colour over each plain, up to the drawn wall ink (preview/map.svg), not over it."""
import sys, re; sys.path.insert(0,'scratch')
from tor import *; from gaps import ink
CLS=sys.argv[1] if len(sys.argv)>1 else 'rm-f-canopy'
I=ink().buffer(-.35); tor=unary_union(list(load().values()))
s=open('out/decor.svg').read(); s=re.sub(r'<path id="ways-[a-z]+"[^>]*/>\n?','',s)
def d(g):
    o=''
    for p in getattr(g,'geoms',[g]):
        if p.geom_type!='Polygon' or p.area<.3: continue
        for r in [p.exterior,*p.interiors]: o+='M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in r.coords[:-1])+' Z '
    return o.strip()
F=dict(all_floor())
for i,area in (('floor-100','west-plain'),('floor-200','east-plain')):
    g=F[i].difference(I).difference(tor).simplify(.08)
    t=f'<path id="ways-{area[:4]}" class="{CLS}" fill-rule="evenodd" data-layer="decorations" d="{d(g)}"/>\n'
    m=re.search(rf'<g id="{area}"[^>]*?(/?)>\n?',s)
    s=s[:m.end()]+t+s[m.end():]; print(area,round(g.area),len(t))
open('out/decor.svg','w').write(s)
