raise SystemExit("r0 only: decor.svg already holds this work")
import re,random
P='./'
trees=[(716,724,'north-arm'),(750,821,'north-arm'),(596,884,'west-woods'),(784,918,'west-woods'),(819,1011,'west-woods'),(691,1044,'west-woods'),(625,1168,'west-woods'),
(946,1006,'outpost-woods'),(1004,982,'outpost-woods'),(1196,1198,'east-woods'),(1346,1222,'east-woods'),(1293,1301,'east-woods'),
(851,1300,'south-woods'),(786,1391,'south-woods'),(990,1412,'south-woods'),(1067,1422,'south-woods'),(1132,1398,'south-woods'),
(1329,1455,'southeast-glades'),(1397,1461,'southeast-glades'),(1263,1551,'southeast-glades')]
trunks=[(590,951,'west-woods'),(588,987,'west-woods'),(718,1072,'west-woods'),(723,1108,'west-woods'),(846,1040,'west-woods'),(845,1075,'west-woods'),(812,1171,'west-woods'),(686,1201,'west-woods'),(685,1235,'west-woods'),
(1011,1050,'outpost-woods'),(978,1137,'outpost-woods'),(1006,1169,'outpost-woods'),(940,1174,'outpost-woods'),(914,1208,'outpost-woods'),(941,1240,'outpost-woods'),(1044,1199,'outpost-woods'),(1076,1205,'outpost-woods'),
(909,1297,'south-woods'),(851,1332,'south-woods'),(882,1370,'south-woods'),(947,1367,'south-woods'),(915,1395,'south-woods'),(846,1425,'south-woods'),(945,1433,'south-woods'),(851,1460,'south-woods'),(972,1460,'south-woods'),(1037,1460,'south-woods'),
(1170,1329,'east-woods'),(1228,1332,'east-woods'),(1230,1265,'east-woods'),(1299,1363,'east-woods'),
(1356,1490,'southeast-glades'),(1361,1528,'southeast-glades'),(1394,1521,'southeast-glades'),(1357,1555,'southeast-glades'),(1358,1585,'southeast-glades'),(1330,1585,'southeast-glades'),(1293,1560,'southeast-glades'),(1293,1593,'southeast-glades'),(1325,1620,'southeast-glades')]
import json
SHORT=json.load(open(P+'scratch/short.json')) if __import__('os').path.exists(P+'scratch/short.json') else {}
g={}
for i,(x,y,a) in enumerate(trees,1):
    s=[1,.94,1.06,.97,1.04][i%5]
    w,h=round(32*s,1),round(56*s,1); ax,ay=16*s,54*s
    m=f' transform="translate({2*x} 0) scale(-1 1)"' if i%2 else ''
    g.setdefault(a,[]).append((y,f'<use id="tree-{i}" data-layer="decorations" href="#rm-conifer" x="{x-ax:.1f}" y="{y-ay:.1f}" width="{w}" height="{h}"{m}/>'))
for i,(x,y,a) in enumerate(trunks,1):
    h=SHORT.get(str(i),[21,23,20,22][i%4])
    g.setdefault(a,[]).append((y,f'<path id="trunk-{i}" data-layer="decorations" class="rm-f-tree" d="M{x-6} {y}L{x-3} {y-5}L{x-2} {y-h}L{x+2} {y-h-1}L{x+3} {y-5}L{x+6} {y}L{x+1} {y+1}Z"/>'))
pits=[('west-woods','M646 1044L658 1044L659 1039L653 1033C649 1030 642 1033 642 1038C642 1041 644 1044 646 1044Z','M653 1033C649 1030 642 1033 642 1038C642 1041 644 1044 646 1044'),
('outpost-woods','M905 1036L907 1043L914 1043L917 1039L917 1034L914 1034L909 1029C905 1029 903 1032 905 1036Z','M909 1029C905 1029 903 1032 905 1036')]
pits+=[('south-woods','M902 1261L906 1270L914 1267L914 1260L907 1252C903 1251 899 1256 902 1261Z','M907 1252C903 1251 899 1256 902 1261'),
('east-woods','M1200 1226L1196 1226L1194 1233L1200 1238L1205 1237L1205 1233C1210 1230 1206 1224 1200 1226Z','M1205 1233C1210 1230 1206 1224 1200 1226')]
for i,(a,f,l) in enumerate(pits,1):
    g[a].insert(0,(0,f'<path id="pit-{i}" data-layer="landmarks" class="rm-s-building" d="{l}"/>'))
t=open(P+'decor.svg').read()
for a,l in g.items():
    l.sort(key=lambda q:q[0])
    t=re.sub(rf'(<g id="{a}"[^>]*>\n)',lambda m:m.group(1)+'\n'.join(q[1] for q in l)+'\n',t)
open(P+'out/decor.svg','w').write(t)
