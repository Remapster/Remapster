"""Writes the area groups of out/drawing.svg from the module plan (px)."""
import re
from shapely.geometry import box, LineString, MultiLineString
from shapely.ops import unary_union, linemerge
R=29; C=12; D=4
def room(x,y): return box(x-R,y-R,x+R,y+R)
def hneck(x,y): return box(x-3,y-D,x+3,y+D)
def vneck(x,y): return box(x-D,y-3,x+D,y+3)
def ell(x,y,h,v):
    a=box(x-C if h>0 else x-R, y-C, x+R if h>0 else x+C, y+C)
    b=box(x-C, y-C if v>0 else y-R, x+C, y+R if v>0 else y+C)
    return unary_union([a,b])
def hall(x,y,s=61): return box(x-s,y-s,x+s,y+s)
def cv(x,y): return box(x-C,y-R,x+C,y+R)
def ch(x,y): return box(x-R,y-C,x+R,y+C)
W={ # west half; the east half is its mirror about x=1024
 'north-west-room':('North-west Room',[room(960,768),hneck(928,768)]),
 'north-west-hall':('North-west Hall',[ell(896,768,1,1),vneck(896,800),box(884,803,908,835),hall(896,896),box(884,957,908,989),vneck(896,992)]),
 'west-rooms':('West Rooms',[room(896,1024),hneck(864,1024),ell(832,1024,1,1),vneck(832,1056),room(832,1088),hneck(864,1088),ch(896,1088),
      vneck(832,1120),ell(832,1152,-1,-1),hneck(800,1152),room(768,1152),vneck(768,1184),cv(768,1216)]),
 'south-west-hall':('South-west Hall',[vneck(768,1248),ell(768,1280,1,-1),hneck(800,1280),box(803,1268,835,1292),
      box(835,1219,957,1340),box(884,1187,908,1219)]),
 'south-west-room':('South-west Room',[room(896,1152),vneck(896,1184)]),
}
ring=[]
for x,y,h,v in((960,1024,1,1),(1088,1024,-1,1),(960,1152,1,-1),(1088,1152,-1,-1)): ring.append(ell(x,y,h,v))
ring+=[room(960,1088),room(1088,1088),room(1024,1024),room(1024,1152)]
for x in(992,1056):
    for y in(1024,1152): ring.append(hneck(x,y))
for x in(960,1088):
    for y in(1056,1120): ring.append(vneck(x,y))
ring+=[hneck(928,1088),hneck(1120,1088)]
A={}
for k,(n,s) in W.items():
    A[k]=(n,unary_union(s),k=='south-west-hall',False)
    from shapely.affinity import scale
    A[k.replace('west','east')]=(n.replace('west','east').replace('West','East'),scale(unary_union(s),-1,1,origin=(1024,0)),k=='south-west-hall',True)
A['centre-rooms']=('Centre Rooms',unary_union(ring),False,False)
A['centre-lift']=('Centre North Room',unary_union([vneck(1024,992),cv(1024,960),vneck(1024,928),room(1024,896)]),False,False)
def pts(c): return ' '.join(('M' if i==0 else 'L')+f'{int(round(x))},{int(round(y))}' for i,(x,y) in enumerate(c))
def ringd(r):
    r=r.simplify(0); c=list(r.coords)[:-1]; return pts(c)+' Z'
out=[]; n=l=f=0
full=unary_union([a[1] for a in A.values()]); assert full.geom_type=='Polygon',full.geom_type
print('floor',full.bounds,'holes',len(full.interiors))
for k,(name,p,apse,m) in A.items():
    X=(lambda x:2048-x) if m else (lambda x:x)
    p=p.simplify(0); f+=1
    g=[f'<g id="{k}" data-name="{name}">']
    g.append(f'<path id="floor-{f}" class="rm-f-floor_built" data-layer="floor-L0" d="'+' '.join([ringd(p.exterior)]+[ringd(i) for i in p.interiors])+'"/>')
    s1,s0=(0,1) if m else (1,0)
    if apse:
        # the U-shaped balcony belongs to the hall, the round end lies 4.5 yalms lower
        g[-1]=''
        c=[(X(x),y) for x,y in W['south-west-hall'] and list(unary_union(W['south-west-hall'][1]).simplify(0).exterior.coords)[:-1]]
        base=pts(c)+' Z'
        bal=f'M{X(877)},1340 L{X(877)},1350 A19,19 0 0 {s0} {X(915)},1350 L{X(915)},1340 Z'
        g[-1]=f'<path id="floor-{f}" class="rm-f-floor_built" data-layer="floor-L0" d="{base}"/>'
        f+=1
        # hall south edge -> the balcony is a piece of its own
        g.append(f'<path id="floor-{f}" class="rm-f-floor_built" data-layer="floor-L0" d="{bal}"/>')
        f+=1
        g.append(f'<path id="floor-{f}" class="rm-f-floor_built" data-layer="floor-L0" d="M{X(844)},1340 L{X(877)},1340 L{X(877)},1350 A19,19 0 0 {s0} {X(915)},1350 L{X(915)},1340 L{X(948)},1340 L{X(948)},1365 L{X(958)},1376 A89,89 0 0 {s1} {X(834)},1376 L{X(844)},1365 Z"/>')
    b=p.boundary.intersection(full.boundary)
    if apse: b=b.difference(LineString([(X(844),1340),(X(948),1340)]))
    b=linemerge(b) if b.geom_type!='LineString' else b
    for ln in (b.geoms if hasattr(b,'geoms') else [b]):
        ln=ln.simplify(0); c=list(ln.coords); n+=1
        d=pts(c[:-1])+' Z' if c[0]==c[-1] else pts(c)
        g.append(f'<path id="wall-{n}" class="rm-s-wall_built" data-layer="walls" d="{d}"/>')
    if apse:
        n+=1
        g.append(f'<path id="wall-{n}" class="rm-s-wall_built" data-layer="walls" d="M{X(844)},1340 L{X(844)},1365 L{X(834)},1376 A89,89 0 0 {s0} {X(958)},1376 L{X(948)},1365 L{X(948)},1340"/>')
        l+=1
        g.append(f'<path id="ledge-{l}" class="rm-s-wall_built" data-layer="walls" d="M{X(844)},1340 L{X(877)},1340 L{X(877)},1350 A19,19 0 0 {s0} {X(915)},1350 L{X(915)},1340 L{X(948)},1340"/>')
    g.append('</g>'); out+=g
s=open('out/drawing.svg').read()
s=re.sub(r'(</defs>).*(</svg>)',lambda q:q[1]+'\n'+'\n'.join(out)+'\n'+q[2],s,flags=re.S)
open('out/drawing.svg','w').write(s); print(n,'walls',f,'floors')
