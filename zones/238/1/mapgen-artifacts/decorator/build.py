import json,re,subprocess
P='./'
s=open(P+'scratch/base.decor.svg').read()
dr=open(P+'drawing.svg').read()
def d(i): return re.search(r'id="%s"[^>]* d="([^"]+)"'%i,dr).group(1)
def pts(i): return re.findall(r'(-?\d+),(-?\d+)',d(i))
def poly(l): return 'M'+' L'.join(f'{x},{y}' for x,y in l)
G={}
def add(g,x): G.setdefault(g,[]).append(x)
def path(g,i,layer,cls,dd): add(g,f'<path id="{i}" data-layer="{layer}" class="{cls}" d="{dd}"/>')
GOLD='rm-f-building rm-s-building'
# water
w=pts('wall-t56918'); ne=pts('wall-te562e'); se=pts('wall-t4ec37')
path('shores','water.west-pond','water','rm-f-pond',poly(ne+[(1141,1201)]+se[::-1]+w[::-1])+' Z')
path('shores','water.aurastery-pond','water','rm-f-pond',poly(pts('wall-t5cc16')+pts('wall-33')[::-1])+' Z')
rw=pts('wall-tf29d9'); rl=pts('wall-ta3e35'); rr=pts('wall-t1622f')
xl=[(1307,1596),(1312,1628),(1324,1648)]; xr=[(1379,1596),(1380,1622),(1389,1638)]
path('blacktea-river','water.blacktea','water','rm-f-water',poly(rw+rr+xr+xl[::-1]+rl[::-1])+' Z')
path('blacktea-river','river.bank-west','decorations','rm-s-decoration',poly([(1302,1568)]+xl))
path('blacktea-river','river.bank-east','decorations','rm-s-decoration',poly([(1373,1568)]+xr))
# gold
path('huntsmans-court','optistery','landmarks',GOLD,'M753,938 L753,930 L758,917 L768,908 L790,908 L800,917 L806,930 L806,942 L814,942 L814,969 L861,969 L861,930 L866,917 L876,908 L896,908 L906,917 L911,930 L911,996 L906,1009 L896,1018 L876,1018 L866,1009 L861,996 L861,985 L806,985 L806,996 L800,1009 L790,1018 L768,1018 L758,1009 L753,996 L753,993 L742,988 L736,979 L736,938 Z')
path('huntsmans-court','optistery.stair','landmarks','rm-s-building','M753,954 L753,993')
path('aurastery','aurastery.building','landmarks',GOLD,'M1353,766 L1353,756 L1358,744 L1369,735 L1390,735 L1400,744 L1406,756 L1406,769 L1462,769 L1462,756 L1467,744 L1477,735 L1499,735 L1509,744 L1514,756 L1514,824 L1509,836 L1499,845 L1477,845 L1467,836 L1462,824 L1462,787 L1414,787 L1414,816 L1406,816 L1406,824 L1400,836 L1390,845 L1369,845 L1358,836 L1353,824 L1353,817 L1338,817 L1338,787 L1343,774 Z')
path('aurastery','aurastery.stair','landmarks','rm-s-building','M1353,766 L1353,804')
for g,i,f in [('culinarians','guild.west','floor-9'),('culinarians','guild.east','floor-10'),('huntsmans-court','catalyst-shop','floor-4'),('tavern-hostelry','tavern','floor-14'),('tavern-hostelry','hostelry','floor-15')]:
    path(g,i,'landmarks',GOLD,d(f))
path('tavern-hostelry','tavern.landing','landmarks',GOLD,'M737,1233 L771,1247 L762,1269 L728,1255 Z')
path('tavern-hostelry','tavern.landing-rail','landmarks','rm-s-building','M767,1257 L748,1249')
path('tavern-hostelry','hostelry.landing','landmarks',GOLD,'M717,1278 L752,1293 L743,1315 L708,1300 Z')
path('tavern-hostelry','hostelry.landing-rail','landmarks','rm-s-building','M713,1288 L732,1296')
path('hostel','hostel.west','landmarks',GOLD,'M1393,507 L1449,507 L1449,615 L1443,621 L1393,621 Z')
path('hostel','hostel.west-inner','landmarks','rm-s-building','M1393,608 L1427,608 L1427,507')
path('hostel','hostel.east','landmarks',GOLD,'M1466,507 L1523,507 L1523,615 L1517,621 L1466,621 Z')
path('hostel','hostel.east-inner','landmarks','rm-s-building','M1466,608 L1501,608 L1501,507')
# gate
for i,x in (('west',1422),('east',1523)):
    add('residential',f'<ellipse id="gate.hut-{i}" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="{x}" cy="1443" rx="13" ry="28"/>')
path('residential','gate.arch','decorations','rm-s-decoration','M1456,1440 A16,15 0 0 1 1488,1440')
path('south-walk','south.arrow','decorations','rm-s-leader','M862,1606 L862,1668')
path('south-walk','south.arrow-head','decorations','rm-f-label','M862,1688 L853,1662 L862,1667 L871,1662 Z')
add('huntsmans-court','<circle id="court.circle" data-layer="decorations" class="rm-s-decoration" cx="832" cy="1058" r="39"/>')
# stairs
def st(g,n,ls): path(g,'stair.'+n,'stairs','rm-s-stair',' '.join(f'M{a},{b} L{c},{e}' for a,b,c,e in ls))
H=lambda x0,x1,ys:[(x0,y,x1,y) for y in ys]
st('huntsmans-court','optistery-east',H(937,952,range(930,961,5)))
st('huntsmans-court','court-east',H(910,971,range(1044,1070,5)))
st('huntsmans-court','court-west',[(680,1056,715,1056),(681,1062,716,1060),(681,1068,716,1064),(682,1074,716,1068),(682,1080,717,1072)])
st('huntsmans-court','court-south',[(x,1173,x,1208) for x in range(884,910,5)])
st('hostel','hostel-west',H(1303,1315,range(563,591,5)))
st('hostel','hostel-middle',H(1451,1464,range(508,532,5)))
st('hostel','hostel-east',H(1525,1539,range(508,532,5)))
st('residential','gate-front',H(1463,1481,[1401,1405,1409]))
st('residential','gate-tunnel',H(1462,1482,[1443,1448,1453,1491,1496,1501]))
for g,x in G.items():
    s,n=re.subn(r'(<g id="%s"[^>]*>\n)'%g,lambda m:m.group(1)+'\n'.join(x)+'\n',s); assert n==1,g
open(P+'out/decor.svg','w').write(s)
# labels
L=json.load(open(P+'scratch/base.labels.json'))
E={e['id']:e for e in L['labels']}
def lab(i,t,a,txt,off,align='left',lead=None,wrap=None,note=''):
    e={'id':i,'type':t,'anchor':{'map':list(a)},'label':{'text':txt,'offset':list(off),'align':align,'valign':'middle'},'note':note}
    if wrap: e['label']['wrap']=wrap
    if lead is not None: e['leader']={'points':lead,'shape':'straight','start':'dot'}
    L['labels'].append(e)
def ex(i,ang,gap,ln,off,al):
    e=E[i]; e['arrow'].update(angle=ang,gap=gap,length=ln); e['label'].update(offset=off,align=al,valign='middle')
ex('exit.zone_line:z6m0',270.0,62,80,[42,-136],'left')
E['exit.zone_line:z6m4']['anchor']['map']=[1601,1191]
ex('exit.zone_line:z6m4',70.0,10,60,[40,-39],'left')
ex('exit.residential:zmr6',90.0,8,56,[36,33],'left')
gm=lambda x,y,m='':f'gamemap: printed at ({x}, {y})'+m
lab('place.odins-gate','place',(824,600),"Odin's Gate",(-74,40),'right',note=gm(676,578,'; one line, to stay between the grid lines'))
lab('shop.ensasa','building',(1008,1097),"Ensasa's Catalyst Shop",(-108,-460),'left',[[50,-47],[50,-420]],260,gm(1010,682))
lab('building.optistery','building',(779,945),'Optistery',(-150,-136),'right',[[-116,-136]],note=gm(520,822))
lab('shop.culinarians','building',(626,1084),"Culinarians' Guild",(-156,-62),'right',[[-62,-62]],note=gm(275,1004))
lab('shop.tavern','building',(735,1226),'Timbre Timbers Tavern',(-235,-42),'right',[[-130,-42]],note=gm(250,1182))
lab('shop.hostelry','building',(695,1312),'Rarab Tail Hostelry',(-200,90),'right',[[-90,90]],note=gm(220,1368))
lab('place.court','place',(772,1048),"Huntsman's Court",(-272,-136),'right',[[-136,-136]],note=gm(838,1075,'; moved west with a leader, clear of the circle in the court'))
lab('building.aurastery','building',(1492,760),'Aurastery',(203,-77),'left',[[114,-77]],note=gm(1790,683))
lab('building.hostel','building',(1495,565),'Acolyte Hostel',(80,-30),'left',note=gm(1545,568,'; moved east, off the two gold buildings'))
lab('water.blacktea','water_name',(1352,1645),'Blacktea River',(-10,60),'left',note=gm(1400,1765,'; one line'))
json.dump(L,open(P+'out/labels.json','w'),indent=1,ensure_ascii=False)
