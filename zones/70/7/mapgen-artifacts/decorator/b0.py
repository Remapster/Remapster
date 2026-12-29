import numpy as np, contourpy, math
from scipy import ndimage as nd
from shapely.geometry import Polygon, LineString, box
R='./'
m=np.load(R+'scratch/m.npy'); l,n=nd.label(m); m=l==1+np.argmax(nd.sum(m,l,range(1,n+1)))
cs=contourpy.contour_generator(z=nd.gaussian_filter(m.astype(float),1.5)).lines(.5)
c=max(cs,key=len)+[280,560]
band=Polygon(c).buffer(0)
# the two edges, cut before the tunnel mouths, then led on to them
cut=band.difference(box(1238,860,1262,930)).difference(box(1500,930,1566,985))
cut=max(getattr(cut,'geoms',[cut]),key=lambda g:g.area)
p=[(round(x),round(y)) for x,y in cut.simplify(1.8).exterior.coords][:-1]
def near(q): return min(range(len(p)),key=lambda i:math.dist(p[i],q))
wn,ws=(near((1238,886)),near((1238,911))); en,es=near((1577,985)),near((1553,985))
def walk(i,j,s):
    o=[p[i]]
    while i!=j: i=(i+s)%len(p); o.append(p[i])
    return o
def pick(i,j,bad):
    for s in(1,-1):
        w=walk(i,j,s)
        if p[bad] not in w: return w
outer=[(1249,887)]+pick(wn,en,ws)+[(1557,964)]
inner=[(1249,909)]+pick(ws,es,wn)+[(1543,976)]
print(len(outer),len(inner),outer[:3],outer[-4:],inner[:3],inner[-4:])
D=lambda q,z=False:'M'+' L'.join(f'{round(x)},{round(y)}' for x,y in q)+(' Z' if z else '')
G={k:[] for k in 'circuit tunnel bridge grandstand lake'.split()}
def add(a,i,layer,cls,d,extra=''): G[a].append(f'<path id="{i}" data-layer="{layer}" class="{cls}" d="{d}"{extra}/>')
def circ(a,i,cls,x,y,r): G[a].append(f'<circle id="{i}" data-layer="landmarks" class="{cls}" cx="{x}" cy="{y}" r="{r}"/>')
def soft(q):
    # corners rounded: quadratic curves through the middles of the sides, on whole px
    mid=[(round((a[0]+b[0])/2),round((a[1]+b[1])/2)) for a,b in zip(q,q[1:])]
    return f'{q[0][0]},{q[0][1]} L{mid[0][0]},{mid[0][1]}'+''.join(f' Q{a[0]},{a[1]} {b[0]},{b[1]}' for a,b in zip(q[1:],mid[1:]))+f' L{q[-1][0]},{q[-1][1]}'
def halves(q):
    # the edges stop at the bridge, u 687 to 708, south side of the circuit
    ls=LineString(q).difference(box(687,1200,708,1340)); return [[(round(x),round(y)) for x,y in g.coords] for g in ls.geoms]
add('circuit','track','decorations','rm-f-road','M'+soft(outer)+' L'+soft(inner[::-1])+' Z')
for n,q in(('outer',outer),('inner',inner)):
    for k,h in zip(('west','east'),halves(q)): add('circuit',f'track-edge-{n}-{k}','decorations','rm-s-detail','M'+soft(h))
ys=sorted(y for y in [g for g in LineString([(880,1200),(880,1300)]).intersection(Polygon(outer+inner[::-1]).buffer(0)).bounds][1::2])
add('circuit','finish-line','decorations','rm-s-detail',f'M880,{round(ys[0])} L880,{round(ys[1])}')
rocks={
'n1':([(962,806),(970,802),(976,808),(975,818),(968,828),(963,840),(955,842),(950,834),(953,822),(960,816)],(958,830,3,6)),
'n2':([(995,834),(1003,832),(1006,842),(1005,854),(996,862),(984,864),(981,856),(990,850),(996,842)],None),
'n3':([(1044,848),(1054,838),(1068,836),(1072,842),(1064,848),(1054,852),(1048,864),(1042,871),(1034,870),(1030,860),(1036,852)],None),
's1':([(812,930),(822,930),(824,938),(824,946),(814,954),(804,964),(788,965),(784,959),(788,951),(800,946),(805,938)],None),
's2':([(856,942),(868,936),(875,940),(874,947),(864,954),(858,969),(852,965),(852,950)],(860,949,4,4)),
's3':([(896,960),(906,960),(906,982),(894,990),(887,999),(879,994),(884,980),(894,974)],(900,969,3,5)),
'w':([(542,1286),(549,1291),(558,1306),(556,1311),(566,1320),(575,1328),(570,1333),(554,1328),(545,1320),(543,1314),(531,1299)],(544,1302,4,5)),
'e1':([(1172,1216),(1190,1216),(1196,1228),(1207,1234),(1206,1250),(1188,1248),(1187,1243),(1192,1238),(1186,1230),(1170,1224)],(1181,1222,5,3)),
'e2':([(1322,1309),(1331,1309),(1339,1319),(1352,1332),(1360,1336),(1358,1342),(1340,1344),(1330,1333),(1320,1325)],(1346,1337,5,3)),
}
def peak(a,i,c):
    x,y,rx,ry=c; add(a,i,'decorations','rm-s-detail',f'M{x-rx},{y} C{x-rx},{y-ry} {x+rx},{y-ry} {x+rx},{y} C{x+rx},{y+ry} {x-rx},{y+ry} {x-rx},{y} Z')
for k,(q,c) in rocks.items():
    d=D(q,True)
    add('circuit',f'rock-{k}','decorations','rm-f-rock rm-s-decoration',d)
    if c:
        x,y,rx,ry=c; add('circuit',f'rock-{k}-peak','decorations','rm-s-detail',D([(x-rx,y+1),(x-1,y-ry),(x+rx,y-1),(x+1,y+ry)],True))
for i,(x,y,s,f) in enumerate([(899,867,1,0),(940,863,.93,1),(977,794,1,1),(891,949,1.05,0),(962,961,.93,0),(870,1017,1,1)],1):
    w,h=28*s,20*s; t=f' transform="translate({2*x} 0) scale(-1 1)"' if f else ''
    G['circuit'].append(f'<use id="boulder-{i}" data-layer="decorations" href="#rm-rock" x="{x-14*s:g}" y="{y-18*s:g}" width="{w:g}" height="{h:g}"{t}/>')
gold,paper='rm-f-building rm-s-building','rm-f-paper rm-s-building'
rect=lambda a,b,c,d:f'M{a},{b} L{c},{b} L{c},{d} L{a},{d} Z'
add('circuit','hall','landmarks',gold,rect(748,1184,1012,1232))
for k,x in(('west',832),('east',928)):
    add('circuit',f'hall-wing-{k}','landmarks',gold,rect(x-11,1184,x+11,1232))
    circ('circuit',f'hall-tower-north-{k}',gold,x,1185,11); add('circuit',f'hall-tower-south-{k}','landmarks',gold,f'M{x-11},1232 L{x-11},1235 L{x-6},1242 L{x+6},1242 L{x+11},1235 L{x+11},1232 A11,11 0 0 0 {x-11},1232 Z')
add('circuit','hall-end-west','landmarks',gold,rect(736,1184,748,1242))
add('circuit','hall-end-east','landmarks',gold,rect(1012,1184,1024,1242))
circ('circuit','tower-north',gold,719,1020,12);circ('circuit','tower-south',gold,690,1164,12)
circ('circuit','tower-west',paper,583,1143,12);circ('circuit','tower-east',paper,1319,1166,12)
add('bridge','bridge-gold','landmarks',gold,rect(687,1219,708,1338))
add('bridge','bridge-rails','landmarks','rm-s-detail','M693,1238 L693,1322 M702,1238 L702,1322')
add('bridge','bridge-ends','landmarks','rm-s-building','M687,1238 L708,1238 M687,1322 L708,1322')
for i,x in enumerate((741,799,856,914,971),1):
    d=' '.join(f'M{a},{y} L{b},{y}' for y0 in(1353,1372) for y in(y0,y0+4,y0+8) for a,b in((x+1,x+14),(x+35,x+48)))
    add('grandstand',f'box-{i}-stairs','stairs','rm-s-stair',d)
shore=[(482,595),(486,610),(508,625),(515,638),(535,645),(548,645),(563,628),(572,627),(587,634),(599,651),(602,662),(608,672),(600,760),(612,790),(602,826),(563,840),(528,844),(503,855),(480,874),(473,886),(443,907),(434,904),(436,879),(422,865),(400,859),(379,873),(366,870),(355,879),(346,880),(335,888),(316,914),(306,941),(315,951),(318,961),(309,987),(300,1003),(287,1021)]
SEAWARD=[(249,1049),(240,1057),(210,1057),(196,1051),(184,1034),(185,1018),(206,1001),(202,975),(209,946),(201,925),(182,912),(180,871),(171,851),(153,836),(133,838),(121,856),(104,858),(87,846),(81,833),(85,791),(78,772),(67,752),(60,743),(0,743),(0,0),(455,0),(455,440),(470,560)]
add('lake','lake-water','water','rm-f-water',D(shore+SEAWARD,True))
peak('lake','island-peak',(413,628,5,6))
s=open(R+'scratch/decor.base.svg').read()
import re
for a,e in G.items(): s=re.sub(rf'(<g id="{a}"[^>]*>\n)',lambda k:k.group(1)+'\n'.join(e)+('\n' if e else ''),s)
open(R+'out/decor.svg','w').write(s)
