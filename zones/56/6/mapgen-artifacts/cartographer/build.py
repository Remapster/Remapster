"""Builds out/drawing.svg for 56/6 from the height maps; hand-set shapes are listed below."""
import sys, re; sys.path.insert(0,'.')
import numpy as np, measure, shapely
from scipy import ndimage as nd
from shapely.geometry import Polygon, MultiPolygon, LineString, Point, box
from shapely.ops import unary_union, linemerge
X0,Y0,X1,Y1=700,765,1170,1350
F,k,o=measure.floor_heights('ground',X0,Y0,X1,Y1)[:3]
def polys(mask):
    out=[]
    m=mask.astype(int)
    for r in range(m.shape[0]):
        d=np.diff(np.concatenate([[0],m[r],[0]])); a=np.where(d==1)[0]; b=np.where(d==-1)[0]
        out+= [box(o[0]+p/k,o[1]+r/k,o[0]+q/k,o[1]+(r+1)/k) for p,q in zip(a,b)]
    return unary_union(out)
def parts(g): return [p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon' and p.area>0]
def rnd(g): return shapely.set_precision(g,1)
def smooth(g,r,tol): return g.buffer(r).buffer(-2*r).buffer(r).simplify(tol)
seen=~np.isnan(F)
land=polys(seen).intersection(box(X0,Y0,1152,Y1))
land=max(parts(smooth(land,1.2,1.0)),key=lambda p:p.area) if len(parts(smooth(land,1.2,1.0)))==1 else smooth(land,1.2,1.0)
pieces=[p for p in parts(land) if p.area>60]
outer=[]; holes=[]
for p in pieces:
    outer.append(Polygon(p.exterior)); holes+=[Polygon(h) for h in p.interiors if Polygon(h).area>22]
print('pieces',[(round(p.area),p.bounds) for p in outer]); print('holes',[(round(p.area),[round(v) for v in p.bounds]) for p in holes])
outer=rnd(unary_union(outer)); holes=[rnd(h) for h in holes]
# straight cuts at the passages
outer=rnd(outer.union(box(858,832,871,836)).union(box(1018,793,1024,807)).union(Polygon([(1149,973),(1158,973),(1158,1005),(1149,1011)])))
# the recesses behind the two gates' posts are rock
POSTS=[Polygon([(821,974),(821,980),(825,985),(836,985),(836,974)]),box(820,999,837,1008),box(975,1087,986,1102),box(1000,1087,1008,1098)]
for b in POSTS:
    hit=[i for i,h in enumerate(holes) if h.intersects(b) and h.area>1000]
    if hit: holes[hit[0]]=Polygon(max(parts(rnd(holes[hit[0]].union(b).buffer(1).buffer(-1))),key=lambda p:p.area).exterior).simplify(.8)
    else: outer=max(parts(rnd(outer.difference(b))),key=lambda p:p.area)
holes=[rnd(h) for h in holes]
# rocks on the cavern floor (hand-set from the heights)
rock=lambda s: Polygon([tuple(map(int,q.split(','))) for q in s.split()])
ROCKS=[rock('874,887 879,884 886,886 890,889 892,894 890,900 885,908 880,907 873,902 871,895'),
       rock('923,1024 929,1022 935,1023 939,1028 941,1035 936,1041 929,1043 922,1041 919,1036 920,1029')]
EASTROCK=rock('1138,994 1143,990 1149,990 1155,994 1157,1001 1153,1007 1146,1008 1138,1005 1136,999')
# outcrops in the three spiral chambers with the ledge from each to the wall
CROPS=[(rock('928,794 940,794 942,800 940,806 935,806 934,803 929,800'),[(935,806),(934,814),(933,826)]),
       (rock('794,1043 805,1042 806,1049 801,1052 799,1056 794,1056'),[(806,1049),(814,1050),(826,1052)]),
       (rock('872,1243 877,1244 878,1254 867,1254 865,1250 871,1248'),[(872,1243),(872,1235),(869,1222)])]
B1=box(891,937,901,985); B2=box(1001,1019,1049,1028)
# pools: under 1 yalm, with the wrecks in them filled and the parts under the bridges joined
low=nd.binary_closing(np.where(seen,F,99)<1.0,iterations=2)
pool=polys(low).intersection(box(X0,Y0,1152,1062))
pool=pool.union(rock('891,952 892,948 900,957 900,974 892,962')).union(rock('1010,1019 1027,1019 1043,1028 1023,1029'))
for r in ROCKS+[EASTROCK]: pool=pool.difference(r.buffer(1.5))
pool=smooth(pool,1.6,1.1)
pool=[Polygon(p.exterior) for p in parts(pool) if p.area>90]
pool=rnd(unary_union(pool).intersection(outer))
print('pools',[(round(p.area),[round(v) for v in p.bounds]) for p in parts(pool)])
# plateaus over 11.5 yalms in the cavern
G=np.where(seen,F,0); hi=polys(G>11.5).intersection(box(840,835,1090,1083)).difference(B1).difference(B2)
hi=smooth(hi,1.8,1.1); hi=[Polygon(p.exterior) for p in parts(hi) if p.area>500 and p.bounds[3]>900]
print('plateaus',[(round(p.area),[round(v) for v in p.bounds]) for p in hi])
ring=unary_union([outer.boundary]+[h.boundary for h in holes])
cliffs=[]
frame=box(842,840,1088,1081).boundary.buffer(4)
for p in hi:
    l=rnd(p).boundary.difference(ring.buffer(4.5))
    l=linemerge(l) if l.geom_type!='LineString' else l
    for s in getattr(l,'geoms',[l]):
        if s.length>9 and s.intersection(box(846,890,1086,1080)).length>9: cliffs.append(s)
def onring(pt):
    q=shapely.ops.nearest_points(ring,Point(pt))[0]; return (round(q.x),round(q.y)),q.distance(Point(pt))
C2=[]
for s in cliffs:
    c=[(round(x),round(y)) for x,y in s.coords]
    if c[0]!=c[-1]:
        for e in (0,-1):
            q,d=onring(c[e])
            if d<10: c=[q]+c if e==0 else c+[q]
    C2.append([c[0]]+[b for a,b in zip(c,c[1:]) if a!=b])
for c in C2: print('cliff',len(c),c[0],c[-1])
for c in C2:
    if c[-1]==(941,956): c.append(onring((948,956))[0])
    if c[0]==(941,956): c.insert(0,onring((948,956))[0])
# no slivers of floor: a rock reaches the pool beside it, and a pool the cliff or wall over it
def gap(a,b,r): return a.union(b).buffer(r).buffer(-r).difference(a).difference(b)
ROCKS=[max(parts(rnd(r.union(gap(r,pool,4)).buffer(-.6).buffer(.6).simplify(1))),key=lambda p:p.area) for r in ROCKS]
EASTROCK=max(parts(rnd(EASTROCK.union(gap(EASTROCK,pool,2.5)).simplify(.8))),key=lambda p:p.area)
HI=unary_union([rnd(p) for p in hi]); off=box(1085,1040,1152,1080).difference(outer)
pool=pool.difference(HI)
pool=pool.union(gap(pool,HI,3)).union(gap(pool,off,3).intersection(outer)).difference(unary_union(ROCKS+[EASTROCK]))
pool=rnd(unary_union([Polygon(p.exterior) for p in parts(pool.buffer(-.8).buffer(.8)) if p.area>60]).simplify(.8).intersection(outer))


# ---- lofts: floor over the store chambers, clipped to the rock wall
W=6
def loft(x0,x1,y0,y1,side,stair,top,inner):
    """side w/e: the wall it leans on; stair (y0,y1) or None; top: stair at the top; inner: x of the stair's upper end"""
    a,b=(x0-W,x1) if side=='w' else (x0,x1+W)
    return a,b
LOFTS=[]
for x,y,top,east,west in [(711,846,0,'s','s'),(775,846,0,'n','s'),(711,984,1,'s','s'),(1031,1176,1,'s','s'),(967,1240,1,'s','n'),(903,1304,1,'s','s')]:
    for side,st in (('w',west),('e',east)):
        yy=lambda v: y+v if not top else y+26-v     # v: from the far end (0) to the stair side (26)
        X=(lambda d: x+d) if side=='w' else (lambda d: x+50-d)   # d: from the rock wall inwards
        if st=='s':
            P=[(X(-W),yy(0)),(X(17),yy(0)),(X(17),yy(26)),(X(-W),yy(26))]
            L=[[(X(-W),yy(0)),(X(17),yy(0)),(X(17),yy(19)),(X(7),yy(19))],[(X(-W),yy(26)),(X(17),yy(26))]]
        else:
            P=[(X(-W),yy(0)),(X(17),yy(0)),(X(17),yy(19)),(X(7),yy(19)),(X(7),yy(26)),(X(-W),yy(26))]
            L=[P]
        g=rnd(Polygon(P).intersection(outer)); g=max(parts(g),key=lambda p:p.area)
        ls=[]
        for l in L:
            q=LineString(l).intersection(outer)
            q=max(getattr(q,'geoms',[q]),key=lambda t:t.length)
            ls.append([(round(a),round(b)) for a,b in q.coords])
        LOFTS.append((g,ls))
# ---- write
def d(c,close=False): return 'M'+' L'.join(f'{round(a)},{round(b)}' for a,b in (c[:-1] if close else c))+(' Z' if close else '')
def pd(p): return ' '.join(d(list(r.coords),True) for r in [p.exterior,*p.interiors])
n={'wall':0,'floor':0}
def el(kind,cls,layer,dd,extra=''):
    n[kind]+=1; return f'<path id="{kind}-{n[kind]}" class="{cls}" data-layer="{layer}" d="{dd}"{extra}/>'
def lines(g):
    g=linemerge(g) if g.geom_type=='MultiLineString' else g
    return [list(s.coords) for s in getattr(g,'geoms',[g]) if s.geom_type=='LineString' and s.length>2]
def wall(c,cls='rm-s-wall',layer='walls'): return el('wall',cls,layer,d(c,c[0]==c[-1]))
cut=unary_union([LineString([(850,832),(880,832)]),LineString([(1024,780),(1024,820)]),LineString([(1152,1009),(1152,1100)]),LineString([(1158,973.7),(1158,1004.3)])]).buffer(0.6)
gone=unary_union(ROCKS+[EASTROCK]+[c[0] for c in CROPS])
solid=unary_union(holes+[gone])
floor=rnd(outer.difference(unary_union([solid,pool])))
print('floor',[(round(p.area),p.bounds) for p in parts(floor)])
main=[el('floor','rm-f-floor_field','floor-L0',' '.join(pd(p) for p in parts(floor) if p.area>30))]
main+=[wall(c) for c in lines(outer.boundary.difference(cut))]
main+=[wall(list(h.exterior.coords)) for h in holes]
main+=[wall(list(c[0].exterior.coords)) for c in CROPS]
main+=[wall(c[1][:-1]+[onring(c[1][-1])[0]]) for c in CROPS]
# gates of the two doors: short stubs either side of an 8 px opening
for a,b in [((826,985),(826,988)),((826,996),(826,999)),((986,1094),(988,1094)),((996,1094),(1000,1094))]:
    q=LineString([a,b]).intersection(outer); main.append(wall([a,b],'rm-s-wall_built'))
cav=[wall(list(r.exterior.coords)) for r in ROCKS]
cav+=[wall(c) for c in lines(EASTROCK.boundary)]
BR=[box(892,935,900,986),box(1000,1020,1050,1028)]
under=unary_union(BR)
for c in C2:
    # under a bridge's end the cliff is left open: bridge and plateau are one way
    for s in lines(LineString(c).difference(under)): cav.append(wall(s))
shore=pool.boundary.difference(outer.boundary.buffer(1.6)).difference(unary_union([gone,HI]).buffer(1.6))
for s in lines(shore.difference(under)): cav.append(wall(s))
for s in lines(shore.intersection(under)): cav.append(wall(s,layer='walls-hidden'))
cav+=[el('floor','rm-f-floor_built','floor-L1',pd(b)) for b in BR]
for a,b in [((892,937),(892,985)),((900,937),(900,985)),((1001,1020),(1049,1020)),((1001,1028),(1049,1028))]: cav.append(wall([a,b],'rm-s-wall_built'))
lo=[]
for g,ls in LOFTS:
    lo.append(el('floor','rm-f-floor_built','floor-L1',pd(g))); lo+=[wall(l,'rm-s-wall_built') for l in ls]
# ways past the map's edge
def yat(x,lo_,hi_):
    q=outer.boundary.intersection(LineString([(x,lo_),(x,hi_)])); return q.bounds
e=[p for p in sorted({(round(b[1]),round(b[3])) for b in [s.bounds for s in getattr(floor.boundary.intersection(cut.buffer(-0.3)),'geoms',[floor.boundary])] if b[0]>1150})]
print('east floor edge',e)
print('north',[s.bounds for s in getattr(floor.boundary.intersection(cut),'geoms',[])])
CTX=open('scratch/context.txt').read().split('\n') if __import__('os').path.exists('scratch/context.txt') else []
ctx=[el('floor','rm-f-floor_field','context',c) for c in CTX if c.strip()]
svg=open('drawing.svg').read(); head=svg[:svg.index('</defs>')+7]
G_=lambda i,nm,xs: f'<g id="{i}" data-name="{nm}">\n'+'\n'.join(xs)+'\n</g>\n'
open('out/drawing.svg','w').write(head+'\n'+G_('passages','Passages',ctx)+G_('caves','Caves and tunnels',main)+G_('cavern','Cavern',cav)+G_('store-chambers','Store chambers',lo)+'</svg>\n')
