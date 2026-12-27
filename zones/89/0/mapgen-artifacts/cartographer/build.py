import json,re,sys
from shapely.geometry import *
from shapely.ops import unary_union,linemerge,polygonize
from shapely import node,set_precision
from collections import Counter,defaultdict
def geoms(g): return list(g.geoms) if hasattr(g,'geoms') else [g]
def op(g,r): return g.buffer(-r).buffer(r)
def cl(g,r): return g.buffer(r).buffer(-r)
def P(s): return Polygon([tuple(map(float,p.split(','))) for p in s.split()]).buffer(0)
walk=json.load(open('walkable.geojson'))
W=unary_union([shape(f['geometry']).buffer(0) for f in walk['features'] if f['properties']['piece'] in(0,7,8,9,10,11,12)])
SL=[P("1022,766 1019,762 1008,757 1002,752 996,749 991,747 987,744 980,745 974,750 972,757 974,765 975,772 973,778 966,782 957,782 949,785 944,791 943,798 942,803 937,809 929,813 921,811 913,807 908,803 901,802 900,803 906,806 909,810 908,818 917,819 925,820 933,823 941,820 946,814 948,807 947,800 948,793 953,788 960,786 969,785 975,780 979,773 979,765 982,758 988,754 995,754 1000,756 1006,762 1013,766"),
P("706,1308 712,1304 716,1302 716,1294 721,1291 730,1292 738,1289 746,1290 752,1295 755,1302 755,1310 754,1317 758,1322 766,1325 773,1324 781,1325 788,1330 792,1338 790,1346 785,1351 781,1356 778,1362 775,1370 770,1374 770,1370 772,1362 774,1355 778,1350 782,1345 781,1338 776,1333 768,1329 760,1328 753,1325 749,1320 750,1313 748,1306 743,1301 735,1299 728,1301 722,1304 715,1306 709,1310"),
P("739,1411 742,1417 745,1420 755,1421 756,1428 754,1436 757,1441 760,1447 757,1453 751,1458 743,1460 734,1457 728,1458 724,1463 722,1470 724,1478 722,1486 717,1492 710,1496 703,1494 697,1489 693,1486 686,1482 678,1479 674,1474 675,1472 682,1475 690,1477 697,1481 702,1486 709,1485 715,1480 719,1474 719,1466 721,1459 727,1454 735,1453 743,1451 749,1447 750,1438 746,1431 743,1425 742,1420 738,1415"),
P("760,1635 754,1637 753,1643 755,1650 757,1655 756,1665 758,1672 758,1680 756,1688 757,1695 755,1704 755,1712 754,1719 754,1727 754,1735 758,1742 764,1749 767,1756 765,1760 760,1756 753,1748 749,1740 748,1730 748,1719 750,1708 750,1696 749,1688 749,1678 750,1668 749,1660 748,1652 750,1643 751,1635 760,1633"),
P("805,608 804,613 810,618 816,626 819,634 819,646 820,658 819,670 819,682 818,696 819,708 819,722 818,730 819,740 821,748 819,752 819,758 824,763 817,765 814,758 813,751 811,745 812,735 812,728 810,722 811,712 812,700 811,688 813,675 812,662 811,648 812,636 809,626 803,619 800,612 801,608")]
bridge=box(742,1718,762,1727)
S=unary_union([s.buffer(1) for s in SL]).difference(bridge)
caves={1:(780,1530,825,1562),2:(1088,712,1114,752),3:(495,1605,537,1627),4:(1325,898,1367,922),5:(708,620,730,664),6:(1382,1474,1422,1503),7:(655,1220,697,1246),8:(485,1058,525,1084)}
CB={k:box(*v) for k,v in caves.items()}
X=[P("1293,404 1291,395 1284,381 1276,371 1254,392 1264,403 1272,412 1281,421 1290,420"),
P("1499,488 1497,478 1492,467 1488,452 1513,445 1516,454 1515,466 1512,476 1511,488"),
P("355,1850 342,1848 330,1847 316,1847 316,1868 330,1866 342,1865 355,1863")]
towers=unary_union([box(1290,452,1307,464),box(1315,452,1330,464),box(1514,536,1531,548),box(1539,536,1556,548),box(366,1814,380,1826),box(388,1814,404,1826)])
fort=P("1153,1061 1174,1061 1178,1065 1178,1074 1174,1078 1153,1078 1149,1074 1149,1065")
hut=box(650,1564,663,1576)
def fill_small(g,a):
    gs=g.geoms if hasattr(g,'geoms') else [g]
    return unary_union([Polygon(p.exterior,[h for h in p.interiors if Polygon(h).area>=a]) for p in gs])
W=W.union(box(330,1016,331,1017)) 
Wc=fill_small(W,5.76)
cav={}
for k,b in CB.items():
    c=max(getattr(op(cl(Wc,1),1.2).intersection(b),'geoms',[op(cl(Wc,1),1.2).intersection(b)]),key=lambda g:g.area)
    cav[k]=c
C=unary_union(list(cav.values()))
F=Wc.difference(unary_union(list(CB.values())))
F=cl(op(F,2.2),2.5)
F=max(F.geoms,key=lambda g:g.area) if hasattr(F,'geoms') and False else F
F=F.union(bridge)
# keep small rocks: holes of the walkable floor that closing filled
rocks=[Polygon(h).buffer(.4) for p in (Wc.geoms if hasattr(Wc,'geoms') else [Wc]) for h in p.interiors if Polygon(h).area<90 and Polygon(h).area>=40]
ponds=[box(*b) for b in [(810,621,820,715),(779,648,798,670),(834,651,856,670),(834,610,853,632),(776,674,798,693),(853,622,863,638),(754,674,767,688),(770,693,786,703),(846,641,862,651),(769,642,779,658)]]
pp=[Polygon(h).buffer(.5) for p in (Wc.geoms if hasattr(Wc,'geoms') else [Wc]) for h in p.interiors if any(Polygon(h).intersection(b).area>.4*Polygon(h).area for b in ponds[1:]) and Polygon(h).area<1200]
PO=unary_union(pp)
rocks=[r for r in rocks if not r.intersects(PO) and not r.intersects(S.buffer(2)) and not r.intersects(hut.buffer(3)) and not r.intersects(towers.buffer(2))]
rocks=[r for r in rocks if not (r.centroid.x>930 or 1700<r.centroid.y)]
print('ponds',len(pp),'rocks',[(round(r.centroid.x),round(r.centroid.y),round(r.area)) for r in rocks])
XX=unary_union(X)
U=fill_small(cl(F.union(S).union(C).union(XX),2.5),36)
F=U.difference(S).difference(C).difference(XX.difference(F)).difference(PO).difference(unary_union(rocks)).difference(fort).difference(hut).difference(towers)
# clean slivers: floor loses them, caves and exits take up the gap
F=op(F,.6)
F=unary_union([g for g in geoms(F) if g.area>60])
F=F.union(PO.buffer(2.5).difference(PO).difference(S))
fixed=unary_union([F,S,PO,towers,fort,hut,unary_union(rocks)])
C=op(C.buffer(1).difference(fixed),.8); C=unary_union([g for g in geoms(C) if g.area>40])
XX=op(XX.buffer(.8).difference(unary_union([fixed,C])),.8); XX=unary_union([g for g in geoms(XX) if g.area>100])
U2=cl(unary_union([F,S,C,XX]),1)
S=op(S.union(U2.difference(unary_union([F,C,XX,PO,towers,fort,hut,unary_union(rocks)])).intersection(S.buffer(1.5))),.3)
F=set_precision(F,.01);S=set_precision(S.difference(F),.01);C=set_precision(C.difference(F),.01);XX=set_precision(XX.difference(F),.01)
R={'F':F,'S':S.difference(F),'C':C,'X':XX,'P':PO,'T':towers.difference(F)}
AR=[('skyrend',box(0,830,700,1180)),('witchfire-glen',box(600,500,885,830)),
('central-field',unary_union([box(700,830,1080,1260),box(885,786,1080,830),box(600,1180,800,1320)])),
('guntower-field',box(1080,940,1700,1290)),
('north-field',unary_union([box(885,300,1700,786),box(1080,786,1700,940)])),
('west-field',unary_union([box(250,1320,735,2000),box(735,1630,862,1800)])),
('south-field',box(0,0,2048,2048))]
rest=box(-10,-10,2060,2060);areas=[]
for n,g in AR:
    areas.append((n,g.intersection(rest)));rest=rest.difference(g)
import numpy as np
from PIL import Image,ImageDraw
Z=4;X0,Y0,X1,Y1=200,330,1640,1920
im=Image.new('L',((X1-X0)*Z,(Y1-Y0)*Z),0);dr=ImageDraw.Draw(im)
LAB={'-':0,'F':1,'S':2,'C':3,'X':4,'P':5,'T':6,'B':7}
def paint(g,v):
    for p in geoms(g):
        if p.geom_type!='Polygon' or p.is_empty: continue
        m=Image.new('1',im.size,0);d=ImageDraw.Draw(m)
        t=lambda r:[((x-X0)*Z,(y-Y0)*Z) for x,y in r.coords]
        d.polygon(t(p.exterior),fill=1)
        for h in p.interiors: d.polygon(t(h),fill=0)
        im.paste(v,mask=m)
for k in 'XCFSP': paint(R[k],LAB[k])
for r in rocks: paint(r,0)
paint(towers,LAB['T']);paint(fort,LAB['B']);paint(hut,LAB['B'])
A=np.array(im)
from collections import deque
# crumbs of a label (under 12 px2) go to the label round them
def comps(A):
    from shapely import box as _b
    H,Wd=A.shape;seen=np.zeros(A.shape,bool)
    return seen
inv={v:k for k,v in LAB.items()}
def segs(A):
    d=defaultdict(list)
    ys,xs=np.nonzero(A[:,1:]!=A[:,:-1])
    for y,x in zip(ys.tolist(),xs.tolist()):
        k=''.join(sorted(inv[int(A[y,x])]+inv[int(A[y,x+1])]));d[k].append(((x+1,y),(x+1,y+1)))
    ys,xs=np.nonzero(A[1:]!=A[:-1])
    for y,x in zip(ys.tolist(),xs.tolist()):
        k=''.join(sorted(inv[int(A[y,x])]+inv[int(A[y+1,x])]));d[k].append(((x,y+1),(x+1,y+1)))
    return d
A0=A
sg=segs(A)
polyall=[]
u=unary_union([LineString(q) for v in sg.values() for q in v])
for p in polygonize(u):
    if p.area<14*Z*Z:
        rp=p.representative_point();v=A[int(rp.y),int(rp.x)]
        nb=Counter()
        for x,y in p.exterior.segmentize(1).coords:
            for dx,dy in((1,1),(-1,-1),(1,-1),(-1,1)):
                yy,xx=int(y+dy),int(x+dx)
                if 0<=yy<A.shape[0] and 0<=xx<A.shape[1] and A[yy,xx]!=v: nb[int(A[yy,xx])]+=1
        if nb and not any(r.buffer(1).contains(Point(rp.x/Z+X0,rp.y/Z+Y0)) for r in rocks):
            t=nb.most_common(1)[0][0]
            m=Image.new('1',im.size,0);ImageDraw.Draw(m).polygon([(x-.5,y-.5) for x,y in p.exterior.coords],fill=1)
            mm=np.array(m)&(A==v);print('crumb',inv[int(v)],'->',inv[t],round(rp.x/Z+X0),round(rp.y/Z+Y0),round(p.area/Z/Z,1));A=A.copy();A[mm]=t
sg=segs(A)
nodes=Counter();allseg=[(k,q) for k,v in sg.items() for q in v]
deg=Counter();kinds=defaultdict(set)
for k,(p,q) in allseg:
    for z in(p,q): deg[z]+=1;kinds[z].add(k)
arcs=[]
from shapely.ops import linemerge as lm
for k,v in sg.items():
    m=lm([LineString(q) for q in v])
    for l in geoms(m): arcs.append((k,LineString([(x/Z+X0,y/Z+Y0) for x,y in l.coords])))
from shapely.ops import split
bnd=towers.boundary
out=[]
def rnd(l): 
    c=[]
    for x,y in l.coords:
        q=(round(x),round(y))
        if not c or c[-1]!=q:c.append(q)
    return c
def simp(l,t):
    if l.is_ring:
        # start a ring at its farthest point pair, so that its shape holds
        co=list(l.coords)[:-1];m=max(range(len(co)),key=lambda i:Point(co[0]).distance(Point(co[i])))
        a=LineString(co[:m+1]).simplify(t);b=LineString(co[m:]+[co[0]]).simplify(t)
        return LineString(list(a.coords)+list(b.coords)[1:])
    return l.simplify(t)
small=[]
final=[]
for s,l in arcs:
    # built parts along the gate towers are arcs of their own
    t=.8 if l.length<60 else 1.1
    if s in('CF','-C','FX','-X'): t=.8
    q=rnd(simp(l,t))
    if len(q)<2 or(len(q)==2 and q[0]==q[1]): print('dropped',l.bounds,s);continue
    if s=='BF': q=[(int(x),int(y)) for x,y in (fort if l.distance(fort)<5 else hut).exterior.coords]
    final.append((s,q,l))
# split arcs F- / S- at gate tower corners: a point on tower outline
polys=list(polygonize(node(unary_union([LineString(q) for _,q,_ in final]))))
reg=defaultdict(list)
for p in polys:
    # judge by largest overlap
    ov={r:p.intersection(g).area for r,g in R.items() if r!='T'};b=max(ov,key=ov.get)
    if ov[b]>.5*p.area: reg[b].append(p)
for r in reg: print(r,len(reg[r]),round(sum(p.area for p in reg[r])),round(R[r].area))
def pathd(ps):
    d=[]
    for p in ps:
        for ring in [p.exterior,*p.interiors]:
            d.append('M'+' L'.join(f'{round(x)},{round(y)}' for x,y in list(ring.coords)[:-1])+' Z')
    return ' '.join(d)
el=defaultdict(list)
FF=geoms(unary_union(reg['F']))
print('floor pieces',[(g.bounds,round(g.area)) for g in FF])
def aof(l): return max(areas,key=lambda a:a[1].intersection(l).length)[0]
el['fields'].append(f'<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" d="{pathd(FF)}"/>')
for c in geoms(unary_union(reg['C'])):
    k=min(cav,key=lambda k:cav[k].distance(c.centroid)); el[aof(c.boundary)].append(f'<path id="floor-{k+1}" class="rm-f-paper" data-layer="floor-L0" d="{pathd([c])}"/>')
for i,c in enumerate(sorted(geoms(unary_union(reg['X'])),key=lambda g:-g.bounds[1])):
    n=['south-west','north-east','north-west'][i]
    el['north-field' if i else 'west-field'].append(f'<path id="floor-{10+i}" class="rm-f-floor_field" data-layer="context" d="{pathd([c])}"/>')
tr=[]
for m in re.finditer(r'<path id="(wall-t\w+)"[^>]* d="M([^"]+)"',open('walls.svg').read()):
    pts=[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',m[2])]
    if len(pts)>1: tr.append((m[1],LineString(pts)))
used={'wall-t960c3','wall-t7e819',*('wall-'+k for k in 'tf5e43 t7f63c tc433c t03ef6 tc3530 t3af33 t40738 t4a85d'.split())};n=[0]
def tid(l):
    b=l.buffer(5);best=max(tr,key=lambda t:(t[0] not in used)*t[1].intersection(b).length)
    if best[0] not in used and best[1].intersection(b).length>8 and best[1].buffer(5).intersection(l).length>.5*l.length: used.add(best[0]);return best[0]
    n[0]+=1;return f'wall-{n[0]}'
def D(c):
    if c[0]==c[-1]: return 'M'+' L'.join(f'{x},{y}' for x,y in c[:-1])+' Z'
    return 'M'+' L'.join(f'{x},{y}' for x,y in c)
def emit(c,cls,ar=None,idd=None,extra=''):
    l=LineString(c); a=ar or aof(l)
    el[a].append(f'<path id="{idd or tid(l)}" class="{cls}" data-layer="walls"{extra} d="{D(c)}"/>')
def cutareas(c):
    # cut a line at the drawn points where it changes area
    if c[0]==c[-1] and LineString(c).length<700: return [c]
    ar=[next(n for n,g in areas if g.covers(Point(p))) for p in c]
    res=[];cur=[c[0]]
    for i in range(1,len(c)):
        cur.append(c[i])
        if ar[i]!=ar[i-1] and i<len(c)-1: res.append(cur);cur=[c[i]]
    res.append(cur);return [r for r in res if len(r)>1]
def ontower(a,b):
    m=Point((a[0]+b[0])/2,(a[1]+b[1])/2);return towers.boundary.distance(m)<1.2 and towers.boundary.distance(Point(a))<1.8 and towers.boundary.distance(Point(b))<1.8
def onbridge(a,b): return a[1]==b[1] and a[1] in(1718,1727) and 740<(a[0]+b[0])/2<764
we=0
for s,c,l in sorted(final,key=lambda t:-t[2].length):
    if s in('-F','-S') and l.length<9: print('stub',s,c);continue
    if s in('-F','-S','FT','BF'):
        if s=='BF': emit(c,'rm-s-wall_built',idd='wall-t960c3' if Point(c[0]).distance(fort)<5 else 'wall-t7e819' );used.add('wall-t960c3');continue
        # runs of built and natural
        runs=[];cur=[c[0]];k0=None
        for a,b in zip(c,c[1:]):
            k=ontower(a,b)
            if k0 is not None and k!=k0: runs.append((k0,cur));cur=[a]
            cur.append(b);k0=k
        runs.append((k0,cur))
        if len(runs)>2 and c[0]==c[-1] and runs[0][0]==runs[-1][0]: runs[0]=(runs[0][0],runs[-1][1]+runs[0][1][1:]);runs.pop()
        for k,r in runs:
            if k: emit(r,'rm-s-wall_built')
            else:
                for q in cutareas(r): emit(q,'rm-s-wall')
    elif s=='FS':
        runs=[];cur=[c[0]];k0=None
        for a,b in zip(c,c[1:]):
            k=onbridge(a,b)
            if k0 is not None and k!=k0: runs.append((k0,cur));cur=[a]
            cur.append(b);k0=k
        runs.append((k0,cur))
        for k,r in runs:
            we+=1
            if k: emit(r,'rm-s-wall_built',ar='west-field',idd=f'wall-{900+we}')
            else: emit(r,'rm-s-water_edge',idd=f'wall-{700+we}')
    elif s=='-C': we+=1;emit(c,'rm-s-trail',idd=f'wall-{800+we}')
    elif s in('CF','FX','-X','FP','-T','ST'): pass
    else: print('??',s,c[:4],round(l.length))

print(Counter(s for s,_,_ in final))
cs=[c for s_,c,_ in final if s_=='-F'];pts=[p for c in cs for p in c if 1240<p[0]<1262 and 1070<p[1]<1105]
nn=min(pts,key=lambda p:(p[0]-1252)**2+(p[1]-1080)**2);ss=min(pts,key=lambda p:(p[0]-1252)**2+(p[1]-1095)**2);print('lake from',nn,ss,sorted(set(pts)))
def co(st,t): return [st]+[tuple(map(int,p.split(','))) for p in t.split()]
emit(co(nn,'1285,1079 1320,1066 1365,1062 1400,1053 1445,1039 1494,1048 1522,1034 1552,1006 1590,1000 1625,982 1662,962 1690,935 1706,910 1728,895 1765,876 1812,869 1838,869 1866,846'),'rm-s-wall',ar='guntower-field',idd='wall-950')
emit(co(ss,'1276,1096 1298,1103 1362,1106 1392,1112 1480,1119 1515,1132 1538,1150 1558,1158 1576,1184 1598,1206 1612,1204 1640,1218 1680,1250 1715,1245 1800,1249 1872,1257'),'rm-s-wall',ar='guntower-field',idd='wall-951')
import math
for i,(cx,cy,an,rx,ry,g,t) in enumerate([(1163,988,45,-1,1,'guntower-field','tf5e43'),(1152,1164,0,0,-1,'guntower-field','t7f63c'),(1176,1218,0,0,-1,'guntower-field','tc433c'),(1288,667,0,0,1,'north-field','t03ef6'),(1479,705,30,-.5,.87,'north-field','tc3530'),(1247,830,30,-.5,.87,'north-field','t3af33'),(1281,1346,28,.47,-.88,'south-field','t40738'),(1291,861,60,-.87,.5,'north-field','t4a85d')]):
    ux,uy=math.cos(math.radians(an)),math.sin(math.radians(an));L=(rx*rx+ry*ry)**.5;vx,vy=rx/L,ry/L
    q=lambda a,b:(round(cx+a*ux+b*vx),round(cy+a*uy+b*vy))
    deck=[q(-8.5,-4.5),q(8.5,-4.5),q(8.5,4.5),q(4,4.5),q(4,12),q(-4,12),q(-4,4.5),q(-8.5,4.5)]
    el[g].append(f'<path id="floor-{20+i}" class="rm-f-floor_built" data-layer="floor-L0" d="{D(deck+deck[:1])}"/>')
    el[g].append(f'<path id="wall-{t}" class="rm-s-wall_built" data-layer="walls" d="{D([q(4,4.5),q(8.5,4.5),q(8.5,-4.5),q(-8.5,-4.5),q(-8.5,4.5),q(-4,4.5)])}"/>')
names={'fields':'Fields','skyrend':'Skyrend','witchfire-glen':'Witchfire Glen','central-field':'Central field','guntower-field':'Guntower field','north-field':'North field','west-field':'West field','south-field':'South field'}
extra=open('scratch/extra.txt').read() if __import__('os').path.exists('scratch/extra.txt') else ''
src=open('drawing.svg').read();head=src[:src.index('</defs>')+7]
body=''.join(f'\n<g id="{g}" data-name="{names[g]}">\n'+'\n'.join(el[g])+'\n</g>' for g in names)
open('out/drawing.svg','w').write(head+body+extra+'\n</svg>\n')
print({g:len(v) for g,v in el.items()})
