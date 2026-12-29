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
for b in B:
    for i,_ in fs:
        subs=['M'+q for q in new[i].split('M')[1:]]; F=Polygon(P(subs[0]))
        if F.intersection(b).area<8: continue
        G=F.difference(b); G=max(getattr(G,'geoms',[G]),key=lambda q:q.area)
        subs[0]=D(rd(G.exterior.coords),True); new[i]=' '.join(x.strip() for x in subs); ch.append(i)
        inner=b.exterior.intersection(F)
        inner=linemerge(inner) if inner.geom_type=='MultiLineString' else inner
        inner=max(getattr(inner,'geoms',[inner]),key=lambda q:q.length)
        for w,_ in ws:
            z=new[w].endswith('Z'); c=P(new[w]); L=LineString(c+c[:1] if z else c)
            if L.intersection(b).length<4 or not G.exterior.distance(Point(c[0]))<1.5: continue
            R=L.difference(b); parts=[q for q in getattr(R,'geoms',[R])]
            # snap everything to whole px, then join with the corner's own edge
            pts=[rd(q.coords) for q in parts]; a=rd(inner.coords)
            M=linemerge([LineString(q) for q in pts+[a] if len(q)>1])
            if M.geom_type!='LineString':
                gs=sorted(M.geoms,key=lambda q:-q.length); print('split',w,[int(v) for v in b.bounds],[round(q.length,1) for q in gs]); M=gs[0]
            new[w]=D(rd(M.coords),z); ch.append(w)
for i,d in fs+ws:
    if new[i]!=d: s=s.replace(f' d="{d}"',f' d="{new[i]}"')
open(p,'w').write(s); print(sorted(set(ch)))
for i,_ in fs+ws:
    q=P(new[i].split(' M')[0]); 
    if new[i].endswith('Z') and not Polygon(q).is_valid: print('invalid',i)
