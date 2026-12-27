"""Builds out/drawing.svg from the walkable floor (rim, huts), the fort heights (banks) and measured gates, bridges, stairways."""
import sys, json
S='./'
sys.path.insert(0,S)
import numpy as np, shapely, measure
from shapely import Polygon, LineString, box, Point, set_precision
from shapely.geometry import shape
from shapely.ops import unary_union, linemerge
from scipy import ndimage as nd

def polys(g): return [p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon' and not p.is_empty]
def lines(g):
    g=linemerge(g) if g.geom_type in('MultiLineString','GeometryCollection') else g
    return [l for l in getattr(g,'geoms',[g]) if l.geom_type=='LineString' and l.length>2.5]
def smooth(g,r): return g.buffer(r).buffer(-2*r).buffer(r)
def whole(g): return set_precision(g,1)

# gates: towers left and right of a door 8 px wide
G={'gate-2k0':[[(704,819),(714,819),(714,852),(717,852),(717,860),(701,860),(701,852),(704,852)],
               [(701,868),(717,868),(717,876),(714,876),(714,909),(704,909),(704,876),(701,876)]],
   'gate-2ke':[[(719,1019),(728,1019),(728,1015),(734,1015),(734,1032),(728,1032),(728,1029),(719,1029)],
               [(742,1015),(748,1015),(748,1019),(757,1019),(757,1029),(748,1029),(748,1032),(742,1032)]],
   'gate-2kd':[[(975,826),(984,826),(984,823),(990,823),(990,840),(984,840),(984,836),(975,836)],
               [(998,823),(1004,823),(1004,826),(1013,826),(1013,836),(1004,836),(1004,840),(998,840)]],
   'gate-2k2':[[(1355,827),(1364,827),(1364,824),(1370,824),(1370,841),(1364,841),(1364,837),(1355,837)],
               [(1378,824),(1384,824),(1384,827),(1393,827),(1393,837),(1384,837),(1384,841),(1378,841)]],
   'gate-2k3':[[(1405,1038),(1415,1038),(1415,1047),(1418,1047),(1418,1054),(1402,1054),(1402,1047),(1405,1047)],
               [(1402,1062),(1418,1062),(1418,1068),(1415,1068),(1415,1078),(1405,1078),(1405,1068),(1402,1068)]],
   'gate-2k1':[[(1147,1166),(1157,1166),(1157,1200),(1160,1200),(1160,1207),(1144,1207),(1144,1200),(1147,1200)],
               [(1144,1215),(1160,1215),(1160,1222),(1157,1222),(1157,1256),(1147,1256),(1147,1222),(1144,1222)]]}
G={k:[Polygon(p) for p in v] for k,v in G.items()}
gates=unary_union([p for v in G.values() for p in v])

# footbridges: the middle line and half the width; they run a little past each bank
def bar(a,b,w): return LineString([a,b]).buffer(w/2,cap_style='flat')
B={'P19':((1182,924.5),(1199,924.5),7),'P16':((1438,925.5),(1455,925.5),7),'P17':((734,1052.5),(751,1052.5),7),
   'P15':((1250,990),(1250,1007),6),'P18':((1378,990),(1378,1007),6),'P9':((694.5,1233),(689.5,1255),7),
   'P7':((793,1276),(869,1234.5),7),'north':((896.5,1116),(896.5,1191),7)}
B={k:bar(*v) for k,v in B.items()}

# banks: ground under 1 yalm
f,k,o=measure.heights('fort',440,640,1620,1480)
f=np.where(np.isnan(f),20,f)
low=measure.mask_polygon(nd.median_filter(f,5)<1,k,o)
low=low.intersection(box(560,690,1480,1400))
extra=[]
for b in B.values():
    c=np.array(b.exterior.coords)[:4]; m=[(c[i]+c[(i+1)%4])/2 for i in range(4)]
    i=max((0,1),key=lambda i:np.hypot(*(m[i]-m[i+2]))); l=LineString([m[i],m[i+2]])
    q=LineString([l.interpolate(4),l.interpolate(l.length-4)]); extra.append(q.buffer(5,cap_style='flat'))
extra.append(Polygon([(693,855),(704,853),(722,850),(722,876),(704,875),(693,873)]))
st,k2,o2=measure.heights('stairways',440,640,1620,1480)
way=measure.mask_polygon((np.where(np.isnan(st),20,st)<0.5),k2,o2)
for q in ((723,1008,751,1040),(979,816,1009,848),(1359,816,1389,848),(1396,1043,1424,1073)): extra.append(way.intersection(box(*q)))
low=unary_union([low]+extra)
low=smooth(low,3.0)
low=[Polygon(p.exterior,[r for r in p.interiors if Polygon(r).area>900]) for p in polys(low) if p.area>600]
low=whole(unary_union(low).simplify(1.1))

wf=json.load(open(S+'walkable.geojson'))['features']
p0=[p for x in wf if x['properties']['piece']==0 for p in polys(shape(x['geometry']))]
p0=max(p0,key=lambda p:p.area)
outer=smooth(Polygon(p0.exterior).union(gates),3.0)
outer=whole(max(polys(outer),key=lambda p:p.area).simplify(1.0)).buffer(0)
# the slabs of the gate across the neck end at the rim, not past it
rim0=smooth(Polygon(p0.exterior).union(box(1144,1184,1160,1248)),3.0)
outer=whole(max(polys(rim0),key=lambda p:p.area).simplify(1.0)).buffer(0)
def patch(g,b,r):
    b=box(*b); return unary_union([g,g.buffer(r).buffer(-r).intersection(b)])
for b in ((940,725,972,765),(870,1036,925,1080),(1196,660,1236,692),(1345,1090,1378,1128),(1505,1040,1530,1072),(596,1332,620,1352)): outer=patch(outer,b,20)
outer=whole(max(polys(outer),key=lambda p:p.area).simplify(.8)).buffer(0)
low=whole(patch(low,(828,1300,860,1332),10).simplify(.8))
print('outer pts',len(outer.exterior.coords),'low',[(len(p.exterior.coords),len(p.interiors),[int(v) for v in p.bounds]) for p in polys(low)])

hut=[(886,1231),(906,1212),(930,1234),(956,1202),(972,1222),(1033,1148),(1041,1305),(768,1351),(714,1285),(771,1279),(695,1208),
     (625,1236),(632,1403),(769,1418),(728,812),(758,832),(835,835),(880,895),(814,752),(700,931)]
holes=[Polygon(r) for r in p0.interiors]
huts=[]
for x,y in hut:
    h=min(holes,key=lambda q:q.distance(Point(x,y)) - (q.area>150)*5)
    h=max(polys(h.buffer(-5).buffer(5)),key=lambda q:q.area)
    r=max(6,min(10,(h.area/np.pi)**.5)); c=h.centroid
    a=np.radians(np.arange(8)*45+22.5)
    huts.append(whole(Polygon([(c.x+r*np.cos(t),c.y+r*np.sin(t)) for t in a])))
    print('hut',(x,y),(round(c.x),round(c.y)),round(r,1))
t=np.radians(np.arange(8)*45+22.5)
tower=whole(Polygon([(819+13*np.cos(a),1189+13*np.sin(a)) for a in t]))
solid=unary_union(huts+[tower,gates])

# covered stairways: outer side, inner side (both from the mouth down), and the way past the cut
C={'stair-nw':([(725,982),(725,971),(729,963),(735,957),(741,953),(752,949),(764,949),(773,954),(779,961),(784,968),(785,976)],
               [(738,982),(737,976),(740,970),(748,963),(757,962),(765,966),(771,972),(773,976)],[(773,976),(785,976),(785,1008),(773,1008)]),
   'stair-n':([(981,874),(981,885),(986,893),(994,903),(1004,907),(1018,907),(1029,902),(1039,893),(1041,881)],
              [(994,874),(993,880),(995,888),(1003,893),(1012,894),(1020,892),(1026,887),(1029,881)],[(1029,881),(1041,881),(1041,849),(1029,849)]),
   'stair-ne':([(1386,790),(1386,778),(1381,767),(1374,761),(1365,757),(1347,757),(1337,764),(1329,773),(1327,783)],
               [(1374,790),(1374,778),(1365,771),(1353,770),(1345,774),(1339,783)],[(1327,783),(1339,783),(1356,803),(1345,809)]),
   'stair-e':([(1450,1068),(1462,1066),(1474,1061),(1480,1050),(1484,1041),(1484,1030),(1480,1021),(1472,1012),(1466,1008),(1457,1008)],
              [(1450,1055),(1459,1055),(1466,1051),(1470,1043),(1470,1034),(1466,1026),(1457,1020)],[(1457,1008),(1457,1020),(1425,1033),(1425,1021)])}
cov={k:Polygon(v[0]+v[1][::-1]) for k,v in C.items()}
covall=unary_union(list(cov.values()))

RA=[((1295,879),(1307,867)),((1231,943),(1243,931)),((1393,943),(1381,931)),((657,1229),(671,1243))]
ramps=unary_union([LineString(q).buffer(4,cap_style='flat') for q in RA])
X=608; W=576
main=box(X,600,1700,1500).union(box(550,1050,1700,1500)); strip=box(W,771,X,957)
cut=LineString([(X,600),(X,1050)]).buffer(0.6)
low_m=whole(low.intersection(main)); 
high=outer.difference(low).difference(solid).difference(box(560,600,618,766)).difference(box(560,962,618,1050))
out=[]; n={}
def fmt(cs,close=False):
    pts=[]
    for x,y in cs:
        q=(round(x),round(y))
        if not pts or pts[-1]!=q: pts.append(q)
    if close and pts[0]==pts[-1]: pts.pop()
    return 'M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if close else '')
def pd(p): return ' '.join(fmt(r.coords,True) for r in [p.exterior,*p.interiors] if Polygon(r).area>6)
A={}
def put(area,kind,d,layer,cls,more=''):
    n[kind]=n.get(kind,0)+1
    A.setdefault(area,[]).append((layer,f'<path id="{kind}-{n[kind]}" class="{cls}" data-layer="{layer}"{more} d="{d}"/>'))
def where(g):
    c=g.representative_point() if g.geom_type=='Polygon' else g.interpolate(.5,normalized=True)
    return ('east-ways' if c.x>1100 else 'south-west-basin' if c.y>1080 else 'north-west-ways')
FL='rm-f-floor_field'
for p in polys(high.intersection(main)):
    if p.area>200: put('high-ground' if p.area>50000 else where(p),'floor',pd(p),'floor-L0',FL)
for p in polys(low_m.difference(solid)):
    if p.area>60: put(where(p),'floor',pd(p),'floor-L0',FL)
for p in polys(outer.difference(low).intersection(strip))+polys(low.intersection(strip)):
    if p.area>60: put('exit-pashhow','floor',pd(p),'context',FL)
for k,v in C.items():
    c=cov[k].difference(low)
    for p in polys(c):
        if p.area>60: put(k,'floor',pd(p),'floor-L0','rm-f-paper')
    put(k,'floor',fmt(v[2],True),'context','rm-f-paper',' data-covered="yes"')
    q=v[2]
    ends=[(q[0],q[3]),(q[1],q[2])]
    for side in v[:2]:
        e=min(ends,key=lambda e:Point(e[0]).distance(Point(side[-1])))
        m=LineString(e).interpolate(26); side=side[:-1]+[e[0],(m.x,m.y)]
        for l in lines(LineString(side).difference(low)): put(k,'wall',fmt(l.coords),'walls','rm-s-trail')
for k,b in B.items():
    bb=b.intersection(low.buffer(2))
    bb=max(polys(bb),key=lambda q:q.area)
    put('footbridges','floor',pd(bb),'floor-L1',FL)
    cs=list(b.exterior.coords)[:4]
    e=sorted((LineString([cs[i],cs[(i+1)%4]]) for i in range(4)),key=lambda l:-l.length)[:2]
    for l in e:
        for q in lines(l.intersection(low.buffer(.5))): put('footbridges','wall',fmt(q.coords),'walls','rm-s-wall_built')
bars=unary_union(list(B.values()))
rim=outer.boundary.intersection(main).difference(box(560,600,618,766)).difference(box(560,962,618,1050)).difference(cut).difference(gates)
for l in lines(rim): put('high-ground','wall',fmt(l.coords,l.is_ring),'walls','rm-s-wall')
bank=low.boundary.intersection(main.union(box(W+2,800,X+1,900))).difference(LineString([(W,800),(W,900)]).buffer(3)).difference(gates).difference(covall)
bank=bank.difference(ramps)
for l in lines(bank.difference(bars)): put(where(l),'wall',fmt(l.coords,l.is_ring),'walls','rm-s-wall')
for k,v in G.items():
    for p in v:
        q=p.intersection(outer) if k=='gate-2k1' else p
        put('gates','wall',pd(max(polys(q),key=lambda z:z.area)),'walls','rm-s-wall_built')
for h in huts: put('huts','wall',pd(h),'walls','rm-s-wall')
put('huts','wall',pd(tower),'walls','rm-s-wall_built')
names={'exit-pashhow':'Way to Pashhow Marshlands [S]','high-ground':'High ground','north-west-ways':'North-west sunken ways','south-west-basin':'South-west basin',
 'east-ways':'East sunken ways','footbridges':'Footbridges','stair-nw':'Stairway west','stair-n':'Stairway north-west','stair-ne':'Stairway north-east','stair-e':'Stairway east','gates':'Gates','huts':'Huts and tower'}
head=open(S+'drawing.svg').read().split('</defs>')[0]+'</defs>\n'
order={'context':0,'floor-L0':1,'floor-L1':2,'walls-hidden':3,'walls':4}
s=head
for a,nm in names.items():
    s+=f'<g id="{a}" data-name="{nm}">\n'+'\n'.join(x for _,x in sorted(A.get(a,[]),key=lambda e:order[e[0]]))+'\n</g>\n'
open(S+'out/drawing.svg','w').write(s+'</svg>\n')
print(n,len(s))
