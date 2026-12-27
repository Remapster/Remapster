import re,math,sys
A={}
def add(a,s): A.setdefault(a,[]).append(s)
n=[0]
def P(a,layer,cls,d,id=None,extra=''):
    n[0]+=1
    add(a,f'<path id="{id or layer+"-"+str(n[0])}" data-layer="{layer}" class="{cls}"{extra} d="{d}"/>')
def C(a,cls,x,y,r,id): add(a,f'<circle id="{id}" data-layer="landmarks" class="{cls}" cx="{x}" cy="{y}" r="{r}"/>')
pts=lambda L:'M'+' L'.join(f'{round(x)},{round(y)}' for x,y in L)
W='rm-f-water'; PB='rm-f-paper rm-s-building'; GB='rm-f-building rm-s-building'; LN='rm-s-building'
cliff="688,424 686,468 668,487 644,502 642,531 621,563 583,579 557,555 530,548 508,551 494,576 482,604 449,611 425,627 417,653 397,678 372,704 380,730 376,755 345,787 330,806 323,832 346,858 355,883 343,915 338,934 346,960 349,986 332,1011 327,1037 357,1062 354,1088 375,1110 407,1114 442,1134 458,1190 455,1216 446,1242 454,1267 479,1293 478,1312 488,1340 505,1350"
NORTH=open('scratch/north.txt').read().split('\n')
P('river-banks','water',W,'M'+' L'.join((NORTH[0]+' '+cliff+" 560,1345 598,1352 640,1308 700,1248 755,1190 760,1130 620,1130 600,1100 600,935 612,926 608,922 589,913 576,903 565,890 559,874 557,858 557,828 560,798 571,772 592,752 622,742 880,742 884,730 890,540 947,530 1100,560 1140,600 1140,660 1146,666 1182,666 1210,694 1236,694 "+NORTH[1]).split())+' Z','water.west')
P('gold-street','water',W,'M935,930 L1197,930 L1197,947 L1210,973 L1210,986 L1221,999 L1248,1021 L1274,1032 L1299,1036 L1325,1036 L1350,1032 L1376,1021 L1403,999 L1414,986 L1515,986 L1515,1045 L1475,1083 L1284,1083 L1120,1005 L1000,1005 L970,1030 L970,1072 L905,1072 L905,995 L935,965 Z','water.north-channel')
P('gold-street','water',W,'M905,1068 L1120,1078 L1146,1084 L1290,1155 L1632,1155 L1632,1190 L1568,1190 L1560,1200 L1290,1200 L1130,1125 L980,1125 L976,1165 L985,1186 L940,1215 L890,1215 L845,1190 L845,1160 L870,1140 L905,1105 Z','water.south-channel')
P('river-banks','water',W,'M594,1458 L609,1473 L609,1510 L571,1547 L587,1570 L608,1596 L636,1600 L659,1585 L685,1581 L711,1598 L736,1604 L763,1600 L787,1572 L813,1567 L839,1572 L858,1597 L902,1549 L1312,1549 L1338,1574 L1850,1574 L1875,1549 L1875,1344 L1850,1318 L1773,1318 L1696,1242 L1568,1242 L1550,1230 L1540,1270 L1345,1270 L1345,1292 L1290,1292 L1165,1230 L1100,1190 L1000,1193 L970,1212 L945,1224 L915,1230 L850,1212 L826,1195 L774,1190 L740,1215 L700,1260 L610,1350 Z','water.blackash-river')
P('metalworks-crossing','decorations','rm-s-decoration','M1146,666 L1182,666 L1210,694 L1236,694 L1240,704 L1234,717 L1218,717','terrace-wall')
P('metalworks-crossing','landmarks',PB,'M954,947 L992,947 L1005,958 L1107,958 L1120,947 L1197,947 L1203,959 L1124,959 L1113,970 L944,970 L945,969 L941,960 L945,951 Z','crossing-south-strip')
P('kulatz-bridge','decorations','rm-s-decoration','M486,1436 L518,1464 L550,1464 L566,1444','west-gate-court')
# Metalworks
M='metalworks'
P(M,'landmarks',LN,'M1018,793 L1018,780 L1005,768 L953,768 L927,760 L880,755 L622,755 L599,762 L593,785','inner-wall-nw')
P(M,'landmarks',LN,'M1018,871 L1018,884 L1005,896 L953,896 L927,903 L880,909 L622,909 L598,901 L592,868','inner-wall-sw')
P(M,'landmarks',LN,'M1094,793 L1094,781 L1107,768 L1491,768 L1504,781 L1504,883 L1491,896 L1107,896 L1094,883 L1094,871','inner-wall-east')
P(M,'landmarks',PB,'M502,561 L679,738 L654,768 L484,598 Z','trestle-north')
P(M,'landmarks',PB,'M357,1062 L566,853 L601,872 L369,1103 L354,1088 Z','trestle-west')
P(M,'landmarks',LN,'M373,1046 L399,1073','trestle-west-deck')
P(M,'landmarks',PB,'M815,782 L969,782 L988,800 L998,826 L988,852 L969,870 L815,870 Z','nave')
P(M,'landmarks',LN,'M830,802 L920,802 C934,802 940,812 940,826 C940,840 934,850 920,850 L830,850','nave-roof')
P(M,'landmarks',PB,'M567,826 L572,796 L591,776 L621,768 L677,769 L711,773 L787,773 L815,782 L831,800 L838,826 L831,852 L815,870 L787,879 L711,879 L677,883 L621,884 L591,876 L572,856 Z','metalworks-tower')
P(M,'landmarks',LN,'M586,826 C586,800 608,785 648,785 C680,785 692,796 712,796 C732,792 745,792 762,792 C790,792 806,808 806,826 C806,844 790,860 762,860 C745,860 732,860 712,856 C692,856 680,867 648,867 C608,867 586,852 586,826 Z','tower-tier')
P(M,'landmarks',LN,'M612,826 C612,810 628,801 650,801 C672,801 689,810 689,826 C689,842 672,851 650,851 C628,851 612,842 612,826 Z','tower-top')
C(M,LN,632,826,4,'tower-chimney-1'); C(M,LN,650,826,6,'tower-chimney-2')
P(M,'landmarks',PB,'M690,632 L690,725 L712,725 L712,632 Z','pipe-bridge')
C(M,PB,695,622,29,'round-tower-1'); C(M,PB,764,678,29,'round-tower-2')
C(M,PB,809,716,9,'chimney-small-1'); C(M,PB,820,737,11,'chimney-small-2')
for i,(x,y) in enumerate([(698,743),(762,743),(696,924),(760,924)]): C(M,PB,x,y,22,f'chimney-{i+1}')
for i,(x,y,r) in enumerate([(1171,793,31),(1274,793,31),(1171,870,31),(1274,870,31),(1414,831,52)]): C(M,PB,x,y,r,f'tank-{i+1}')
# Firewater
F='firewater-circle'
P(F,'landmarks',GB,'M597,967 A37,37 0 0 1 671,967 L671,1105 A37,37 0 0 1 597,1105 Z M597,967 L671,967 M597,1105 L671,1105','auction-house')
cx,cy=826,1062
d=f'M{cx-18},{cy-37} Q{cx},{cy-62} {cx+18},{cy-37} L{cx+25},{cy-47} L{cx+48},{cy-25} L{cx+37},{cy-18} Q{cx+62},{cy} {cx+37},{cy+18} L{cx+48},{cy+25} L{cx+25},{cy+47} L{cx+18},{cy+37} Q{cx},{cy+62} {cx-18},{cy+37} L{cx-25},{cy+47} L{cx-48},{cy+25} L{cx-37},{cy+18} Q{cx-62},{cy} {cx-37},{cy-18} L{cx-48},{cy-25} L{cx-25},{cy-47} Z'
P(F,'landmarks','rm-f-vegetation rm-s-building',d,'firewater-basin')
C(F,PB,cx,cy,10,'firewater-tower')
# gatehouses
P('north-quarter','landmarks',GB,'M878,519 L878,474 L890,462 L926,462 L926,474 L938,474 L938,519 Z','gatehouse-west')
P('north-quarter','landmarks',GB,'M1016,519 L1016,474 L1004,462 L968,462 L968,474 L956,474 L956,519 Z','gatehouse-east')
# Kulatz shops
for k in range(3):
    o=54*k; q=lambda x,y:f'{x-o},{y+o}'
    P('kulatz-bridge','landmarks',GB,f'M{q(785,1245)} L{q(807,1267)} L{q(812,1277)} L{q(810,1287)} L{q(804,1296)} L{q(795,1302)} L{q(784,1304)} L{q(775,1299)} L{q(753,1277)} A23,23 0 0 1 {q(785,1245)} Z',f'kulatz-shop-{k+1}')
C('kulatz-bridge',GB,518,1384,12,'west-gate-tower-1'); C('kulatz-bridge',GB,568,1432,12,'west-gate-tower-2')
# Gold Street shops, local frame: u along, v towards the front; back at v=-b
def shop(id,cx,cy,ang,uL,uR,b,f,sep,turret):
    a=math.radians(ang); c,s=math.cos(a),math.sin(a)
    T=lambda u,v:f'{round(cx+u*c-v*s)},{round(cy+u*s+v*c)}'
    r=(b+f)/2
    left=f'M{T(uL+r,-b)}'
    rr=f'{r:.1f}'.rstrip('0').rstrip('.')
    if turret:   # u right = turret
        tu=uR-9
        m=(f-b)/2
        d=f'{left} L{T(sep+12,-b)} L{T(tu-14,m-14)} L{T(tu-7,m-7)} A9,9 0 1 1 {T(tu-7,m+7)} L{T(tu-14,m+14)} L{T(sep+12,f)}'
    else:
        d=f'{left} L{T(uR-r,-b)} A{rr},{rr} 0 0 1 {T(uR-r,f)}'
    d+=f' L{T(sep,f)} L{T(sep-3,f+7)} L{T(-sep+3,f+7)} L{T(-sep,f)} L{T(uL+r,f)} A{rr},{rr} 0 0 1 {T(uL+r,-b)} Z M{T(-sep,-b)} L{T(-sep,f)} M{T(sep,-b)} L{T(sep,f)}'
    P('gold-street','landmarks',GB,d,id)
shop('goldsmiths-guild',1047,1020,0,-65,60,24,23,18,1)
shop('carmelides-jewelry',1209,1064,26.6,-57,57,27,21,18,0)
shop('gold-street-shop-west',1388,1099,0,-52,60,26,23,18,1)
shop('gold-street-shop-east',1580.5,1072,45,-65,67,25,22,18,0)
shop('harmodios-music-shop',1440,1256,180,-53,60,26,22,18,1)
# tents
def tent(a,id,cx,cy,L,Wd,ang):
    t=math.radians(ang);c,s=math.cos(t),math.sin(t)
    R=lambda u,v:(cx+u*c-v*s,cy+u*s+v*c)
    P(a,'landmarks',GB,pts([R(-L/2,-Wd/2),R(L/2,-Wd/2),R(L/2,Wd/2),R(-L/2,Wd/2)])+' Z',id)
for i,x in enumerate((965,995,1026)): tent('north-quarter',f'tent-notary-{i+1}',x,659,42,20,90)
for i,y in enumerate((571,604,638)): tent('north-quarter',f'tent-east-{i+1}',1125,y,40,20,0)
tent('gold-street','tent-square-1',999,1146,40,20,90)
tent('gold-street','tent-square-2',1164.5,1186.5,41,20,26.6)
tent('gold-street','tent-square-3',1229,1217,41,20,26.6)
tent('gold-street','tent-square-4',1298.5,1243,41,20,0)
# stairs
def st(a,lines,id): P(a,'stairs','rm-s-stair',' '.join(pts(l) for l in lines),id)
def lerp(p,q,t): return (p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t)
def flight(a0,a1,b0,b1,k): return [(lerp(a0,a1,i/(k-1)),lerp(b0,b1,i/(k-1))) for i in range(k)]
N='north-quarter';X='metalworks-crossing';G='gold-street'
st(N,[((902,704),(866,707)),((903,707),(867,717)),((904,710),(871,724)),((906,712),(876,732)),((908,714),(882,736)),((911,715),(889,741)),((913,716),(898,741)),((915,717),(907,741))],'stairs-winding')
st(N,flight((928,718),(978,718),(928,741),(978,741),11),'stairs-north-west')
st(X,flight((1133,718),(1171,718),(1133,754),(1171,754),9),'stairs-north-east')
st(X,flight((1133,910),(1171,910),(1133,946),(1171,946),9),'stairs-south-east')
st(X,flight((954,910),(992,910),(954,946),(992,946),9),'stairs-south-west')
st(X,flight((1041,757),(1043,767),(1072,757),(1070,767),3),'stairs-crossing-north')
st(X,flight((1043,897),(1041,907),(1070,897),(1072,907),3),'stairs-crossing-south')
st(F,flight((916,1025),(916,1061),(927,1025),(927,1061),8),'stairs-firewater-east')
st(F,flight((780,1146),(780,1158),(786,1146),(786,1158),3)+flight((813,1146),(813,1158),(820,1146),(820,1158),3),'stairs-firewater-south')
st('arc-stair',[((915+50*s,1206-13*s*s),(915+67*s,1239-19*s*s)) for s in [i/10-1 for i in range(21)]],'stairs-arc')
st(G,flight((1108,1063),(1132,1063),(1108,1087),(1132,1087),6),'stairs-gold-north')
st(G,flight((1504,1089),(1494,1099),(1528,1113),(1518,1123),4),'stairs-gold-east')
st('galkan-bridge',flight((1044,1219),(1044,1279),(1068,1219),(1068,1279),13),'stairs-galkan-north')
st('galkan-bridge',flight((1198,1235),(1247,1259),(1188,1256),(1237,1280),11),'stairs-galkan-east')
st('galkan-bridge',flight((1312,1281),(1337,1281),(1312,1304),(1337,1304),6),'stairs-galkan-upper')
st('galkan-bridge',flight((1029,1345),(1031,1369),(1070,1345),(1069,1369),6),'stairs-galkan-south')
st(N,flight((865,627),(865,639),(916,627),(916,639),3),'stairs-north-terrace')
for k,(x,y) in enumerate([(725,1271),(671,1325)]):
    st('kulatz-bridge',[((x+4*i-5,y+4.3*i+5),(x+4*i+5,y+4.3*i-5)) for i in range(6)],f'stairs-kulatz-{k+1}')
src=open('decor.svg').read()
src=re.sub(r'(<g id="[^"]*"[^>]*>\n).*?(</g>)',r'\1\2',src,flags=re.S)
for a,L in A.items():
    src,m=re.subn(rf'(<g id="{a}"[^>]*>\n)',lambda g:g[1]+'\n'.join(L)+'\n',src); assert m==1,a
open('out/decor.svg','w').write(src)
