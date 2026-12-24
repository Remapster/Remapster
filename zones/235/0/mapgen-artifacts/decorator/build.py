import math,re
A={}
def add(area,s): A.setdefault(area,[]).append(s)
n=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
def pts(p,close=False): return 'M'+' L'.join(f'{n(x)},{n(y)}' for x,y in p)+(' Z' if close else '')
def path(area,id,layer,cls,d): add(area,f'<path id="{id}" data-layer="{layer}" class="{cls}" d="{d}"/>')
def circ(area,id,layer,cls,x,y,r): add(area,f'<circle id="{id}" data-layer="{layer}" class="{cls}" cx="{x}" cy="{y}" r="{r}"/>')
P='rm-f-paper rm-s-building';G='rm-f-building rm-s-building';L='rm-s-building'
draw=open('drawing.svg').read()
def W(id):
    d=re.search(f'id="{id}"[^>]* d="([^"]+)"',draw).group(1)
    return [tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',d)]
# --- water
north=[(776,0),(773,64),(777,114),(764,167),(774,194),(812,254),(814,319),(800,382),(784,398),(736,394),(721,404),(685,425)]
R='blackash-river'
harbour=north+W('wall-t20a12')[1:]+W('wall-19')+W('wall-20')+[(478,1344),(490,1367),(505,1367),(532,1396),(594,1458),(609,1473),(609,1510)]+W('wall-t55bd6')[:13]\
 +[(902,1549),(1312,1549),(1338,1574),(1850,1574),(1875,1549),(1875,1344),(1850,1318),(1773,1318),(1696,1242),(1568,1242),
 (1480,1240),(1320,1240),(1290,1225),(1130,1160),(1000,1180),(966,1205),(915,1222),(866,1208),(840,1190),(800,1175),(770,1160),(746,1152),(736,1152),(723,1139),(698,1139),
 (685,1152),(582,1152),(570,1146),(557,1139),(550,1126),(550,1101),(554,1088),(554,1011),(550,998),(550,973),(557,960),(570,953),(595,947),(634,947),(634,922),
 (660,940),(720,900),(800,850),(845,770),(838,742),(846,728),(851,716),(851,550),(877,525),(908,525),(918,556),(976,556),(986,525),(1146,525),(1171,550),(1171,666),(1182,666),(1210,695),(1238,695),(1244,690),(1244,0)]
path(R,'water.harbour','water','rm-f-water',pts(harbour,1))
path(R,'coast.north','decorations','rm-s-decoration',pts(north))
w12=W('wall-12')
w27=W('wall-t27401')
pit=w12+[(1502,1037)]+w27[13-13:0]
i=w27.index((1502.,1037.))
pit=w12+w27[:i+1][::-1]+[(928,1061),(928,1011),(915,1011),(915,998)]
path('gold-street','water.pit','water','rm-f-water',pts(pit,1))
path('gold-street','water.pond','water','rm-f-water',pts([p for p in W('wall-t5892b')],1))
for k,w in enumerate(['wall-13','wall-14','wall-15'],1): path('gold-street',f'water.canal-{k}','water','rm-f-water',pts(W(w),1))
path('gold-street','water.canal-4','water','rm-f-water','M1504,1165 L1632,1165 L1632,1190 L1504,1190 Z')
# --- factory
M='metalworks-square'
top=[(838,742),(879,742),(905,744),(930,748),(954,755),(1005,755),(1015,758),(1023,766),(1030,781),(1030,799),(1037,799),(1037,821),(985,821),(985,843),(1037,843),(1037,865),(1030,865),(1030,883),(1023,898),(1015,906),(1005,909),(954,909),(925,915),(895,920),(874,922),(610,922)]
arc=' C578,920 557,893 556,864 L556,800 C557,771 578,744 610,743 Z'
top=[(838,745),(879,745),(904,747),(929,751),(953,758),(1004,758),(1013,761),(1020,768),(1027,782),(1027,802),(1034,802),(1034,818),(985,818),(985,846),(1034,846),(1034,862),(1027,862),(1027,882),(1021,896),(1014,903),(1004,906),(953,906),(925,912),(895,917),(874,919),(610,919)]
path(M,'factory.base','landmarks','rm-f-paper',pts(top)+arc)
path(M,'factory.outer','landmarks',L,'M634,922 L610,922 C578,920 557,893 556,864 L556,800 C557,771 578,744 610,743 L838,742')
path(M,'factory.inner','landmarks',L,'M1030,799 L1021,799 L1021,784 L1015,773 L1005,768 L950,768 L915,760 L880,756 L615,756 C590,757 567,778 566,802 L566,862 C567,886 590,908 615,909 L880,909 L915,904 L950,896 L1005,896 L1015,891 L1021,880 L1021,865 L1030,865')
path(M,'factory.nave','landmarks',P,'M812,782 L958,782 C985,784 998,805 998,826 C998,847 985,868 958,870 L812,870 Z')
path(M,'factory.nave-roof','landmarks',L,'M832,801 L908,801 C924,802 932,814 932,826 C932,838 924,850 908,851 L832,851')
path(M,'factory.hall','landmarks',P,'M625,769 L788,771 C822,774 842,798 842,826 C842,854 822,878 788,881 L625,883 C592,881 570,855 570,826 C570,797 592,771 625,769 Z')
path(M,'factory.hall-roof','landmarks',L,'M588,826 C588,803 615,786 648,786 C680,786 690,797 710,797 C726,797 730,794 748,794 C782,794 806,808 806,826 C806,844 782,858 748,858 C730,858 726,855 710,855 C690,855 680,866 648,866 C615,866 588,849 588,826 Z')
add(M,f'<ellipse id="factory.core" data-layer="landmarks" class="{L}" cx="651" cy="826" rx="39" ry="25"/>')
circ(M,'factory.vent-1','landmarks',L,649,826,6); circ(M,'factory.vent-2','landmarks',L,630,826,3)
# pipes and tanks
path(M,'pipe.tank','landmarks',P,'M690,623 L712,623 L712,745 L690,745 Z')
for k,(x,y,r) in enumerate([(695,622,28),(764,678,28),(697,745,23),(762,745,23),(809,716,9),(819,737,11),(697,919,23),(761,919,23)],1): circ(M,f'tank-{k}','landmarks',P,x,y,r)
path(R,'truss-n.1','landmarks',L,'M505,563 L679,735')
path(R,'truss-n.2','landmarks',L,'M482,604 L647,769')
path(R,'truss-s.1','landmarks',L,'M574,845 L367,1052')
path(R,'truss-s.2','landmarks',L,'M599,875 L394,1080')
path(R,'truss-s.foot-1','landmarks',P,'M362,1047 L372,1057 L343,1087 L333,1077 Z')
path(R,'truss-s.foot-2','landmarks',P,'M388,1074 L398,1084 L368,1114 L358,1105 Z')
path(R,'truss-s.pipe','landmarks',P,'M386,1055 L393,1062 L357,1098 L350,1091 Z')
# east block
path(M,'yard.base','landmarks',P,'M1209,755 L1490,755 L1516,781 L1516,883 L1490,909 L1209,909')
path(M,'yard.inner','landmarks',L,'M1080,799 L1095,799 L1096,788 C1099,775 1106,768 1118,768 L1484,768 L1503,787 L1503,877 L1484,896 L1118,896 C1106,896 1099,889 1096,876 L1095,865 L1080,865')
for k,(x,y,r) in enumerate([(1171,794,29),(1274,794,29),(1171,870,29),(1274,870,29),(1414,832,51)],1): circ(M,f'yard.tower-{k}','landmarks',P,x,y,r)
# --- port gate
for k,x in ((1,908),(2,966)):
    path('port-bastok-road',f'port-gate.tower-{k}','landmarks',G,f'M{x},502 A10,10 0 0 1 {x+20},502 L{x+20},552 A10,10 0 0 1 {x},552 Z')
# --- gold shops in local frames
def shop(area,id,cx,cy,ang,half,r,nose,porch,lines,ph=8):
    """nose: None, 1 (right) or -1 (left); porch side 1 below, -1 above"""
    c,s=math.cos(math.radians(ang)),math.sin(math.radians(ang))
    T=lambda x,y:f'{n(cx+x*c-y*s)},{n(cy+x*s+y*c)}'
    h=half-r
    if nose is None:
        d=f'M{T(-h,-r)} L{T(h,-r)} A{r},{r} 0 0 1 {T(h,r)} L{T(-h,r)} A{r},{r} 0 0 1 {T(-h,-r)} Z'
    else:
        q=nose; f=1 if q>0 else 0
        d=(f'M{T(-q*h,-r)} L{T(q*(half-34),-r)} L{T(q*(half-19),-9)} L{T(q*(half-6),-9)} Q{T(q*half,-7)} {T(q*half,0)} Q{T(q*half,7)} {T(q*(half-6),9)} '
           f'L{T(q*(half-19),9)} L{T(q*(half-34),r)} L{T(-q*h,r)} A{r},{r} 0 0 {f} {T(-q*h,-r)} Z')
    path(area,id,'landmarks',G,d)
    a,b=lines
    path(area,id+'.lines','landmarks',L,f'M{T(a,-r)} L{T(a,r)} M{T(b,-r)} L{T(b,r)}')
    y=porch*r; y2=porch*(r+ph)
    path(area,id+'.porch','landmarks',L,f'M{T(a+2,y)} L{T(a+4,y2)} L{T(b-4,y2)} L{T(b-2,y)}')
shop('north-plaza','shop.sororo',1000,668.5,0,54,22.5,None,-1,(-19,19))
shop('north-plaza','shop.north-east',1136.5,598,90,52,21.5,None,1,(-18,19))
g='gold-street'
shop(g,'shop.goldsmiths',1039,1021,0,55,20,1,1,(-12,26),7)
shop(g,'shop.jewelry',1213,1060,26.57,58,22,None,1,(-18,18))
shop(g,'shop.street-south',1220,1214,26,60,21,-1,-1,(-18,18))
shop(g,'shop.street-north',1395.5,1100.5,0,57.5,20.5,1,1,(-23,12),7)
shop(g,'shop.east',1582.5,1072,44.6,62,23,None,1,(-19,17))
shop(g,'shop.music',1437,1256,0,58,21,-1,-1,(-13,25),7)
K='kulatz-bridge'
for id,x,y in (('dragon',784,1275),('brunhilde',730,1330),('mjoll',676,1385)): circ(K,'shop.'+id,'landmarks',G,x,y,27)
circ('west-gate','west-gate.tower-1','landmarks',G,518,1384,13); circ('west-gate','west-gate.tower-2','landmarks',G,570,1430,13)
def cart(k,x,y,a):
    c,s=math.cos(math.radians(a)),math.sin(math.radians(a))
    path(g,f'cart-{k}','landmarks',G,pts([(x+u*c-v*s,y+u*s+v*c) for u,v in((-12,-8),(12,-8),(12,8),(-12,8))],1))
cart(1,990,1132,-28);cart(2,1099,1178,-35)
# --- auction house
H='auction-house'
path(H,'auction.house','landmarks',G,'M606,986 L646,986 Q650,975 644,967 Q637,961 620,961 L600,962 Q580,965 571,976 Q567,984 568,998 L572,1020 L572,1080 L568,1102 Q567,1116 577,1126 Q588,1134 610,1136 L630,1137 Q643,1135 647,1124 Q649,1118 646,1114 L606,1114 Z')
path(H,'auction.lines','landmarks',L,'M568,998 L606,986 M568,1102 L606,1114')
path(H,'auction.counter','decorations','rm-f-paper rm-s-decoration','M629,986 L638,986 Q646,1050 638,1114 L629,1114 Q637,1050 629,986 Z')
# --- fountain
F='firewater-circle'
circ(F,'fountain.garden','decorations','rm-s-decoration',812,1049,79)
circ(F,'fountain.basin','landmarks',P,812,1049,60)
circ(F,'fountain.pool','landmarks','rm-f-pond rm-s-water_edge',812,1049,51)
circ(F,'fountain.spout','landmarks',P,812,1049,7)
# --- stairs: lines from edge a0-a1 to edge b0-b1
def flight(area,id,a0,b0,a1,b1,step=5):
    ln=min(math.dist(a0,a1) or 99,math.dist(b0,b1) or 99); ln=(math.dist(a0,a1)+math.dist(b0,b1))/2
    k=max(2,round(ln/step)); d=[]
    for i in range(1,k):
        t=i/k; p=[a0[j]+(a1[j]-a0[j])*t for j in(0,1)]; q=[b0[j]+(b1[j]-b0[j])*t for j in(0,1)]
        d.append(pts([p,q]))
    path(area,'stairs.'+id,'stairs','rm-s-stair',' '.join(d))
def hor(area,id,x0,y0,x1,y1): flight(area,id,(x0,y0),(x1,y0),(x0,y1),(x1,y1))
def ver(area,id,x0,y0,x1,y1): flight(area,id,(x0,y0),(x0,y1),(x1,y0),(x1,y1))
N='north-plaza'
hor(N,'bridge-head',928,525,966,550);ver(N,'plaza-1',1043,538,1069,563);hor(N,'plaza-2',966,601,992,616)
ver(N,'plaza-3',917,652,930,679);ver(N,'plaza-4',1069,627,1083,654);hor(N,'plaza-5',864,624,918,640)
inner=[(902,704),(906,712),(914,717)];outer=[(864,704),(868,722),(879,742),(905,743)]
def along(p,t):
    s=[math.dist(a,b) for a,b in zip(p,p[1:])];u=t*sum(s)
    for a,b,l in zip(p,p[1:],s):
        if u<=l+1e-9: return (a[0]+(b[0]-a[0])*u/l,a[1]+(b[1]-a[1])*u/l)
        u-=l
path(N,'stairs.spiral','stairs','rm-s-stair',' '.join(pts([along(inner,i/12),along(outer,i/12)]) for i in range(13)))
ver(M,'spiral-foot',928,717,979,742);ver(M,'square-1',954,909,992,947);ver(M,'square-2',1133,717,1171,755);ver(M,'square-3',1133,909,1171,947)
flight(M,'square-4',(1038,755),(1074,755),(1043,769),(1069,769));flight(M,'square-5',(1043,895),(1069,895),(1038,909),(1074,909))
ver(H,'auction-2',687,1036,704,1063)
flight(H,'auction-1',(677,982),(684,1008),(692,976),(700,1003));flight(H,'auction-3',(684,1091),(677,1117),(700,1096),(692,1123))
hor(F,'south',780,1144,820,1159);hor(F,'sunken',915,1023,928,1061)
path(K,'stairs.crescent','stairs','rm-s-stair',' '.join(pts([(915+r*math.sin(math.radians(a)),1105+r*math.cos(math.radians(a))) for r in(100,134)]) for a in [-29+58*i/20 for i in range(21)]))
flight(K,'shops-1',(721,1274),(729,1267),(745,1298),(753,1291));flight(K,'shops-2',(667,1328),(674,1322),(690,1352),(697,1346))
ver(g,'goldsmiths',1107,1062,1134,1088);ver(g,'carts',1107,1114,1134,1140)
flight(g,'east',(1492,1101),(1516,1126),(1505,1089),(1529,1114));ver(g,'south',1313,1280,1338,1305)
B='galkan-bridge'
flight(B,'slope',(1197,1233),(1187,1256),(1247,1257),(1237,1281));hor(B,'galkan-1',1043,1216,1069,1280);hor(B,'galkan-2',1028,1344,1071,1370)
s=open('decor.svg').read()
order={'water':0,'stairs':1,'landmarks':2,'decorations':3}
for a,items in A.items():
    s=re.sub(rf'(<g id="{a}"[^>]*>\n)',lambda m:m.group(1)+'\n'.join(items)+'\n',s)
open('out/decor.svg','w').write(s)
