import re,math
s=open('out/drawing.svg').read()
P=[]
for m in re.finditer(r'<path id="([^"]+)"([^>]*?) d="([^"]+)"',s):
    if 'data-layer="walls"' not in m[2]: continue
    for sub in re.split(r'(?=M)',m[3]):
        pts=[tuple(map(float,p)) for p in re.findall(r'(-?[\d.]+),(-?[\d.]+)',sub)]
        if not pts: continue
        if 'Z' in sub: pts.append(pts[0])
        P.append((m[1],pts))
def near(x,y,skip=()):
    r=[]
    for i,pts in P:
        if i in skip or i.startswith(tuple(skip) or('~',)): continue
        b=None
        for a,c in zip(pts,pts[1:]):
            dx,dy=c[0]-a[0],c[1]-a[1];L=dx*dx+dy*dy
            t=0 if not L else max(0,min(1,((x-a[0])*dx+(y-a[1])*dy)/L))
            q=(a[0]+t*dx,a[1]+t*dy);d=math.dist(q,(x,y))
            if b is None or d<b[0]: b=(round(d,1),i,tuple(round(v,1) for v in q),a,c)
        r.append(b)
    return sorted(r)[:2]
T=[('4w',558,1284),('4e',620,1318),('2',726,1044),('3',662,1076),('5',796,1229),('6',888,1196),('7',938,1076),('8',1130,1388),('12',1170,1090),('15',1225,1172),('17',791,1364),('18',983,1580),('20',727,1396),('21',922,1620),('23',1129,1492),('24',1188,1683)]
for n,x,y in T: print(n,(x,y),near(x,y,('ledge-',)))
for x,y in [(1350,791),(1377,881),(1418,945),(1436,979),(1480,1072),(1471,1107),(1388,1289),(1344,1354)]: print('chain',(x,y),near(x,y,('ledge-',)))
