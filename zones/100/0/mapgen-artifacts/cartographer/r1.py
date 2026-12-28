import re,json
from shapely.geometry import Polygon
p='out/drawing.svg';s=open(p).read()
P=lambda t:[tuple(map(int,q.split(','))) for q in re.findall(r'-?\d+,-?\d+',t)]
D=lambda a,c=0:'M'+' L'.join('%d,%d'%q for q in a)+(' Z' if c else '')
ch=[]
def setd(i,d):
    global s
    s,n=re.subn(r'(<path id="%s"[^>]*? d=")[^"]*'%i,lambda m:m[1]+d,s);assert n==1,i;ch.append(i)
def getd(i):return re.search(r'<path id="%s"[^>]*? d="([^"]*)'%i,s)[1]
els=[(m[1],P(m[2])) for m in re.finditer(r'<path id="(wall-[^"]+)"[^>]*? d="([^"]*)"',s)]
def byend(x,y):
    c=[(i,q) for i,q in els if q[-1]==(x,y) and len(q)<5];assert len(c)==1,(x,y,c);return c[0]
def tail(end,new):
    i,q=byend(*end);setd(i,D([q[0]]+new));print(end,i,[q[0]]+new)
# down-right necks: hill A, its neighbour at A+32,+32
for (ax,ay),e1,e2 in [((928,768),(940,779),(946,784)),((864,960),(878,971),(886,978)),((992,992),(1006,1003),(1013,1011)),((1120,1472),(1134,1483),(1142,1490)),((1184,1504),(1200,1518),(1206,1525))]:
    tail(e1,[(ax+13,ay+7),(ax+19,ay+13)]);tail(e2,[(ax+21,ay+20)])
# up-right necks: hill A, neighbour at A+32,-32
for (ax,ay),e1,e2 in [((960,800),(972,788),(978,784)),((1056,1184),(1067,1173),(1074,1168))]:
    tail(e1,[(ax+13,ay-7),(ax+18,ay-13)]);tail(e2,[(ax+21,ay-20)])
tail((914,1584),[(917,1580)])
i,q=byend(1275,1512);setd(i,D([q[0],(1254,1524),(1258,1519)]))
setd('wall-t1087f',D([(1288,1508),(1293,1512),(1295,1517)]))
hill=[(905,1600),(903,1595),(898,1593),(893,1595),(890,1600),(892,1606),(896,1609)]
rock=[(1312,1529),(1306,1531),(1304,1536),(1307,1542),(1312,1544)]
setd('wall-tee415',D(hill,1));setd('wall-t144b1',D(rock,1))
n=max(int(k) for k in re.findall(r'id="wall-(\d+)"',s))
new=''
for k,a in enumerate([[(903,1595),(909,1593),(914,1587)],[(1306,1531),(1305,1524),(1302,1519)],[(1265,1517),(1272,1512)]]):
    new+=f'<path id="wall-{n+1+k}" class="rm-s-wall" data-layer="walls" d="{D(a)}"/>\n';ch.append(f'wall-{n+1+k}')
s=s.replace('<g id="south-field" data-name="South Field">\n','<g id="south-field" data-name="South Field">\n'+new,1)
# field wall
setd('wall-t54704',getd('wall-t54704').replace('1044,1454','1040,1454').replace('1044,1424','1040,1424'))
r=next(i for i,q in els if (1042,1454) in q);setd(r,getd(r).replace('1042,1454','1040,1454'))
w=next(i for i,q in els if q==[(1298,1424),(1311,1424)]);setd(w,'M1298,1424 L1312,1424')
# pond: contour of the water, corners cut once
c=P('905,1327 909,1329 909,1334 911,1337 915,1337 926,1334 930,1334 935,1337 938,1341 938,1346 935,1352 937,1359 934,1366 936,1369 940,1370 950,1368 956,1366 963,1366 970,1368 977,1371 985,1369 989,1366 996,1366 1001,1364 1008,1366 1012,1369 1017,1369 1018,1366 1014,1361 1011,1359 1010,1353 1007,1351 998,1351 993,1354 988,1353 982,1350 976,1349 966,1352 962,1354 958,1354 953,1351 950,1346 950,1342 953,1337 951,1331 954,1322 952,1319 948,1318 941,1318 932,1322 924,1322 919,1324 912,1321 906,1318 903,1319 902,1322')
sm=[]
for a,b in zip(c,c[1:]+c[:1]):
    for t in(.25,.75):
        q=(round(a[0]+(b[0]-a[0])*t),round(a[1]+(b[1]-a[1])*t))
        if not sm or q!=sm[-1]:sm.append(q)
rings=[P(x) for x in getd('floor-1').split('Z') if x.strip()]
out=[]
for k,g in enumerate(rings):
    if (904,1319) in g and len(g)<40:g=sm
    g=[(1040,1454) if q==(1042,1454) else q for q in g]
    if k==0:
        a=g.index((1311,1526));g[a:a+3]=rock
        a=g.index((905,1600));g[a:a+4]=hill
        g=[(1312,y) if x==1311 else (x,y) for x,y in g]
    out.append(g)
assert Polygon(out[0],out[1:]).is_valid
setd('floor-1',' '.join(D(g,1) for g in out))
open(p,'w').write(s);json.dump(ch,open('scratch/ch.json','w'));print(ch)
