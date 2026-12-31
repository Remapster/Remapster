import json,subprocess
A=2055 # mirror: y -> 2055-y
C=lambda x,y:(x,y,1)
P=lambda x,y:(x,y,0)
half=[P(1181,1008),P(1186,986),P(1199,954),P(1218,935),C(1233,931),C(1238,936),P(1225,964),P(1216,994),P(1222,1010),C(1256,1014),P(1264,994),C(1277,974),C(1277,945),C(1284,940),P(1313,956),P(1333,953),C(1355,957),C(1367,926),P(1361,912),P(1336,905),C(1296,904),P(1296,893),P(1333,880),P(1372,887),P(1412,906),P(1446,938),P(1464,978),P(1462,990),C(1455,994),P(1424,950),P(1407,941),P(1392,949),C(1378,970),P(1396,998),P(1410,1015)]
pts=half+[(1428,1027.5,1)]+[(x,A-y,c) for x,y,c in reversed(half)]
n=len(pts)
def f(v): return f'{v:.0f}' if abs(v-round(v))<.01 else f'{v:.1f}'
def tan(i):
    a,b=pts[i-1],pts[(i+1)%n]; return ((b[0]-a[0])/6,(b[1]-a[1])/6)
d=f'M{f(pts[0][0])},{f(pts[0][1])}'
for i in range(n):
    p,q=pts[i],pts[(i+1)%n]
    if p[2] and q[2]: d+=f' L{f(q[0])},{f(q[1])}'; continue
    L=((q[0]-p[0])**2+(q[1]-p[1])**2)**.5
    def cl(t):
        m=(t[0]**2+t[1]**2)**.5; k=min(1,.35*L/m) if m else 1
        return t[0]*k,t[1]*k
    t0=(0,0) if p[2] else cl(tan(i)); t1=(0,0) if q[2] else cl(tan((i+1)%n))
    d+=f' C{f(p[0]+t0[0])},{f(p[1]+t0[1])} {f(q[0]-t1[0])},{f(q[1]-t1[1])} {f(q[0])},{f(q[1])}'
d+=' Z'
S=[('cave','<circle id="round-stone" data-layer="landmarks" class="rm-s-decoration" cx="528" cy="1006" r="37"/>'),
('platform',f'<path id="platform-emblem" data-layer="landmarks" class="rm-s-decoration" d="{d}"/>'),
('platform','<circle id="platform-disc" data-layer="landmarks" class="rm-s-decoration" cx="1330" cy="1027.5" r="49"/>'),
('platform','<circle id="platform-disc-inner" data-layer="landmarks" class="rm-s-decoration" cx="1330" cy="1027.5" r="25"/>')]
for s,y in(('north',979),('south',1076)):
  for k,(x,w,h) in enumerate([(992,8,10),(1048,10,15),(1105,12,21)],1):
    a,b=round(w*.42),round(h*.36)
    q=[(0,-h),(a,-b),(w,0),(a,b),(0,h),(-a,b),(-w,0),(-a,-b)]
    S.append(('platform',f'<path id="pillar-{s}-{k}" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M'+' L'.join(f'{x+i},{y+j}' for i,j in q)+' Z"/>'))
  q=[(-12,-11),(0,-8),(12,-11),(9,0),(12,11),(0,8),(-12,11),(-9,0)]
  S.append(('platform',f'<path id="pillar-{s}-4" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M'+' L'.join(f'{1145+i},{y+j}' for i,j in q)+' Z"/>'))
S.append(('platform','<path id="statue-foot" data-layer="landmarks" class="rm-s-decoration" d="M1567,1007 L1596,1011 L1610,1018 L1610,1038 L1596,1044 L1567,1048 Z M1553,1007 L1567,1007 M1553,1048 L1567,1048"/>'))
for g,x in S:
    r=subprocess.run(['./mgpy','svgq.py','add',g,x],capture_output=True,text=True); print(r.returncode,(r.stdout+r.stderr).strip()[-200:])
# are the pillar spots walkable?
def inside(x,y,r):
    c=0
    for (a,b),(e,g) in zip(r,r[1:]):
        if (b>y)!=(g>y) and x<(e-a)*(y-b)/(g-b)+a:c^=1
    return c
fs=json.load(open('walkable.geojson'))['features']
for t in[(992,979),(1048,979),(1105,979),(1145,979),(1145,1076),(1136,970),(1155,988),(1160,979),(1105,995),(491,960),(570,955),(486,1046),(578,1048)]:
    w=0
    for z in fs:
        G=z['geometry']
        for p in ([G['coordinates']] if G['type']=='Polygon' else G['coordinates']): w|=sum(inside(*t,r) for r in p)%2
    print(t,'walkable' if w else 'no')
