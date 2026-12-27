import pickle,re,shapely
from shapely.geometry import Polygon,LineString,Point,box,MultiLineString
from shapely.geometry.polygon import orient
from shapely.ops import unary_union,linemerge,nearest_points,snap
full,water=pickle.load(open('scratch/full.pkl','rb'))
P=Polygon
rock={
'w1':[(100,642),(110,642),(126,652),(134,670),(138,689),(124,697),(90,697),(90,642)],
'w2':[(290,641),(282,641),(257,650),(251,670),(245,690),(258,697),(295,697)],
'w3':[(356,642),(366,642),(382,652),(390,670),(394,689),(380,697),(346,697),(346,642)],
'n':[(453,512),(461,521),(490,517),(505,505),(506,490),(504,474),(450,474)],
's':[(580,764),(590,756),(602,761),(620,762),(630,772),(635,785),(642,797),(575,797)],
'mw':[(893,963),(907,972),(901,990),(899,1005),(882,1017),(869,1024),(855,1024),(855,963)],
'me':[(1154,1092),(1141,1100),(1146,1120),(1155,1137),(1170,1146),(1181,1155),(1195,1155),(1195,1092)],
'k1':[(639,628),(652,625),(662,642),(672,637),(680,644),(694,641),(700,610),(639,600)],
'k2':[(1027,966),(1017,982),(1019,997),(1032,1005),(1042,1014),(1060,1014),(1060,966)],
'bn':[(1248,1257),(1260,1261),(1271,1255),(1271,1242),(1266,1232),(1240,1226),(1240,1257)],
'sp1':[(1304,1236),(1328,1230),(1328,1264),(1318,1268),(1308,1268),(1303,1262)],
'sp2':[(1292,1297),(1330,1297),(1330,1312),(1292,1312)],
'gap':[(1340,1262),(1347,1262),(1346,1275),(1345,1290),(1347,1306),(1350,1330),(1340,1330)],
'nc':[(730,440),(730,485),(752,488),(766,485),(780,471),(792,466),(792,440)],
'nc2':[(806,440),(806,478),(813,492),(840,492),(840,440)],
'wc':[(1447,1262),(1450,1285),(1442,1305),(1430,1318),(1470,1325),(1470,1262)],
}
g=full
for k,p in rock.items(): g=g.difference(P(p).buffer(0))
def big(g): return max(getattr(g,'geoms',[g]),key=lambda a:a.area)
# passage and data ends stay square: round only away from them
ends=[box(185,870,200,925),box(490,815,535,840),box(825,1130,842,1175),box(1645,1080,1685,1100),box(1590,745,1610,790)]
r=5.5
o=big(g.buffer(-r,quad_segs=4).buffer(r,quad_segs=4))
o=o.buffer(4,quad_segs=4).buffer(-4,quad_segs=4)
o=big(o.difference(P(rock['gap'])).buffer(0))
for e in ends: o=big(o.union(g.intersection(e)))
o=P(o.exterior,[i for i in o.interiors if P(i).area>92])
print('holes',[(round(P(i).area),[round(v) for v in P(i).bounds]) for i in o.interiors])
def rnd(p): return [(round(x),round(y)) for x,y in p]
o=o.simplify(1.7)
o=shapely.set_precision(o,1)
o=big(o)
# exit cuts
west=box(1500,1120,1706,1200).union(box(1500,1060,1700,1130))   # past z490
east=box(1480,734,1620,800)                                     # past z492
beyond1=o.intersection(west).intersection(box(1600,1060,1706,1200))
beyond2=o.intersection(east)
core=big(o.difference(box(1600,1060,1706,1200)).difference(east))
c1=big(beyond1.intersection(box(1672,1134,1706,1200)))
c2=big(beyond2.intersection(box(1480,734,1560,772)))
# passages: strips past the data end
c3=P([(191,881),(191,910),(228,909),(228,881)])
xs=[p for p in core.exterior.coords]
def endpts(f): return sorted(set(p for p in xs if f(p)))
eA=endpts(lambda p:188<=p[0]<=194 and 870<p[1]<925); eB=endpts(lambda p:828<=p[1]<=836 and 490<p[0]<535); eC=endpts(lambda p:829<=p[0]<=836 and 1130<p[1]<1175)
print(eA,eB,eC)
c3=P([eA[0],eA[-1],(eA[0][0]+38,eA[-1][1]),(eA[0][0]+38,eA[0][1])])
c4=P([eB[0],eB[-1],(eB[-1][0],eB[0][1]+38),(eB[0][0],eB[0][1]+38)])
c5=P([eC[0],eC[-1],(eC[0][0]-38,eC[-1][1]),(eC[0][0]-38,eC[0][1])])
# ledges: name,(points),snap start,snap end
f=lambda dx:[(127+dx,599),(150+dx,601),(162+dx,612),(167+dx,625),(168+dx,637),(166+dx,652)]
L=[('ledge-tbf4ff','west-cave',f(0),1,0),
('auto','west-cave',[(255,599),(232,602),(219,615),(215,630),(215,645),(218,660)],1,0),
('ledge-t1a59f','west-hall',f(256),1,0),
('auto','west-hall',[(550,514),(550,530),(540,544),(525,551),(507,551),(496,546)],1,0),
('auto','west-hall',[(624,731),(642,726),(660,730),(672,740),(678,755),(686,768)],0,1),
('auto','south-hall',[(931,1009),(936,1025),(934,1040),(922,1057),(907,1062),(895,1064)],0,1),
('auto','south-hall',[(1115,1136),(1110,1152),(1115,1172),(1125,1185),(1140,1190),(1151,1191)],0,1),
('auto','south-hall',[(887,870),(877,882),(876,890),(871,901)],1,1),
('ledge-tcd0e2','north-crossing',[(1296,880),(1281,889),(1264,906),(1259,914)],1,1),
('ledge-t7ab76','west-hall',[(550,646),(546,628),(541,607),(533,604),(494,607),(484,603),(477,608),(474,640),(476,655),(484,676),(492,683),(506,679),(534,678)],0,0),
('ledge-t12a06','south-hall',[(1018,1112),(1037,1117),(1056,1122),(1060,1130),(1057,1168),(1061,1179),(1056,1186),(1020,1190),(1003,1187),(990,1180),(982,1171),(987,1157),(987,1138)],0,0)]
tr={'wall-tbf8e8':('west-hall',[(489,622),(496,616),(505,614),(512,612),(530,616),(534,624),(534,640),(530,653),(524,657),(514,653),(504,654),(497,648),(490,640)]),
'wall-t989cc':('south-hall',[(996,1146),(999,1136),(1006,1131),(1018,1130),(1034,1133),(1042,1139),(1043,1146),(1038,1162),(1032,1170),(1024,1175),(1012,1176),(1002,1171),(998,1163),(994,1155)])}
walls0=core.boundary
led=[]; pts=[]
for n,a,p,s,e in L:
    p=list(p)
    for i,flag in ((0,s),(-1,e)):
        if flag:
            q=nearest_points(walls0,Point(p[i]))[0]; q=(round(q.x),round(q.y))
            print(n,a,'snap',p[i],'->',q); p[i]=q; pts.append(q)
    led.append((n,a,p))
def ins(ring):
    c=list(ring.coords)
    for q in pts:
        if q in c: continue
        d=[LineString([c[i],c[i+1]]).distance(Point(q)) for i in range(len(c)-1)]
        i=min(range(len(d)),key=d.__getitem__)
        if d[i]<1.5: c.insert(i+1,q)
    return c
core=P(ins(core.exterior),[ins(i) for i in core.interiors])
print('valid',core.is_valid)
w=[shapely.set_precision(x.simplify(1.5),1) for x in water]
floor=core
for x in w: floor=floor.difference(x)
for a,p in tr.values(): floor=floor.difference(P(p))
floor=shapely.set_precision(floor,1)
fl=[p for p in getattr(floor,'geoms',[floor]) if p.area>60]
print('floors',[(round(p.area),[round(v) for v in p.bounds]) for p in fl])
# areas, first match wins
A=[('west-cave',box(0,400,262,752)),('south-west-tunnel',box(0,752,262,1000)),('west-hall',box(262,400,700,900)),
('north-chamber',box(700,400,850,588)),('middle-hall',box(700,588,1070,890)),('south-hall',box(800,890,1182,1246)),
('north-east-tunnel',box(1220,600,1620,862)),('north-crossing',box(1100,850,1620,1016)),('north-crossing',box(1182,1016,1360,1100)),
('round-chamber',box(1360,1016,1575,1165)),('sanctuary-tunnel',box(1480,1165,1840,1330)),('sanctuary-tunnel',box(1575,1060,1840,1330)),
('east-chamber',box(1343,1165,1480,1420)),('root-crossing',box(1182,1165,1343,1420)),('south-chamber',box(980,1246,1182,1570)),('root-crossing',box(1182,1100,1480,1570)),('root-crossing',box(0,0,2048,2048))]
# openings
op=unary_union([LineString(x) for x in ((eA[0],eA[-1]),(eB[0],eB[-1]),(eC[0],eC[-1]))]+[box(1705,1100,1707,1200),box(1490,733,1560,735)])
wl=[]
for ring in [core.exterior,*core.interiors]:
    ln=LineString(ring.coords).difference(op.buffer(.3))
    rest=ln
    for n,b in A:
        x=rest.intersection(b); rest=rest.difference(b)
        if x.is_empty: continue
        ls=[q for q in getattr(x,'geoms',[x]) if q.geom_type=='LineString']
        m=linemerge(ls) if len(ls)>1 else ls[0]
        for q in getattr(m,'geoms',[m]):
            if q.length>2: wl.append((n,rnd(q.coords)))
def dd(p,z=False):
    o=[p[0]]
    for q in p[1:]:
        if q!=o[-1]: o.append(q)
    if z and o[0]==o[-1]: o=o[:-1]
    return 'M'+' L'.join(f'{x},{y}' for x,y in o)+(' Z' if z else '')
def pd(p):
    p=orient(p); return ' '.join(dd(rnd(r.coords),True) for r in (p.exterior,*p.interiors))
names={'west-cave':'West Cave','south-west-tunnel':'South-west Tunnel','west-hall':'West Hall','north-chamber':'North Chamber','middle-hall':'Middle Hall','south-hall':'South Hall','north-east-tunnel':'North-east Tunnel','north-crossing':'North Crossing','round-chamber':'Round Chamber','sanctuary-tunnel':'Sanctuary Tunnel','east-chamber':'East Chamber','root-crossing':'Root Crossing','south-chamber':'South Chamber'}
S={k:[] for k in ['caves',*names]}
F='rm-f-floor_field'
S['caves'].append('')
n=[0,0]
def fid(): n[0]+=1; return f'floor-{n[0]}'
def wid(): n[1]+=1; return f'wall-{n[1]}'
S['caves']=[f'<path id="{fid()}" class="{F}" data-layer="floor-L0" d="{pd(p)}"/>' for p in fl]
for a,c in (('sanctuary-tunnel',c1),('north-east-tunnel',c2),('south-west-tunnel',c3),('west-hall',c4),('south-hall',c5)):
    S[a].append(f'<path id="{fid()}" class="{F}" data-layer="context" d="{pd(c)}"/>')
for a,p in wl: S[a].append(f'<path id="{wid()}" class="rm-s-wall" data-layer="walls" d="{dd(p,p[0]==p[-1])}"/>')
for i,(k,(a,p)) in enumerate(tr.items()): S[a].append(f'<path id="{k}" class="rm-s-wall" data-layer="walls" d="{dd(p,True)}"/>')
k=0
for i,a,p in led:
    if i=='auto': k+=1; i=f'ledge-{k}'
    S[a].append(f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{dd(p)}"/>')
names={'caves':'Caves',**names}
t=open('drawing.svg').read()
body='\n'.join(f'<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(S[k])+'\n</g>' for k in names)
open('out/drawing.svg','w').write(t.replace('</svg>',body+'\n</svg>'))
print(len(wl),'walls',sum(len(p) for _,p in wl),'points')
