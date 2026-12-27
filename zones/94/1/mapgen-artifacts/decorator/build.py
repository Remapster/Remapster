import re,math,subprocess
dr=open('drawing.svg').read()
P=lambda i:[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',re.search(r'id="%s"[^>]* d="([^"]*)"'%i,dr).group(1))]
def poly(pts,close=True):
    o=[]
    for p in pts:
        if not o or o[-1]!=p:o.append(p)
    return 'M'+' L'.join('%d,%d'%(round(x),round(y)) for x,y in o)+(' Z' if close else '')
def curve(p):
    q=[p[0]]+p+[p[-1]];o='M%d,%d'%p[0]
    for i in range(1,len(q)-2):
        a,b,c,d=q[i-1:i+3]
        o+=' C%d,%d %d,%d %d,%d'%tuple(round(v) for v in(b[0]+(c[0]-a[0])/6,b[1]+(c[1]-a[1])/6,c[0]-(d[0]-b[0])/6,c[1]-(d[1]-b[1])/6,*c))
    return o
out={}
def add(area,s): out.setdefault(area,[]).append(s)
def el(area,id,layer,cls,d,extra=''): add(area,f'<path id="{id}" data-layer="{layer}" class="{cls}" d="{d}"{extra}/>')
# water
el('west-lake','water.west-lake','water','rm-f-water',poly(P('wall-t28e69')+[(893,1417),(906,1431)]+P('wall-tfa981')[::-1]+P('wall-t79c13')[::-1]))
el('north-east-lake','water.north-east-lake','water','rm-f-water',poly(P('wall-t02139')+P('wall-24')))
W=P('wall-t149eb'); E=P('wall-t3c5ba')
wx=[(1312,1568),(1330,1608),(1346,1636),(1356,1668),(1374,1696),(1380,1712)]
ex=[(1370,1568),(1384,1604),(1402,1632),(1410,1662),(1428,1690),(1434,1712)]
el('blacktea-river','water.blacktea-river','water','rm-f-water',poly(P('wall-tf29d9')+[(1301,1190),(1303,1204)]+E+ex[1:]+wx[::-1]+W[::-1][1:]))
el('blacktea-river','bank.blacktea-west','water','rm-s-building',curve(wx))
el('blacktea-river','bank.blacktea-east','water','rm-s-building',curve(ex))
G='rm-f-building rm-s-building'
def capsule(cx,cy,h,r,deg):
    a=math.radians(deg);u=(math.cos(a),math.sin(a));v=(-u[1],u[0]);k=.5523*r
    q=lambda s,t:'%d,%d'%(round(cx+s*u[0]+t*v[0]),round(cy+s*u[1]+t*v[1]))
    return (f'M{q(-h,-r)} L{q(h,-r)} C{q(h+k,-r)} {q(h+r,-k)} {q(h+r,0)} C{q(h+r,k)} {q(h+k,r)} {q(h,r)} '
            f'L{q(-h,r)} C{q(-h-k,r)} {q(-h-r,k)} {q(-h-r,0)} C{q(-h-r,-k)} {q(-h-k,-r)} {q(-h,-r)} Z')
# guild, shop, tavern, hostelry
el('west-decks','culinarians-link','landmarks','rm-f-paper rm-s-building','M588,1083 L603,1078 L608,1091 L593,1096 Z',' data-unreached="1"')
el('west-decks','culinarians-west','landmarks',G,capsule(566,1098,12,24,72))
el('west-decks','culinarians-east','landmarks',G,capsule(626,1074,12,24,72))
el('huntsmans-court','ensasas-shop','landmarks',G,capsule(1020,1094,11,24,0))
a=math.atan2(29,71);u=(math.cos(a),math.sin(a));v=(-u[1],u[0])
def onwall(p0,s): return (p0[0]+s*u[0],p0[1]+s*u[1])
r=22
c=onwall((714,1236),38);c=(c[0]-r*v[0],c[1]-r*v[1])
el('west-decks','timbre-timbers','landmarks',G,capsule(*c,30,r,math.degrees(a)))
q=onwall((714,1236),17);w=onwall((714,1236),58)
el('west-decks','timbre-timbers-landing','landmarks',G,poly([q,w,(w[0]+19*v[0],w[1]+19*v[1]),(q[0]+19*v[0],q[1]+19*v[1])]))
c=onwall((695,1284),36);c=(c[0]+r*v[0],c[1]+r*v[1])
el('west-decks','rarab-tail','landmarks',G,capsule(*c,30,r,math.degrees(a)))
q=onwall((695,1284),18);w=onwall((695,1284),58)
el('west-decks','rarab-tail-landing','landmarks',G,poly([q,w,(w[0]-19*v[0],w[1]-19*v[1]),(q[0]-19*v[0],q[1]-19*v[1])]))
# Optistery
el('huntsmans-court','optistery','landmarks',G,'M816,969 L816,942 L806,942 L806,926 Q806,907 788,907 L770,907 Q752,907 752,926 L752,935 L736,935 L736,980 Q738,992 752,992 L752,1003 Q752,1021 770,1021 L788,1021 Q806,1021 806,1003 L806,985 L859,985 L859,1003 Q859,1021 877,1021 L895,1021 Q913,1021 913,1003 L913,992 Q927,992 927,978 L927,935 L913,935 L913,926 Q913,907 895,907 L877,907 Q859,907 859,926 L859,942 L849,942 L849,969 Z')
el('huntsmans-court','optistery-inner','landmarks','rm-s-building','M752,992 L752,952 M913,992 L913,952')
el('huntsmans-court','optistery-arch','landmarks','rm-s-trail','M821,970 L821,984 M844,970 L844,984')
# Aurastery
el('aurastery','aurastery-west','landmarks',G,'M1427,770 L1407,770 L1407,752 Q1407,733 1389,733 L1371,733 Q1353,733 1353,752 L1353,762 Q1338,762 1338,776 L1338,818 L1353,818 L1353,832 Q1353,851 1371,851 L1389,851 Q1407,851 1407,832 L1407,811 L1415,811 L1415,786 L1427,786 Z')
el('aurastery','aurastery-east','landmarks',G,'M1440,770 L1460,770 L1460,752 Q1460,733 1478,733 L1497,733 Q1515,733 1515,752 L1515,832 Q1515,851 1497,851 L1478,851 Q1460,851 1460,832 L1460,786 L1440,786 Z')
el('aurastery','aurastery-inner','landmarks','rm-s-building','M1353,762 L1353,804')
# Hostel
el('aurastery','hostel-west','landmarks',G,'M1394,512 L1449,512 L1449,616 L1445,620 L1397,620 L1397,608 L1394,595 Z')
el('aurastery','hostel-west-inner','landmarks','rm-s-building','M1429,512 L1429,595 L1394,595')
el('aurastery','hostel-east','landmarks',G,'M1466,512 L1523,512 L1523,615 L1517,621 L1472,621 L1472,608 L1466,602 Z')
el('aurastery','hostel-east-inner','landmarks','rm-s-building','M1504,512 L1504,597 L1466,597')
# towers, gates, mounds
def octa(cx,cy,r):
    k=round(r*.414);return poly([(cx-k,cy-r),(cx+k,cy-r),(cx+r,cy-k),(cx+r,cy+k),(cx+k,cy+r),(cx-k,cy+r),(cx-r,cy+k),(cx-r,cy-k)])
B='rm-f-paper rm-s-building'
for i,x in enumerate((1412,1443,1501,1532),1): el('residential-glade',f'gate-tower-{i}','landmarks',B,octa(x,1355,9))
for n,y in(('north',1093),('south',1150)): el('road-east',f'east-gate-{n}','landmarks',B,octa(1409,y,9))
el('road-east','east-gate-posts','landmarks','rm-s-building','M1409,1102 L1409,1108 M1409,1136 L1409,1141')
for n,x in(('west',1422),('east',1523)): add('residential-glade',f'<ellipse id="mound-{n}" data-layer="landmarks" class="{B}" cx="{x}" cy="1438" rx="14" ry="30"/>')
el('residential-glade','residential-arch','landmarks','rm-s-building','M1460,1440 Q1460,1426 1472,1426 Q1485,1426 1485,1440')
# room platforms
for i,(y,h) in enumerate(((1199,16),(1224,16)),1): add('plaza-room',f'<rect id="room-platform-{i}" data-layer="decorations" class="rm-s-decoration" x="993" y="{y}" width="12" height="{h}"/>')
# stairs
def H(area,n,x0,x1,ys): el(area,n,'stairs','rm-s-stair',' '.join(f'M{x0},{y} L{x1},{y}' for y in ys))
H('huntsmans-court','stairs.court-east',910,971,range(1046,1070,5))
H('huntsmans-court','stairs.terrace',937,952,range(930,961,5))
el('huntsmans-court','stairs.court-south','stairs','rm-s-stair',' '.join(f'M{x},1173 L{x},1208' for x in range(886,909,5)))
H('aurastery','stairs.hostel-west',1304,1314,range(566,591,5))
H('aurastery','stairs.hostel-middle',1451,1464,range(507,532,5))
H('aurastery','stairs.hostel-east',1525,1539,range(507,532,5))
H('residential-glade','stairs.residential',1462,1483,(1402,1407,1443,1448,1453))
s=open('decor.svg').read()
for k,l in out.items():
    s,n=re.subn(r'(<g id="%s"[^>]*>\n)'%k,lambda m:m.group(1)+'\n'.join(l)+'\n',s);assert n==1,k
open('out/decor.svg','w').write(s)
