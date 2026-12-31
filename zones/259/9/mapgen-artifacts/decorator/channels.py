"""Join the 15 basins and the 15 channel strips (handoff channel-strips) into one water path."""
import re
from shapely.geometry import box, Polygon
from shapely.ops import unary_union
p='out/decor.svg'; s=open(p).read()
pat=re.compile(r'<path id="water-[^"]+" data-layer="water" class="rm-f-water" d="([^"]+)"/>\n')
polys=[]
for d in pat.findall(s):
    x=y=0; pts=[]
    for c,a in re.findall(r'([MHV])([\d,]+)',d):
        if c=='M': x,y=map(int,a.split(','))
        elif c=='H': x=int(a)
        else: y=int(a)
        pts.append((x,y))
    polys.append(Polygon(pts))
assert len(polys)==15
NS=[(704,832),(832,960),(960,960),(1216,960),(1216,1088),(832,1216),(1088,1216),(1216,1216),(960,1344)]
WE=[(768,768),(1024,768),(1280,768),(896,1280),(1024,1280),(1280,1280)]
st=[box(x-16,y-8,x+16,y+8) for x,y in NS]+[box(x-8,y-16,x+8,y+16) for x,y in WE]
u=unary_union(polys+st)
assert u.geom_type=='Polygon' and abs(u.area-sum(q.area for q in polys)-15*512)<1e-6
u=u.simplify(0)
ring=lambda r:'M'+' L'.join(f'{int(x)},{int(y)}' for x,y in list(r.coords)[:-1])+' Z'
d=' '.join(ring(r) for r in [u.exterior,*u.interiors])
new=f'<path id="water-channel" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="{d}"/>\n'
i=pat.search(s).start(); s=pat.sub('',s); open(p,'w').write(s[:i]+new+s[i:])
print(len(u.interiors),'holes'); print(new)
