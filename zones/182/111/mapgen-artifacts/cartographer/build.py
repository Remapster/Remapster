import re, math
from shapely.geometry import LineString, Polygon
def arc(cx,cy,r,a,b,n=12):  # degrees clockwise from north
    return [(round(cx+r*math.sin(math.radians(a+(b-a)*i/n))),round(cy-r*math.cos(math.radians(a+(b-a)*i/n)))) for i in range(n+1)]
B,N='b','n'
W=[
('terrace-j5',B,[(1127,579),*arc(1284,656,77,0,180),(977,733)]),
('terrace-g6',B,[(977,733),(977,835)]),
('terrace-j7',B,[(977,835),(1303,835)]),
('terrace-j7',N,[(1303,835),(1310,838),(1316,848),(1316,861),(1323,874),(1330,880),(1343,878),(1361,886)]),
('terrace-j7',B,[(1361,886),(1361,963),(1428,963)]),
('terrace-j7',N,[(1428,963),(1431,975),(1429,989)]),
('terrace-j7',B,[(1429,989),(977,989)]),
('terrace-g8',B,[(977,989),(977,1091)]),
('terrace-j9',B,[(977,1091),(1316,1091)]),
('terrace-j9',N,[(1316,1091),(1323,1094),(1332,1093),(1347,1098),(1354,1096),(1361,1098),(1367,1094),(1375,1094),(1387,1091)]),
('terrace-j9',B,[(1387,1091),(1431,1091)]),
('terrace-j9',N,[(1431,1091),(1438,1094),(1444,1104),(1444,1118),(1451,1130),(1457,1136),(1470,1134),(1489,1142)]),
('terrace-j9',B,[(1489,1142),(1489,1187)]),
('terrace-j9',N,[(1489,1187),(1476,1207),(1466,1217),(1463,1232),(1454,1235),(1450,1242),(1438,1245)]),
('terrace-j9',B,[(1438,1245),(1386,1245),(1386,1283),(1310,1283),(1310,1245),(977,1245)]),
('terrace-g10',B,[(977,1245),(977,1347)]),
('terrace-j11',B,[(977,1347),(1429,1347)]),
('terrace-j11',N,[(1429,1347),(1431,1356),(1440,1361),(1441,1373)]),
('terrace-j11',B,[(1441,1373),(1361,1373),(1361,1501),(1140,1501)]),
('terrace-j11',N,[(1140,1501),(1138,1488),(1140,1475)]),
('terrace-j11',B,[(1140,1475),(1207,1475),(1207,1373)]),
('terrace-g10',B,[(1207,1373),(875,1373),(875,1411),(798,1411),(798,1373),(751,1373)]),
('terrace-g10',N,[(751,1373),(746,1370),(740,1363),(734,1360),(722,1350),(708,1347),(705,1339),(698,1334),(695,1321)]),
('terrace-g10',B,[(695,1321),(695,1139)]),
('terrace-g10',N,[(695,1139),(707,1139),(710,1147),(721,1151)]),
('terrace-g10',B,[(721,1151),(721,1219),(798,1219),(798,1181),(875,1181),(875,1219),(1207,1219)]),
('terrace-j9',B,[(1207,1219),(1207,1117)]),
('terrace-g8',B,[(1207,1117),*arc(900,1040,77,180,360),(1207,963)]),
('terrace-j7',B,[(1207,963),(1207,861)]),
('terrace-g6',B,[(1207,861),(868,861)]),
('terrace-g6',N,[(868,861),(862,858),(855,859),(837,854),(831,855),(823,854),(817,857),(810,857),(798,861)]),
('terrace-g6',B,[(798,861),*arc(770,784,77,180,360),(798,707),(798,669),(875,669),(875,707),(1207,707)]),
('terrace-j5',B,[(1207,707),(1207,605),(1140,605)]),
('terrace-j5',N,[(1140,605),(1135,594),(1128,590),(1127,579)]),
]
for i,w in enumerate(W): assert w[2][-1]==W[(i+1)%len(W)][2][0],i
ring=[p for w in W for p in w[2][:-1]]
basin=[(812,1259),(861,1259),(874,1272),(874,1321),(861,1334),(812,1334),(799,1321),(799,1272)]
sq=lambda x,y:[(x,y),(x+10,y),(x+10,y+10),(x,y+10)]
closed=[('terrace-g10',basin),('terrace-g6',sq(831,779)),('terrace-j9',sq(1279,1163)),('terrace-j9',sq(1407,1163))]
edge=lambda i:W[i][2]
E_=lambda i,inner:edge(i)+inner   # natural edge, then back inside
patch=[
('terrace-g10',E_(22,[(698,1321),(712,1311),(727,1303),(740,1307),(752,1305),(765,1316),(766,1325),(761,1341),(763,1355),(757,1368)])),
('terrace-j7',E_(3,[(1349,896),(1334,899),(1318,896),(1303,890),(1298,880),(1297,857),(1295,843)])),
('terrace-j7',[(1284,929),(1297,925),(1311,927),(1313,937),(1307,947),(1297,956),(1285,951)]),
('terrace-j9',E_(11,[(1475,1152),(1460,1154),(1443,1153),(1425,1154),(1428,1138),(1427,1122),(1422,1108),(1424,1100)])),
('terrace-j9',E_(13,[(1427,1234),(1425,1222),(1419,1210),(1425,1197),(1424,1183),(1434,1175),(1444,1175),(1463,1179),(1480,1179)])),
('terrace-j9',E_(9,[(1380,1096),(1373,1105),(1362,1110),(1350,1103),(1337,1104),(1325,1101)])),
('terrace-g6',E_(30,[(808,852),(817,845),(823,842),(833,848),(845,845),(858,848),(863,854)])),
('terrace-g10',[(695,1240),(703,1240),(712,1246),(711,1256),(713,1268),(707,1276),(699,1284),(695,1283)]),
]
floor=Polygon(ring,[c for _,c in closed])
assert floor.is_valid
for a,p in patch:
    q=Polygon(p); assert q.is_valid,(a,p); print(a,round(q.area/10.24),'yalm2'); floor=floor.difference(q)
print(floor.geom_type,floor.is_valid,len(floor.interiors))
tr=[(m[1],LineString([tuple(map(float,x.split(','))) for x in re.findall(r'[\d.]+,[\d.]+',m[2])])) for m in re.finditer(r'<path id="([^"]+)"[^>]*? d="([^"]+)"',open('walls.svg').read())]
used=set()
def tid(pts,close=False):
    z=LineString(pts+[pts[0]] if close else pts).buffer(3)
    c=sorted(((l.intersection(z).length,i) for i,l in tr if i not in used and l.intersection(z).length>.6*l.length),reverse=True)
    if c and c[0][0]>8: used.add(c[0][1]); return c[0][1]
    return 'auto'
n=0
def d(p,z=False): return 'M'+' L'.join(f'{round(x)},{round(y)}' for x,y in p)+(' Z' if z else '')
areas={'terraces':[]}
names={'terraces':'Terraces','terrace-j5':'Terrace J-5','terrace-g6':'Terrace G-6','terrace-j7':'Terrace J-7','terrace-g8':'Terrace G-8','terrace-j9':'Terrace J-9','terrace-g10':'Fountain terrace G-10','terrace-j11':'Terrace J-11'}
for k in names: areas.setdefault(k,[])
areas['terraces'].append(f'<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="{" ".join(d(list(r.coords)[:-1],True) for r in [floor.exterior,*floor.interiors])}"/>')
for i,(a,p) in enumerate(patch): areas[a].append(f'<path id="floor-{i+2}" class="rm-f-floor_field" data-layer="floor-L0" d="{d(p,True)}"/>')
def wid(p,z=False):
    global n
    t=tid(p,z)
    if t=='auto': n+=1; t=f'wall-{n}'
    return t
M=[]
for a,k,p in W:  # one line through a built corner: no nib where two ends meet
    if M and k==B==M[-1][1]: M[-1][2]+=p[1:]; M[-1][3].append((LineString(p).length,a))
    else: M.append([a,k,list(p),[(LineString(p).length,a)]])
for _,k,p,l in M:
    a=max(l)[1]
    areas[a].append(f'<path id="{wid(p)}" class="{"rm-s-wall_built" if k==B else "rm-s-wall"}" data-layer="walls" d="{d(p)}"/>')
for a,p in closed: areas[a].append(f'<path id="{"wall-100" if p is basin else wid(p,True)}" class="rm-s-wall_built" data-layer="walls" d="{d(p,True)}"/>')
areas={k:v for k,v in areas.items() if v}
s=open('drawing.svg').read()
s=s.replace('</svg>',''.join(f'<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(v)+'\n</g>\n' for k,v in areas.items())+'</svg>')
open('out/drawing.svg','w').write(s); print(n,'own ids')
