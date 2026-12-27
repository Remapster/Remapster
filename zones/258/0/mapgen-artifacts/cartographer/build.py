import pickle,json,re,math,sys
import numpy as np
from shapely.geometry import box,Polygon,LineString,MultiLineString,shape,Point
from shapely.ops import unary_union,linemerge
f,b=pickle.load(open('scratch/vec.pkl','rb'))
def parts(g): return [p for p in (g.geoms if hasattr(g,'geoms') else [g]) if not p.is_empty]
def polys(g): return [p for p in parts(g) if p.geom_type=='Polygon']
def mo(g,r): return g.buffer(r,join_style=2,mitre_limit=10)
def sn(v):
    k=math.floor(v+1e-6); fr=v-k
    if abs(fr-.5)<.26: return k if k%2==0 else k+1
    return round(v)
def ring(c):
    o=[]
    for x,y in c[:-1]:
        p=(sn(x),sn(y))
        if not o or o[-1]!=p:o.append(p)
    ch=True
    while ch and len(o)>3:
        ch=False
        for i in range(len(o)):
            a,m,c2=o[i-1],o[i],o[(i+1)%len(o)]
            if (m[0]-a[0])*(c2[1]-m[1])==(m[1]-a[1])*(c2[0]-m[0]): o.pop(i);ch=True;break
    return o
def clean(g):
    out=[]
    for p in polys(g):
        e=ring(list(p.exterior.coords))
        if len(e)<4: continue
        hs=[ring(list(i.coords)) for i in p.interiors]
        out.append(Polygon(e,[h for h in hs if len(h)>3 and Polygon(h).area>40]).buffer(0))
    return unary_union(out)
AR=box(1718,1415,1884,1552); OV=box(1753,1304,1816,1344)
doors=[(d['properties'].get('id') or d.get('id'),shape(d['geometry']).centroid) for d in json.load(open('features.geojson'))['features'] if d['properties'].get('kind')=='door']
F=f.difference(AR).difference(OV)
# the drawbridges: the walkway runs on over the gap, the arch above it goes
strips=[]
for n,c in doors:
    x,y=round(c.x),round(c.y)
    if n[-3:-1]!='76' and '_76' not in n: continue
    k=n.split('_')[-1]
    if k in('76w','76x','76y'): continue
    if k in '76r 76s 76t 76u 76v'.split(): continue
    vert=F.intersection(box(x-2,y-28,x+2,y-18)).area>30
    F=F.difference(box(x-14,y-14,x+14,y+14))
    strips.append(box(x-4,y-15,x+4,y+15) if vert else box(x-15,y-4,x+15,y+4))
strips+=[box(914,808,926,816),box(1106,808,1118,816),box(1600,808,1616,816)]
for n,c in doors:
    k=n.split('_')[-1]; x,y=round(c.x),round(c.y)
    if k[0]=='p' or k in '76r 76s 76t 76u 76v'.split():
        vert=F.intersection(box(x-2,y-9,x+2,y-6)).area>8
        strips.append(box(x-4,y-6,x+4,y+6) if vert else box(x-6,y-4,x+6,y+4))
F=mo(mo(F,-.6),.6); F=unary_union([p for p in polys(F) if p.area>40])
F=F.union(unary_union(strips))
for y in (620,1004): # beams beside the bridge of a crossing
    F=F.difference(box(1764,y-9,1779.5,y-4)).difference(box(1764,y+4,1779.5,y+9)).difference(box(1788.5,y-9,1804,y-4)).difference(box(1788.5,y+4,1804,y+9)).union(box(1764,y-4,1804,y+4)).union(box(1780,y-9,1788,y+9))
F=mo(mo(F,1.1),-1.1); F=mo(mo(F,-1.8),1.8)
F=unary_union([p for p in polys(F) if p.area>200]); F=clean(F)
B=mo(mo(b.difference(AR),-9),9)
B=unary_union([p for p in polys(B) if p.area>300]); B=clean(B)
OVB=box(1756,1308,1812,1340); B=B.difference(mo(OVB,3))
BL=polys(B)
pickle.dump((F,B),open('scratch/fb.pkl','wb'))
print('floor',len(polys(F)),'blocks',len(BL))
for p in polys(F): print(' ',[round(v) for v in p.bounds],round(p.area),len(p.interiors))
odd=[c for p in polys(F) for r in [p.exterior,*p.interiors] for c in r.coords if c[0]%2 or c[1]%2]; print('odd',len(odd),odd[:20])
short=[(l.coords[0],round(l.length)) for p in polys(F) for r in [p.exterior,*p.interiors] for l in [LineString(r.coords[i:i+2]) for i in range(len(r.coords)-1)] if l.length<6]; print('short',len(short),short[:40])
sh=[(l.coords[0],round(l.length)) for p in BL for r in [p.exterior,*p.interiors] for l in [LineString(r.coords[i:i+2]) for i in range(len(r.coords)-1)] if l.length<10]; print('bshort',len(sh),sh[:40])
