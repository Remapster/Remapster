# builds out/drawing.svg: ruled corridors and chambers by hand, caves from the walkable outline
import json,re
from shapely.geometry import shape,box,Polygon,LineString,Point,MultiLineString
from shapely.ops import unary_union,linemerge
W=unary_union([shape(f['geometry']) for f in json.load(open('walkable.geojson'))['features']]).buffer(1).buffer(-1)
P=Polygon
def big(cx,cy): return [box(cx-19,cy-13,cx+19,cy+13),box(cx-13,cy-19,cx+13,cy+19)]
def small(cx,cy): return [box(cx-16,cy-10,cx+16,cy+10),box(cx-10,cy-16,cx+10,cy+16)]
def nh(cx,a,b): return [box(cx-4,a,cx+4,b)]   # doorway in a north-south way
def nw(cy,a,b): return [box(a,cy-4,b,cy+4)]
def ring(pts,mx,my):
    return P([(3392-x if mx else x, 2624-y if my else y) for x,y in pts])
nwr=[(1626,1293),(1626,1261),(1645,1242),(1674,1242),(1674,1254),(1650,1254),(1638,1266),(1638,1293)]
built={
'northwest': big(480,608)+[box(384,531,403,557),box(387,528,400,560),box(429,531,448,557),box(432,528,445,560)]
  +small(544,544)+nw(544,403,410)+nw(544,422,429)
  +[box(410,474,422,614),box(410,474,520,486),box(410,602,458,614)]+nw(608,458,461)
  +[box(474,538,486,586),box(474,538,525,550)]+nh(480,586,589)+nw(544,525,528)
  +nh(480,627,630)+[box(474,630,486,640)],
'west': big(224,1120)+nh(224,1098,1101)+[box(218,1088,230,1098)]+nw(1120,202,205)+[box(192,1114,202,1126)]
  +nh(224,1139,1142)+[box(218,1142,230,1190),box(218,1178,328,1190)],
'southwest':[box(730,1050,768,1062),box(730,1050,742,1160)],
'main': big(1120,864)+nh(1120,842,845)+[box(1114,832,1126,842)]+nh(1120,883,886)+[box(1114,886,1126,896)]
  +nw(864,1098,1101)+[P([(1098,858),(1069,858),(1050,877),(1050,922),(952,922),(952,934),(1062,934),(1062,882),(1074,870),(1098,870)])]
  +big(1632,864)+nh(1632,842,845)+[box(1626,832,1638,842)]+nh(1632,883,886)+[box(1626,886,1638,896)]
  +nw(864,1651,1654)+[P([(1654,858),(1702,858),(1702,910),(1714,922),(1754,922),(1754,824),(1766,824),(1766,934),(1709,934),(1690,915),(1690,870),(1654,870)])]
  +[box(1242,1114,1254,1152),box(1242,1114,1318,1126),box(1306,1080,1318,1126)],
'linked-chambers': big(1696,1248)+big(1696,1376)+small(1632,1312)+small(1696,1312)+small(1760,1312)+small(1504,1312)
  +nw(1312,1520,1523)+[box(1523,1306,1613,1318)]+nw(1312,1613,1616)
  +sum([nw(1312,a,a+3)+[box(a+3,1306,a+29,1318)]+nw(1312,a+29,a+32) for a in (1648,1712)],[])
  +nw(1312,1776,1779)+[box(1779,1306,1792,1318)]
  +sum([[ring(nwr,mx,my)] for mx in(0,1) for my in(0,1)],[])
  +sum([nh(x,1293,1296)+nh(x,1328,1331) for x in(1632,1696,1760)],[])
  +sum([nw(y,1674,1677)+nw(y,1715,1718) for y in(1248,1376)],[])
  +[box(1690,1270,1702,1293),box(1690,1331,1702,1354)]+nh(1696,1267,1270)+nh(1696,1354,1357),
}
built={k:unary_union(v) for k,v in built.items()}
# where built meets cave: (corner, corner)
J=[((474,640),(486,640)),((218,1088),(230,1088)),((192,1114),(192,1126)),((768,1050),(768,1062)),
 ((1114,832),(1126,832)),((1114,896),(1126,896)),((1626,832),(1638,832)),((1626,896),(1638,896)),
 ((1242,1152),(1254,1152)),((1792,1306),(1792,1318))]
E=[((520,474),(520,486)),((328,1178),(328,1190)),((730,1160),(742,1160)),((952,922),(952,934)),((1754,824),(1766,824)),((1306,1080),(1318,1080))]
passages=[((1472,1625),(1472,1639)),((1536,1498),(1536,1511))]
hidden=((1318,1118),(1311,1126))
context={'northwest':[('rm-f-floor_built',[(520,474),(552,474),(552,486),(520,486)])],
'west':[('rm-f-floor_built',[(328,1178),(360,1178),(360,1190),(328,1190)])],
'southwest':[('rm-f-floor_built',[(730,1160),(742,1160),(742,1192),(730,1192)])],
'main':[('rm-f-floor_built',[(952,922),(952,934),(920,934),(920,922)]),('rm-f-floor_built',[(1754,824),(1754,792),(1766,792),(1766,824)]),
 ('rm-f-floor_built',[(1306,1080),(1306,1048),(1318,1048),(1318,1080)]),
 ('rm-f-floor_field',[(1472,1625),(1472,1639),(1440,1639),(1440,1625)]),
 ('rm-f-floor_field',[(1536,1498),(1552,1498),(1564,1505),(1572,1514),(1575,1524),(1574,1544),(1561,1544),(1562,1527),(1560,1521),(1553,1515),(1546,1511),(1536,1511)])]}
curl=P([(1498,1536),(1498,1533),(1496,1531),(1488,1531),(1479,1527),(1478,1512),(1477,1504),(1479,1485),(1484,1478),(1491,1475),(1500,1477),(1511,1475),(1519,1482),(1524,1488),(1523,1496),(1516,1499),(1509,1494),(1502,1491),(1495,1494),(1491,1501),(1490,1508),(1492,1514),(1502,1516),(1508,1520),(1511,1527),(1510,1536)])
east=P([(1536,1498),(1524,1499),(1516,1499),(1509,1494),(1502,1491),(1495,1494),(1491,1501),(1490,1508),(1492,1514),(1498,1514),(1505,1512),(1515,1513),(1523,1514),(1529,1511),(1536,1511)])
# caves = walkable less the built part
cut=unary_union([b.buffer(6,join_style=2) for b in built.values()])
def joinmask(j):
    (x0,y0),(x1,y1)=j
    return box(x0-9,y0-9,x1+9,y1+9)
near=unary_union([joinmask(j) for j in J])
half=[]
for (a,b) in J:  # the cave side of each joint stays
    xm,ym=(a[0]+b[0])/2,(a[1]+b[1])/2
    if a[1]==b[1]:
        s=1 if any(x.buffer(.1).contains(Point(xm,ym-3)) for x in built.values()) else -1
        half.append(box(xm-10,min(ym,ym+s*12),xm+10,max(ym,ym+s*12)))
    else:
        s=1 if any(x.buffer(.1).contains(Point(xm-3,ym)) for x in built.values()) else -1
        half.append(box(min(xm,xm+s*12),ym-10,max(xm,xm+s*12),ym+10))
# around the crossing only the corridor itself is cut out
cross=box(1319,1100,1345,1150).union(box(1295,1127,1345,1150))
N=W.difference(cut.difference(unary_union(half)).difference(cross).union(box(1295,1110,1318,1126)))
N=N.difference(box(1460,1460,1545,1536)).union(curl)
past=[box(*b) for b in ((915,890,950,936),(1319,1045,1350,1078),(1767,790,1795,822),(700,1164,744,1194),(522,444,554,490),(330,1176,362,1220))]
geoms=[g for g in N.geoms if g.area>150 and not any(g.representative_point().within(b) for b in past)]+[east]
print('caves',[(round(g.area),[round(v) for v in g.bounds]) for g in geoms],'left out',[round(g.area) for g in N.geoms if g.area<=150])
piece=lambda x,y: 'northwest' if x<700 and y<900 else 'west' if x<400 else 'southwest' if x<950 and y>1000 else 'main'
walls=[];floors=[];hid=[]
def rnd(p): return (round(p[0]),round(p[1]))
def simp(pts,tol):
    ls=LineString(pts).simplify(tol); out=[]
    for p in map(rnd,ls.coords):
        if not out or out[-1]!=p: out.append(p)
    return out
def ringout(coords,area,tol):
    pts=list(coords)[:-1]; n=len(pts); segs=[]
    ends=[(j,'j') for j in J+passages]+[(hidden,'h')]
    marks=[] # index pairs in ring to pin
    R=LineString(coords)
    pins=[]
    for (a,b),k in ends:
        A,B=Point(a),Point(b)
        if A.distance(R)<7 and B.distance(R)<7 and abs(R.project(A)-R.project(B))>1:
            pins.append((R.project(A),R.project(B),a,b,k))
    if not pins:
        # start at the northernmost corner
        i=min(range(n),key=lambda i:(pts[i][1],pts[i][0])); q=pts[i:]+pts[:i+1]
        s=simp(q,tol); return s,[s]
    L=R.length; gaps=[]
    for pa,pb,a,b,k in pins:
        if (pb-pa)%L>L/2: pa,pb,a,b=pb,pa,b,a
        gaps.append((pa,pb,a,b,k))
    gaps.sort(); full=[];chains=[]
    for i,g in enumerate(gaps):
        h=gaps[(i+1)%len(gaps)]; s,e=g[1],h[0]
        if e<=s: e+=L
        ds=[(R.project(Point(p))) for p in pts]; mid=sorted([(d+L if d<s else d,p) for d,p in zip(ds,pts)])
        mid=[p for d,p in mid if s+2.5<d<e-2.5]
        c=simp([g[3]]+mid+[h[2]],tol); chains.append(c); full+=c
        if h[4]=='h': hid.append((area,[h[2],h[3]]))
    return full+[full[0]],chains
for g in geoms:
    a=piece(*g.representative_point().coords[0]); tol=0 if g is east else 1.1
    rings=[]
    for r in [g.exterior]+[i for i in g.interiors if P(i).area>20]:
        f,c=ringout(r.coords,a,tol); rings.append(f); walls+=[(a,'rm-s-wall',x) for x in c]
    floors.append((a,'rm-f-floor_field',rings))
for a,b in built.items():
  for b in getattr(b,'geoms',[b]):
    rings=[list(r.coords) for r in [b.exterior]+list(b.interiors)]
    rings=[[rnd(p) for p in LineString(r).simplify(0).coords] for r in rings]
    floors.append((a,'rm-f-floor_built',rings))
    lines=b.boundary
    op=unary_union([LineString(s) for s in J+E]).buffer(.01,cap_style=2)
    d=lines.difference(op); d=linemerge(d) if d.geom_type!='LineString' else d
    for l in getattr(d,'geoms',[d]):
        if l.length>.5: walls.append((a,'rm-s-wall_built',simp(l.coords,0)))
# the east way shares the curl's wall: draw the shared part once
sh=(1516,1499),(1492,1514)
for i,(a,c,w) in enumerate(walls):
    if w[0] in((1536,1498),(1536,1511)) and sh[0] in w and sh[1] in w:
        i0,i1=sorted((w.index(sh[0]),w.index(sh[1]))); walls[i]=(a,c,w[:i0+1]); walls.append((a,c,w[i1:]))
# ledges: the same cave shapes come back turned or mirrored, so one line each, placed by the measured drops
step=[(797,1165),(802,1168),(807,1168),(812,1173),(816,1183),(820,1189)]
shelf=[(1384,1103),(1379,1107),(1377,1112),(1380,1117),(1385,1119),(1387,1122)]
led=[('southwest',step)]+[('main',[f(*p) for p in step]) for f in (lambda x,y:(2112-x,y-320),lambda x,y:(2624-y,1728-x),lambda x,y:(y+64,x+448),lambda x,y:(2240-x,y+320))]
steps_n=len(led)
rel=[(x-1376,y-1120) for x,y in shelf]
for a,cx,cy,f in (('northwest',608,736,lambda u,v:(u,-v)),('northwest',608,800,lambda u,v:(v,u)),('west',160,1056,lambda u,v:(-u,-v)),
  ('main',1312,1248,lambda u,v:(u,v)),('main',1376,992,lambda u,v:(-u,-v)),('main',1376,1120,lambda u,v:(u,v)),('main',1632,928,lambda u,v:(u,-v))):
    led.append((a,[(cx+f(u,v)[0],cy+f(u,v)[1]) for u,v in rel]))
def onwall(p):
    q=min((LineString(w) for _,c,w in walls),key=lambda l:l.distance(Point(p)))
    r=q.interpolate(q.project(Point(p))); print('ledge end',p,'to wall',rnd((r.x,r.y)),round(r.distance(Point(p)),1)); return rnd((r.x,r.y))
led=[(a,[onwall(l[0])]+l[1:-1]+[onwall(l[-1]) if i<steps_n else l[-1]]) for i,(a,l) in enumerate(led)]
# keep the id of the traced line each wall follows best
tr=[]
for m in re.finditer(r'<(\w+)[^>]*\bid="(wall-t\w+)"[^>]*>',open('walls.svg').read()):
    s=m.group(0); q=re.search(r'\b(?:d|points)="([^"]+)"',s)
    if q:
        n=list(map(float,re.findall(r'-?\d+\.?\d*',q.group(1)))); pts=list(zip(n[::2],n[1::2]))
        if len(pts)>1: tr.append((m.group(2),LineString(pts)))
print(len(tr),'traced')
ids={};used=set();cand=[]
for i,(a,c,w) in enumerate(walls):
    b=LineString(w).buffer(5)
    for t,l in tr:
        s=l.intersection(b).length
        if s>.6*l.length: cand.append((s,i,t))
for s,i,t in sorted(cand,reverse=True):
    if i not in ids and t not in used: ids[i]=t;used.add(t)
def path(r):
    z=r[0]==r[-1]; r=r[:-1] if z else r
    return 'M'+'L'.join('%d %d'%p for p in r)+('Z' if z else '')
head=open('drawing.svg').read().split('</defs>')[0]+'</defs>\n'
out=head;k=w_=0
names={'northwest':'Northwest','west':'West','southwest':'Southwest','main':'Main caves','linked-chambers':'Linked chambers'}
for a,n in names.items():
    out+=f'<g id="{a}" data-name="{n}">\n'
    for kind in('context','floor'):
        its=[(c,[r+[r[0]]]) for c,r in context.get(a,[])] if kind=='context' else [(c,r) for x,c,r in floors if x==a]
        for c,r in its:
            k+=1; out+=f'<path id="floor-{k}" class="{c}" data-layer="{"context" if kind=="context" else "floor-L0"}" fill-rule="evenodd" d="{"".join(map(path,r))}"/>\n'
    for i,(x,c,w) in enumerate(walls):
        if x!=a: continue
        if i in ids: d=ids[i]
        else: w_+=1; d=f'wall-{w_}'
        out+=f'<path id="{d}" class="{c}" data-layer="walls" d="{path(w)}"/>\n'
    for i,(x,w) in enumerate(led):
        if x==a: out+=f'<path id="ledge-{i+1}" class="rm-s-wall" data-layer="walls" d="{path(w)}"/>\n'
    for x,w in hid:
        if x==a: w_+=1; out+=f'<path id="wall-{w_}" class="rm-s-wall" data-layer="walls-hidden" d="{path(w)}"/>\n'
    out+='</g>\n'
open('out/drawing.svg','w').write(out+'</svg>\n')
print(len(walls),'walls',sum(len(w[2]) for w in walls),'points; hidden',hid)
