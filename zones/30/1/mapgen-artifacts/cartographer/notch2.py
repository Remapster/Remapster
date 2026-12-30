import re,runpy,contourpy,numpy as np
from scipy import ndimage as nd
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import linemerge
g=runpy.run_path('scratch/over.py'); fl,bad,e,l=g['fl'],g['bad'],g['e'],g['l']
p='out/drawing.svg'; s=open(p).read()
P=lambda t:[tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',t)]
def rd(c):
    q=[(round(x),round(y)) for x,y in c]
    return [k for i,k in enumerate(q) if i==0 or k!=q[i-1]]
D=lambda c,z:'M'+' L'.join(f'{x},{y}' for x,y in (c[:-1] if z else c))+(' Z' if z else '')
B=[]
for i,sl in enumerate(nd.find_objects(l)):
    m=l[sl]==i+1
    if m.sum()/16<=12 or (e[sl]*(m&bad[sl])).max()<5: continue
    x0,y0=sl[1].start/4,sl[0].start/4
    if 878<x0<882 and 912<y0<916: continue        # F002: the edge the reviewer names
    f=nd.gaussian_filter(np.pad(m,16).astype(float),3)
    r=max((Polygon(c) for c in contourpy.contour_generator(z=f).lines(.5) if len(c)>8),key=lambda q:q.area)
    B.append(Polygon([(x0+(x-15.5)/4,y0+(y-15.5)/4) for x,y in r.exterior.coords]).simplify(1.1).buffer(1.2,join_style=2))
print(len(B),'corners'); ch=[]
fs=[(m[1],m[2]) for m in re.finditer(r'<path id="(floor-\d+)"[^>]*? d="([^"]*)"',s)]
ws=[(m[1],m[2]) for m in re.finditer(r'<path id="(wall-\d+)"[^>]*? d="([^"]*)"',s)]
new=dict(fs+ws)
big=lambda q:max(getattr(q,'geoms',[q]),key=lambda v:v.area)
for i,d in fs:
    subs=['M'+q.strip() for q in d.split('M')[1:]]; o=P(subs[0]); F=Polygon(o); hit=[b for b in B if F.is_valid and F.intersection(b).area>=8]
    if not hit: continue
    G=F
    for b in hit:
        nb=b.buffer(6); g=big(F.difference(b))
        g=big(g.buffer(-3).buffer(3)); g=big(g.buffer(3).buffer(-3))
        G=big(G.difference(nb).union(g.intersection(nb).buffer(.01)))
    r=rd(G.exterior.coords)[:-1]; keep=set(o)
    k=next(k for k,v in enumerate(r) if v in keep); r=r[k:]+r[:k+1]; out=[r[0]]; run=[r[0]]
    for v in r[1:]:
        run.append(v)
        if v in keep: out+=[tuple(map(int,c)) for c in LineString(run).simplify(1.3).coords][1:] if len(run)>1 else []; run=[v]
    H=Polygon(out); print(i,H.is_valid,len(o),len(out),round(F.area-H.area)); subs[0]=D(out,True); s=s.replace(d,' '.join(subs))
open(p,'w').write(s)
