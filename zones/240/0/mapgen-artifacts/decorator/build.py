import re,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
draw=open(R+'/drawing.svg').read()
def pts(i,rev=False):
    d=re.search(r'id="%s"[^>]* d="([^"]+)"'%i,draw).group(1)
    assert not re.search('[AC]',d) , i
    p=re.findall(r'(-?\d+),(-?\d+)',d)
    p=[(int(a),int(b)) for a,b in p]
    return p[::-1] if rev else p
# --- water: one shape; it runs on under quays, bridges and piers
coast_sw=[(243,1728),(236,1741),(219,1747),(205,1762),(184,1764),(168,1778),(147,1781),(129,1796),(104,1799),(86,1812),(64,1815),(0,1826)]
w=coast_sw[::-1]+pts('wall-t79170',True)[1:]
w+=[(345,900),(448,900),(448,871)]+pts('wall-t77cd5')
w+=[(928,870),(945,876),(984,876),(1004,858),(1004,803),(1034,774),(1114,781),(1114,730)]
w+=pts('wall-11',True)[1:]+pts('wall-tea925')
w+=pts('wall-t67679',True)+pts('wall-t761ca')
w+=[(1190,781)]+pts('wall-15')+pts('wall-t12f98',True)[1:]
w+=[(1670,938)]+pts('wall-t0bb7e',True)[1:]+pts('wall-t9c429')[1:]
w+=[(2048,905),(2048,1532)]+pts('wall-tad0cc')+[(1815,2048),(0,2048)]
P=lambda p,z='Z':'M'+' L'.join('%d,%d'%q for q in p)+(' '+z if z else '')
G={k:[] for k in re.findall(r'<g id="([^"]+)"',open(R+'/decor.svg').read())}
def add(a,s):G[a].append(s)
GB='rm-f-building rm-s-building';PB='rm-f-paper rm-s-building'
def path(a,i,l,c,d):add(a,f'<path id="{i}" data-layer="{l}" class="{c}" d="{d}"/>')
def lines(a,i,segs):
    for n,(x,y,X,Y) in enumerate(segs,1):path(a,f'{i}-{n}','stairs','rm-s-stair',f'M{x},{y} L{X},{Y}')
path('coast','water.bay','water','rm-f-water',P(w))
path('coast','coast.southwest','decorations','rm-s-decoration',P(coast_sw,''))
def dof(i):return re.search(r'id="%s"[^>]* d="([^"]+)"'%i,draw).group(1)
L='landmarks'
for a,i,k in(('fishmonger-landing','warehouse-3','wall-t0b1fc'),('warehouses','warehouse-1','wall-t4ad39'),('warehouses','warehouse-2','wall-ta4152'),('fishmonger-landing','consulate','wall-t383f3'),('air-travel-agency','air-travel','wall-t2dd74')):
    path(a,i,L,GB,dof(k))
path('fishmonger-landing','consulate.roof',L,'rm-s-building','M692,657 L716,680 L690,705 L666,681 Z')
for a,i,x,y in(('fishmonger-landing','warehouse-3.steps',424,837),('warehouses','warehouse-1.steps',858,715),('warehouses','warehouse-2.steps',914,715)):
    path(a,i,'decorations','rm-s-decoration',f'M{x},{y} L{x},{y+11} M{x+13},{y} L{x+13},{y+11}')
    lines(a,i+'.tread',[(x,y+6,x+13,y+6),(x,y+11,x+13,y+11)])
# consulate steps
F='fishmonger-landing'
path(F,'consulate.landing','decorations','rm-s-decoration','M651,709 L642,718 L652,728 L661,719')
for n,o in enumerate((0,5,10),1):
    path(F,f'consulate.steps-w{n}','stairs','rm-s-stair',f'M{637+o},691 Q{638+o},{703-o//5} {645+o*3//5},{712-o*3//5}')
    path(F,f'consulate.steps-e{n}','stairs','rm-s-stair',f'M{658+o*3//5},{725-o*3//5} Q{667+o//5},{731-o} 679,{732-o}')
# Orastery
O='orastery'
path(O,'orastery.fill',L,'rm-f-building','M547,858 L560,858 L560,819 L574,817 L578,805 L588,795 L602,792 L615,795 L625,805 L629,817 L643,819 L643,858 L657,858 L657,907 A55,55 0 0 1 547,907 Z')
path(O,'orastery.terrace',L,'rm-s-building',dof('wall-tab0db'))
path(O,'orastery.hall',L,'rm-s-building',dof('wall-tce9d9'))
add(O,f'<circle id="orastery.dome-n" data-layer="{L}" class="{GB}" cx="602" cy="845" r="25"/>')
add(O,f'<circle id="orastery.dome-s" data-layer="{L}" class="{GB}" cx="602" cy="866" r="24"/>')
path(O,'orastery.way-w',L,'rm-s-trail','M596,908 L596,960')
path(O,'orastery.way-e',L,'rm-s-trail','M608,908 L608,960')
# Air Travel Agency
A='air-travel-agency'
lines(A,'air-travel.stair',[(1646+k,803+k,1653+k,796+k) for k in (0,4,8,11,15,19,22)])
add(A,f'<circle id="stall" data-layer="{L}" class="{GB}" cx="1726" cy="881" r="13"/>')
for i,x in(('root-w',1529),('root-e',1629)):
    r=x+(29 if x==1529 else 30)
    path(A,i,L,PB,f'M{x},428 L{x},458 L{x+7},466 L{r-8},466 L{r},458 L{r},428 C{r},404 {x},404 {x},428 Z')
lines(A,'residential.stair-n',[(1583,y,1604,y) for y in(373,378,383)])
lines(A,'residential.stair-m',[(1585,y,1602,y) for y in(422,427,432)])
lines(A,'residential.stair-s',[(1584,y,1603,y) for y in(467,471,475)])
# ships: (along, across) -> px
def ship(a,i,f):
    q=lambda *p:' '.join('%g,%g'%f(*z) for z in p)
    hull=f"M{q((977,0))} C{q((977,-12),(984,-19),(996,-19))} L{q((1062,-19))} C{q((1079,-18),(1087,-9),(1097,0))} C{q((1087,9),(1079,18),(1062,19))} L{q((996,19))} C{q((984,19),(977,12),(977,0))} Z"
    aw=f"M{q((1004,-15))} L{q((1054,-15))} C{q((1074,-15),(1074,15),(1054,15))} L{q((1004,15))} C{q((984,15),(984,-15),(1004,-15))} Z"
    path(a,i+'.spars',L,'rm-s-building',f"M{q((966,0))} L{q((977,0))} M{q((1097,0))} L{q((1139,0))}")
    path(a,i,L,GB,hull); path(a,i+'.awning',L,'rm-s-building',aw)
ship('warehouses','ship.kususu',lambda u,v:(u,953+v))
ship('warehouses','ship.hohbiba',lambda u,v:(u,1081+v))
ship('warehouses','ship.guruna',lambda u,v:(2035-u,1223+v))
ship(F,'ship.guild',lambda u,v:(416+v,u-24))
path('docks','pole-1',L,'rm-s-building','M370,1222 L442,1294');path('docks','pole-2',L,'rm-s-building','M370,1318 L442,1390')
path('lighthouse','lighthouse.base',L,PB,'M1441,1844 L1471,1844 L1493,1866 L1493,1897 L1471,1919 L1441,1919 L1419,1897 L1419,1866 Z')
add('lighthouse',f'<circle id="lighthouse.tower" data-layer="{L}" class="{PB}" cx="1456" cy="1881" r="15"/>')
s=open(R+'/decor.svg').read()
for k,v in G.items():
    s=re.sub(r'(<g id="%s"[^>]*>\n)'%re.escape(k),lambda m:m.group(1)+''.join(x+'\n' for x in v),s)
open(R+'/out/decor.svg','w').write(s)
