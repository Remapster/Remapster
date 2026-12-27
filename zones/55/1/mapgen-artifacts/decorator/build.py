import pickle,re
from shapely.geometry import Point,Polygon
F=pickle.load(open('scratch/faces.pkl','rb'))
def at(x,y): return next(f for f in F if Polygon(f.exterior).contains(Point(x,y)))
def d(f): return ' '.join('M'+' L'.join(f'{round(x)},{round(y)}' for x,y in list(r.coords)[:-1])+' Z' for r in [f.exterior,*f.interiors])
def add(g,t):
    global s
    s=re.sub(rf'(<g id="{g}"[^>]*>\n)',lambda m:m[1]+t+'\n',s,count=1)
s=open('decor.svg').read()
W=lambda i,f:f'<path id="{i}" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="{d(f)}"/>'
add('west-beach',W('water-west',at(426,1021)))
add('east-beach',W('water-east',at(1629,1050)))
add('south-islands',W('water-south-bay',at(1030,1184)))
add('ship',W('water-ship-bay',at(1128,1118)))
def ln(g,i,p,c='rm-s-decoration',l='landmarks'):
    add(g,f'<path id="{i}" data-layer="{l}" class="{c}" d="M{" L".join(p.split())}"/>')
# coast past the drawn walls, as far as the game map draws it
ln('southeast-beach','coast-southeast','1390,1298 1400,1304 1412,1303 1426,1286 1446,1264 1465,1238','rm-s-decoration','decorations')
# boulders: one inner line each, the edge of the top
B={'west-beach':['873,1034 880,1030 889,1032 891,1042 885,1048','845,1060 850,1060 853,1068 859,1074'],
'east-beach':['1101,978 1108,975 1116,977 1119,986 1117,996','1143,957 1149,959 1152,967','1212,1029 1218,1031 1220,1038','1008,1107 1015,1105 1020,1111 1017,1119'],
'south-beach':['989,1273 997,1272 1003,1278 1001,1283','989,1316 996,1311 1005,1314 1009,1322 1007,1331']}
n=0
for g,ls in B.items():
    for p in ls:
        n+=1; ln(g,f'boulder-{n}',p,'rm-s-detail','decorations')
T={'stern':['1188,1121 1194,1123','1188,1126 1193,1127','1187,1130 1192,1131'],
'bow-west':['1196,1092 1202,1094','1195,1096 1201,1098','1194,1101 1200,1102'],
'bow-east':['1206,1094 1213,1096','1205,1099 1212,1101','1204,1103 1211,1105']}
for k,ls in T.items():
    for j,p in enumerate(ls,1): ln('ship',f'stair-{k}-{j}',p,'rm-s-stair','stairs')
s=s.replace('<path id="coast-southeast"','<path id="coast-southeast"')
open('out/decor.svg','w').write(s)
