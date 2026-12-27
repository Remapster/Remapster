import json,subprocess,re
from shapely.geometry import Polygon,LineString,Point,box
from shapely.ops import substring
import xml.etree.ElementTree as ET
o=json.loads(subprocess.run(['./mgpy','measure.py','outline','450','560','1760','1520','--climb','60','--tol','0.15','--min-area','25','--json'],capture_output=True,text=True).stdout)
rs=o['floors'][0]['rings']
ring=lambda r:[tuple(x['from']) for x in r['runs']]
P=Polygon(ring(rs[0]),[ring(r) for r in rs[1:]])
# the two fenced burrows of the big chamber end at the wall; the south-west one is part of the pit
P=P.difference(box(1535,905,1570,934)).difference(box(1420,1024,1450,1060)).difference(box(600,1459,656,1510))
# take the straight cut at the passages past the edge, so that smoothing keeps their corners
P=P.union(box(1647,540,1682,578)).union(box(1518,1086,1554,1120))
P=P.buffer(-4).buffer(7).buffer(-4)
P=P.simplify(1.8)
P=P.difference(box(1600,500,1720,576)).difference(box(1490,1088,1600,1200))
if P.geom_type!='Polygon': P=max(P.geoms,key=lambda g:g.area)
rd=lambda c:(int(round(c[0])),int(round(c[1])))
def dd(c):
    r=[]
    for p in map(rd,c):
        if not r or p!=r[-1]: r.append(p)
    return r
rings=[dd(P.exterior.coords)]+[dd(i.coords) for i in P.interiors if Polygon(i).area>300]
rings=[r[:-1] if r[0]==r[-1] else r for r in rings]
def put(p):
    "make p's nearest place on the outlines a point of them"
    best=None
    for k,r in enumerate(rings):
        for i in range(len(r)):
            s=LineString([r[i],r[(i+1)%len(r)]]); d=s.distance(Point(p))
            if best is None or d<best[0]: best=(d,k,i,s)
    d,k,i,s=best; r=rings[k]
    for q in (r[i],r[(i+1)%len(r)]):
        if Point(q).distance(Point(p))<=d+4: return q
    q=rd(s.interpolate(s.project(Point(p))).coords[0]); r.insert(i+1,q); return q
N=[(797,1001),(784,1014),(766,1022),(754,1034),(742,1038),(737,1046)]
S=[(737,1130),(743,1142),(762,1148),(778,1157),(800,1168)]
L=[]
for i,(n,s) in enumerate(zip(['wall-t544bd','wall-t3a61f','wall-t7f6f4'],['','',''])):
    for nm,l in (('n',N),('s',S)): L.append((f'{nm}{i}',[(x+128*i,y) for x,y in l]))
L.append(('w',[(617,1253),(629,1266),(638,1285),(648,1299),(666,1313)]))
L.append(('e',[(1503,1016),(1512,1011),(1519,1005),(1524,998),(1528,991)]))
ledges=[]
for n,l in L:
    ledges.append((n,[put(l[0])]+l[1:-1]+[put(l[-1])]))
jn,js=put((832,1390)),put((832,1426))
pw,pe=put((620,1457)),put((654,1461))
pr=put((690,1434))
e=rings[0]; a,b=e.index(pr),e.index(pe); n=len(e)
f=[e[k%n] for k in range(a,(b if b>=a else b+n)+1)]; g=[e[k%n] for k in range(b,(a if a>=b else a+n)+1)][::-1]
ALONG=min(f,g,key=len)
# soften the hall's corners: its outline is drawn as it is, compose does not round it
a,b=e.index(jn),e.index(js)
f=[e[k%n] for k in range(a,(b if b>=a else b+n)+1)]; g=[e[k%n] for k in range(b,(a if a>=b else a+n)+1)]
h=min(f,g,key=len)
c=[h[0]]
for p,q in zip(h,h[1:]):
    c+=[(p[0]*.72+q[0]*.28,p[1]*.72+q[1]*.28),(p[0]*.28+q[0]*.72,p[1]*.28+q[1]*.72)]
c=dd(LineString(c+[h[-1]]).simplify(.7).coords)
i=e.index(h[0]); e=e[i:]+e[:i]; rings[0]=c+e[len(h):]
pit=[pw,(619,1446),(628,1439),(641,1437),(649,1430),(655,1421),(668,1416),(680,1418),*ALONG,(653,1476),(647,1494),(627,1494),(622,1484)]
cuts={l[0] for _,l in ledges}|{l[-1] for _,l in ledges}|{jn,js,pw,pe,pr}
fl=[]
def edge(p,q): # open mouths
    return (p[1]==q[1]==576) or (p[1]==q[1]==1088 and min(p[0],q[0])>1500)
segs=[]
for r in rings:
    n=len(r); st=[i for i in range(n) if r[i] in cuts or edge(r[i-1],r[i]) or edge(r[i],r[(i+1)%n])]
    if not st: segs.append((r+[r[0]],True)); continue
    for a,b in zip(st,st[1:]+[st[0]+n]):
        s=[r[i%n] for i in range(a,b+1)]
        if len(s)==2 and edge(*s): continue
        if set((s[0],s[-1]))=={pw,pe} and len(s)<12: continue   # along the pit
        if set((s[0],s[-1]))=={pr,pe}: continue
        segs.append((s,False))
T={}
for e in ET.parse('walls.svg').iter():
    if e.get('id','').startswith('wall-t'):
        T[e.get('id')]=LineString([tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',e.get('d'))])
used=set()
def tid(s):
    b=LineString(s).buffer(6); c=sorted(((t.intersection(b).length,k) for k,t in T.items() if k not in used),reverse=True)
    if c and c[0][0]>25: used.add(c[0][1]); return c[0][1]
    return None
d=lambda s:'M'+' L'.join(f'{x},{y}' for x,y in s)
A={k:[] for k in ('north-caves','crossings','west-tunnel','lower-cave','hall')}
def area(s):
    x,y=LineString(s).centroid.coords[0]
    if y>1330 and x>830: return 'hall'
    if x<720 and (x<615 or y>1310): return 'west-tunnel'
    if x<830 and y>1125: return 'lower-cave'
    return 'crossings' if x<1240 else 'north-caves'
no=[100]
def nid(k='wall'):
    no[0]+=1; return f'{k}-{no[0]}'
hall=None
segs.sort(key=lambda s:-LineString(s[0]).length)
for s,cl in segs:
    if {s[0],s[-1]}=={jn,js} and LineString(s).centroid.x>832:
        hall=s; continue
    i=tid(s) or nid()
    A[area(s)].append(f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{d(s[:-1])+" Z" if cl else d(s)}"/>')
for n,l in ledges:
    A['north-caves' if n=='e' else 'crossings' if n!='w' else 'west-tunnel'].append(f'<path id="{nid("ledge")}" class="rm-s-wall" data-layer="walls" d="{d(l)}"/>')
A['west-tunnel'].append(f'<path id="wall-120" class="rm-s-wall" data-layer="walls" d="{d(pit)} Z"/>')
if hall[0]==js: hall=hall[::-1]
hall=[(832,1400)]+hall+[(832,1416)]
A['hall'].append(f'<path id="floor-4" class="rm-s-room" data-layer="interiors" data-sub-area="hall" d="{d(hall)}"/>')
F=Polygon(rings[0],rings[1:])
assert F.is_valid
G=F.difference(Polygon(pit)); G=max(G.geoms,key=lambda g:g.area) if G.geom_type!='Polygon' else G
D=' '.join(d(dd(r.coords)[:-1])+' Z' for r in [G.exterior]+list(G.interiors))
top=sorted(p for p in rings[0] if p[1]==576); bot=sorted(p for p in rings[0] if p[1]==1088 and p[0]>1500)
print(top,bot,jn,js,pw,pe,len(D),ledges,len(segs))
A['north-caves'][:0]=[f'<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="{D}"/>',
 f'<path id="floor-2" class="rm-f-floor_field" data-layer="context" d="{d([top[0],top[-1],(1690,560),(1706,532),(1672,526),(1656,554)])} Z"/>',
 f'<path id="floor-3" class="rm-f-floor_field" data-layer="context" d="{d([bot[0],bot[-1],(bot[-1][0],1132),(bot[0][0],1132)])} Z"/>']
src=open('out/drawing.svg').read(); head=src[:src.index('</defs>')+7]
names={'north-caves':'North caves','crossings':'Crossings','west-tunnel':'West tunnel','lower-cave':'Lower cave','hall':'Hall behind the door'}
open('out/drawing.svg','w').write(head+'\n'+'\n'.join(f'<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(v)+'\n</g>' for k,v in A.items())+'\n</svg>\n')
