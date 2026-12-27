import re
from shapely.geometry import Polygon
from shapely.ops import unary_union
d=dict(re.findall(r'<path id="(floor-\d+)"[^>]* d="([^"]+)"',open('drawing.svg').read()))
def poly(i):
    rs=[[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',r)] for r in d[i].split('Z') if r.strip()]
    return Polygon(rs[0],rs[1:]).buffer(0)
bridges=unary_union([poly(f'floor-{k}') for k in range(5,13)]).buffer(2.2,join_style=2)
def dstr(g):
    gs=[p for p in getattr(g,'geoms',[g]) if p.area>12]
    out=''
    for p in gs:
        for r in [p.exterior,*p.interiors]:
            c=[]
            for x,y in r.coords[:-1]:
                q=(round(x*2)/2,round(y*2)/2)
                if not c or c[-1]!=q: c.append(q)
            out+=('' if not out else ' ')+'M'+' L'.join(f'{x:g},{y:g}' for x,y in c)+'Z'
    return out
s=open('decor.svg').read()
def put(g,x):
    global s
    m=re.search(r'<g id="%s"[^>]*>\n'%g,s); s=s[:m.end()]+x+'\n'+s[m.end():]
for g,fs in[('mud-north-west',('floor-2','floor-39')),('mud-east',('floor-3',)),('mud-south',('floor-4',))]:
    a=unary_union([poly(f) for f in fs]).buffer(.05).buffer(-1.7,join_style=2).difference(bridges).simplify(.4)
    put(g,f'<path id="mud.{g[4:]}" data-layer="decorations" class="rm-f-pond" fill-rule="evenodd" d="{dstr(a)}"/>')
out=[]
for n,(x,y) in enumerate([(887,1231),(907,1212),(931,1233),(956,1202),(972,1223)],1):
    out.append(f'<circle id="furnace-{n}" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="{x}" cy="{y}" r="9"/>\n<circle id="furnace-{n}-top" data-layer="landmarks" class="rm-s-decoration" cx="{x}" cy="{y}" r="4"/>')
put('mud-south','\n'.join(out))
open('out/decor.svg','w').write(s)
