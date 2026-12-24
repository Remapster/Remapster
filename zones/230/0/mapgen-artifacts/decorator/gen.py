import re, json
from shapely.geometry import LineString, Polygon
from shapely.affinity import scale
O={}
def add(a,s): O.setdefault(a,[]).append(s)
def r(v): 
    v=round(v,1); return int(v) if v==int(v) else v
def P(pts,z=False): return 'M'+' L'.join(f'{r(x)},{r(y)}' for x,y in pts)+('Z' if z else '')
def mir(pts,ax=2304): return [(ax-x,y) for x,y in pts]
def line(a,i,pts,cls='rm-s-decoration',layer='decorations',z=False):
    add(a,f'<path id="{i}" data-layer="{layer}" class="{cls}" d="{P(pts,z)}"/>')
def flight(a,i,A,B,n):
    "treads from segment A to segment B, n lines"
    d=[]
    for k in range(n):
        t=k/(n-1); d.append([(A[j][0]+(B[j][0]-A[j][0])*t, A[j][1]+(B[j][1]-A[j][1])*t) for j in range(len(A))])
    add(a,f'<path id="stairs.{i}" data-layer="stairs" class="rm-s-stair" d="{" ".join(P(x) for x in d)}"/>')
def both(aw,ae,i,A,B,n):
    flight(aw,i+'-w',A,B,n); flight(ae,i+'-e',mir(A),mir(B),n)
def tree(a,i,x,y,k=1,flip=False):
    w,h=44*k,52*k
    t=f' transform="translate({r(2*x)} 0) scale(-1 1)"' if flip else ''
    add(a,f'<use id="tree.{i}" data-layer="decorations" href="#rm-tree" x="{r(x-22*k)}" y="{r(y-50*k)}" width="{r(w)}" height="{r(h)}"{t}/>')
# --- landmarks
G='rm-f-building rm-s-building'
line('stable-square','stables',[(1103,1373),(1154,1373),(1154,1382),(1167,1382),(1167,1402),(1190,1402),(1190,1420),(1090,1420),(1090,1392),(1103,1392)],G,'landmarks',True)
line('stable-square','stables.wing',[(1103,1392),(1110,1392),(1110,1420)],'rm-s-building','landmarks')
line('stable-square','stables.back',[(1094,1420),(1094,1470),(1175,1470),(1175,1420)],'rm-f-paper rm-s-decoration','decorations')
O['stable-square'].insert(0,O['stable-square'].pop())
for i,x in(('w',1064),('e',1240)): line('victory-square','stall.market-'+i,[(x-10,1117),(x+10,1117),(x+10,1137),(x-10,1137)],G,'landmarks',True)
def dia(x,y,h): return [(x,y-h),(x+h,y),(x,y+h),(x-h,y)]
for i,x,y in(('w1',922,1088),('w2',948,1114),('e1',1382,1088),('e2',1356,1114)):
    line('victory-square','stall.street-'+i,dia(x,y,12),G,'landmarks',True)
line('lion-square','monument',dia(1536,806,17),'rm-f-paper rm-s-building','landmarks',True)
line('lion-square','monument.top',dia(1536,806,7),'rm-s-decoration','landmarks',True)
# --- auction platform
line('victory-square','auction.plinth',[(1081,1196),(1081,1190),(1093,1178),(1114,1178),(1139,1165),(1165,1165),(1190,1178),(1211,1178),(1223,1190),(1223,1196)])
line('victory-square','auction.counter',[(1114,1201),(1123,1201),(1123,1204),(1181,1204),(1181,1201),(1190,1201),(1190,1211),(1181,1211),(1181,1209),(1123,1209),(1123,1211),(1114,1211)],'rm-f-paper rm-s-decoration','landmarks',True)
both('victory-square','victory-square','auction',[(1070,1198),(1070,1214)],[(1100,1198),(1100,1214)],7)
# --- lawns
for s,f in(('n',lambda y:y),('s',lambda y:1549-y)):
    line('manor','lawn.path-'+s,[(358,f(751)),(332,f(751)),(320,f(765)),(291,f(765))])
    line('manor','lawn.house-'+s,[(244,f(726)),(278,f(726)),(278,f(749))])
line('pikemans-way','planter.pikeman-w',[(448,793),(474,793),(500,819),(500,845)])
line('west-garden','lawn.garden',[(602,884),(602,934)])
line('west-street','planter.west-street',[(576,947),(614,983)])
for s,m in(('w',lambda p:p),('e',mir)):
    line('victory-square','lawn.steps-'+s,m([(1024,1088),(1036,1088),(1062,1062),(1062,1037),(1126,1037)]))
    line('victory-square','lawn.square-'+s,m([(1126,1060),(1126,1088),(1101,1113),(1037,1113),(1018,1094)]))
line('stable-square','lawn.stables',[(1253,1354),(1178,1354),(1161,1370),(1161,1382)])
lawn=[(770,1146),(783,1165),(820,1165),(896,1246),(896,1277),(912,1293)]
long=LineString([(764,1137)]+lawn[1:-1]+[(922,1303)])
sq=Polygon([(819,1097),(963,1242),(880,1325),(736,1180)]).buffer(-1.5)
tr=[]
for d in(4,8,12):
    for side in(-1,1):
        g=long.offset_curve(side*d,join_style=2).intersection(sq)
        if Polygon(lawn+[(963,1242),(819,1097)]).distance(g)>1: tr.append(sorted(g.coords) if g.coords[0][0]>g.coords[-1][0] else list(g.coords))
print(len(tr))
for a,s,m in(('westgate','w',lambda p:p),('eastgate','e',mir)):
    line(a,'lawn.gate-'+s,m(lawn))
    add(a,f'<path id="stairs.gate-{s}" data-layer="stairs" class="rm-s-stair" d="{" ".join(P(m(t)) for t in tr)}"/>')
# --- stairs
flight('manor','pikeman',[(384,757.5),(384,791.5)],[(409,757.5),(409,791.5)],6)
flight('manor','manor-door',[(283,766.5),(283,782.5)],[(288,766.5),(288,782.5)],2)
flight('west-street','west-a',[(515,896),(548,896)],[(515,908),(548,908)],4)
flight('west-street','west-b',[(653,1014),(653,1046)],[(666,1014),(666,1046)],4)
flight('west-street','garden',[(692,885.5),(692,906.5)],[(706,885.5),(706,906.5)],4)
flight('west-street','ring-n',[(718.5,848),(740.5,848)],[(718.5,856),(740.5,856)],3)
flight('west-street','ring-e',[(846.5,908),(881.5,908)],[(846.5,922),(881.5,922)],4)
flight('west-street','ring-se',[(823,959),(846,982)],[(833,949),(856,972)],4)
flight('west-street','ramp-w',[(654.5,964),(664.5,964)],[(654.5,989),(664.5,989)],6)
flight('west-street','ramp-e',[(667.5,964),(676.5,964)],[(667.5,989),(676.5,989)],6)
def cr(k,a,b): return [((k+a)/2,(k-a)/2),((k+b)/2,(k-b)/2)]     # x+y=k, between x-y=a and b
def cl(k,a,b): return [((a+k)/2,(a-k)/2),((b+k)/2,(b-k)/2)]     # x-y=k, between x+y=a and b
both('west-street','lion-square','street',cr(1885,-144,-241),cr(1934,-144,-241),8)
both('westgate','eastgate','lane',cr(1937,-265,-256),cr(1958,-265,-256),4)
both('westgate','eastgate','lane-end',[(954,1203.5),(954,1210.5)],[(964,1203.5),(964,1210.5)],3)
flight('west-street','tanners-a',cl(-480,1526,1540),cl(-501,1526,1540),4)
flight('west-street','tanners-b',cl(-480,1544,1556),cl(-501,1544,1556),4)
flight('lion-square','lion-nw',cr(2243,656,778),cr(2263,656,778),4)
flight('lion-square','lion-ne',cl(810,2294,2391),cl(831,2294,2391),4)
flight('lion-square','lion-sw',cl(605,2295,2391),cl(649,2295,2391),7)
flight('lion-square','block-w',[(1498,1026.5),(1498,1060.5)],[(1511,1026.5),(1511,1060.5)],4)
flight('lion-square','block-e',[(1535,1026.5),(1535,1060.5)],[(1549,1026.5),(1549,1060.5)],4)
flight('pikemans-way','walkway-w',[(552.5,840),(560.5,840)],[(552.5,870),(560.5,870)],7)
flight('squire-alley','walkway-e',[(1601.5,846),(1610.5,846)],[(1601.5,870),(1610.5,870)],6)
flight('watchdog-alley','passage-n',[(661.5,814),(669.5,814)],[(661.5,829),(669.5,829)],4)
flight('watchdog-alley','passage-w',[(677,834.5),(677,842.5)],[(707,834.5),(707,842.5)],7)
flight('watchdog-alley','passage-e',[(748.5,848),(755.5,848)],[(748.5,862),(755.5,862)],4)
def vic(t): return [(1125,1012+25*t),(1062,1012+25*t),(1037+25*t,1037),(1037+25*t,1062),(1037,1062+25*t),(1025.5,1062+25*t)]
both('victory-square','victory-square','victory',vic(0),vic(.8),5)
# --- trees
tree('manor','manor-n',302,745); tree('manor','manor-s',304,853,.95,True)
tree('west-garden','garden-w',632,931,1.0)
for i,x,f in(('w',1090,False),('e',1214,True)): tree('victory-square','victory-'+i,x,1106,.95,f)
for i,x,f in(('w',1040,False),('e',1264,True)): tree('victory-square','auction-'+i,x,1210,.9,f)
tree('westgate','gate-w1',821,1161,.92); tree('westgate','gate-w2',922,1271,1)
tree('eastgate','gate-e1',1483,1161,.95,True); tree('eastgate','gate-e2',1382,1271,.95,True)
tree('stable-square','stables',1222,1414,1)
tree('lion-square','lion-n',1590,724); tree('lion-square','lion-e',1640,776,.93,True)
tree('lion-square','residential',1645,611,.9)
s=open('scratch/decor.start.svg').read()
for a,items in O.items():
    s,n=re.subn(rf'(<g id="{a}"[^>]*>)\n',lambda m:m[1]+'\n'+'\n'.join(items)+'\n',s); assert n==1,a
open('out/decor.svg','w').write(s)
