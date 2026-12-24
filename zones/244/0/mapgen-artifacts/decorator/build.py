import json,math,re,subprocess
base=open('decor.svg').read()
G={}
def add(a,x): G.setdefault(a,[]).append(x)
def P(ps,close=True): return 'M'+' L'.join(f'{round(x)},{round(y)}' for x,y in ps)+(' Z' if close else '')
def gold(a,i,ps,inner=()):
    add(a,f'<path id="{i}" data-layer="landmarks" class="rm-f-building rm-s-building" d="{P(ps)}"/>')
    for n,l in enumerate(inner,1): add(a,f'<path id="{i}-line-{n}" data-layer="landmarks" class="rm-s-building" d="{P(l,False)}"/>')
def lerp(p,q,t): return (p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t)
def along(poly,t):
    L=[math.dist(a,b) for a,b in zip(poly,poly[1:])];s=t*sum(L)
    for a,b,l in zip(poly,poly[1:],L):
        if s<=l+1e-6:return lerp(a,b,s/l)
        s-=l
def stairs(a,i,s1,s2,sp=5,skip=(0,0)):
    ln=lambda s:sum(math.dist(p,q) for p,q in zip(s,s[1:]))
    n=max(1,round((ln(s1)+ln(s2))/2/sp))
    for k in range(skip[0],n+1-skip[1]):
        p,q=along(s1,k/n),along(s2,k/n)
        add(a,f'<path id="{i}-{k+1}" data-layer="stairs" class="rm-s-stair" d="M{p[0]:.1f},{p[1]:.1f} L{q[0]:.1f},{q[1]:.1f}"/>')
# gold
def tower(a,i,ps): gold(a,i,ps,[(ps[0],ps[2]),(ps[1],ps[3])])
tower('street','tower-north',[(830,692),(878,667),(903,710),(855,735)])
tower('street','tower-east',[(988,862),(1031,837),(1056,880),(1013,905)])
gold('street','house-market',[(924,772),(958,752),(985,797),(951,817)])
gold('street','house-north-west',[(776,846),(830,811),(855,855),(800,887)])
gold('west-court','house-annex',[(758,971),(787,955),(800,979),(771,995)])
gold('west-court','house-eatery',[(726,914),(757,896),(790,953),(758,971)])
gold('west-court','house-west-1',[(787,957),(825,935),(856,989),(818,1011)])
gold('west-court','house-west-2',[(828,1016),(861,997),(890,1047),(857,1067)])
gold('south-court','hall-west',[(783,1119),(894,1056),(922,1103),(811,1165)])
gold('south-court','house-infirmary',[(852,1229),(944,1176),(974,1228),(882,1281)])
gold('east-alley','hall-north',[(1030,935),(1131,877),(1160,925),(1058,984)])
gold('east-alley','house-weapons',[(943,971),(1024,925),(1058,984),(977,1031)],[((986,947),(1020,1006))])
gold('east-alley','hall-south',[(1077,1046),(1176,989),(1205,1038),(1106,1096)])
gold('east-alley','house-shields',[(1037,1069),(1077,1046),(1112,1108),(1073,1132)])
gold('temple-terrace','temple',[(947,1160),(1003,1127),(1055,1217),(999,1250)],[((975,1144),(1027,1234))])
# plaza
add('tower-plaza','<circle id="plaza-pillar" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="1143.5" cy="1304" r="5"/>')
add('tower-plaza','<path id="plaza-plinth" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M1157,1345 L1171,1337 L1179,1351 L1165,1359 Z"/>')
# rings
def arc(i,c,r,a,b):
    n=max(2,math.ceil((b-a)/3));ps=[(c[0]+r*math.cos(math.radians(a+(b-a)*k/n)),c[1]+r*math.sin(math.radians(a+(b-a)*k/n))) for k in range(n+1)]
    add('tower-plaza',f'<path id="{i}" data-layer="landmarks" class="rm-s-building" d="M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in ps)+'"/>')
def ang(c,p): return math.degrees(math.atan2(p[1]-c[1],p[0]-c[0]))%360
def meet(c1,r1,c2,r2):
    d=math.dist(c1,c2);a=(r1*r1-r2*r2+d*d)/2/d;h=math.sqrt(r1*r1-a*a)
    ux,uy=(c2[0]-c1[0])/d,(c2[1]-c1[1])/d;m=(c1[0]+a*ux,c1[1]+a*uy)
    return [(m[0]-h*uy,m[1]+h*ux),(m[0]+h*uy,m[1]-h*ux)]
A,Ao,Ai=(1204,1415),211,170
B,Br=(1420,1633),411
C,Cr=(1374,1703),360
D,Dr=(1381,1708),209
for nm,r,l,rr in(('ring-street-outer',Ao,(1070,1252),(1142,1213)),('ring-street-inner',Ai,(1112,1273),(1133,1261))):
    m=sorted(meet(A,r,C,Cr))
    arc(nm+'-west',A,r,ang(A,m[0]),ang(A,l)); arc(nm+'-east',A,r,ang(A,rr),ang(A,m[1])+360*(ang(A,m[1])<ang(A,rr)))
m=max(meet(A,Ao,B,Br)); print('B starts',m)
arc('ring-gardens',B,Br,ang(B,m),ang(B,(1722,1352)))
WEST=(1186,1402);EAST=(1207,1390)
arc('ring-great-west',C,Cr,ang(C,(1050,1862)),ang(C,WEST)); arc('ring-great-east',C,Cr,ang(C,EAST),ang(C,(1651,1472)))
arc('ring-residential',D,Dr,ang(D,(1200,1814)),ang(D,(1547,1582)))
# stairs
stairs('west-court','steps-west-court',[(789,895),(815,939)],[(789,895),(815,939)]) if 0 else None
stairs('west-court','steps-west-court',[(799,889),(789,895)],[(825,934),(815,940)],4)
stairs('yard','steps-yard',[(906,959),(944,937)],[(913,971),(951,949)],5,(0,0))
stairs('east-alley','steps-alley',[(1022,1019),(1012,1025)],[(1042,1052),(1032,1058)],4)
stairs('south-court','steps-court-east',[(917,1117),(928,1111)],[(930,1137),(940,1131)],4)
stairs('south-court','steps-court-north',[(886,1136),(891,1143)],[(904,1125),(908,1132)],4)
stairs('south-court','steps-court-south',[(883,1186),(887,1192)],[(894,1180),(898,1186)],4)
stairs('temple-terrace','steps-temple-front',[(946,1129),(949,1134)],[(979,1110),(981,1115)],5)
stairs('temple-terrace','steps-temple-corner',[(1003,1111),(1009,1122)],[(1008,1109),(1014,1120)],5) if 0 else None
stairs('temple-terrace','steps-temple-corner',[(1003,1111),(1008,1108)],[(1010,1122),(1015,1120)],5)
for i,a,q in(('market','street',((932,788),(926,791),(938,803),(932,806))),('eatery','west-court',((778,915),(783,912),(786,927),(791,925))),
 ('west-1','street',((843,955),(847,953),(850,967),(854,965))),('west-2','street',((876,1013),(881,1011),(883,1025),(888,1022))),
 ('weapons','east-alley',((990,1025),(992,1031),(1001,1019),(1004,1024))),('hall','east-alley',((1035,1000),(1037,1005),(1046,994),(1048,999))),
 ('infirmary','south-court',((889,1198),(891,1202),(900,1192),(902,1196))),
 ('shields','east-alley',((1052,1059),(1050,1054),(1064,1052),(1061,1047)))):
    stairs(a,'steps-door-'+i,q[:2],q[2:],5)
stairs('street','steps-door-north-west',[(823,876),(826,881)],[(834,870),(837,875)],5)
stairs('tower-plaza','steps-plaza-west',[(1110,1323),(1112,1328)],[(1134,1309),(1137,1314)],5)
stairs('tower-plaza','steps-plaza-east',[(1153,1300),(1156,1305)],[(1178,1287),(1181,1292)],5)
stairs('tower-plaza','steps-way-lower-jeuno',[(1143,1353),(1120,1368),(1095,1387)],[(1152,1369),(1130,1382),(1107,1399)],5,(0,0))
stairs('tower-plaza','steps-way-gardens',[(1185,1327),(1208,1315),(1233,1305)],[(1194,1344),(1216,1331),(1242,1321)],5)
stairs('tower-plaza','steps-way-residential',[(1191,1364),(1217,1408)],[(1172,1376),(1196,1418)],5)
# the short end of the yard's fence; the gate is the gap
add('yard','<path id="yard-fence" data-layer="decorations" class="rm-s-decoration" d="M922,899 L927,907"/>')
out=base
for a,xs in G.items(): out,n=re.subn(rf'(<g id="{a}"[^>]*>\n)',lambda m:m[1]+'\n'.join(xs)+'\n',out); assert n==1,a
open('out/decor.svg','w').write(out)
# labels
L=json.load(open('scratch/exits0.json'));lab={l['id']:l for l in L['labels']}
def lb(i,t,typ,anc,at,al,room=None,pts=None,note='',**k):
    e={'id':i,'type':typ,'anchor':{'map':list(anc)},'label':{'text':t,'offset':[at[0]-anc[0],at[1]-anc[1]],'align':al,**k}}
    if room:e['room']=room
    if pts:e['leader']={'points':[[x-anc[0],y-anc[1]] for x,y in pts],'shape':'straight','start':'dot'}
    e['note']=note;L['labels'].append(e)
n=lambda x,y,s='':f'gamemap: printed at ({x}, {y})'+s
lb('shop.mp',"M & P's Market",'building',(952,774),(1008,522),'left',447,[(952,522)],n(1171,522))
lb('stables','Chocobo Stables','building',(937,868),(1237,681),'left',443,[(1180,681)],n(1418,631,'; lower, so that the leader clears the landing and runs along no wall'))
lb('shop.viette',"Viette's Finest Weapons",'building',(994,1002),(1278,875),'left',445,[(1121,875)],n(1426,837,'; lower, off the grid line at 832; wrapped as printed'),wrap=300)
lb('shop.shields','Durable Shields','building',(1066,1107),(1287,1062),'left',444,[(1255,1062)],n(1452,1063))
lb('eatery','Marble Bridge Eatery','building',(757,930),(555,930),'right',448,[(600,930)],n(403,890,'; on one line, to stay off the grid lines'))
lb('infirmary','Infirmary Monberaux','building',(895,1235),(712,1302),'right',446,[(828,1302)],n(588,1330,'; wrapped as printed'),wrap=260)
lb('temple','Temple of the Goddess','building',(1008,1212),(672,1430),'right',449,[(790,1430)],n(551,1468,'; higher, clear of Lower Jeuno; wrapped as printed'),wrap=260)
lb('street.artisan','Artisan Bridge','door',(883,956),(883,956),'center',None,None,n(902,1003,'; the street is too narrow between its shops and piers for the larger types'),rotate=60,valign='middle')
def ex(i,at,al,va='middle',wrap=None,gap=None,length=None):
    l=lab[i];a=l['anchor']['map'];l['label'].update(offset=[round(at[0]-a[0],1),round(at[1]-a[1],1)],align=al,valign=va)
    if wrap:l['label']['wrap']=wrap
    if gap is not None:l['arrow']['gap']=gap
ex('exit.zone_line:z6s0',(505,386),'left',wrap=200)
ex('exit.zone_line:z6s4',(1436,1180),'left',wrap=480)
ex('exit.zone_line:z6s2',(985,1560),'right')
ex('exit.residential:zmro',(1300,1666),'left',gap=40)
json.dump(L,open('out/labels.json','w'),indent=1)
