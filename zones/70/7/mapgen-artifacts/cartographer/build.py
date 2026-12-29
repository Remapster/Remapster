import json,re,math,shapely
from shapely import wkt
from shapely.geometry import Polygon,LineString,box,Point,MultiLineString
from shapely.ops import unary_union,linemerge,snap
d=json.load(open('scratch/raw.json'))
G=dict(grid_size=1)
rnd=lambda g: shapely.set_precision(g,1)
R=rnd(wkt.loads(d['R'])); P=[wkt.loads(p) for p in d['pits']]
tower=lambda x:Polygon([(x-11,1225),(x-11,1235),(x-6,1242),(x+6,1242),(x+11,1235),(x+11,1225)])
bld=unary_union([box(736,1150,1024,1232),box(736,1150,748,1242),box(1012,1150,1024,1242),tower(832),tower(928)])
stand=box(731,1307,1029,1430)
# fill the ground right up to the two buildings
R=R.union(box(728,1243,1032,1312),**G).difference(unary_union([box(724,1200,736,1238),box(1024,1200,1037,1238)]),**G)
R=R.difference(bld,**G).difference(stand,**G)
if R.geom_type!='Polygon': R=max(R.geoms,key=lambda g:g.area)
R=Polygon(R.exterior,[i for i in R.interiors if Polygon(i).area>20000]); print('holes',len(R.interiors))
big=lambda g:max(g.geoms,key=lambda q:q.area) if hasattr(g,'geoms') else g
pits=[]
for p in P:
    p=big(p.intersection(R,**G)); rest=R.difference(p,**G)
    core=big(rest.buffer(-6)).buffer(6.5)
    sl=[s for s in getattr(rest.difference(core),'geoms',[rest.difference(core)]) if s.area>15 and s.distance(p)<1]
    p=big(unary_union([p]+[s.buffer(.6) for s in sl]).intersection(R)); p=rnd(Polygon(p.exterior).simplify(1.2))
    p=rnd(big(p.intersection(R,**G))); pits.append(Polygon(p.exterior))
W=[(1249,870),(1249,935)]; E=[(1531,985),(1570,954)]
cut=unary_union([LineString(W),LineString(E)])
parts=shapely.ops.split(shapely.ops.split(R,LineString(W)) .geoms[0],LineString(E)).geoms if 0 else None
from shapely.ops import polygonize
parts=[q for q in polygonize(unary_union([R.boundary,LineString(W),LineString(E)])) if R.buffer(1).contains(q)]
tun=[q for q in parts if q.contains(Point(1400,905))][0]
main=[q for q in parts if q is not tun and q.area>500]
tun=rnd(tun); print('main parts',[q.area for q in main])
br=box(687,1219,708,1338); ab=[box(687,1190,708,1256),box(687,1303,708,1350)]
def path(g):
    out=''
    for q in getattr(g,'geoms',[g]):
        if q.geom_type!='Polygon':continue
        for r in [q.exterior,*q.interiors]:
            c=[(round(x),round(y)) for x,y in r.coords[:-1]]
            out+='M'+' L'.join(f'{x},{y}' for x,y in c)+' Z '
    return out.strip()
def lines(g):
    g=linemerge(g) if g.geom_type=='MultiLineString' else g
    return [l for l in getattr(g,'geoms',[g]) if l.geom_type=='LineString' and l.length>3]
def ld(l): 
    c=[];[c.append(p) for p in ((round(x),round(y)) for x,y in l.coords) if not c or c[-1]!=p]
    return 'M'+' L'.join(f'{x},{y}' for x,y in c)
n={};area={}
def put(ar,kind,layer,cls,dd,**k):
    n[kind]=n.get(kind,0)+1
    x=''.join(f' {a.replace("_","-")}="{v}"' for a,v in k.items())
    area.setdefault(ar,[]).append(f'<path id="{kind if "-t" in kind else kind+"-"+str(n[kind])}" data-layer="{layer}" class="{cls}"{x} d="{dd}"/>')
F,B,N='rm-f-floor_field','rm-f-floor_built','rm-s-wall'; BW='rm-s-wall_built'
for q in main:
    f=rnd(q)
    for p in pits+ab: f=f.difference(p,**G)
    f=[s for s in getattr(f,'geoms',[f]) if s.area>60]
    for s in f: put('circuit','floor','floor-L0',F,path(s))
put('tunnel','floor','floor-L0','rm-f-paper',path(tun))
rb=tun.boundary
side=rb.difference(unary_union([LineString(W),LineString(E)]).buffer(.1))
for l in lines(side): put('tunnel','wall','walls','rm-s-trail',ld(l.simplify(3)))
# walls of the circuit: its outline without tunnel, buildings, pits and the bridge
rest=R.boundary.difference(tun.buffer(.3)).difference(br.buffer(.01))
for p in pits: rest=rest.difference(p.exterior.buffer(.8))
bl=unary_union([bld,stand]).buffer(1.2)
nat=rest.difference(bl); blt=rest.intersection(bl)
def close(ls,targets):  # exact ends: pull to the nearest drawn vertex
    return ls
for l in lines(nat): put('circuit','wall','walls',N,ld(l))
for l in lines(blt):
    if l.length>8 and l.bounds[3]<1260: put('circuit','wall','walls',BW,ld(l))
for p in pits: put('circuit','wall','walls',N,path(p),data_hole=1)
put('circuit','ledge-t9c82f','walls',N,'M434,904 L416,899 L404,890 L396,875 L379,873')
put('circuit','ledge-te6cb7','walls',N,'M597,768 L605,772 L607,786 L604,797 L596,813')
# bridge
put('bridge','floor','floor-L1',B,path(br))
put('bridge','wall','walls',BW,'M687,1219 L687,1338 L708,1338 L708,1219 Z')
for y in (1256,1303): put('bridge','wall','walls-hidden',BW,f'M687,{y} L708,{y}')
# grandstand
X=[round(57.6*i) for i in range(5)]
def bx(o): return [(741+o,1410),(741+o,1336),(746+o,1336),(751+o,1331),(779+o,1331),(784+o,1336),(789+o,1336),(789+o,1410),(784+o,1410),(784+o,1421),(746+o,1421),(746+o,1410)]
boxes=[Polygon(bx(o)) for o in X]
links=[]
for i in range(4):
    y=(1397,1405) if i%2==0 else (1385,1393)
    links.append((789+X[i],741+X[i+1],*y))
solid=unary_union([box(789+X[i],1326,741+X[i+1],1430) for i in range(4)]+[box(720,1328,741,1430),box(789+X[4],1328,1040,1430)])
ter=box(731,1307,1029,1337).difference(unary_union(boxes+[solid]),**G)
ter=big(ter)
put('grandstand','floor','floor-L1',B,path(ter))
put('grandstand','floor','floor-L2',B,path(unary_union(boxes+[box(a,c,b,e) for a,b,c,e in links])))
put('grandstand','wall','walls',BW,f'M741,1328 L731,1328 L731,1307 L1029,1307 L1029,1328 L{789+X[4]},1328')
for i in range(4):
    a,b=789+X[i],741+X[i+1]; put('grandstand','wall','walls',BW,f'M{a},1336 L{a},1326 L{b},1326 L{b},1336')
put('grandstand','wall','walls',BW,'M741,1328 L741,1336'); put('grandstand','wall','walls',BW,f'M{789+X[4]},1328 L{789+X[4]},1336')
for i,o in enumerate(X):
    put('grandstand','ledge','walls',BW,ld(LineString(bx(o)[1:7])))
    L=links[i-1] if i else None; Rr=links[i] if i<4 else None
    c=bx(o)
    left=[(741+o,1336),(741+o,1410),(746+o,1410),(746+o,1421),(760+o,1421)]
    right=[(789+o,1336),(789+o,1410),(784+o,1410),(784+o,1421),(770+o,1421)]
    for pts,k,xx in ((left,L,741+o),(right,Rr,789+o)):
        g=LineString(pts)
        if k: g=g.difference(box(xx-1,k[2],xx+1,k[3]))
        for l in getattr(g,'geoms',[g]): put('grandstand','wall','walls',BW,ld(l))
    put('grandstand','wall','walls',BW,f'M{746+o},1411 L{761+o},1411'); put('grandstand','wall','walls',BW,f'M{769+o},1411 L{784+o},1411')
    put('grandstand','floor','context',B,f'M{760+o},1421 L{770+o},1421 L{770+o},1467 L{760+o},1467 Z')
for a,b,c,e in links:
    for y in (c,e): put('grandstand','wall','walls',BW,f'M{a},{y} L{b},{y}')
# lake: land on the far side, the island
put('lake','wall','walls',N,LAKE_N:='M482,595 L486,610 L508,625 L515,638 L535,645 L548,645 L563,628 L572,627 L587,634 L599,651 L602,662')
put('lake','wall','walls',N,'M318,961 L309,987 L300,1003 L287,1021')
isl='M399,641 L404,648 L417,647 L427,636 L440,637 L446,631 L446,624 L437,616 L422,614 L411,607 L401,608 L397,618 Z'
put('lake','floor','floor-L0',F,isl); put('lake','wall','walls',N,isl,data_unreached=1)
names=dict(circuit='Circuit',tunnel='Tunnel',bridge='Bridge',grandstand='Grandstand',lake='Lake')
s=open('drawing.svg').read()
body='\n'.join(f'<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(v)+'\n</g>' for k,v in ((k,area[k]) for k in names))
s=s.replace('</defs>','</defs>\n'+body,1)
open('out/drawing.svg','w').write(s)
print({k:len(v) for k,v in area.items()})
print('tun',tun.bounds,tun.area,'R',R.area,R.bounds,[(q.bounds,round(q.area)) for q in parts])
