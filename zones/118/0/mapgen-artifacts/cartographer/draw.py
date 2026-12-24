import json,re,shapely
from collections import defaultdict
from shapely.geometry import LineString,Point,Polygon,box,MultiLineString
from shapely.ops import linemerge,unary_union,split
import xml.etree.ElementTree as ET
P=[]
for c,g in json.load(open('scratch/cov.json')):
    g=shapely.from_wkt(g)
    for p in getattr(g,'geoms',[g]): P.append((c,p))
own=defaultdict(set)
for i,(c,p) in enumerate(P):
    for r in [p.exterior,*p.interiors]:
        q=list(r.coords)
        for a,b in zip(q,q[1:]):
            if a!=b: own[tuple(sorted((a,b)))].add(i)
kinds=defaultdict(list)
for e,o in own.items():
    if len(o)<2: continue
    cs=tuple(sorted(P[i][0] for i in o))[:2] if len(o)==2 else tuple(sorted({P[i][0] for i in o}))[-2:]
    kinds[cs].append(LineString(e))
print({k:len(v) for k,v in kinds.items()})
A=max((p for c,p in P if c==3),key=lambda p:p.area)
cuts=dict(
 tunnel=box(757,722,767,732), rampK=box(980,1092,1008,1114), rampM=box(1284,853,1306,875),
 wayW=box(807,1219,822,1230), wayR=box(786,1218,797,1225.5), wayM1=box(876,1219,889,1230), wayM2=box(903,1219,917,1230), wayE=box(1381,803,1392,818),
 tahr=box(440,840,449,875), mha=box(1140,1190,1210,1200))
hole=unary_union(list(cuts.values()))
take=[]
for k in [(2,3),(0,3),(1,3),(3,4),(2,4),(0,4),(2,5),(1,5),(0,5),(3,5),(1,2)]:
    for s in kinds.get(k,[]):
        if k==(1,2):
            x,y=s.centroid.coords[0]
            if y<650 and x>1100 or (y>1388 and x>1000) or (y>1355 and x<700): continue
        take.append(s)
ln=linemerge(unary_union(take).difference(hole))
walls=[l for l in getattr(ln,'geoms',[ln]) if l.length>5]
def near(l,x,y): return l.distance(Point(x,y))
# traced ids for walls along a traced line
tr=[]
for m in re.finditer(r'<path id="(wall-t\w+)"[^>]*? d="([^"]+)"',open('walls.svg').read()):
    n=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',m[2])]
    if len(n)>1: tr.append((m[1],LineString(n)))
used=set(); W=[];num=[0]
def rnd(l):
    o=[]
    for x,y in l.coords:
        q=(round(x),round(y))
        if not o or o[-1]!=q:o.append(q)
    return o
def d(c,close=False):
    s='M'+' L'.join(f'{int(x)},{int(y)}' for x,y in (c[:-1] if c[0]==c[-1] else c)); return s+(' Z' if c[0]==c[-1] else '')
def ident(l,own=False):
    b=l.buffer(4);best=max(((t.intersection(b).length,i) for i,t in tr if i not in used),default=(0,''))
    if best[0]>8 and not own: used.add(best[1]);return best[1]
    num[0]+=1;return f'wall-{num[0]}'
G=defaultdict(list)
def add(g,s):G[g].append(s)
def wall(g,c,cl='rm-s-wall',i=None,layer='walls'):
    add(g,f'<path id="{i or ident(LineString(c))}" class="{cl}" data-layer="{layer}" d="{d(c)}"/>')
fn=[0]
def floor(g,p,cl='rm-f-floor_field',layer='floor-L0'):
    for q in getattr(p,'geoms',[p]):
        if q.geom_type!='Polygon' or q.area<4: continue
        fn[0]+=1
        s=' '.join(d(rnd(r)) for r in [q.exterior,*q.interiors])
        add(g,f'<path id="floor-{fn[0]}" class="{cl}" data-layer="{layer}" fill-rule="evenodd" d="{s}"/>')
tc=box(400,780,523,900); mc=box(1140,1142,1210,1200)
floor('tahrongi-road',A.intersection(tc),layer='context'); floor('mhaura-road',A.intersection(mc),layer='context')
floor('peninsula',A.difference(tc).difference(mc))
for c,p in P:
    if c==4:
        if p.area<150: print('small beach',p.area,p.bounds);continue
        floor('mighoya-dunes' if p.centroid.x>1200 else 'khoonta-dunes',p)
    if c==5: floor('far-shores',p)
# covered ways
ways={
 'bibiki-way':([(781,1220),(792,1217),(805,1217),(818,1221)],[(781,1226),(791,1222),(804,1222),(812,1227)]),
 'beach-way':([(880,1221),(891,1217),(901,1217),(912,1221)],[(885,1227),(891,1222),(902,1222),(908,1227)]),
 'onzozo-way':([(1380,780),(1378,791),(1377,805),(1382,814)],[(1386,780),(1386,786),(1382,792),(1382,804),(1392,799)]),
 'shakrami-way':([(736,705),(750,710),(760,718),(765,730)],[(736,710),(742,711),(748,714),(755,720),(761,730)])}
MOUTH={'bibiki-way':[(813,1226)],'beach-way':[(908,1226)],'onzozo-way':[(1386,812)]};MOUTH2=[(884,1226)]
ends=[Point(q) for l in walls for q in (l.coords[0],l.coords[-1])]
def snap_end(q):
    e=min(ends,key=lambda z:z.distance(Point(q)))
    if e.distance(Point(q))<8: print('mouth',q,e); return (round(e.x),round(e.y))
    print('mouth stays',q,e); return q
for g in ways:
    for s in ways[g]:
        if g!='shakrami-way': s[-1]=snap_end(s[-1])
        if g=='beach-way': s[0]=snap_end(s[0])
for g,(a,b) in ways.items():
    floor(g,Polygon(a+MOUTH.get(g,[])+b[::-1]+(MOUTH2 if g=='beach-way' else [])),'rm-f-paper')
    for s in (a,b): wall(g,s,'rm-s-detail')
floor('bibiki-way',Polygon([(748,1220),(781,1220),(781,1226),(748,1226)]),'rm-f-paper','context')
floor('onzozo-way',Polygon([(1380,757),(1386,757),(1386,780),(1380,780)]),'rm-f-paper','context')
floor('shakrami-way',Polygon([(736,705),(729,707),(724,705),(720,697),(716,696),(715,690),(716,680),(720,679),(723,672),(717,672),(712,675),(709,688),(711,701),(716,702),(720,710),(723,712),(736,710)]),'rm-f-paper','context')
for l in walls:
    x,y=l.centroid.coords[0]; c=rnd(l)
    if A.boundary.distance(l)<1.5 and l.intersection(A.boundary.buffer(1.5)).length>.4*l.length: g='peninsula'
    elif any(p.boundary.distance(l)<1 for q,p in P if q==5): g='far-shores'
    elif 880<x<1100 or 800<x<880: g='khoonta-dunes'
    else: g='far-shores'
    wall(g,c)
# coast of Mhaura past the end of the data, from the game map
ends=[Point(q) for l in walls for q in (l.coords[0],l.coords[-1])]
def end(x,y):
    e=min(ends,key=lambda q:q.distance(Point(x,y)));print('end',x,y,e);return (round(e.x),round(e.y))
wall('mhaura-coast',[(1096,1390),(1106,1411),(1118,1425),(1140,1440),(1150,1455),(1158,1478),(1170,1487),(1200,1481),(1215,1492),(1240,1503),(1256,1520),(1264,1534),(1290,1537),(1304,1525),(1296,1508),(1284,1478),(1280,1462),(1288,1435),(1291,1412),(1304,1390)])
# steep banks inside the plateau, where the walkable floor is broken
T=dict(tr)
wants=dict(t0541c=[(1236,1006),(1234,1020),(1233,1034),(1241,1037),(1251,1040)],tde5c1=None,t2136c=None,tf4a77=[(1073,955),(1074,969),(1070,976),(1052,977)],t7b5a6=None,t83849=None)
for i,c in wants.items():
    if i[0]!='t':continue
    if 'wall-'+i in used: print('already',i);continue
    wall('peninsula',c or rnd(T['wall-'+i]),i='ledge-'+i)
names={'peninsula':'Buburimu Peninsula','khoonta-dunes':'Khoonta Dunes','mighoya-dunes':'Mighoya Dunes','far-shores':'Unreached shores and islets','mhaura-coast':'Coast round Mhaura','tahrongi-road':'Road to Tahrongi Canyon','mhaura-road':'Road to Mhaura','bibiki-way':'Way to Bibiki Bay','beach-way':'Way between the beaches','onzozo-way':'Way to the Labyrinth of Onzozo','shakrami-way':'Tunnel to the Maze of Shakrami'}
src=open('drawing.svg').read().replace('</svg>','')
for g,n in names.items(): src+=f'<g id="{g}" data-name="{n}">\n'+'\n'.join(G[g])+'\n</g>\n'
open('out/drawing.svg','w').write(src+'</svg>\n')
for l in walls:
    if not l.is_ring and l.length<400 or l.length<30: print(round(l.length),l.coords[0],l.coords[-1])
