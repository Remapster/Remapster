import sys; sys.path.insert(0,'scratch')
from shape import P
import numpy as np, math, json, re
from PIL import Image
from scipy import ndimage as nd
from shapely.geometry import Polygon,LineString,Point,MultiPolygon,box
from shapely.ops import unary_union,linemerge
def poly(id):
    s=P[id]; g=Polygon(s[0]).buffer(0)
    for h in s[1:]: g=g.difference(Polygon(h).buffer(0))
    return g
floors=[poly('floor-%d'%i) for i in range(1,6)]
basin=[]
for i in range(30,35): basin+=P['wall-%d'%i][0]
basin=Polygon(basin); print('basin valid',basin.is_valid,basin.area)
sea=unary_union([g.buffer(.6,join_style=2) for g in floors]+[basin.buffer(.6,join_style=2)]).buffer(-.6,join_style=2)
built=unary_union([poly('floor-%d'%i) for i in range(6,13)])
C=(1024,1088)
im=np.asarray(Image.open('scratch/c/texture.sea-64-64-1984-1984-x1.png').convert('RGB')).astype(int)
r,g,b=im[...,0],im[...,1],im[...,2]
yy,xx=np.mgrid[64:1984,64:1984]
d=np.hypot(xx-C[0],yy-C[1])
def ring(mask):
    # contour via union of row runs
    from shapely.geometry import box as B
    rs=[]
    for y in range(mask.shape[0]):
        q=np.flatnonzero(np.diff(np.r_[0,mask[y].astype(int),0]))
        rs+=[B(a+64,y+64,c+64,y+65) for a,c in zip(q[::2],q[1::2])]
    return unary_union(rs)
teal=nd.gaussian_filter((g-r).astype(float),2)
rad=[]
for k in range(360):
    a=math.radians(k); rr=np.arange(215,300,.5)
    v=nd.map_coordinates(teal,[C[1]-64+rr*math.sin(a),C[0]-64+rr*math.cos(a)],order=1)
    # outermost radius still on the plate: ends a run of 6 px of teal
    tl=v>24
    i=next((i for i in range(len(rr)-12) if tl[i:i+12].all()),None)
    rad.append(rr[i] if i is not None else np.nan)
rad=np.array(rad); rad[86:95]=np.nan
ok=~np.isnan(rad); rad=np.interp(range(360),np.flatnonzero(ok),rad[ok],period=360)
rad=nd.median_filter(rad,5,mode='wrap')
print(rad[::5].round())
cap=Polygon([(C[0]+q*math.cos(math.radians(k)),C[1]+q*math.sin(math.radians(k))) for k,q in enumerate(rad)]).simplify(2)
print('cap',cap.bounds,len(cap.exterior.coords))
def pts(c): return ' L'.join('%d,%d'%(round(x),round(y)) for x,y in c)
def dd(g):
    o=''
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        if p.area<4: continue
        for q in [p.exterior,*p.interiors]: o+='M'+pts(q.coords[:-1])+' Z '
    return o.strip()
out={}
def add(a,x): out.setdefault(a,[]).append(x)
add('inner-sea','<path id="water.sea" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="%s"/>'%dd(cap.difference(Point(C).buffer(152,quad_segs=16))))
tint=sea.buffer(-1,join_style=2).difference(cap).difference(built.buffer(1,join_style=2)).difference(box(1019,1300,1029,1445))
add('inner-sea','<path id="water.shallows" data-layer="decorations" class="rm-f-water" fill-rule="evenodd" d="%s"/>'%dd(tint))
# capital
add('inner-sea','<path id="capital.shelf" data-layer="landmarks" class="rm-s-water_edge" d="M%s Z"/>'%pts(cap.exterior.coords[:-1]))
R1,R2,W=197,152,11
add('inner-sea','<circle id="capital.disc" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="1024" cy="1088" r="152"/>')
A=[18,90,162,234,306]
for k,a in enumerate(A):
    t=math.radians(a); u=(math.cos(t),math.sin(t)); v=(-u[1],u[0]); s=''
    for w in (-W,W):
        q=lambda r:(C[0]+u[0]*r+v[0]*w,C[1]+u[1]*r+v[1]*w)
        i=LineString([q(100),q(400)]).intersection(cap.exterior)
        e=min(getattr(i,'geoms',[i]),key=lambda p:p.distance(Point(C)))
        s+='M%s L%d,%d '%(pts([q(math.sqrt(R2*R2-W*W))]),round(e.x),round(e.y))
    add('inner-sea','<path id="capital.spoke-%d" data-layer="landmarks" class="rm-s-building" d="%s"/>'%(k+1,s.strip()))
    h=math.degrees(math.asin(W/R1))
    arc=[(C[0]+R1*math.cos(math.radians(z)),C[1]+R1*math.sin(math.radians(z))) for z in np.linspace(a+h,a+72-h,17)]
    add('inner-sea','<path id="capital.ring-%d" data-layer="landmarks" class="rm-s-building" d="M%s"/>'%(k+1,pts(arc)))
add('causeway','<path id="causeway.road" data-layer="landmarks" class="rm-f-paper" d="M1020,1240 L1028,1240 L1028,1373 L1020,1373 Z"/>')
add('causeway','<path id="causeway.sides" data-layer="landmarks" class="rm-s-building" d="M1020,1240 L1020,1440 M1028,1240 L1028,1440"/>')
# shelves
h=np.asarray(Image.open('scratch/c/height.sea-64-64-1984-1984-x1.png').convert('RGB')).astype(int)
sm=(abs(h[...,0]-66)<25)&(abs(h[...,1]-140)<50)&(h[...,2]>200)
sm=nd.binary_closing(nd.binary_opening(sm,iterations=2),iterations=3)
sg=[p for p in ring(sm).geoms if p.area>90]
print('shelves',len(sg))
shore=unary_union([sea.boundary,built.boundary]); shoreb=shore.buffer(5)
tot=[]
for p in sg:
    p=Polygon(p.exterior).simplify(1.8)
    ln=p.exterior.intersection(sea).difference(shoreb)
    if ln.is_empty: continue
    if ln.geom_type=='MultiLineString': ln=linemerge(ln)
    for q in getattr(ln,'geoms',[ln]):
        if q.length<16: continue
        if not q.is_ring:
            from shapely.ops import nearest_points
            c=list(q.coords)
            for e in (0,-1):
                n=nearest_points(shore,Point(c[e]))[0]
                if n.distance(Point(c[e]))<14: c.insert(0,(n.x,n.y)) if e==0 else c.append((n.x,n.y))
            q=LineString(c)
        tot.append(q)
areas={'north-sea':floors[3],'east-sea':floors[2],'south-sea':floors[1],'west-sea':floors[0]}
for j,q in enumerate(tot):
    a=min(areas,key=lambda k:areas[k].distance(q.centroid))
    z=' Z' if q.is_ring else ''; c=q.coords[:-1] if q.is_ring else q.coords
    add(a,'<path id="shelf-%d" data-layer="decorations" class="rm-s-water_edge" d="M%s%s"/>'%(j+1,pts(c),z))
t=open('decor.svg').read()
for a,x in out.items():
    t=re.sub(r'(<g id="%s"[^>]*>\n)'%a,lambda m:m.group(1)+'\n'.join(x)+'\n',t)
open('out/decor.svg','w').write(t)
