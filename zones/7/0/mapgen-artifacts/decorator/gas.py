"""Remark gas-blocked: the same small cloud across the way at the 16 places. argv: variant, scale"""
import sys, re, math; sys.path.insert(0,'scratch')
from tor import *; from gaps import P
from shapely.geometry import Point, LineString
from shapely import affinity
C={(1386,998):(1385.9,998.1),(695,888):(695.3,887.7),(699,1050):(698.9,1050.1),(808,1129):(807.2,1129.8),(808,1159):(808,1159),(776,1194):(775,1195),
(1323,1224):(1322.5,1224.5),(1225,1255):(1225.7,1254.3),(1400,1000):(1398.5,998.5),(1429,1160):(1429.9,1160.9),(1220,1042):(1222,1042.3),(1234,1219):(1234,1216.8),
(696,983):(696.6,983),(1315,974):(1313.3,974),(754,956):(755.6,956),(1303,967):(1304.1,967)}
A=sys.argv[1]; K=float(sys.argv[2])
# the cloud: long side across the way (y), short side along it (x)
puffs=[(-3.6,1.1,2.1),(-1.5,-1.5,2.5),(1.7,-1.0,2.2),(3.9,1.2,1.9),(.2,1.5,2.4)]
cloud=unary_union([Point(x,y).buffer(r) for x,y,r in puffs]); cloud=affinity.scale(cloud,K,K,origin=(0,0))
# a curl of paper inside, so that it reads as gas and not as a rock or a blot
curl=LineString([(2.5*math.cos(t)*(1-t/9)-.2,1.55*math.sin(t)*(1-t/9)+.1) for t in [i*.25-2.6 for i in range(20)]]).buffer(.34)
curl=affinity.scale(curl,K,K,origin=(0,0))
def d(g): return ' '.join('M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in r.simplify(.04).coords[:-1])+' Z' for p in getattr(g,'geoms',[g]) for r in [p.exterior,*p.interiors])
s=open('out/decor.svg').read(); s=re.sub(r'<path id="gas-[^"]*"[^>]*/>\n?','',s); out={'west-plain':'','east-plain':''}
for n,(p,a) in enumerate(P.items(),1):
    v=A if A!='mix' else 'DE'[n%2]
    f=lambda g:d(affinity.translate(g,*C[p]))
    t=''
    def put(k,cls,g): return f'<path id="gas-{n}{k}" class="{cls}" fill-rule="evenodd" data-layer="decorations" d="{f(g)}"/>\n'
    if v=='A': t=put('-edge','rm-f-paper',cloud.buffer(.9))+put('','rm-f-ink',cloud)
    if v=='E': t=put('-edge','rm-f-paper',cloud.buffer(.9))+put('','rm-f-ink',cloud)
    if v=='D': t=put('-edge','rm-f-paper',cloud.buffer(.9))+put('','rm-f-ink',cloud.difference(curl))
    if v=='B': t=put('-edge','rm-f-ink',cloud.buffer(.7))+put('','rm-f-ink_deco',cloud)
    if v=='C': t=put('-edge','rm-f-paper',cloud.buffer(.9))+put('','rm-f-label_residential',cloud)
    out['west-plain' if p[0]<1000 else 'east-plain']+=t
for a,t in out.items():
    j=s.index('</g>',s.index(f'<g id="{a}"')); s=s[:j]+t+s[j:]
open('out/decor.svg','w').write(s); print(cloud.bounds)
