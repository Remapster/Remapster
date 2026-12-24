import re
A=[('north-arm',lambda x,y:y<830),('west-loop',lambda x,y:x<740 and y<1300),('great-glade',lambda x,y:y<1240 and x<1060),
('south-east',lambda x,y:x>1240 and y>1375),('east-glade',lambda x,y:x>1400),('middle-path',lambda x,y:y<1335 and x>1025),('south-path',lambda x,y:True)]
crown=[(717,722),(750,819),(595,881),(782,915),(691,1041),(819,1009),(946,1005),(1005,978),(625,1164),(851,1297),(786,1389),(974,1389),(1067,1421),(1133,1394),(1196,1196),(1326,1229),(1292,1297),(1329,1452),(1395,1458),(1265,1548)]
trunk=[(590,947),(588,980),(846,1037),(844,1070),(718,1069),(723,1102),(978,1133),(1006,1165),(812,1166),(941,1170),(686,1197),(684,1230),(1075,1201),(913,1203),(1041,1196),(942,1235),(1230,1260),(912,1290),(850,1324),(1170,1325),(1228,1326),(1299,1358),(947,1362),(882,1363),(915,1390),(846,1421),(945,1427),(851,1454),(972,1454),(1036,1454),(1357,1486),(1390,1516),(1359,1523),(1354,1549),(1294,1555),(1330,1581),(1358,1580),(1292,1588),(1324,1614),(1010,1043)]
g={}
def put(x,y,s): g.setdefault(next(a for a,f in A if f(x,y)),[]).append((y,s))
for i,(x,y) in enumerate(sorted(crown),1):
    put(x,y,f'<use id="tree-{i}" data-layer="decorations" href="#rm-conifer" x="{x-16}" y="{y+8-54}" width="32" height="56"/>')
for i,(x,y) in enumerate(sorted(trunk),1):
    b=y+8
    put(x,y,f'<path id="trunk-{i}" data-layer="decorations" class="rm-f-tree" d="M{x-3} {b-28} Q{x-4} {b-8} {x-9} {b-1} Q{x} {b+2} {x+9} {b-1} Q{x+4} {b-8} {x+3} {b-28} Z"/>')
for i,(x,y) in enumerate([(656,1039),(912,1040),(912,1264),(1201,1231)],1):
    put(x,y,f'<use id="crystal-{i}" data-layer="landmarks" href="#rm-crystal" x="{x-10}" y="{y+5-30}" width="20" height="32"/>')
put(960,1215,'<rect id="outpost" data-layer="landmarks" class="rm-f-building rm-s-building" x="954" y="1210" width="12" height="10"/>')
t=open('decor.svg').read()
for a,l in g.items():
    t,n=re.subn(rf'(<g id="{a}"[^>]*>\n)',lambda m:m[1]+''.join(s+'\n' for _,s in sorted(l)),t); assert n==1,a
open('out/decor.svg','w').write(t)
