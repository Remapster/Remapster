import re
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union
P='out/drawing.svg'; s=open(P).read()
pts=lambda t:[tuple(map(int,p.split(','))) for p in re.findall(r'-?\d+,-?\d+',t)]
def sub(a,b,n):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
# walls and floor get a point where a shore meets them (on the line already)
for a,m,b in [("1534,914","1530,902","1528,896"),("1404,1016","1414,1019","1428,1023"),("701,1390","697,1383","689,1368"),("1041,1374","1050,1375","1058,1376"),("1001,1447","1008,1443","1015,1439")]:
    n=0
    for u,v in ((a,b),(b,a)):
        n+=s.count(f"{u} L{v}"); s=s.replace(f"{u} L{v}",f"{u} L{m} L{v}")
    print(m,n); assert n==2
# compose lays a room's own floor over the water, so the hall is floor with cave walls, open at the door
sub('<path id="floor-4" class="rm-s-room" data-layer="interiors" data-sub-area="hall"','<path id="wall-127" class="rm-s-wall" data-layer="walls"',1)
G8="886,973 901,974 903,984 905,993 911,1002 904,1009 894,1011 881,1007 881,1016 877,1024 869,1028 861,1039 853,1037 846,1030 838,1022 841,1015 853,1010 861,998 879,988"
g=pts(G8)
ponds={}   # name: (area group, ring, islands)
for i,(x,c) in enumerate([(-128,'F'),(0,'G'),(128,'H')]):
    ponds[c+'-8']=('crossings',[(a+x,b) for a,b in g],[])
    ponds[c+'-9']=('crossings',[(a+x,2176-b) for a,b in g],[])
ponds['E-10']=('west-tunnel',pts("617,1265 625,1269 627,1279 623,1295 635,1296 640,1302 651,1311 656,1318 652,1326 647,1331 641,1337 633,1333 626,1321 617,1315 609,1302 601,1292 590,1288 589,1278 595,1274 608,1270"),[])
ponds['E-11']=('west-tunnel',pts("636,1413 634,1406 635,1398 642,1393 651,1398 657,1403 665,1403 672,1397 678,1391 681,1385 689,1381 697,1383 701,1390 701,1400 693,1413 688,1438 676,1451 660,1460 655,1458 653,1476 647,1494 627,1494 622,1484 622,1458 619,1446 628,1439 635,1431 637,1424"),[])
ponds['L-8']=('north-caves',pts("1530,902 1523,903 1511,900 1503,903 1493,911 1486,922 1490,930 1481,934 1479,923 1470,922 1459,934 1449,934 1442,937 1435,951 1434,963 1437,968 1446,969 1446,977 1441,979 1434,974 1423,981 1415,991 1412,999 1415,1011 1414,1019 1428,1023 1445,1023 1444,1013 1451,1003 1465,1002 1471,1006 1490,1009 1499,1009 1507,1001 1514,998 1518,993 1516,979 1516,966 1514,955 1514,946 1516,940 1524,934 1534,934 1534,914"),
  [pts(t) for t in ("1473,947 1476,942 1481,942 1483,945 1483,950 1479,953 1476,952","1460,960 1463,955 1468,955 1471,957 1470,963 1466,966 1463,965","1447,986 1450,981 1456,981 1458,983 1458,988 1453,991 1450,991")])
ponds['K-8']=('north-caves',pts("1394,930 1417,930 1422,939 1426,944 1425,950 1414,953 1405,952 1402,941"),[])
ponds['way']=('north-caves',pts("1512,1011 1519,1005 1524,998 1529,1012 1534,1022 1540,1035 1542,1047 1546,1062 1545,1088 1545,1132 1527,1132 1527,1088 1524,1061 1519,1040 1513,1025"),[])
ponds['H-11']=('hall',pts("915,1396 917,1399 922,1402 934,1402 935,1418 942,1429 951,1433 966,1433 978,1436 987,1443 997,1447 998,1438 995,1428 1001,1425 1006,1429 1005,1437 1008,1443 1015,1439 1024,1436 1030,1436 1037,1432 1040,1424 1044,1417 1055,1410 1058,1402 1058,1394 1055,1384 1050,1375 1041,1374 1026,1369 1017,1361 1009,1358 1007,1365 1013,1370 1009,1378 1004,1375 998,1377 994,1371 996,1363 996,1357 987,1358 973,1366 963,1360 949,1361 939,1361 930,1369 928,1376 932,1381 939,1381 939,1388 934,1389 930,1385 921,1383 919,1390"),
  [pts(t) for t in ("952,1373 955,1366 960,1366 962,1368 962,1374 957,1376","959,1395 962,1390 967,1390 969,1387 975,1386 978,1388 978,1392 974,1397 974,1403 962,1401","970,1417 972,1413 976,1412 980,1414 981,1418 978,1423 975,1423 970,1421","994,1396 997,1391 1001,1390 1006,1393 1007,1396 1004,1402 1000,1403 995,1400","1036,1390 1037,1387 1042,1384 1046,1385 1049,1390 1048,1394 1042,1397 1039,1396")])
def rnd(r,fixed):
    out=[];n=len(r)
    for i in range(n):
        a,b,c=r[i-1],r[i],r[(i+1)%n]
        if fixed(a,b) or fixed(b,c): out.append(b); continue
        for o in (a,c):
            d=((o[0]-b[0])**2+(o[1]-b[1])**2)**.5; t=min(.28,4/d)
            q=(round(b[0]+(o[0]-b[0])*t),round(b[1]+(o[1]-b[1])*t))
            if not out or out[-1]!=q: out.append(q)
    return out
L0=unary_union([LineString(pts(x)) for x in re.findall(r'(?:data-layer="(?:walls|interiors)")[^>]* d="([^"]+)"',s)]).buffer(0.9)
fx=lambda a,b: L0.contains(LineString([a,b])) or a[1]==b[1]==1088 or a[1]==b[1]==1132
ponds={k:(a,rnd(r,fx),i) for k,(a,r,i) in ponds.items()}
# the pool's old north line lies in the water now
s,n=re.subn(r'(id="wall-120"[^>]* d=")[^"]+',r'\1M628,1439 L619,1446 L622,1458 L622,1484 L627,1494 L647,1494 L653,1476 L655,1458 L660,1460 L676,1451 L688,1438',s); assert n==1
# floor
m=re.search(r'(id="floor-1"[^>]* d=")([^"]+)',s)
rs=[pts(q) for q in m.group(2).split('Z') if q.strip()]
F=Polygon(rs[0],rs[1:]); print('floor valid',F.is_valid)
W=[]
for k,(a,r,isl) in ponds.items():
    p=Polygon(r,isl); assert p.is_valid,k
    print(k,round(p.area/10.24),'outside floor',round(p.difference(F).area/10.24,1)); W.append(p)
N=F.difference(unary_union(W))
gs=[g for g in getattr(N,'geoms',[N])]
print([(round(g.area/10.24,1),[round(v) for v in g.bounds]) for g in gs])
q=lambda c:'M'+' L'.join(f'{round(x)},{round(y)}' for x,y in list(c)[:-1])+' Z'
bad=[c for g in gs for r in [g.exterior,*g.interiors] for c in r.coords if abs(c[0]-round(c[0]))+abs(c[1]-round(c[1]))>1e-6]; print('not whole px',bad)
d=' '.join(q(r.coords) for g in gs if g.area>10 for r in [g.exterior,*g.interiors])
s=s[:m.start(2)]+d+s[m.end(2):]
a='M1519,1088 L1552,1088 L1552,1132 L1519,1132 Z'; assert s.count(a)==1
s=s.replace(a,'M1519,1088 L1527,1088 L1527,1132 L1519,1132 Z M1545,1088 L1552,1088 L1552,1132 L1545,1132 Z')
# shores: every edge of the ring that no wall, ledge or room line already runs along
lines=[LineString(pts(x)) for x in re.findall(r'(?:data-layer="(?:walls|interiors)")[^>]* d="([^"]+)"',s)]
L=unary_union(lines).buffer(0.9)
no=130
for k,(a,r,isl) in ponds.items():
    R=r+[r[0]]; e=[not L.contains(LineString(R[i:i+2])) and not (R[i][1]==R[i+1][1]==1132) for i in range(len(r))]
    runs=[]
    if all(e): runs=[R]
    else:
        st=next(i for i in range(len(r)) if e[i] and not e[i-1]); cur=None
        for j in range(len(r)):
            i=(st+j)%len(r)
            if e[i]:
                if cur is None: cur=[r[i]]; runs.append(cur)
                cur.append(r[(i+1)%len(r)])
            else: cur=None
    out=''
    for c in runs+[i+[i[0]] for i in isl]:
        closed=c[0]==c[-1]; c2=c[:-1] if closed else c
        out+=f'<path id="wall-{no}" class="rm-s-water_edge" data-layer="walls" data-landing="1" d="M'+' L'.join(f'{x},{y}' for x,y in c2)+(' Z' if closed else '')+'"/>\n'; no+=1
    print(k,len(runs),[ (c[0],c[-1]) for c in runs])
    i=s.index(f'<g id="{a}"'); i=s.index('</g>',i); s=s[:i]+out+s[i:]
open(P,'w').write(s)
import json
json.dump({k:[r,i] for k,(a,r,i) in ponds.items()},open('scratch/ponds.json','w'))
q2=lambda r:'M'+' L'.join(f'{x},{y}' for x,y in r)+' Z'
st=re.search(r'<defs>.*?</defs>',s,re.S).group(0).replace('.rm-f-paper','.rm-f-pond{fill:#879a52;fill-opacity:0.5}\n.rm-f-paper')
open('scratch/trial-decor.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="2048" viewBox="0 0 2048 2048">\n'+st+'\n'+''.join(f'<path id="pond-{n}" class="rm-f-pond" data-layer="water" fill-rule="evenodd" d="{" ".join(q2(x) for x in [r]+i)}"/>\n' for n,(k,(a,r,i)) in enumerate(ponds.items(),1))+'</svg>\n')
