import json,re,sys,math,numpy as np
from shapely.geometry import shape,box,Polygon,LineString,Point,MultiLineString
from shapely.ops import unary_union,linemerge
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
from scipy.ndimage import distance_transform_edt
def polys(g): return [p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon' and p.area>0]
def lines(g):
    if g.is_empty: return []
    L=[x for x in getattr(g,'geoms',[g]) if x.geom_type=='LineString']
    if len(L)>1:
        m=linemerge(L); L=list(getattr(m,'geoms',[m]))
    return L
d=json.load(open('walkable.geojson'))
F={f['properties']['piece']:shape(f['geometry']).buffer(0) for f in d['features']}
U=unary_union(list(F.values())).buffer(1.2).buffer(-1.2)
# heights through measure.py, so that its decoding is used
# --- holes: pools (stay out of the floor) and trunks (walls)
holes=[Polygon(r) for p in polys(U) for r in p.interiors]
POOLBOX=[box(1322,870,1334,888),box(1334,870,1360,890),box(1358,868,1390,886),box(1380,842,1402,860),box(1390,842,1440,892),box(1476,962,1494,986),
 box(706,1380,764,1420),box(702,1424,736,1462),box(804,1408,858,1438),box(802,1442,828,1464)]
pools=[];trunks=[]
for h in holes:
    if h.area<14: continue
    if any(b.buffer(3).contains(h) for b in POOLBOX): pools.append(h)
    elif h.area<400 and h.area>=22: trunks.append(h)
for q in ([(1412,854),(1422,849),(1432,846),(1437,850),(1437,886),(1428,888),(1410,884),(1393,888),(1392,881),(1408,879),(1413,874)],
          [(712,1429),(724,1427),(732,1434),(731,1446),(724,1457),(712,1458),(708,1450),(709,1438)]):
    q=Polygon(q)
    if not any(q.intersection(h).area>.5*q.area for h in pools): pools.append(q)
V=unary_union([U]+[p.buffer(.3) for p in pools]+[t.buffer(.3) for t in trunks]+[h.buffer(.3) for h in holes if h.area<22])
def cl(g,r=1.5): return g.buffer(r,join_style=2).buffer(-r,join_style=2)
V=cl(V)
r=5
O=[g for g in polys(V.buffer(-r).buffer(r*1.15).intersection(V)) if g.area>150]
rest=[g for g in polys(V.difference(unary_union(O).buffer(.3))) if g.area>12]
T=[]
for g in rest:
    if g.area>118: T.append(g)
    else: O.append(g.buffer(.6))   # small nooks and links go back to their ground
O=polys(unary_union(O).intersection(V))
O=[o for o in O if o.area>150]
print('open',len(O),'tunnels',len(T),'pools',len(pools),'trunks',len(trunks))
for t in T: print('  T',[round(v) for v in t.bounds],round(t.area))
def rd(c): return (int(round(c[0])),int(round(c[1])))
def simp(p,tol):
    # smooth out nooks, then simplify, whole px, no holes
    q=Polygon(p.exterior).buffer(1.8).buffer(-3.6).buffer(1.8)
    q=max(polys(q),key=lambda x:x.area) if polys(q) else p
    q=q.simplify(tol)
    c=[]
    for v in q.exterior.coords:
        v=rd(v)
        if not c or c[-1]!=v:c.append(v)
    return Polygon(c).buffer(0)
def simh(p,tol):
    q=simp(p,tol);
    for h in p.interiors:
        h=Polygon(h)
        if h.area>250:q=q.difference(simp(h,tol))
    return q
Os=[simh(o,1.3) for o in O]
# exit to Kazham: past the zone line the ground is only a way on
KZ=box(860,560,1010,662)
ctx=[]
Os=[max(polys(o.difference(KZ)),key=lambda x:x.area) if o.intersects(KZ) else o for o in Os]
for g in polys(simp(max(O,key=lambda o:o.intersection(KZ).area),1.3).intersection(box(860,606,916,662))): ctx.append((g,'rm-f-floor_field'))
OU=unary_union(Os)
# exits of the covered ways: where they are cut
LINES={'x0':576,'yho':1184}
def cutT(t):
    x0,y0,x1,y1=t.bounds
    if x0<540: return t.intersection(box(576,0,2048,2048)),t.intersection(box(0,0,576,2048)),576,'w'
    if x1>1195 and x1<1240 and y0>970: return t.intersection(box(0,0,1177 if y0>1430 else 1184,2048)),t.intersection(box(1177 if y0>1430 else 1184,0,2048,2048)),1177 if y0>1430 else 1184,'e'
    if y0<690 and x1>1400: return t.intersection(box(0,704,2048,2048)),t.intersection(box(0,0,2048,704)),704,'n'
    return t,None,None,None
tun=[]
for t in T:
    k,c,at,dr=cutT(t)
    if c is not None and not c.is_empty:
        c=max(polys(c),key=lambda x:x.area)
        if dr=='e' and c.bounds[2]-at<34:
            ys=[p[1] for p in c.exterior.coords if abs(p[0]-at)<.6]; y0,y1=min(ys),max(ys)
            c=Polygon([(at,y0),(at+36,y0),(at+36,y1),(at,y1)])
        else: c=c.simplify(1)
        ctx.append((Polygon([rd(p) for p in c.exterior.coords]),'rm-f-paper'))
    tun.append((max(polys(k),key=lambda x:x.area),at,dr))
print('ctx',[[round(v) for v in c.bounds] for c,_ in ctx])
CLOSED=[(624,1069),(979,1421),(977,880),(1030,786),(970,1166),(1149,911),(818,1114)]
closed=unary_union([Point(p).buffer(9) for p in CLOSED])
out={}
def add(g,x): out.setdefault(g,[]).append(x)
def path(ls,closedring=False):
    c=[]
    for v in ls:
        v=rd(v)
        if not c or c[-1]!=v:c.append(v)
    if closedring and c[0]==c[-1]: c=c[:-1]
    return 'M'+' L'.join(f'{x},{y}' for x,y in c)+(' Z' if closedring else '')
n={'wall':0,'floor':0,'ledge':0}
def nid(k): n[k]+=1; return f'{k}-{n[k]}'
def wall(g,ls,cls='rm-s-wall',layer='walls',kind='wall',ring=False,extra=''):
    add(g,f'<path id="{nid(kind)}" class="{cls}" data-layer="{layer}"{extra} d="{path(ls,ring)}"/>')
def floor(g,p,cls='rm-f-floor_field',layer='floor-L0',extra=''):
    s=' '.join(path(q.coords,True) for q in [p.exterior]+list(p.interiors))
    add(g,f'<path id="{nid("floor")}" class="{cls}" data-layer="{layer}" fill-rule="evenodd"{extra} d="{s}"/>')
NAMES=[((900,760),'kazham-valley','Valley south of Kazham'),((990,920),'glade-h7','Glade in H-7'),((1190,740),'glade-i6','Glade in I-6'),((600,1100),'west-valley','West valley'),((800,1390),'south-valley','South valley'),((1400,930),'gemini-falls','Gemini Falls'),((1125,880),'maze-i7','Maze, I-7'),((1072,1010),'maze-i8','Maze, I-8'),((660,930),'maze-e7','Maze, E-7'),((845,935),'maze-f7','Maze, F-7'),((1060,1460),'maze-h11','Maze, H-11'),((850,1090),'maze-centre','Maze, G-8 to H-10')]
gname={};names=[]
for i,o in enumerate(Os):
    b=min(NAMES,key=lambda q:o.distance(Point(q[0])))
    k=b[1];t=b[2]
    j=2
    while k in [x[0] for x in names]: k=f'{b[1]}-{j}';j+=1
    names.append((k,t));gname[i]=k
    print('area',k,[round(v) for v in o.bounds],round(o.area))
def gof(p):
    i=min(range(len(Os)),key=lambda i:Os[i].distance(p));return gname[i]
# covered ways: under the open ground's fill at their mouths
CW='covered-ways'
Tall=unary_union([t for t,_,_ in tun])
mouth=[]
wallends=[]
for t,at,dr in tun:
    m=t.buffer(1.6).intersection(OU.boundary)
    for l in lines(m) :
        pass
    mouth.append(t.buffer(.8).intersection(OU.boundary.buffer(2.2)).difference(closed))
M=unary_union([m.buffer(.6) for m in mouth])
ends=[]
wl=[]
for i,o in enumerate(Os):
    p=pools
    rings=[o.exterior]+list(o.interiors)
    fl=o
    for h in pools:
        if o.intersection(h).area>.3*h.area: fl=fl.difference(simp(h,1.0) if h.area<900 else simp(h,1.2))
    fl=max(polys(fl),key=lambda x:x.area)
    floor(gname[i],fl)
    for rr in rings:
        b=LineString(rr.coords).difference(M)
        if o.bounds[1]>600 and abs(o.bounds[1]-662)<1: b=b.difference(box(860,655,1010,662.5).intersection(box(860,661.5,1010,662.5)))
        for l in lines(b):
            if l.length<5: continue
            wl.append((gname[i],[rd(c) for c in l.coords],l.is_ring))
            if not l.is_ring: ends+= [rd(l.coords[0]),rd(l.coords[-1])]
for g,c,ring in wl: wall(g,c,ring=ring)
# trunks
for h in trunks:
    if not OU.buffer(-1).intersects(h) or box(834,1090,849,1107).contains(h.centroid) or box(975,1086,988,1098).contains(h.centroid): continue
    s=simp(h,1.2)
    if OU.contains(s.buffer(1)) and s.area>=18: wall(gof(h.centroid),s.exterior.coords,ring=True)
def near(p,es,mx=7):
    e=min(es,key=lambda e:math.dist(p,e));return e if math.dist(p,e)<=mx else None
und=[]
for t,at,dr in tun:
    s=Polygon(t.exterior,[h for h in t.interiors if Polygon(h).area>100]).simplify(1.3)
    if s.geom_type!='Polygon': s=max(polys(s),key=lambda x:x.area)
    s=Polygon([rd(c) for c in s.exterior.coords],[[rd(c) for c in h.coords] for h in s.interiors]).buffer(0)
    f=unary_union([s,s.buffer(4).intersection(OU).intersection(t.buffer(4)),t.buffer(.5).intersection(OU.boundary.buffer(4))])
    f=max(polys(f),key=lambda x:x.area)
    floor(CW,Polygon(f.exterior,[h for h in f.interiors if Polygon(h).area>60]).simplify(.6),'rm-f-paper')
    b=s.boundary.difference(OU.buffer(.9)).difference(OU.buffer(3.2).intersection(closed))
    if dr in('e','w'): b=b.difference(box(at-.7,0,at+.7,2048))
    if dr=='n': b=b.difference(box(0,at-.7,2048,at+.7))
    for l in lines(b):
        if l.length<6: continue
        c=[rd(v) for v in l.coords]
        if not l.is_ring:
            for k in (0,-1):
                e=near(c[k],ends)
                if e: c[k]=e
        wall(CW,c,'rm-s-trail')
# tunnels under the open ground: the ground over them, and their dashed sides
ROOF={'west-valley':[2,9,11],'south-valley':[4,14],'glade-h7':[7],'kazham-valley':[8,12],'maze-centre':[10],'gemini-falls':[13]}
OPEN=[box(643,1156,652,1181),box(938,1362,950,1373),box(998,1158,1004,1174),box(964,1158,972,1175),box(740,1320,760,1330),box(748,1303,760,1308.5),box(1366,936,1372.5,949),box(1385,945,1392,955)]
for g,ps in ROOF.items():
    u=unary_union([F[k].buffer(1.5) for k in ps]).buffer(-1.3)
    for q in polys(u):
        q=Polygon(q.exterior).simplify(1.2)
        q=Polygon([rd(c) for c in q.exterior.coords]).buffer(0)
        q=max(polys(q),key=lambda x:x.area)
        q=max(polys(q.intersection(OU)),key=lambda x:x.area)
        floor(g,q,layer='floor-L1')
        b=q.exterior.difference(unary_union(OPEN)).difference(Tall.buffer(1.5)).difference(OU.boundary.buffer(1))
        for l in lines(b):
            if l.length>6: wall(g,l.coords,'rm-s-trail')
exec(open('scratch/hand.py').read())
svg=open('drawing.svg').read()
order=[CW]+[k for k in out if k!=CW]
titles=dict(names);titles[CW]='Covered ways';titles['ways-on']='Ways past the exits';titles['maze-corner']='Maze corner nobody reaches'
for p,c in ctx: floor('ways-on',p,c,'context')
order=[CW,'ways-on']+[k for k in out if k not in(CW,'ways-on')]
def rank(x):
    m=re.search(r'data-layer="([^"]+)"',x).group(1);return {'floor-L0':0,'floor-L1':1,'context':0}.get(m,2)
body=''.join(f'<g id="{k}" data-name="{titles[k]}">\n'+'\n'.join(sorted(out[k],key=rank))+'\n</g>\n' for k in order)
open('out/drawing.svg','w').write(svg.replace('</svg>',body+'</svg>'))
print(n)
