"""Builds out/drawing.svg for 169/2: one polygon per area, walls = edges of their union, ledges by hand."""
import re
from shapely.geometry import Polygon, LineString, MultiLineString, box, Point
from shapely.ops import unary_union, linemerge
P=Polygon; L=LineString
def oct_(cx,cy): return P([(cx-6,cy-19),(cx+6,cy-19),(cx+19,cy-6),(cx+19,cy+6),(cx+6,cy+19),(cx-6,cy+19),(cx-19,cy+6),(cx-19,cy-6)])
def sgn(p,q):
    f=lambda a:(a>0)-(a<0); return (f(q[0]-p[0]),f(q[1]-p[1]))
def way(pts,cut=None):
    """a 12 px way along a centre line; cut = (outer, inner) chamfer at bends"""
    parts=[]
    for p,q in zip(pts,pts[1:]):
        d=sgn(p,q); e=[]
        for r,s in ((p,-1),(q,1)):
            k=6 if r in pts[1:-1] else 0
            e.append((r[0]+s*k*d[0],r[1]+s*k*d[1]))
        (x0,y0),(x1,y1)=e
        parts.append(box(min(x0,x1)-6*abs(d[1]),min(y0,y1)-6*abs(d[0]),max(x0,x1)+6*abs(d[1]),max(y0,y1)+6*abs(d[0])))
    u=unary_union(parts)
    for i in range(1,len(pts)-1):
        if not cut: break
        c=pts[i]; a=sgn(c,pts[i-1]); b=sgn(c,pts[i+1])
        O=(c[0]-6*a[0]-6*b[0],c[1]-6*a[1]-6*b[1]); I=(c[0]+6*a[0]+6*b[0],c[1]+6*a[1]+6*b[1])
        at=lambda p,m,n:(p[0]+m*a[0]+n*b[0],p[1]+m*a[1]+n*b[1])
        if cut=='tunnel':
            u=u.difference(P([O,at(O,19,0),at(O,5,5),at(O,0,19)]))
            u=u.union(P([I,at(I,7,0),at(I,2,2),at(I,0,7)]))
        else: u=u.difference(P([O,at(O,cut,0),at(O,0,cut)]))
    return u
T=lambda f,g:type(g)([f(*p) for p in (g.exterior.coords if g.geom_type=='Polygon' else g.coords)])
rot=lambda x,y:(1920-x,2176-y); mir=lambda x,y:(x+320,2240-y); tr=lambda x,y:(832+y-1088,1248+x-1248)
mirr=lambda x,y:(y-128,x+128)

A={}       # area -> dict(name, L0 polygon, L1 polygons, ledges, hidden, unreached)
def area(i,name,poly,un=False): A[i]=dict(name=name,poly=poly,L1=[],ledge=[],hid=[],un=un); return A[i]

# canal halls: north, and the south one turned by 180 degrees
nc=P([(898,858),(902,853),(917,853),(922,850),(947,850),(954,853),(1005,853),(1009,858),(1009,870),(1005,875),(902,875),(898,870)])
nl=[L([(934,863),(955,863),(957,859),(1001,859),(1001,869),(906,869),(906,859),(921,859),(925,856),(948,856)]),L([(995,859),(995,869)]),L([(898,858),(898,870)])]
nh=[L([(898,859),(906,859)]),L([(898,869),(906,869)])]; nb=box(898,859,906,869)
a=area('north-canal','North canal',nc); a['ledge']=nl;a['hid']=nh;a['L1']=[nb]
a=area('south-canal','South canal',T(rot,nc)); a['ledge']=[T(rot,g) for g in nl];a['hid']=[T(rot,g) for g in nh];a['L1']=[T(rot,nb)]
wc=P([(794,1026),(789,1030),(789,1132),(794,1137),(806,1137),(811,1133),(811,1079),(819,1079),(834,1064),(834,1048),(819,1033),(811,1033),(811,1030),(806,1026)])
wl=[L([(806,1051),(816,1051),(816,1042),(805,1042),(805,1032),(795,1032),(795,1129),(805,1129),(805,1070),(816,1070),(816,1061),(806,1061)]),L([(795,1123),(805,1123)]),L([(794,1026),(806,1026)])]
wh=[L([(795,1026),(795,1032)]),L([(805,1026),(805,1032)])]; wb=box(795,1026,805,1032)
a=area('west-canal','West canal',wc); a['ledge']=wl;a['hid']=wh;a['L1']=[wb]
a=area('middle-canal','Middle canal',T(mir,wc)); a['ledge']=[T(mir,g) for g in wl];a['hid']=[T(mir,g) for g in wh];a['L1']=[T(mir,wb)]
a=area('east-canal','East canal',P([(1114,911),(1109,915),(1109,998),(1114,1003),(1210,1003),(1214,998),(1214,986),(1210,981),(1207,981),(1207,973),(1192,958),(1176,958),(1161,973),(1161,981),(1131,981),(1131,915),(1126,911)]))
a['ledge']=[L([(1179,986),(1179,976),(1170,976),(1170,987),(1125,987),(1125,918),(1115,918),(1115,997),(1207,997),(1207,987),(1198,987),(1198,976),(1189,976),(1189,986)]),L([(1115,925),(1125,925)]),L([(1214,986),(1214,998)])]
a['hid']=[L([(1207,987),(1214,987)]),L([(1207,997),(1214,997)])];a['L1']=[box(1207,987,1214,997)]

# the two big halls
def hall(entry): return entry
eh=P([(1178,1058),(1184,1065),(1174,1075),(1174,1101),(1203,1130),(1238,1130),(1238,1140),(1242,1144),(1254,1144),(1258,1140),(1258,1130),(1293,1130),(1322,1101),(1322,1075),(1293,1046),(1258,1046),(1258,1036),(1254,1032),(1242,1032),(1238,1036),(1238,1046),(1203,1046),(1194,1056),(1190,1053)])
flipx=lambda x,y:(2496-x,y); flipy=lambda x,y:(x,2176-y); both=lambda x,y:(2496-x,2176-y)
q=L([(1196,1079),(1196,1085),(1181,1085),(1181,1078),(1206,1053),(1213,1053),(1213,1085),(1204,1085),(1204,1079)])
bay=L([(1219,1085),(1219,1053),(1240,1053),(1243,1051),(1243,1047),(1253,1047),(1253,1051),(1256,1053),(1277,1053),(1277,1085),(1219,1085)])
half=[q,T(flipx,q),bay,L([(1240,1053),(1240,1085)]),L([(1256,1053),(1256,1085)]),L([(1242,1032),(1254,1032)])]
hl=half+[T(flipy,g) for g in half]
h1=[L([(1243,1032),(1243,1047)]),L([(1253,1032),(1253,1047)]),L([(1213,1067),(1219,1067)]),L([(1213,1074),(1219,1074)]),L([(1277,1067),(1283,1067)]),L([(1277,1074),(1283,1074)])]
hh=h1+[T(flipy,g) for g in h1]+[L([(1244,1085),(1244,1091)]),L([(1252,1085),(1252,1091)])]
b1=[box(1243,1032,1253,1047),box(1213,1067,1219,1074),box(1277,1067,1283,1074)]
hb=b1+[T(flipy,g) for g in b1]+[box(1244,1085,1252,1091)]
a=area('east-hall','East hall',eh); a['ledge']=hl;a['hid']=hh;a['L1']=hb
wh_=P([(806,1182),(811,1184),(819,1174),(845,1174),(874,1203),(874,1238),(884,1238),(888,1242),(888,1254),(884,1258),(874,1258),(874,1293),(864,1303),(868,1306),(868,1318),(861,1317),(854,1311),(845,1322),(819,1322),(790,1293),(790,1258),(780,1258),(776,1254),(776,1242),(780,1238),(790,1238),(790,1203),(800,1193),(794,1186),(794,1182)])
a=area('west-hall','West hall',wh_); a['ledge']=[T(tr,g) for g in hl];a['hid']=[T(tr,g) for g in hh];a['L1']=[T(tr,g) for g in hb]

# round halls; the south-east one is the north-west one turned by 180 degrees
nw=P([(883,982),(909,982),(919,992),(925,987),(928,986),(936,986),(936,998),(930,998),(928,1001),(938,1011),(938,1037),(909,1066),(883,1066),(874,1057),(870,1060),(870,1064),(858,1064),(858,1055),(864,1047),(854,1037),(854,1011)])
ring=L([(929,1034),(929,1046)])
arc=L([(886,1025),(886,1020),(891,1015),(897,1014)])  # platform over the foot of the two curved stairs
nq=[P([(878,1000),(887,991),(906,991),(914,1000),(903,1011),(899,1009),(887,1009)]),P([(872,1006),(881,1015),(881,1026),(883,1031),(872,1042),(863,1033),(863,1015)])]
eq=P([(920,1006),(929,1015),(929,1034),(910,1034),(904,1027),(905,1021)])
rl=[L(p.exterior.coords) for p in nq]+[L(eq.exterior.coords),T(mirr,L(eq.exterior.coords)),ring,T(mirr,ring),arc]
a=area('north-west-hall','North-west round hall',nw); a['ledge']=rl
se=P([(1011,1110),(1037,1110),(1046,1119),(1050,1117),(1050,1112),(1062,1112),(1062,1121),(1056,1129),(1066,1139),(1066,1165),(1056,1175),(1060,1178),(1064,1178),(1064,1190),(1053,1190),(1046,1184),(1037,1194),(1011,1194),(1001,1184),(995,1190),(984,1190),(984,1178),(991,1178),(992,1175),(982,1165),(982,1139)])
a=area('south-east-hall','South-east round hall',se); a['ledge']=[T(rot,g) for g in rl]

# ways and round rooms
exit_way=way([(992,742),(992,800),(1056,800),(1056,858)],5)
area('entrance','Way from Windurst Walls',unary_union([exit_way,box(1009,858,1126,870),box(1114,858,1126,911)]))
area('north-room','North round room',unary_union([box(986,875,998,909),oct_(992,928)]))
a=area('warp-room','Warp room',unary_union([oct_(1056,928),box(1050,947,1062,993),box(1008,982,1062,993),box(1006,984,1008,990)]))
a=area('furnished-room','Furnished room',unary_union([box(991,979,1006,1005),box(963,988,991,995)])); a['ledge']=[L([(1001,979),(1001,995)])]
area('north-west-way','Way to the north-west hall',box(936,986,963,998))
area('lower-corridor','Lower corridor',unary_union([box(994,1005,1000,1008),box(992,1008,1002,1041),P([(992,1041),(1002,1041),(1003,1046),(1003,1050),(1037,1050),(1037,1062),(990,1062),(990,1046)]),oct_(1056,1056)]))
area('west-way','Way on the west',unary_union([box(730,1024,742,1062),box(730,1050,789,1062)]))
area('north-west-link','Way from the west canal',unary_union([box(811,1114,870,1126),box(858,1064,870,1126)]))
area('south-west-link','Way to the west hall',box(794,1137,806,1182))
area('south-way','South way and round room',unary_union([box(868,1306,911,1318),box(922,1323,934,1357),oct_(928,1376)]))
area('middle-way','Way to the middle canal',box(1064,1178,1109,1190))
area('middle-room','Middle round room',unary_union([oct_(1120,1056),box(1114,1075,1126,1103)]))
area('east-way','Way to the east hall',box(1178,1003,1190,1053).union(P([(1178,1053),(1190,1053),(1178,1058)])))
mid=P([(952,1051),(968,1051),(978,1061),(988,1051),(991,1050),(1000,1050),(1000,1062),(994,1062),(986,1071),(997,1080),(997,1096),(987,1106),(991,1110),(981,1120),(977,1116),(968,1125),(952,1125),(943,1115),(934,1124),(934,1178),(984,1178),(984,1190),(927,1190),(922,1185),(922,1119),(933,1106),(923,1096),(923,1080),(933,1070),(929,1066),(939,1056),(943,1061)])
area('middle-hall','Middle hall',mid)
ramp=unary_union([way([(1000,1056),(1056,1056),(1056,1075)],6)])
a=area('ramp','Ramp',box(1050,1075,1062,1112)); a['L1']=[ramp]

# deep tunnels
north=unary_union([way([(864,760),(864,928),(800,928),(800,1026)],'tunnel'),box(832,794,864,806),box(864,858,898,870),box(768,986,800,998),box(861,755,867,760),oct_(864,736)])
area('north-tunnel','North tunnel',north)
east=unary_union([way([(1214,992),(1248,992),(1248,1032)],'tunnel')]); area('east-tunnel','East tunnel',east)
south=unary_union([way([(1248,1144),(1248,1184),(1184,1184),(1184,1248)],'tunnel'),way([(1224,1248),(1056,1248),(1056,1352)],'tunnel'),box(1114,1214,1126,1248),box(1022,1306,1056,1318),box(1224,1245,1229,1251),oct_(1248,1248),box(1053,1352,1059,1357),oct_(1056,1376)])
area('south-tunnel','South tunnel',south)
west=unary_union([way([(776,1248),(736,1248),(736,1184),(672,1184)],'tunnel'),way([(672,1224),(672,1120),(504,1120)],'tunnel'),way([(608,1120),(608,1056),(576,1056)],'tunnel'),way([(544,1120),(544,1184),(504,1184)],'tunnel')]
  +[box(669,1224,675,1229),oct_(672,1248),box(499,1117,504,1123),oct_(480,1120),box(499,1181,504,1187),oct_(480,1184)])
area('west-tunnel','West tunnels',west,True)
area('small-tunnel','Basin east of the west hall',unary_union([box(888,1242,904,1254),box(904,1245,909,1251),oct_(928,1248)]),True)

ctx=[('exit',box(986,730,1024,742)),('p1',box(544,1050,576,1062)),('p2',box(730,992,742,1024)),('p3',box(736,986,768,998)),('p4',box(800,794,832,806))]
opens=unary_union([L([(986,742),(998,742)]),L([(576,1050),(576,1062)]),L([(730,1024),(742,1024)]),L([(768,986),(768,998)]),L([(832,794),(832,806)])])

lines=lambda g:[x for x in (g.geoms if hasattr(g,'geoms') else [g]) if x.geom_type=='LineString' and x.length>0.5]
def merge(g):
    ls=lines(g)
    if not ls: return []
    m=linemerge(ls) if len(ls)>1 else ls[0]
    return lines(m)
# two sheets: the ramp's upper stretch and the middle hall lie over the lower corridor
upper=unary_union([A['middle-hall']['poly'],ramp])
low=unary_union([v['poly'] for k,v in A.items() if k!='middle-hall'])
seamU=unary_union([L([(1050,1075),(1062,1075)]),L([(984,1178),(984,1190)])])
seamL=unary_union([opens,L([(1050,1075),(1062,1075)]) if False else L([(984,1178),(984,1190)])])
BU=upper.boundary.difference(seamU); BL=low.boundary.difference(seamL.buffer(1e-6))
cover=upper
hidden_low=BL.intersection(cover.buffer(-1e-9)); 
n={'wall':0,'ledge':0,'floor':0}; 
def nid(k): n[k]+=1; return f'{k}-{n[k]}'
fmt=lambda c:f'{round(c[0])},{round(c[1])}'
def simp(cs):
    cs=[(round(x),round(y)) for x,y in cs]; out=[]
    for c in cs:
        if out and c==out[-1]: continue
        out.append(c)
    cl=out[0]==out[-1]
    i=1
    while i<len(out)-1:
        (ax,ay),(bx,by),(cx,cy)=out[i-1:i+2]
        if (bx-ax)*(cy-by)==(by-ay)*(cx-bx): out.pop(i)
        else: i+=1
    if cl and len(out)>4:
        (ax,ay),(bx,by),(cx,cy)=out[-2],out[0],out[1]
        if (bx-ax)*(cy-by)==(by-ay)*(cx-bx): out=out[1:-1]+[out[1]]
    return out,cl
def ln(g,layer,kind='wall',un=False):
    pts,cl=simp(g.coords); u=' data-unreached="1"' if un else ''
    d='M'+' L'.join(fmt(p) for p in (pts[:-1] if cl else pts))+(' Z' if cl else '')
    return f'<path id="{nid(kind)}" data-layer="{layer}" class="rm-s-wall_built"{u} d="{d}"/>'
def fl(g,layer):
    out=[]
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        if p.geom_type!='Polygon' or p.area<1: continue
        d=' '.join('M'+' L'.join(fmt(c) for c in simp(r.coords)[0][:-1])+' Z' for r in [p.exterior,*p.interiors])
        out.append(f'<path id="{nid("floor")}" data-layer="{layer}" class="rm-f-floor_built" fill-rule="evenodd" d="{d}"/>'.replace(' fill-rule="evenodd"',''))
    return out
body=[]; done=None
for k,v in A.items():
    el=[]; p=v['poly']
    f=p if done is None or k=='middle-hall' else p.difference(done)
    el+=fl(f,'floor-L1' if k=='middle-hall' else 'floor-L0')
    if k!='middle-hall': done=p if done is None else done.union(p)
    for b in v['L1']: el+=fl(b,'floor-L1')
    src=BU if k=='middle-hall' else BL
    mine=src.intersection(p.boundary)
    vis=mine if k=='middle-hall' else mine.difference(cover.buffer(1e-6))
    for g in merge(vis): el.append(ln(g,'walls',un=v['un']))
    if k=='ramp':
        for g in merge(BU.intersection(ramp.boundary)): el.append(ln(g,'walls'))
    for g in v['ledge']: el.append(ln(g,'walls','ledge',v['un']))
    if k!='middle-hall':
        # only what the ramp truly covers: not what lies on the ramp's own edge
        for g in [] if k=='lower-corridor' else merge(mine.intersection(cover.buffer(1e-6)).difference(BU.buffer(1e-6))): el.append(ln(g,'walls-hidden'))
    for g in v['hid']: el.append(ln(g,'walls-hidden'))
    body.append(f'<g id="{k}" data-name="{v["name"]}">\n'+'\n'.join(el)+'\n</g>')
body.append('<g id="ways-on" data-name="Ways on">\n'+'\n'.join(x for _,g in ctx for x in fl(g,'context'))+'\n</g>')
src=open('drawing.svg').read(); head=src[:src.index('</defs>')+7]
open('out/drawing.svg','w').write(head+'\n'+'\n'.join(body)+'\n</svg>\n')
print(n,'low parts',getattr(low,'geoms',[low]).__len__())
