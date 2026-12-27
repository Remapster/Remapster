"""Draws out/drawing.svg from measured pieces; west half drawn, east half mirrored about x=1024."""
import math,re
from shapely.geometry import Polygon,LineString,Point,box,MultiLineString
from shapely.ops import unary_union,linemerge
from shapely.affinity import scale
R='./'
def ell(cx,cy,rx,ry,n=24,o=.5):
    return Polygon([(cx+rx*math.cos(2*math.pi*(i+o)/n),cy+ry*math.sin(2*math.pi*(i+o)/n)) for i in range(n)])
def way(pts,w=16): return LineString(pts).buffer(w/2,cap_style=2,join_style=2)
def rnd(cx,cy): return ell(cx,cy,28,28)
def hallH(cx,cy):
    return unary_union([ell(cx-31,cy,29,29),ell(cx+31,cy,29,29),box(cx-31,cy-29,cx+31,cy+29),ell(cx,cy-20,25,25),ell(cx,cy+20,25,25)])
def hallV(cx,cy):
    return unary_union([ell(cx,cy-31,29,29),ell(cx,cy+31,29,29),box(cx-29,cy-31,cx+29,cy+31),ell(cx-20,cy,25,25),ell(cx+20,cy,25,25)])
def ovV(cx,cy): return ell(cx,cy,21,32,24,0)
def ovH(cx,cy): return ell(cx,cy,32,21,24,0)
S=18
def tap(p,q):  # a corridor of 15 px widening to a stairway of 18
    (x,y),(u,v)=p,q; L=math.hypot(u-x,v-y); a,b=-(v-y)/L,(u-x)/L
    return Polygon([(x+8*a,y+8*b),(u+9*a,v+9*b),(u-9*a,v-9*b),(x-8*a,y-8*b)])
def st(*pts): return way(pts,S)
def deckV(a,b,x=416): return Polygon([(x-6,a),(x+6,a),(x+13,a+8),(x+13,b-8),(x+6,b),(x-6,b),(x-13,b-8),(x-13,a+8)])
def deckH(a,b,y): return Polygon([(a,y-6),(a+8,y-13),(b-8,y-13),(b,y-6),(b,y+6),(b-8,y+13),(a+8,y+13),(a,y+6)])
# area: id, name, corridors and halls, stair flights on level 0, floor on level 1, past the passages
A=[
('northwest-palace','Northwest palace',[
  way([(544,448),(544,490),(526,508)]),rnd(512,512),way([(526,516),(544,534),(544,608),(524,628)]),
  hallH(480,640),way([(480,670),(480,720),(464,736),(430,736)]),ovV(416,736),way([(416,760),(416,784)],12),
  way([(500,526),(482,544),(432,544),(416,528),(416,519)]),
  way([(416,880),(416,905)],12),ovV(416,928),way([(402,928),(368,928),(352,944),(352,1000),(374,1022)]),
  hallH(416,1024),way([(416,1060),(416,1120),(396,1140)]),rnd(384,1152),way([(396,1164),(416,1184),(416,1216)]),
  way([(374,1166),(356,1184),(304,1184),(288,1168),(288,1159)])],
 [unary_union([tap((416,520),(416,496)),st((416,497),(416,494),(430,480),(448,480))]),st((448,480),(466,480),(480,466),(480,448)),
  unary_union([tap((288,1160),(288,1136)),st((288,1137),(288,1134),(302,1120),(320,1120))]),st((320,1120),(338,1120),(352,1106),(352,1088))],
 [deckV(784,880),st((480,448),(480,430),(494,416),(528,416)),st((352,1088),(352,1070),(366,1056),(408,1056))],
 [way([(544,448),(544,414)]),way([(416,1216),(416,1238),(406,1248),(376,1248)])]),
('north-palace','North palace',[
  way([(640,480),(684,480),(698,466)]),rnd(704,448),way([(710,466),(724,480),(800,480),(822,458)]),
  way([(694,436),(672,414),(672,368),(688,352),(697,352)]),
  hallV(832,416),way([(840,374),(862,352),(912,352),(928,368),(928,402)]),ovH(928,416),way([(952,416),(976,416)],12)],
 [unary_union([tap((696,352),(720,352)),st((719,352),(722,352),(736,366),(736,384))]),st((736,384),(736,402),(750,416),(768,416))],
 [deckH(976,1072,416),st((768,416),(786,416),(800,430),(800,472))],
 [way([(640,480),(610,480),(600,470),(600,440)])]),
('southwest-palace','Southwest palace',[
  way([(480,1344),(480,1376),(460,1396)]),rnd(448,1408),way([(438,1394),(420,1376),(368,1376),(352,1392),(352,1401)]),
  way([(460,1420),(480,1440),(480,1510),(504,1534)]),hallH(544,1536),way([(544,1566),(544,1620)]),
  ovH(544,1632),way([(568,1632),(592,1632)],12)],
 [unary_union([tap((352,1400),(352,1424)),st((352,1423),(352,1426),(366,1440),(384,1440))]),st((384,1440),(402,1440),(416,1454),(416,1472))],
 [deckH(592,688,1632),st((416,1472),(416,1490),(430,1504),(472,1504))],
 [way([(480,1344),(480,1319),(470,1309),(440,1309)])]),
('south-palace','South palace',[
  way([(688,1632),(712,1632)],12),ovH(736,1632),way([(736,1646),(736,1680),(752,1696),(800,1696)]),
  hallV(832,1696),way([(842,1738),(864,1760),(928,1760),(948,1740)]),rnd(960,1728),
  way([(948,1716),(928,1696),(928,1648),(944,1632),(996,1632),(1016,1612)]),hallV(1024,1568),
  way([(972,1732),(992,1752),(992,1808),(976,1824),(967,1824)])],
 [unary_union([tap((968,1824),(944,1824)),st((945,1824),(942,1824),(928,1810),(928,1792))])],
 [st((928,1792),(928,1774),(914,1760),(896,1760)),st((896,1760),(878,1760),(864,1746),(864,1694))],
 [])]
def mir(g): return scale(g,-1,1,origin=(1024,0))
names={'northwest-palace':('northeast-palace','Northeast palace'),'southwest-palace':('southeast-palace','Southeast palace')}
B=[]
for id,nm,*x in A:
    if id in names: B+= [(id,nm,*x),(*names[id],*[[mir(g) for g in a] for a in x])]
    else: B.append((id,nm,*[a+[mir(g) for g in a] for a in x]))
B.append(('lone-rooms','Lone round rooms',[rnd(1024,768),rnd(704,1088),rnd(1344,1088),rnd(1024,1408)],[],[],[]))
E_={'northwest-palace':[((528,407),(528,425)),((408,1047),(408,1065)),((536,448),(552,448)),((408,1216),(424,1216)),((410,784),(422,784)),((410,880),(422,880)),((471,448),(489,448)),((343,1088),(361,1088))],
'north-palace':[((768,407),(768,425)),((791,472),(809,472)),((640,472),(640,488)),((976,410),(976,422))],
'southwest-palace':[((472,1495),(472,1513)),((472,1344),(488,1344)),((592,1626),(592,1638)),((688,1626),(688,1638)),((407,1472),(425,1472))],
'south-palace':[((919,1792),(937,1792)),((855,1694),(873,1694)),((688,1626),(688,1638)),((896,1751),(896,1769))]}
m_=lambda L:[((2048-x,y),(2048-u,v)) for (x,y),(u,v) in L]
END={'northwest-palace':E_['northwest-palace'],'northeast-palace':m_(E_['northwest-palace']),'southwest-palace':E_['southwest-palace'],'southeast-palace':m_(E_['southwest-palace']),
 'north-palace':E_['north-palace']+m_(E_['north-palace']),'south-palace':E_['south-palace']+m_(E_['south-palace'])}
_w=[((408,1047),(408,1065))];_n=[((797,472),(809,472))];_s=[((855,1694),(873,1694))]
DROP={'northwest-palace':_w,'northeast-palace':m_(_w),'north-palace':_n+m_(_n),'south-palace':_s+m_(_s)}
def polys(g): return [p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon' and p.area>1]
def clean(g):
    out=[]
    for p in polys(g):
        p=p.buffer(.8,join_style=2).buffer(-1.6,join_style=2).buffer(.8,join_style=2) if p.area>300 else p
        for q in polys(p):
            q=q.simplify(.35)
            f=lambda r:[(round(x),round(y)) for x,y in r.coords]
            out.append(Polygon(f(q.exterior),[f(r) for r in q.interiors if Polygon(r).area>60]).buffer(0))
    return unary_union(out)
def d(p):
    return ' '.join('M'+' L'.join(f'{round(x)} {round(y)}' for x,y in list(r.coords)[:-1])+' Z' for r in [p.exterior,*p.interiors])
def lines(g):
    if g.is_empty: return []
    if g.geom_type=='LineString': gs=[g]
    else:
        gs=[x for x in g.geoms if x.geom_type=='LineString']
        m=linemerge(gs) if len(gs)>1 else gs[0]
        gs=list(getattr(m,'geoms',[m]))
    out=[]
    for l in gs:
        if l.length<2.5: continue
        c=[(round(x),round(y)) for x,y in l.coords]
        c=[p for i,p in enumerate(c) if i==0 or p!=c[i-1]]
        if len(c)>1: out.append(c)
    return out
n={'wall':0,'floor':0}
def nid(k): n[k]+=1; return f'{k}-{n[k]}'
body=[]
for id,nm,a,f,b,c in B:
    H=clean(unary_union(a)); T=[clean(g) for g in f]; F0=clean(unary_union([H,*T])); F1=[clean(g) for g in b] ; C=[clean(g) for g in c]
    U1=unary_union(F1) if F1 else Polygon(); UC=unary_union(C) if C else Polygon()
    if id=='north-palace': F1=[g for g in F1 if g.bounds[0]<1000 and g.bounds[2]<1050 or g.bounds[0]>1050 or 970<g.bounds[0]<980 and False]+[clean(b[0])]
    e=[f'<g id="{id}" data-name="{nm}">']
    for q in [H,*T]:
     for p in polys(q): e.append(f'<path id="{nid("floor")}" data-layer="floor-L0" class="rm-f-floor_built" d="{d(p)}"/>')
    for g in F1:
        for p in polys(g): e.append(f'<path id="{nid("floor")}" data-layer="floor-L1" class="rm-f-floor_built" d="{d(p)}"/>')
    for g in C:
        for p in polys(g): e.append(f'<path id="{nid("floor")}" data-layer="context" data-covered="no" class="rm-f-floor_built" d="{d(p)}"/>')
    ends=END[id] if id in END else []
    gaps=unary_union([LineString(x).buffer(.3,cap_style=2) for x in ends]) if ends else Polygon()
    w1=unary_union([p.exterior for g in F1 for p in polys(g)]).difference(gaps) if F1 else LineString()
    over=unary_union([U1,UC]).buffer(-.3)
    TOP=[t for q in [((472,1495),(472,1513)),((791,472),(809,472))] for t in (q,m_([q])[0])]
    g0=unary_union([LineString(x).buffer(.3,cap_style=2) for x in ends if x not in TOP]) if ends else Polygon()
    w0=unary_union([r for p in polys(F0) for r in [p.exterior,*p.interiors]]).difference(g0)
    vis=w0.difference(over); hid=w0.intersection(over)
    un=' data-unreached="1"' if id=='lone-rooms' else ''
    for lay,g in (('walls',vis),('walls',w1),('walls-hidden',hid)):
        for l in lines(g):
            closed=l[0]==l[-1]
            s=' '.join(f'{x},{y}' for x,y in (l[:-1] if closed else l))
            e.append(f'<{"polygon" if closed else "polyline"} id="{nid("wall")}" data-layer="{lay}" class="rm-s-wall_built"{un} points="{s}"/>')
    for (x,y),(u,v) in DROP.get(id,[]):  # the drop at the top of a stairway
        e.append(f'<polyline id="{nid("wall")}" data-layer="walls" class="rm-s-wall_built" points="{x},{y} {u},{v}"/>')
    e.append('</g>'); body+=e
src=open(R+'drawing.svg').read()
src=src[:src.index('</defs>')]+'</defs>\n</svg>\n'
# keep last round's ids: the nearest old shape of the same kind, layer and area
from lxml import etree
def shapes(t):
    out=[]
    for g in etree.fromstring(t.encode()):
        if not g.tag.endswith('}g'): continue
        for x in g:
            v=[float(k) for k in re.findall(r'-?\d+(?:\.\d+)?',x.get('points') or x.get('d'))]
            q=LineString(list(zip(v[::2],v[1::2])))
            out.append((x.get('id'),(g.get('id'),x.get('data-layer')),q))
    return out
new=src.replace('</svg>','\n'.join(body)+'\n</svg>')
old=shapes(open(R+'scratch/r1.svg').read()); now=shapes(new)
pairs=sorted((a[2].hausdorff_distance(b[2]),a[0],b[0]) for a in now for b in old if a[1]==b[1])
ids={};used=set()
for dist,a,b in pairs:
    if dist<40 and a not in ids and b not in used: ids[a]=b; used.add(b)
top={k:max(int(o[0].split('-')[1]) for o in old if o[0].startswith(k)) for k in n}
for a in now:
    if a[0] not in ids:
        k=a[0].split('-')[0]; top[k]+=1; ids[a[0]]=f'{k}-{top[k]}'
new=re.sub(r'id="((?:wall|floor)-\d+)"',lambda m:f'id="{ids[m[1]]}"',new)
open(R+'out/drawing.svg','w').write(new)
print(n)
