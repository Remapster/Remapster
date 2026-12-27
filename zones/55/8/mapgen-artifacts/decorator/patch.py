p='scratch/build.py';s=open(p).read()
import re
s=re.sub(r"NE=Polygon\(\[.*?\]\)","NE=Polygon([(1202,625),(1190,620),(1176,618)]+CN+[(1300,0),(2048,0),(2048,1240)]+CE[::-1]+[(1226,922),(1222,911),(1228,902),(1238,896),(1267,829),(1274,793),(1268,760),(1230,720),(1209,717),(1203,705),(1225,695),(1254,674),(1240,640),(1213,640)])",s,flags=re.S)
s=re.sub(r"SO=Polygon\(\[.*?\]\)","SO=Polygon(CS+[(1120,2048),(660,2048)]+CW[::-1]+[(788,1216),(788,1210),(780,1203),(777,1196),(780,1187),(787,1179),(776,1179),(772,1175),(775,1165),(781,1162),(790,1165),(796,1168),(806,1168),(845,1204),(858,1210),(870,1210),(973,1210),(973,1260)])",s,flags=re.S)
s=s.replace("# land past","""CN=[(1168,612),(1161,605),(1157,595),(1160,585),(1168,576)]
CE=[(1240,935),(1250,942),(1262,954),(1268,946),(1279,940),(1299,956),(1286,975),(1290,993),(1301,1004),(1320,1018),(1338,1006),(1349,1015),(1386,1021)]
CS=[(997,1280),(1002,1288),(1003,1299),(994,1310),(992,1321),(1001,1330),(1008,1347),(1020,1358),(1023,1376)]
CW=[(782,1248),(772,1263),(785,1274),(802,1296),(798,1316),(789,1336),(772,1358),(770,1381)]
# land past""")
i=s.index("G.setdefault('wreck-east'"); j=s.index("D=open(")
s=s[:i]+"""def coast(id,p): return '<path id="%s" data-layer="decorations" data-unreached="1" class="rm-s-decoration" d="M%s"/>'%(id,' L'.join('%d,%d'%q for q in p))
def arrow(id,x,y,a): return '<use id="%s" data-layer="decorations" href="#rm-one-way" x="%d" y="%d" width="112" height="40" transform="rotate(%d %d %d)"/>'%(id,x-44,y-21,a,x,y)
def add(k,*v): G.setdefault(k,[]).extend(v)
add('ways-on',coast('coast.north-east',[(1176,618)]+CN),coast('coast.east',CE),coast('coast.south',CS),coast('coast.south-west',CW),
 coast('coast.south-rock-n',[(973,1300),(982,1303),(994,1310)]),coast('coast.south-rock-s',[(992,1321),(986,1336),(984,1352),(982,1368)]))
add('wreck-east',stairs('stairs.east-fore-w',(1190,839),(1197,839),(0,9),3),stairs('stairs.east-fore-e',(1200,839),(1207,839),(0,9),3),stairs('stairs.east-stern',(1189,871),(1195,871),(0,8),3))
add('wreck-north',stairs('stairs.north-fore-w',(1114.4,664.8),(1118.2,670),(8.9,-4.7),3),stairs('stairs.north-fore-e',(1119.2,674.2),(1123.4,679.4),(8.8,-5.3),3),stairs('stairs.north-stern',(1147.8,658.7),(1150.3,662.3),(8.5,-5.2),3))
add('wreck-south',stairs('stairs.south-fore-w',(1059,1229),(1062.3,1233.7),(9.2,-7.2),3),stairs('stairs.south-fore-e',(1066.5,1237.5),(1070.2,1241.7),(8,-7.7),3),stairs('stairs.south-stern',(1082.5,1207.4),(1086.2,1211.6),(6.8,-6.6),3))
add('wreck-west',stairs('stairs.west-fore-n',(885,1104),(886,1110),(9,-1.3),3),stairs('stairs.west-fore-s',(885.5,1115),(886.5,1121),(9,-1.3),3),stairs('stairs.west-stern',(854.5,1107),(855.3,1112),(8.5,-1.2),3))
add('main',arrow('drop.east',1120,885,90),arrow('drop.south',957,1050,0))
add('north-east',arrow('drop.north-east',1254,830,90))
add('south',arrow('drop.south-wreck',881,1175,0))
"""+s[j:]
open(p,'w').write(s)
