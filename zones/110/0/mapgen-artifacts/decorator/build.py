# builds out/decor.svg from scratch/decor.base.svg
import re, json, random
from shapely.geometry import LineString, Polygon, Point
from shapely.ops import unary_union
random.seed(110)
D=open('drawing.svg').read()
def d_of(i): return re.search(r'<path id="%s"[^>]* d="([^"]+)"'%re.escape(i),D).group(1)
def pts(d): return [tuple(map(int,p.split(','))) for p in re.findall(r'-?\d+,-?\d+',d)]
def path(p,close=True): return 'M'+' L'.join(f'{x:g},{y:g}' for x,y in p)+(' Z' if close else '')
ST=json.load(open('style/stencils.json'))
G={}
def add(area,s): G.setdefault(area,[]).append(s)
def stencil(area,layer,id,name,x,y,k=1.0,flip=False):
    w,h=ST[name]['size_px'];ax,ay=ST[name]['anchor_px'];f=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if flip else ''
    add(area,f'<use id="{id}" data-layer="{layer}" href="#rm-{name}" x="{f(x-ax*k)}" y="{f(y-ay*k)}" width="{f(w*k)}" height="{f(h*k)}"{t}/>')
# sea
c=[(0,560)]+pts(d_of('wall-9'))+[(1078,480),(1097,480)]+pts(d_of('wall-10'))+[(1440,512)]+pts(d_of('wall-11'))+[(1504,638),(1536,640)]+pts(d_of('wall-12'))+[(1258,1976),(1236,2006),(1212,2048),(2048,2048),(2048,0),(0,0)]
o=[c[0]]
for p in c[1:]:
    if p!=o[-1]:o.append(p)
add('coast',f'<path id="water.sea" data-layer="water" class="rm-f-water" d="{path(o)}"/>')
# ponds: the holes of floor-1
subs=[pts(s) for s in d_of('floor-1').split('Z') if s.strip()]
def hole(x,y): return next(s for s in subs[1:] if Polygon(s).contains(Point(x,y)))
for i,a,x,y in [('water.promises','fountains',580,1190),('water.partings','fountains',543,1396),('water.pond-west','fields',689,1201),('water.pond-east','fields',1327,1264)]:
    add(a,f'<path id="{i}" data-layer="water" class="rm-f-pond rm-s-water_edge" d="{path(hole(x,y))}"/>')
# road
R=json.load(open('scratch/road.json'))
R['branch'][-1]=[944,1330]
road=unary_union([LineString(v).buffer(4,cap_style=1) for v in R.values()]).simplify(0.5)
assert road.geom_type=='Polygon' and not road.interiors
add('fields',f'<path id="road.main" data-layer="decorations" class="rm-f-road" d="{path([(round(x,1),round(y,1)) for x,y in road.exterior.coords[:-1]])}"/>')
# hills: (kind,x,foot y), from the ridges of the game map
M='mountain';H='hill'
hills={
 'north-fields':[(H,926,794),(H,903,819),(H,945,819),(H,908,848),(H,932,848),
   (H,1187,822),(H,1213,838),(H,1163,836),(H,1130,838),(H,1191,866),(H,1219,872)],
 'east-fields':[(M,1089,958),(H,1024,936),(H,985,944),(H,1136,934),(H,950,956),(H,1188,956),(H,1240,975),
   (M,1190,1012),(M,996,1026),(H,930,1010),(H,1080,1000),(H,1120,1008),(H,1250,1018),
   (M,1118,1068),(H,1044,1040),(H,930,1060),(H,1192,1052),(H,1232,1058),
   (M,1010,1092),(H,944,1066),(M,1260,1096),(H,1066,1074),(H,1185,1094),
   (M,1385,1070),(H,1330,1040),(H,1312,1066),(H,1446,1022),(H,1475,1052),
   (M,1246,1156),(M,1340,1146),(H,1424,1108),(H,1446,1112),(H,1404,1122),(H,1316,1186)],
 'brutuss-field':[(H,832,1201),(H,756,1227),(H,790,1226),(H,824,1226),(H,862,1228),(H,894,1230),
   (M,872,1292),(H,920,1262),(H,928,1294)],
}
P={i:Polygon(pts(d_of(i))) for i in ['wall-t2cdde','wall-t9ebf8','wall-t0a0d9','wall-t9f2a0']}
n=0
for a,l in hills.items():
    for k,x,y in sorted(l,key=lambda t:t[2]):
        n+=1;s=random.choice([.93,.95,1,1.06,1.08]) if k==H else random.choice([.93,.95,1,1])
        w,h=ST[k]['size_px'];ax,ay=ST[k]['anchor_px']
        tri=Polygon([(x-ax*s,y),(x,y-ay*s),(x+(w-ax)*s,y)])
        if not any(p.buffer(-3).contains(tri) for p in P.values()): print('hill outside',a,k,x,y)
        stencil(a,'decorations',f'hill-{n}',k,x,y,s,random.random()<.45)
# cypresses beside the road: centres on the game map; foot 17 px lower
T=[(1251,710),(1282,738),(1198,726),(1226,770),(1154,774),(1122,758),(1082,810),(1022,789),(1046,825),(994,869),(966,848),(895,878),(861,931),(895,970),(858,1014),(890,1078),(858,1098),(922,1126),(956,1166),(989,1204),(959,1225),(986,1269),(1026,1276),(926,1305),(870,1347),(959,1352),(926,1381),(961,1423),(1061,1464),(1005,1497),(1065,1530),(1117,1563),(1094,1591),(1142,1599),(1122,1647)]
W=[(m.group(1),LineString(pts(m.group(2)))) for m in re.finditer(r'<path id="((?:wall|ledge)[^"]*)"[^>]* d="([^"]+)"',D)]
RL=[LineString(v) for v in R.values()]
done=[]
for i,(x0,y0) in enumerate(T,1):
    y0+=17;s=random.choice([.92,.95,1,1.05,1.08]);best=None
    for dx in range(-40,41,2):
        for dy in range(-40,41,2):
            x,y=x0+dx,y0+dy;b=Polygon([(x-16*s,y-10*s),(x-8*s,y-34*s),(x,y-54*s),(x+8*s,y-34*s),(x+16*s,y-10*s),(x,y)])
            foot=Point(x,y);rd=min(l.distance(b) for l in RL)
            fd=min(l.distance(foot) for l in RL)
            if fd<9 or min(l.distance(b) for _,l in W)<2: continue
            cover=b.intersection(road).area
            if any(p.contains(foot) for p in P.values()): continue
            if Polygon(pts(d_of('floor-1').split('Z')[0])).contains(foot) is False: continue
            if any(abs(x-u)<30 and abs(y-v)<52 for u,v in done): continue
            c=dx*dx+dy*dy+12*max(0,6-rd)+2.5*cover
            if best is None or c<best[0]: best=(c,x,y)
    if best is None: print('no place for tree',i,x0,y0); continue
    _,x,y=best;done.append((x,y))
    if best[0]>500: print('tree',i,(x0,y0),'->',(x,y))
    stencil('fields','decorations',f'cypress-{i}','conifer',x,y,s,random.random()<.5)
S_TIPS={1:(0,10),2:(0,4),3:(0,4),4:(0,3),5:(0,8)}
def curve(q,tips):
    # smooth through the points, sharp at the two tips
    n=len(q);f=lambda p:f'{p[0]:.1f},{p[1]:.1f}';o='M'+f(q[0]);g=.17
    for i in range(n):
        a,b,c,d=q[i-1],q[i],q[(i+1)%n],q[(i+2)%n]
        u=b if i in tips else (b[0]+g*(c[0]-a[0]),b[1]+g*(c[1]-a[1]))
        v=c if (i+1)%n in tips else (c[0]-g*(d[0]-b[0]),c[1]-g*(d[1]-b[1]))
        o+=f' C{f(u)} {f(v)} {f(c)}'
    return o+' Z'
# shells, from the texture (3x crop at 1320,770)
S={1:[(92,65),(86,95),(96,130),(108,150),(112,178),(105,196),(116,216),(137,248),(136,285),(146,311),(168,333),(176,308),(168,274),(144,246),(131,205),(121,172),(119,152),(127,128),(125,102),(110,80)],
 2:[(294,528),(302,552),(314,577),(328,580),(334,592),(338,590),(336,580),(330,565),(314,543)],
 3:[(482,905),(469,932),(445,956),(441,985),(454,1012),(467,1005),(475,980),(474,948)],
 4:[(342,1228),(318,1246),(302,1276),(306,1296),(324,1288),(337,1272),(343,1246)],
 5:[(201,1568),(181,1579),(171,1602),(155,1626),(125,1642),(108,1670),(99,1702),(79,1730),(78,1742),(84,1744),(101,1728),(119,1698),(136,1676),(141,1652),(160,1630),(187,1609),(199,1588)]}
for i,p in S.items():
    q=[(1320+x/3,770+y/3) for x,y in p]
    add('east-fields',f'<path id="shell-{i}" data-layer="landmarks" class="rm-f-paper rm-s-decoration" d="{curve(q,S_TIPS[i])}"/>')
stencil('dietmunds-field','landmarks','hut-west','hut',805,1412)
stencil('south-way','landmarks','hut-south','hut',1181,1647)
s=open('scratch/decor.base.svg').read()
for a,l in G.items():
    s,k=re.subn(r'(<g id="%s"[^>]*>\n)'%re.escape(a),lambda m:m.group(1)+'\n'.join(l)+'\n',s);assert k==1,a
open('out/decor.svg','w').write(s)
