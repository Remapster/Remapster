# cut the stairs out of floor-1; argv[1]: "one" piece a stair, or "runs" by height
import re,sys
from shapely.geometry import Polygon,box
from shapely.ops import unary_union
s=open('scratch/base.svg').read()
m=re.search(r'<path id="floor-1"[^>]* d="([^"]*)"/>',s)
R=[[tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',r)] for r in m[1].split('M')[1:]]
P=Polygon(R[0],R[1:])
W=box(590,840,640,945); S=box(850,1088,960,1135)
def dp(P):
    f=lambda r:'M'+' L'.join(f'{round(x)},{round(y)}' for x,y in list(r.coords)[:-1])+' Z'
    return ' '.join(f(r) for r in [P.exterior,*P.interiors])
core=P.difference(W).difference(S)
if sys.argv[1]=='one': parts=[('west-stairs',P&W),('south-stairs',P&S)]
else:
    parts=[('west-stairs',P&b) for b in (box(590,912,640,945),box(590,880,640,912),box(590,840,640,880))]
    parts+=[('south-stairs',P&b) for b in (box(850,1088,880,1135),box(880,1088,920,1135),box(920,1088,960,1135))]
assert core.geom_type=='Polygon' and all(p.geom_type=='Polygon' for _,p in parts)
s=s.replace(m[1],dp(core))
for i,(a,p) in enumerate(parts,50):
    e=f'\n<path id="floor-{i}" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="{dp(p)}"/>'
    s=re.sub(rf'(<g id="{a}"[^>]*>)',lambda k:k[1]+e,s)
open('out/drawing.svg','w').write(s)
