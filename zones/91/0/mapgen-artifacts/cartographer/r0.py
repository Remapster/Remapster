import re
f='out/drawing.svg'; s=open(f).read()
def pts(i): return re.search(r'<path id="%s"[^>]*? d="M([^"]+)"'%i,s)[1].split(' L')
def put(i,p):
    global s
    s,n=re.subn(r'(<path id="%s"[^>]*? d=")[^"]+'%i,lambda m:m[1]+'M'+' L'.join(p),s); assert n==1,i
start={'ledge-2':'724,1048 726,1044','ledge-3':'657,1084 662,1076','ledge-5':'786,1243 796,1229','ledge-7':'944,1084 938,1076',
'ledge-12':'1159,1099 1170,1090','ledge-15':'1230,1178 1225,1172','ledge-17':'785,1371 791,1364','ledge-20':'722,1402 727,1396',
'ledge-23':'1132,1496 1129,1492','ledge-4':'570,1294 564,1286 558,1284'}
end={'ledge-6':'880,1185 884,1191 888,1196','ledge-8':'1136,1377 1130,1388','ledge-18':'976,1571 981,1575 983,1580',
'ledge-21':'912,1602 922,1620','ledge-24':'1200,1667 1188,1683','ledge-4':'618,1321 620,1318'}
for i,a in start.items(): put(i,a.split()[::-1]+pts(i))
for i,a in end.items(): put(i,pts(i)+a.split())
put('wall-taae10',['950,1165','963,1178']); put('wall-t57462',['998,1548','1008,1534']); put('wall-t31c7b',['875,1367','886,1381'])
for n in range(25,34):
    s,k=re.subn(r'<path id="ledge-%d"[^>]*/>\n'%n,'',s); assert k==1
C=['1350,787 1350,791 1357,810 1358,835 1377,881','1418,945 1432,971','1483,1062 1480,1072 1472,1090 1471,1107','1395,1280 1388,1289 1365,1317 1344,1354 1344,1361']
new=''.join('<path id="chain-wall-%d" class="rm-s-wall" data-layer="walls" d="M%s"/>\n'%(k+1,c.replace(' ',' L')) for k,c in enumerate(C))
g='<g id="ridges" data-name="Pale Ridges">\n'; assert g in s
s=s.replace(g,g+new)
open(f,'w').write(s)
