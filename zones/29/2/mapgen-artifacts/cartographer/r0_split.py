import re
p='out/drawing.svg'; s=open(p).read()
def get(i): return re.search(r'(<path id="%s"[^>]* d=")([^"]+)("/>\n)'%i,s)
def pts(i): return re.findall(r'-?\d+,-?\d+',get(i).group(2))
def cut(P,a,b): i=P.index(a); return P[i:P.index(b,i)+1]
def d(P,z=False): return 'M'+' L'.join(P)+(' Z' if z else '')
def put(i,P):
    global s
    m=get(i); s=s[:m.start(2)]+d(P)+s[m.end(2):]
w=pts('wall-17'); w=['1604,1358']+w[w.index('1612,1355'):]
v=pts('wall-22')
S=str.split
heights=(['1554,1342']+cut(v,'1554,1337','1394,1178')[:-1]+['1394,1178'])
i=heights.index('1414,1230'); j=heights.index('1399,1192')
heights=heights[:i+1]+S('1405,1231 1400,1239 1395,1250 1391,1262 1386,1267 1381,1263 1384,1251 1389,1237 1394,1222 1395,1209')+heights[j:]
heights+=cut(v,'1382,1166','1335,1067')+S('1331,1058 1324,1053 1313,1049 1300,1045 1286,1041 1273,1038')+cut(v,'1255,1034','1197,1184')
heights+=S('1199,1192 1205,1204 1209,1217 1211,1230 1208,1235 1204,1230 1199,1217 1193,1206 1187,1199')+cut(v,'1177,1199','1068,1194')
heights+=S('1053,1199 1040,1201 1026,1203 1012,1202 1000,1200')+cut(v,'986,1198','962,1335')
long=S('954,1038 966,1040 980,1043 993,1047 1004,1049 1011,1054')
e=cut(v,'1042,1177','1015,1068'); e.reverse()
long+=e+S('1041,1186 1032,1189 1020,1190 1009,1189')
wst=cut(v,'943,1050','1005,1184'); wst.reverse(); long+=wst
north=cut(v,'1032,1041','973,1024')+S('977,1030 986,1033 997,1036 1008,1038 1019,1041')
east=cut(v,'1351,1042','1294,1018')+S('1294,1026 1301,1032 1313,1035 1325,1039 1338,1044')
put('wall-17',w); put('wall-22',heights)
new=''
for n,P in (('wall-30',north),('wall-31',long),('wall-32',east)):
    assert f'id="{n}"' not in s
    new+=f'<path id="{n}" class="rm-s-wall" data-layer="walls" data-unreached="1" d="{d(P,True)}"/>\n'
m=get('wall-22'); s=s[:m.end()]+new+s[m.end():]
open(p,'w').write(s)
from shapely.geometry import LineString,Polygon
f=lambda P:[tuple(map(int,q.split(','))) for q in P]
H=LineString(f(heights)); C=LineString(f(w)); print('simple',H.is_simple,C.is_simple)
G={k:Polygon(f(P)) for k,P in dict(north=north,long=long,east=east).items()}
for k,g in G.items(): print(k,g.is_valid,'to heights',g.exterior.distance(H),'to coast',g.exterior.distance(C),{q:round(g.distance(h),1) for q,h in G.items() if q!=k})
print('heights-coast',H.distance(C))
