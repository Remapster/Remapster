# Builds out/drawing.svg: traced lines with hand edits, floors polygonized from the same points.
import re
from shapely.geometry import LineString, Polygon, Point
from shapely.ops import unary_union, polygonize
src=open('walls.svg').read()
T={m[1]:[tuple(map(int,p)) for p in re.findall(r'(\d+),(\d+)',m[2])]
   for m in re.finditer(r'<path id="wall-(t\w+)"[^>]*? d="([^"]+)"',src)}
Z={m[1] for m in re.finditer(r'<path id="wall-(t\w+)"[^>]*? d="[^"]+Z"',src)}
def P(s): return [tuple(map(int,p.split(','))) for p in s.split()]
def cut(i,a=None,b=None):
    "points of a traced line from the point a to the point b, both kept"
    t=T[i]; x=t.index(a) if a else 0; y=len(t)-1-t[::-1].index(b) if b else len(t)-1
    return t[x:y+1]
def no(l,s): d=set(P(s)); return [p for p in l if p not in d]
W=[] # area,id,pts,closed
def w(area,i,pts,closed=False,cls='rm-s-wall',layer='walls'):
    W.append([area,i,pts,closed,cls,layer])
A='north-tunnels'
w(A,'tbe0ef',P('704,558')+cut('tbe0ef',b=(709,558))[::-1][0:]+P('')) 
W[-1][2]=P('704,558')+no(T['tbe0ef'][:8],'754,582')[::-1]+P('777,619 786,634 786,656 789,676 792,686')
c=T['tfccdd']; w(A,'tfccdd',P('878,512 880,527 885,539 896,555 903,564'))
w(A,'t6c59b',no(T['t6c59b'],'977,595 976,593 979,593')+P('1006,640 1006,660 1004,676 999,692'))
w(A,'t1e623',P('997,561 946,557 938,555 932,551 926,545 916,530 915,519 915,512'))
w(A,'ta949d',no(P('1170,640')+T['ta949d'][1:-1],'1138,582')+P('997,561'))
w(A,'tb99cd',P('1134,640')+T['tb99cd'][::-1][1:]+P('1055,811 1070,814 1095,814 1102,805'))
w('north-hall','t702c4',T['t702c4'])
B='west-tunnels'
w(B,'tcd72a',P('704,595')+no(cut('tcd72a',a=(692,595))[:0],'')+no([p for p in T['tcd72a'][5:]],'')) # replaced below
t=T['tcd72a']; k=t.index((713,595)); e=t.index((523,663))
W[-1][2]=P('704,595')+no(t[k:e+1],'683,824 680,820 646,806')+P('')
w(B,'tdc415',P('523,663')+no(T['tdc415'][1:],'567,699')+P('618,725 621,742 622,755 622,775'))
w(B,'tec6d1',no(cut('tec6d1',b=(625,1114)),'598,851 590,847 586,865 586,927 591,946 593,945 595,949 594,951')[:9]+[])
W[-1][2]=P('622,775 620,779 612,787 590,796 582,805 582,814 591,829 595,846 588,862 600,882 604,896 601,909 588,927 593,948 582,977 582,984 588,994 612,1006 621,1018 623,1034 623,1051 625,1069 622,1089 625,1114 624,1120')
w(B,'tde018',no(T['tde018'][1:-2],'749,1267')+P('750,1267 762,1265'))
w('pond','t7f06e',P('762,1265 775,1266')+cut('t7f06e',a=(779,1270),b=(797,1288)))
w('pond','auto',P('797,1288 788,1283 774,1283 762,1290 744,1294 732,1302 722,1314 714,1326 712,1331 699,1333 682,1338 680,1346 682,1357 691,1362 719,1364 720,1368'))
w(B,'tdb8de',P('676,896 676,880 679,874')+cut('tdb8de',a=(679,865),b=(750,904))+P('755,925 760,931')+cut('tdb8de',a=(765,932),b=(679,926))+P('679,912'),True)
w(B,'t68a12',T['t68a12'],True)
w(B,'t54ddb',cut('t54ddb')+P('757,1078 762,1069'))
w(B,'t176d3',P('704,1180')+cut('t176d3',a=(713,1179)))
w(B,'t8840b',no(T['t8840b'],'781,1173 852,1103'),True)
C='north-hall'
w(C,'t6134c',T['t6134c'],True); w(C,'t09e5a',T['t09e5a'],True); w(C,'t704bb',T['t704bb']+P('940,1070'),True)
D='great-hall'
w(D,'t088de',T['t088de'],True)
w(D,'t9f301',T['t9f301']+P('914,1166'),True)
w(D,'te569d',T['te569d']+P('1136,1250'),True)
w(D,'t155a0',T['t155a0']+P('1235,1200 1243,1210 1254,1222 1258,1240 1262,1262'),True)
w(D,'tff5d2',P('1024,1326 1034,1331')+T['tff5d2'])
E_='east-tunnels'
w(E_,'tb8eee',no(cut('tb8eee',b=(1102,805)),'1325,815')); 
w(E_,'t7e867',T['t7e867'],True); w(E_,'tc8008',T['tc8008'],True)
w(D,'t82691',P('1246,1097 1237,1097')+cut('t82691',a=(1219,1101))+P('1168,982 1184,979 1200,977 1230,976'))
F='tunnel-to-cloister'
w(F,'t3720a',P('1246,1097 1262,1090 1274,1089 1292,1081 1310,1074')+T['t3720a'][::-1]+P('1397,1097'))
w(F,'t37192',P('1397,1097 1404,1105 1424,1143 1426,1152'))
w(F,'t6c7eb',P('1391,1152 1390,1136 1386,1126 1374,1116 1363,1106 1330,1106 1305,1109'))
G='south-tunnels'
i=T['t89811'].index((1305,1109))
w(G,'t89811',no(T['t89811'][:i+1],'1303,1611 1286,1569 1309,1608')[:])
W[-1][2]=[p if p!=(1310,1602) else (1311,1604) for p in W[-1][2]]
W[-1][2].insert(W[-1][2].index((1298,1575))+1,(1293,1566))
W[-1][2][0]=(1298,1664)
w(G,'t944b9',P('1006,1664')+no(T['t944b9'][1:],'1005,1639'))
w(G,'tff28c',P('1042,1664 1036,1628 1034,1610 1031,1594')+no(cut('tff28c',b=(1163,1686)),'1053,1480'))
w(G,'tfb35f',T['tfb35f'],True); w(G,'te9991',T['te9991'],True); w(G,'tf6daa',T['tf6daa'],True)
w('round-hut-south','t8d7ff',T['t8d7ff'],True)
w('round-hut-south','t2905a',P('1163,1686')+no(cut('t2905a',a=(1175,1697),b=(1272,1676)),'')+P('1274,1664 1272,1648 1266,1639 1263,1637'))
# nicks of under 1.5 yalm beside the small holes behind the tunnel wall (W-07)
NICK={'te9991':'1175,1383 1188,1369','t088de':'1241,855 1254,868','t8d7ff':'1243,1497 1258,1511','tfb35f':'934,1366 923,1379',
'tff5d2':'1050,1437','te569d':'1049,1307','t704bb':'923,1053','t6134c':'791,920 805,935'}
for x in W:
    for q in P(NICK.get(x[1],'')):
        near=[p for p in x[2] if abs(p[0]-q[0])<=2 and abs(p[1]-q[1])<=2]
        print('nick',x[1],q,near); x[2]=[p for p in x[2] if p not in near]
# every line keeps its joints: points used by more than one line are fixed
from collections import Counter
ends=Counter(p for x in W for p in ({x[2][0],x[2][-1]} if not x[3] else set()))
allp=Counter(p for x in W for p in set(x[2]))
TOL=1.4
for x in W:
    pts=[p for j,p in enumerate(x[2]) if j==0 or p!=x[2][j-1]]
    if x[3]:
        if pts[0]==pts[-1]: pts=pts[:-1]
        fix=[j for j,p in enumerate(pts) if allp[p]>1] or [0]
        pts=pts[fix[0]:]+pts[:fix[0]]+[pts[fix[0]]]
    segs=[];s=0
    for j in range(1,len(pts)):
        if j==len(pts)-1 or allp[pts[j]]>1:
            q=pts[s:j+1]
            if x[3] and q[0]==q[-1]:
                m=max(range(len(q)),key=lambda n:(q[n][0]-q[0][0])**2+(q[n][1]-q[0][1])**2)
                r=list(LineString(q[:m+1]).simplify(TOL).coords)+list(LineString(q[m:]).simplify(TOL).coords)[1:]
            else: r=list(LineString(q).simplify(TOL).coords)
            segs+= r if not segs else r[1:]; s=j
    x[2]=[(int(a),int(b)) for a,b in segs]
lines=[LineString(x[2]) for x in W]
for x,l in zip(W,lines):
    if not l.is_simple: print('crosses itself',x[1])
for i in range(len(W)):
    for j in range(i):
        a,b=lines[i],lines[j]
        if a.crosses(b): print('cross',W[i][1],W[j][1],a.intersection(b))
        elif not a.touches(b) and a.distance(b)<5: print('near',W[i][1],W[j][1],round(a.distance(b),1),a.interpolate(a.project(b.interpolate(0))))
ledge=P('1262,1090 1256,1097 1257,1103 1266,1112 1267,1122')
shore=P('797,1288 790,1302 777,1310 770,1319 770,1331 775,1338 772,1346 764,1349 746,1348 738,1352 731,1363 720,1368')
hid=P('1263,1637 1262,1664')
closers=[P('704,558 704,595'),P('878,512 915,512'),P('1134,640 1170,640'),P('1391,1152 1426,1152'),P('1006,1664 1042,1664'),P('1262,1664 1298,1664'),ledge,shore,hid,P('1262,1664 1274,1664')]
polys=list(polygonize(unary_union(lines+[LineString(c) for c in closers])))
def at(x,y):
    r=[p for p in polys if p.contains(Point(x,y))]; assert len(r)==1,(x,y,len(r)); return r[0]
main=at(900,760); tun=at(1350,1090); und=at(1268,1655); low=at(1285,1600)
print('main holes',len(main.interiors),'area yalm2',main.area/10.24, [ (round(p.area),p.representative_point().wkt) for p in polys if p not in(main,tun,und,low) and p.area<400])
def d(p):
    out=''
    for r in [p.exterior,*p.interiors]:
        c=[(round(a),round(b)) for a,b in r.coords][:-1]; out+='M'+' L'.join(f'{a},{b}' for a,b in c)+' Z '
    return out.strip()
def pd(p,z=False):
    return 'M'+' L'.join(f'{a},{b}' for a,b in (p[:-1] if z else p))+(' Z' if z else '')
g={}
names=dict([('north-hall','North hall'),(A,'North tunnels'),(B,'West tunnels'),('pond','Pond'),(D,'Great hall'),(E_,'East tunnels'),(F,'Tunnel to the Cloister of Tides'),(G,'South tunnels'),('round-hut-south','South round hut')])
def add(a,s): g.setdefault(a,[]).append(s)
def fl(a,i,layer,dd): add(a,f'<path id="{i}" class="rm-f-floor_field" data-layer="{layer}" fill-rule="evenodd" d="{dd}"/>')
from shapely.geometry.polygon import orient
fl('north-hall','floor-1','floor-L0',d(unary_union([main,und])))
fl(F,'floor-2','floor-L0',d(tun))
print('low contains und?',low.touches(und), low.area/10.24)
lowall=unary_union([low,und]) if low.area<main.area else None
if low.equals(main):
    print('low is main')
else: fl(G,'floor-3','floor-L0',d(lowall))
fl('round-hut-south','floor-4','floor-L1',d(und))
ctx=[(A,'704,558 700,558 693,561 671,573 668,575 680,600 692,595 704,595'),
(A,'878,512 881,501 893,479 920,484 916,496 915,512'),
(A,'1134,640 1135,659 1131,664 1134,672 1154,672 1164,664 1167,658 1170,640'),
(F,'1391,1152 1392,1186 1428,1186 1426,1168 1426,1152'),
(G,'1006,1664 1006,1672 1009,1682 1013,1689 1022,1697 1047,1693 1045,1687 1041,1682 1042,1664'),
(G,'1276,1664 1275,1698 1298,1698 1298,1664')]
for n,(a,s) in enumerate(ctx): fl(a,f'floor-{n+5}','context',pd(P(s))+' Z')
for a,i,pts,z,cls,layer in W:
    i='wall-'+i if i!='auto' else 'wall-1'
    add(a,f'<path id="{i}" class="{cls}" data-layer="{layer}" d="{pd(pts,z)}"/>')
add(F,f'<path id="ledge-t762eb" class="rm-s-wall" data-layer="walls" d="{pd(ledge)}"/>')
add('round-hut-south',f'<path id="wall-2" class="rm-s-wall" data-layer="walls-hidden" d="{pd(hid)}"/>')
o=open('drawing.svg').read(); head=o[:o.index('</svg>')].split('<g ')[0]
body='\n'.join(f'<g id="{a}" data-name="{n}">\n'+'\n'.join(g[a])+'\n</g>' for a,n in names.items())
open('out/drawing.svg','w').write(head+body+'\n</svg>\n')
print(sum(len(x[2]) for x in W),'points')
