import sys,pickle;sys.path.insert(0,'.');sys.path.insert(0,'scratch')
import numpy as np, scipy.ndimage as nd, shapely
from shapely import geometry as G, ops
import measure as m
def disk(r):
    y,x=np.mgrid[-r:r+1,-r:r+1];return x*x+y*y<=r*r
def op(a,r): e=nd.distance_transform_edt(a)>r;return nd.distance_transform_edt(~e)<=r
def cl(a,r): e=nd.distance_transform_edt(~a)>r;return ~(nd.distance_transform_edt(~e)<=r)
B=(740,720,1620,1330)
f,k,o=m.heights('islands',*B)
H,W=f.shape
U=(np.arange(W)+.5)/k+o[0];V=(np.arange(H)+.5)/k+o[1]
UU,VV=np.meshgrid(U,V)
def box(a,b,c,d): return (UU>a)&(UU<c)&(VV>b)&(VV<d)
ok=np.isfinite(f)
def ground(lo,hi): return ok&(f>=lo)&(f<hi)
yel=op(ground(-5,3.5),2)
lab,_=nd.label(yel)
def at(u,v): return lab==lab[int((v-o[1])*k),int((u-o[0])*k)]
deep=box(1040,1095,1145,1207)|box(1315,1092,1375,1148)
rim=ground(-22,3.5)&~(deep&(f<-5))
def grow(p):
    q=nd.binary_dilation(p,disk(1),iterations=int(13*k),mask=rim)
    q=op(cl(q|p,6),10)
    return nd.gaussian_filter(q.astype(float),1.3*k)>.5
def polys(mask,tol=1.1,hole=60,area=80):
    g=m.mask_polygon(mask,k,o);out=[]
    for p in getattr(g,'geoms',[g]):
        if p.area<area: continue
        p=p.simplify(.4).simplify(tol)
        q=G.Polygon([(round(x),round(y)) for x,y in p.exterior.coords],[[(round(x),round(y)) for x,y in r.coords] for r in p.interiors if G.Polygon(r).area>hole])
        out.append(q)
    return sorted(out,key=lambda p:-p.area)
def d(pts,close=False):
    pts=[(int(round(x)),int(round(y))) for x,y in pts]
    q=[pts[0]]+[b for a,b in zip(pts,pts[1:]) if a!=b]
    if close and q[0]==q[-1]: q=q[:-1]
    return 'M'+' L'.join(f'{x},{y}' for x,y in q)+(' Z' if close else '')
groups={}
cnt={}
def add(area,layer,cls,dd,**kw):
    s={'floor-L0':'floor','walls':'wall'}[layer];cnt[s]=cnt.get(s,0)+1
    ex=''.join(f' data-{a}="{b}"' for a,b in kw.items())
    fr=' fill-rule="evenodd"' if layer=='floor-L0' else ''
    groups.setdefault(area,[]).append(f'<path id="{s}-{cnt[s]}" class="{cls}" data-layer="{layer}"{ex} d="{dd}"/>')
def piece(area,p,pit=()):
    add(area,'floor-L0','rm-f-floor_field',' '.join(d(r.coords,True) for r in (p.exterior,*p.interiors)))
    add(area,'walls','rm-s-wall',d(p.exterior.coords,True))
    for r in p.interiors:
        c=G.Polygon(r)
        if any(c.contains(G.Point(q)) for q in pit): 
            inner=polys(op(ok&(f>-15)&box(1325,1098,1366,1142)&~nd.binary_dilation(MAIN,disk(8)),6),1)[0]
            print('pit',c.bounds,'pillar',inner.bounds)
            add(area,'walls','rm-s-wall',d(r.coords,True)+' '+d(inner.exterior.coords,True),pit=1)
        else: add(area,'walls','rm-s-wall',d(r.coords,True))
land={'central-land-north-west':(900,900),'central-land-west':(870,1000),'central-land-south-west':(1010,1160),'central-land-north':(1140,1040),'central-land-east':(1420,1150)}
MAIN=grow(at(1420,1150))
all_=[]
for n,pt in land.items():
    p=polys(grow(at(*pt)))[0];all_.append(p)
    print(n,[round(x) for x in p.bounds],'pts',len(p.exterior.coords),'holes',[[round(x) for x in G.Polygon(r).bounds] for r in p.interiors])
    piece(n,p,pit=[(1345,1105),(1345,1118)] if n.endswith('east') else ())
A='central-land-heights'
floor=ops.unary_union([p.buffer(0) for p in all_])
def upper(level,near=None,bx=None,cut=5,minlen=14):
    a=nd.gaussian_filter((ok&(f>level)).astype(float),1.6*k)>.5
    if bx: a&=box(*bx)
    nod=~ok
    nodp=ops.unary_union([p.buffer(0) for p in polys(nod,1,area=5)]).buffer(cut) if nod.any() else G.Polygon()
    ls=[]
    for p in polys(a,1.2,area=150):
        for r in (p.exterior,*p.interiors):
            l=G.LineString(r.coords)
            l=l.difference(nodp)
            if near: l=l.intersection(near)
            if l.is_empty: continue
            if l.geom_type!='LineString':
                l=ops.linemerge([x for x in l.geoms if x.geom_type=='LineString'])
            ls+= [x for x in getattr(l,'geoms',[l]) if x.length>minlen]
    return ls
def pale(l): add(A,'walls','rm-s-wall',l if isinstance(l,str) else d(l.coords,l.is_ring),unreached=1)
RIM=floor.buffer(17).difference(floor.buffer(3.2))
if '--norim' not in sys.argv:
    ls=upper(12,near=RIM,minlen=30)
    ls=ops.linemerge([G.LineString([(round(x),round(y)) for x,y in l.coords]) for l in ls])
    for l in getattr(ls,'geoms',[ls]): pale(l)
for l in upper(24,bx=(960,845,1088,985)): pale(l)
for l in upper(24,bx=(1380,870,1465,952)): pale(l)
for l in upper(24,bx=(935,1065,990,1115)): pale(l)
pale('M1096,932 L1100,948 L1095,976 L1130,979 L1165,975 L1205,979 L1258,977 L1261,1006 L1300,1010 L1352,1008 L1362,1002 L1360,965 L1362,944')
for n,pt in (('g6',(900,770)),('l7',(1550,900))):
    p=polys(grow(at(*pt)))[0];print(n,p.bounds)
    lim=box(820,739,1000,860) if n=='g6' else None
    l=G.LineString(p.exterior.coords)
    if n=='g6': G6=p
    if n=='g6': l=l.intersection(G.box(820,739,1000,860))
    if n=='l7': l=l.intersection(G.box(1500,892,1620,1000))
    if l.geom_type!='LineString': l=ops.linemerge([x for x in l.geoms if x.geom_type=='LineString'])
    for x in getattr(l,'geoms',[l]):
        if x.length>14: pale(x)
low={'K10a':((1340,1250),-8,14),'K10b':((1385,1260),-24,2)}
for n,(pt,lo,hi) in low.items():
    c=(int((pt[1]-o[1])*k),int((pt[0]-o[0])*k)); hh=f[c]
    a=op(ok&(f>lo)&(f<hi)&(box(1290,1188,1364,1275) if n=='K10a' else box(1361,1228,1405,1305)),8)
    l,_=nd.label(a);a=l==l[c]
    p=polys(nd.gaussian_filter(a.astype(float),1.3*k)>.5)[0];print(n,round(hh,1),p.bounds)
    pale(p.exterior)
def link(p,q,strong=True):
    x,y=ops.nearest_points(p,q);l=G.LineString([x,y]);print('link',l.wkt)
    if l.length<1: return
    (add(A,'walls','rm-s-wall',d(l.coords)) if strong else pale(l))
link(all_[0],all_[1]); link(all_[1],all_[2]); link(all_[0],G6,False)
pale('M1080,1102 L1073,1106 L1069,1112')
pale('M1095,1103 L1104,1108 L1105,1131 L1115,1135 L1128,1135 L1134,1141 L1138,1145')
pale('M1041,1191 L1052,1197 L1070,1199 L1085,1199 L1097,1194 L1104,1190')
pale('M1488,981 L1497,974 L1514,973 L1519,956 L1524,943')
isl=pickle.load(open('scratch/isl.pkl','rb'))
for n,p in isl.items():
    p=G.Polygon([(round(x),round(y)) for x,y in p.exterior.coords])
    if n=='F-10':
        import json
        wk=json.load(open('walkable.geojson'));best=None
        for ft in wk['features']:
            g=shapely.geometry.shape(ft['geometry'])
            for q in getattr(g,'geoms',[g]):
                for r in getattr(q,'interiors',[]):
                    c=G.Polygon(r)
                    if c.contains(G.Point(751,1279)) and c.area<5000 and (best is None or c.area>best.area): best=c
        print('mound',best and best.bounds)
        fm,km,om=m.heights('islands',700,1240,802,1320)
        mm=np.isfinite(fm)&(fm>-17.6);ll,_=nd.label(nd.binary_fill_holes(op(mm,6)))
        mm=ll==ll[int((1279-om[1])*km),int((751-om[0])*km)]
        b=max(m.mask_polygon(nd.gaussian_filter(mm.astype(float),1.3*km)>.5,km,om).simplify(1.2).buffer(0).geoms if False else [m.mask_polygon(nd.gaussian_filter(mm.astype(float),1.3*km)>.5,km,om).simplify(1.2)],key=lambda q:q.area)
        print('mound foot',b.geom_type,b.bounds)
        p=G.Polygon(p.exterior.coords,[[(round(x),round(y)) for x,y in b.exterior.coords]])
    piece('island-'+n.lower(),p)
src=open('drawing.svg').read();h=src[:src.index('</defs>')+7]
body=''
for g,els in groups.items():
    body+=f'\n<g id="{g}" data-name="{g.replace("-"," ").capitalize() if not g.startswith("island") else "Island "+g[7:].upper()}">\n'+'\n'.join(els)+'\n</g>'
open('out/drawing.svg','w').write(h+body+'\n</svg>\n');print(cnt)
