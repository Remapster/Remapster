import re
from shapely.geometry import Polygon,LineString
p='out/drawing.svg'; s=open(p).read()
def get(i): return re.search(rf'<path id="{i}"[^>]*? d="([^"]*)"',s)
def pts(sub): return [tuple(int(v) for v in q.split(',')) for q in re.findall(r'-?\d+,-?\d+',sub)]
D=lambda q,z=0:'M'+' L'.join(f'{x},{y}' for x,y in q)+(' Z' if z else '')
north=[(1242,768),(1244,771),(1247,772),(1250,771),(1253,768)]
south=[(1241,780),(1244,779),(1247,779),(1251,780),(1254,781)]
w5=pts(get('wall-5')[1]); w8=pts(get('wall-8')[1])
i=w5.index((1243,778)); a,b=w5[:i],w5[i+1:]
j=w8.index((1254,781)); k=w8.index((1255,761))
r8=w8[k:]+w8[:j+1] if w8[0]!=w8[-1] else w8[k:-1]+w8[:j+1]
# the ring is open now: north arm and south arm each run into their cap
new5=a+north+r8[1:] if False else None
s=s.replace(f'd="{get("wall-5")[1]}"',f'd="{D(a+[north[0]])}"',1)
s=s.replace(f'd="{get("wall-8")[1]}"',f'd="{D([north[-1]]+r8)}"',1)
add=[('wall-26',[south[0]]+b,'walls'),('wall-27',north,'walls'),('wall-28',south,'walls')]
x=''.join(f'<path id="{n}" class="rm-s-wall" data-layer="{l}" d="{D(q)}"/>\n' for n,q,l in add)
g=s.index('<g id="great-hall"'); e=s.rindex('</g>',0,g); s=s[:e]+x+s[e:]
f=get('floor-1')[1]
rings=[pts(t) for t in f.split('M') if t.strip()]
P=max((Polygon(r) for r in rings),key=lambda q:q.area)
for r in rings:
    q=Polygon(r)
    if not q.equals(P): P=P.difference(q)
plug=Polygon([(1238,768)]+north+[(1258,768),(1258,781)]+south[::-1]+[(1238,780)])
P=P.difference(plug); P=max(getattr(P,'geoms',[P]),key=lambda q:q.area)
out=' '.join(D([(round(x),round(y)) for x,y in r.coords[:-1]],1) for r in [P.exterior,*P.interiors])
s=s.replace(f'd="{f}"',f'd="{out}"',1)
open(p,'w').write(s); print(P.is_valid,len(P.interiors))
