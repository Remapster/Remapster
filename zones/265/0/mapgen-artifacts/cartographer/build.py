import re,json,sys,numpy as np,contourpy,random
from scipy import ndimage as N
from shapely.geometry import LineString,Polygon,Point,MultiPolygon
from shapely.ops import unary_union,linemerge
random.seed(4)
T={}
for m in re.finditer(r'id="(wall-t\w+)"[^>]* d="([^"]*)"',open('walls.svg').read()):
  T[m[1][6:]]=[tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',m[2])]
def t(k,a=None,b=None):
  p=T[k]
  if a:
    i=min(range(len(p)),key=lambda i:Point(p[i]).distance(Point(a)));j=min(range(len(p)),key=lambda i:Point(p[i]).distance(Point(b)))
    p=p[i:j+1] if i<=j else p[j:i+1][::-1]
  return list(p)
R=lambda k,*a:t(k)[::-1]
simp=lambda p,e:[(round(x),round(y)) for x,y in LineString(p).simplify(e).coords]
# ---- outer edge, clockwise from the east side of the north-west spur
outer=[
 ('7ea0c',R('7ea0c')[0:]),
 ('b1636',[(752,637),(754,632),(763,629),(778,629)]),
 ('90c01',[(778,629),(789,629),(798,630),(806,632),(821,629),(840,632),(853,629)]),
 ('1c175',[(853,629),(866,631),(873,641)]),
 ('d7a37',R('d7a37')+[(942,630)]),
 ('4b959',[(942,630)]+R('4b959')[1:]+[(1072,662)]),
 ('auto',[(1072,662),(1086,664),(1094,673),(1099,685),(1107,692),(1120,694),(1134,693),(1160,695),(1184,694),(1199,691)]),
 ('4d770',t('4d770',(1199,691),(1284,693))+[(1289,710),(1287,719)]),
 ('93b67',[(1287,719)]+R('93b67')[:-3]+[(1357,807)]),
 ('3beda',[(1357,807),(1358,799),(1363,796),(1363,786),(1360,780),(1357,771),(1362,763),(1372,762),(1376,768)]),
 ('beac2',[(1376,768),(1389,767),(1398,762),(1407,765)]),
 ('708d8',[(1407,765),(1409,776),(1403,780),(1404,791),(1410,802),(1409,811),(1396,813),(1390,809),(1381,811)]),
 ('6a39b',R('6a39b')),
 ('791ac',[(1408,956),(1408,960)]+R('791ac')),
 ('bef59',[(1424,972),(1421,968),(1413,969)]+R('bef59')[1:]),
 ('6520f',[(1389,1006)]+t('6520f')[:-1]),
 ('18d9c',[(1357,1132),(1361,1143),(1374,1146),(1378,1151),(1377,1160),(1371,1163),(1373,1169)]),
 ('e7624',R('e7624')),
 ('8bfe8',[(1360,1196),(1357,1192),(1348,1195)]+t('8bfe8')[1:-1]),
 ('dd356',[(1264,1209),(1256,1212),(1252,1222)]+R('dd356')),
 ('bcbd6',[(1360,1308),(1363,1300),(1358,1286),(1358,1278),(1363,1274),(1372,1275),(1376,1280),(1387,1278)]),
 ('1940c',R('1940c')),
 None, # Moh Gates
 ('189d0',t('189d0',(1445,1406),(1392,1324))),
 ('d7a81',[(1392,1324),(1390,1320),(1380,1322)]+t('d7a81',(1376,1324),(1238,1428))),
 ('3e080',[(1238,1428),(1222,1428),(1212,1427),(1202,1426),(1189,1423),(1182,1427),(1162,1427)]),
 ('ec3b7',[(1162,1427)]+t('ec3b7',(1144,1427),(866,1423))+[(858,1426),(846,1428)]),
 ('f3e4f',t('f3e4f',(831,1431),(619,1342))),
 None, # Woh Gates
 ('4c553',[(617,1331)]+R('4c553')[1:]),
 ('9aa92',[(583,1115)]+t('9aa92',(585,1110),(635,883))),
 ('6a41d',[(635,883)]+t('6a41d',(616,878),(617,760))),
 ('d488c',[(617,760),(634,757),(646,757)]),
 ('982e7',[(646,757)]+t('982e7',(668,757),(679,740))+t('982e7',(681,740),(678,695))+[(672,693)]),
 None, # spur
]
outer[0]=('7ea0c',R('7ea0c'))
# drop the banks inside the loop of the eastern ways
isl=[
 ('6b67a',t('6b67a')),
 ('24d08',[(1356,1053),(1343,1055),(1340,1051)]+t('24d08',(1335,1049),(1329,1067))+[(1331,1070),(1344,1071)]),
 ('fb7e9',t('fb7e9')),
 ('2d2bb',[(1265,1200),(1254,1198),(1248,1190),(1250,1176),(1257,1166),(1257,1150),(1254,1135),(1254,1115),(1258,1101),(1252,1076),(1258,1057),(1256,1046),(1250,1035),(1249,1020),(1256,1011),(1269,1006)]),
 ('e9503',[(1269,1006),(1274,1006),(1283,1002),(1296,1004)]),
]
def chain(segs):
  out=[];ring=[];last=None
  for s in segs:
    if s is None: last=None;continue
    p=simp(s[1],1.0)
    p=[q for i,q in enumerate(p) if i==0 or q!=p[i-1]]
    if last: 
      if last!=p[0]: p=[last]+p
    out.append((s[0],p));ring+=p;last=p[-1]
  return out,ring
OW,ring=chain(outer);IW,iring=chain(isl)
P=Polygon(ring);I=Polygon(iring)
for n,q in(('outer',P),('island',I)):
  from shapely.validation import explain_validity
  print(n,explain_validity(q),round(q.area))
# ---- terrace edges from the heights
H=np.load('scratch/H.npy');S=N.gaussian_filter(N.median_filter(np.where(np.isfinite(H),H,90.),5),2.5)
C={}
def con(L,a,b,pre=[],post=[],e=1.3):
  if L not in C: C[L]=[c/4+[500,480] for c in contourpy.contour_generator(z=S).lines(L)]
  best=min(C[L],key=lambda c:max(np.hypot(*(c-a).T).min(),np.hypot(*(c-b).T).min()))
  i,j=np.hypot(*(best-a).T).argmin(),np.hypot(*(best-b).T).argmin()
  d=max(np.hypot(*(best-a).T).min(),np.hypot(*(best-b).T).min())
  if d>6: print('far',L,a,b,round(d,1))
  p=best[i:j+1] if i<=j else best[j:i+1][::-1]
  if np.allclose(best[0],best[-1]) : 
    q=(np.vstack([best[i:],best[:j+1]]) if i>j else np.vstack([best[j:],best[:i+1]])[::-1])
    if LineString(q).length<LineString(p).length:p=q
  p=N.gaussian_filter1d(p,9,axis=0,mode='nearest')
  return simp(pre+[tuple(x) for x in p]+post,e)
LG=[
 ('982e7',con(55,(646,764),(767,696),[(646,757)],[(764,686),(764,673)]),0),
 ('b1636',con(55,(778,634),(779,683),[(778,629)]),0),
 ('46887',con(39,(590,1111),(673,1040),[(585,1110)],[(678,1035),(698,1034)]),0),
 ('0d5d7',con(39,(690,1047),(1070,668),[],[(1072,662)]),0),
 ('400fa',con(23,(1133,698),(877,1287),[(1134,693)]),0),
 ('f3e4f',con(23,(864,1301),(845,1424),[(862,1279)],[(845,1429)]),0),
 ('353d9',con(7.5,(1198,695),(1058,1146),[(1199,691)],[(1064,1149),(1084,1149)]),0),
 ('13479',con(7.5,(1072,1138),(1163,1423),[],[(1162,1427)]),0),
 ('d7a81',con(7.5,(1221,1424),(1155,990),[(1222,1428)]),0),
 ('4d770',con(7.5,(1168,979),(1283,719),[(1170,1003)],[(1287,719)]),0),
 ('2d2bb',con(23,(1250,1101),(1250,1145),[(1258,1101)],[(1257,1150)]),1),
]
# ---- lava cracks: centre lines read off the heights, drawn as pits
K=['775,723 775,740 778,752 781,761 786,760 790,755 800,755 812,756','836,755 850,756 866,757 870,763 872,773 871,784 876,793',
'781,761 776,768 777,778 782,787','711,817 711,830 712,841 717,848 730,850 738,856 748,851 760,850 773,846',
'738,856 743,866 742,877 735,882 725,884 716,886 713,893 712,902 716,911','870,820 871,830 870,845 876,856','871,882 890,883 903,884 911,891',
'905,697 913,692 925,690 936,686','938,730 943,724 960,721 970,725 975,730',
'903,914 903,930 906,942 915,946 930,950 935,958 935,967 931,974 935,985 936,1000 940,1008 950,1011 958,1007 963,1004 968,1015 970,1030 974,1042',
'931,974 920,979 906,985','963,1004 968,998 969,988 975,981 985,979 1004,980','1028,980 1045,981 1060,978 1063,966 1067,956 1074,954 1080,948 1090,950 1096,960 1097,974 1101,985 1097,992 1097,1003 1102,1010 1115,1012 1124,1018 1128,1030 1126,1040 1112,1044 1100,1040 1088,1044 1071,1045 1066,1055 1065,1068 1072,1075 1088,1076 1100,1076',
'1067,956 1067,945 1063,930 1059,918','1124,1076 1145,1077 1161,1077','1026,886 1031,898 1036,913','998,1109 1000,1097 1000,1088 1004,1079 1015,1076 1029,1070',
'904,1139 918,1140 934,1135','1003,1131 999,1142 999,1158 1003,1166 1015,1170 1027,1173 1031,1185 1028,1196 1015,1202 1000,1202 985,1205 974,1206 969,1213 968,1228 968,1240','968,1264 967,1280 970,1294 980,1298 994,1301 1000,1312 1004,1322 995,1331 980,1332 970,1337 967,1350 965,1359 955,1363 932,1364','908,1364 890,1364 874,1362',
'1004,1322 1012,1333 1030,1328','1028,1196 1032,1210 1033,1225 1038,1236','1136,1201 1122,1203 1105,1205 1098,1212 1096,1225 1102,1236','1160,1168 1160,1190 1156,1205','1189,1066 1193,1078 1193,1095 1193,1107','836,1300 840,1315 845,1330','1033,1370 1045,1363 1063,1358',
'648,1106 665,1107 676,1109 679,1118 681,1132 682,1142 688,1145 695,1139 716,1140','740,1140 760,1140 770,1141 774,1150 776,1160 777,1172 780,1178 776,1185 777,1195 781,1202 795,1204 812,1204','836,1204 855,1204 868,1202 879,1209',
'682,1142 680,1155 682,1167 687,1173','780,1178 787,1174 800,1170 808,1165','807,979 806,995 809,1010 813,1018','812,1074 808,1082 808,1095 814,1108','840,1078 855,1076 872,1076 880,1071']
parts=[]
for k in K:
  p=[tuple(map(float,q.split(','))) for q in k.split()]
  ln=LineString(p); n=max(2,int(ln.length//7)); rs=[random.uniform(3.4,4.9) for _ in range(n+1)]
  rs[0]=rs[-1]=3.2
  pts=[ln.interpolate(i/n,normalized=True) for i in range(n+1)]
  parts+=[unary_union([a.buffer(r),b.buffer(s)]).convex_hull for a,b,r,s in zip(pts,pts[1:],rs,rs[1:])]
U=unary_union(parts).buffer(1).buffer(-1)
pits=[]
for g in U.geoms:
  g=Polygon(g.exterior).simplify(.9);pits.append([(round(x),round(y)) for x,y in g.exterior.coords][:-1])
PG=unary_union([Polygon(p) for p in pits]);print('pits',len(pits),[len(p) for p in pits], PG.is_valid,PG.difference(P).area)
# ---- ponds
ponds=[Polygon(t('eb17a')+R('6fe82')+R('439ef'))]+[Polygon(t(k)) for k in 'b8f53 e6ed4 3c64c bef43 9ecad 96bf5 2c5fc 37418 2cc5d 40a93'.split()]
ponds=[p.buffer(-3).buffer(3).simplify(.7) for p in ponds]
print('ponds',[(round(p.area),p.is_valid) for p in ponds])
# ---- write
def d(p,z=0): return 'M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if z else '')
F=P.difference(I).difference(PG).difference(unary_union(ponds))
assert F.geom_type=='Polygon' or print(F.geom_type,[round(g.area) for g in F.geoms])
gs=list(F.geoms) if F.geom_type!='Polygon' else [F]
gs=[g for g in gs if g.area>30]
rd=lambda c:[(round(x),round(y)) for x,y in c][:-1]
out={}
A=lambda a,s:out.setdefault(a,[]).append(s)
for i,g in enumerate(gs): A('basalt-fields',f'<path id="floor-{i+1}" class="rm-f-floor_field" data-layer="floor-L0" d="'+' '.join(d(rd(r.coords),1) for r in [g.exterior,*g.interiors])+'"/>')
moh=OW[[o[0] for o in OW].index('1940c')][1][-1],OW[[o[0] for o in OW].index('189d0')][1][0]
woh=OW[[o[0] for o in OW].index('f3e4f')][1][-1],OW[[o[0] for o in OW].index('4c553')][1][0]
spur=OW[-1][1][-1],OW[0][1][0]
print(moh,woh,spur)
ctx=[('moh-gates-way','yes',[moh[0],(1452,1395),(1456,1392),(1463,1391),(1471,1393),(1478,1398),(1482,1406),(1482,1416),(1475,1416),(1476,1406),(1470,1400),(1460,1400),(1452,1403),moh[1]]),
('woh-gates-way','yes',[woh[0],(612,1339),(607,1336),(592,1336),(587,1341),(588,1350),(585,1357),(576,1357),(580,1349),(580,1343),(584,1336),(591,1331),(600,1328),(609,1329),woh[1]]),
('north-west-spur','no',[spur[0],(671,687),(673,682),(677,677),(679,670),(678,663),(677,656),(687,656),(689,663),(686,672),(682,679),(681,686),spur[1]])]
for a,c,p in ctx: A(a,f'<path id="floor-{10+[c[0] for c in ctx].index(a)}" class="rm-f-floor_field" data-layer="context" data-covered="{c}" d="{d(p,1)}"/>')
n=[0];used=set()
cut={}
def wid(k,pre='wall'):
  if k!='auto' and (k) not in used: used.add(k);return f'{pre}-t{k}'
  if k!='auto': cut[k]=cut.get(k,0)+1;return f'{pre}-t{k}.{cut[k]}'
  n[0]+=1;return f'{pre}-{n[0]}'
east={'3beda','beac2','708d8','791ac','bef59','6520f','18d9c','e7624','8bfe8','bcbd6','1940c','189d0','6b67a','24d08','fb7e9'}
for k,p in OW+IW: A('eastern-ways' if k in east else 'basalt-fields',f'<path id="{wid(k)}" class="rm-s-wall" data-layer="walls" d="{d(p)}"/>')
for k,p,u in LG:
  g=LineString(p).difference(PG.buffer(.1))
  for q in (g.geoms if g.geom_type!='LineString' else [g]):
    if q.length<7: continue
    best=max(T,key=lambda i:0 if i in used else q.intersection(LineString(T[i]).buffer(3)).length)
    ov=0 if best in used else q.intersection(LineString(T[best]).buffer(3)).length
    k=best if ov>.5*q.length else 'auto'
    A('terraces',f'<path id="{wid(k,"ledge")}" class="rm-s-wall" data-layer="walls"{" data-unreached=%s1%s"%(chr(34),chr(34)) if u else ""} d="{d([(round(x),round(y)) for x,y in q.coords])}"/>')
for i,p in enumerate(pits): A('lava-cracks',f'<path id="wall-{100+i}" class="rm-s-wall" data-layer="walls" data-pit="1" d="{d(p,1)}"/>')
nm={'basalt-fields':'Basalt fields','terraces':'Terraces','lava-cracks':'Lava cracks','eastern-ways':'Eastern ways','moh-gates-way':'Way to Moh Gates','woh-gates-way':'Way to Woh Gates','north-west-spur':'North-west spur'}
head=open('drawing.svg').read().rsplit('</svg>',1)[0]
open('out/drawing.svg','w').write(head+''.join(f'<g id="{a}" data-name="{nm[a]}">\n'+'\n'.join(v)+'\n</g>\n' for a,v in out.items())+'</svg>\n')
