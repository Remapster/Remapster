import re,json
W={m[0]:[tuple(map(int,p.split(','))) for p in re.findall(r'-?\d+,-?\d+',m[1])] for m in re.findall(r'<path id="(wall-t\w+)".*? d="([^"]*)"',open('walls.svg').read())}
def rdp(p,t=1.2):
    if len(p)<3: return p
    (ax,ay),(bx,by)=p[0],p[-1];L=((bx-ax)**2+(by-ay)**2)**.5
    d=[abs((bx-ax)*(ay-y)-(ax-x)*(by-ay))/L if L else ((x-ax)**2+(y-ay)**2)**.5 for x,y in p[1:-1]]
    i=max(range(len(d)),key=d.__getitem__)
    return rdp(p[:i+2],t)[:-1]+rdp(p[i+1:],t) if d[i]>t else [p[0],p[-1]]
def cl(p):
    q=rdp(p)
    # tiny jogs: drop the inner point of a segment under 3 px
    o=[q[0]]
    for i,a in enumerate(q[1:-1],1):
        if (a[0]-o[-1][0])**2+(a[1]-o[-1][1])**2>=9: o.append(a)
    return o+[q[-1]]
w=lambda k:W['wall-t'+k]
idx=lambda k,p:w(k).index(p)
S={}
# north tunnels
a=w('41d0d'); S['41d0d']=a[:idx('41d0d',(1368,390))+1]+[(1369,384)]
a=w('4a61c'); i=idx('4a61c',(1384,386)); S['4a61c']=[(960,808)]+a[2:i]+[(1384,384)]
S['697a0']=[(920,512)]+w('697a0')[:-1]+[(960,792)]
# halls
S['a9b60']=w('a9b60')[:-1]+[(862,1015)]
S['fda45']=w('fda45')[1:]
S['69272']=[(1152,1448)]+w('69272')[1:]
S['bd004']=[(1059,1488)]+w('bd004')[1:]
i=idx('742e0',(922,1374)); S['742e0']=[(919,1379)]+w('742e0')[i:-1]+[(1048,1152)]
S['13810']=w('13810')
S['5f5cb']=[(754,1570)]+w('5f5cb')+[(868,1487),(876,1488),(883,1497)]
S['b80b2']=w('b80b2')
S['bcb15']=w('bcb15')[:-1]+[(704,1496)]
# west tunnel: a covered way (E-08), split off at its mouth
def split(k,p):
    i=S[k].index(p); return S[k][:i+1],S[k][i:]
S['bcb15'],S['bcb15.1']=split('bcb15',(800,1433))
S['5f5cb.1'],S['5f5cb']=split('5f5cb',(802,1454))
# ledge line runs on the junction points: keep them through the simplification
PIN={'bcb15':(801,1382),'bd004':(999,1379),'fda45':(1120,1380)}
for k,p in S.items():
    if k in PIN:
        i=p.index(PIN[k]); S[k]=cl(p[:i+1])[:-1]+cl(p[i:])
    else: S[k]=cl(p)
r=lambda k:S[k][::-1]
def ring(*ps):
    o=[]
    for p in ps:
        for q in p:
            if not o or o[-1]!=q:o.append(q)
    return o[:-1] if o[0]==o[-1] else o
A=ring(S['41d0d'],r('4a61c'),r('697a0'))
B=ring(S['a9b60'],S['fda45'],S['69272'],S['bd004'],r('742e0'),S['13810'],r('5f5cb'),r('bcb15'))
C=ring(r('5f5cb.1'),r('b80b2'),r('bcb15.1'))
area=lambda p:sum(p[i-1][0]*p[i][1]-p[i][0]*p[i-1][1] for i in range(len(p)))/2
cols=[]
for f in json.load(open('walkable.geojson'))['features']:
    g=f['geometry']
    for P in (g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]):
        for h in P[1:]:
            h=[(round(x),round(y)) for x,y in h[:-1]]
            h=[p for i,p in enumerate(h) if p!=h[i-1]]
            if 30<abs(area(h))<60:
                cols.append(h if area(h)*area(B)<0 else h[::-1])
d=lambda p,z='':'M'+' L'.join('%d,%d'%q for q in p)+(' Z' if z else '')
from shapely.geometry import Polygon
for n,p in(('A',A),('B',B),('C',C)): print(n,len(p),Polygon(p).is_valid,round(abs(area(p))))
print(len(cols),[max(a[0] for a in c)-min(a[0] for a in c) for c in cols])
def path(i,l,c,dd): return '<path id="%s" class="%s" data-layer="%s" d="%s"/>'%(i,c,l,dd)
F='rm-f-floor_field';WL='rm-s-wall'
ctx={'la-theine':[(1369,384),(1371,371),(1376,367),(1388,354),(1401,354),(1395,362),(1389,371),(1384,378),(1384,384)],
'g-4':[(920,512),(919,500),(920,488),(924,476),(941,476),(936,491),(936,512)],
'h-6':[(960,792),(948,792),(935,795),(924,800),(931,815),(941,811),(950,808),(960,808)],
'i-6':[(1176,704),(1176,692),(1174,682),(1176,672),(1192,672),(1193,682),(1191,692),(1192,704)],
'h-9':[(1048,1152),(1048,1162),(1044,1173),(1037,1186),(1056,1186),(1063,1172),(1064,1152)],
'i-11':[(1152,1432),(1168,1431),(1178,1427),(1187,1420),(1187,1438),(1178,1445),(1168,1448),(1152,1448)],
'f-12':[(704,1496),(692,1495),(680,1494),(668,1496),(668,1512),(680,1510),(692,1512),(704,1512)]}
nor=('la-theine','g-4','h-6')
def grp(i,n,body): return '<g id="%s" data-name="%s">\n%s\n</g>\n'%(i,n,'\n'.join(body))
north=[path('floor-1','floor-L0',F,d(A,1))]+[path('floor-%d'%(3+list(ctx).index(k)),'context',F,d(ctx[k],1)) for k in ctx if k in nor]+[path('wall-t'+k,'walls',WL,d(S[k])) for k in('41d0d','4a61c','697a0')]
hall=[path('floor-2','floor-L0',F,d(B,1)+''.join(' '+d(c,1) for c in cols))]+[path('floor-%d'%(3+list(ctx).index(k)),'context',F,d(ctx[k],1)) for k in ctx if k not in nor]
hall+=[path('wall-t'+k,'walls',WL,d(S[k])) for k in('a9b60','fda45','69272','bd004','742e0','13810','5f5cb','bcb15')]
hall=[x for x in hall if 'id="floor-9"' not in x]
west=[path('floor-10','floor-L0','rm-f-paper',d(C,1)),path('floor-9','context','rm-f-paper',d(ctx['f-12'],1)).replace('id="floor-9"','id="floor-9" data-covered="yes"')]
west+=[path('wall-t'+k,'walls','rm-s-trail',d(S[k])) for k in('5f5cb.1','b80b2','bcb15.1')]
hall+=[path('ledge-t68eed','walls',WL,'M801,1382 L822,1382 L842,1383 L862,1381 L882,1382 L904,1382 L919,1379'),
       path('ledge-t93499','walls',WL,'M999,1379 L1014,1382 L1032,1382 L1054,1380 L1072,1382 L1099,1382 L1120,1380')]
hall+=[path('wall-%d'%(i+1),'walls',WL,d(c,1)) for i,c in enumerate(cols)]
north=[x.replace('id="floor-3"','id="floor-3" data-covered="no"') for x in north]
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>',grp('north-tunnels','North Tunnels',north)+grp('halls','Halls',hall)+grp('west-tunnel','West Tunnel',west)+'</svg>'))
