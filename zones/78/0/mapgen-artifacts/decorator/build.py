import re,math
from shapely.geometry import LineString,Polygon
from shapely.ops import unary_union
t=open('drawing.svg').read()
P=lambda d:[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',d)]
floor=unary_union([Polygon(P(d)).buffer(0) for d in re.findall(r'id="floor-[^"]*"[^>]*d="([^"]*)"',t)])
out={}
def add(g,s): out.setdefault(g,[]).append(s)
n=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
# rock steps: the four lips beyond gate _261, turned and mirrored to the other gates
lips=[[(1259.3,957.5),(1260,952.5),(1259.4,950),(1257.5,946.5)],
[(1251,957.5),(1254.4,954.2),(1255,950.5),(1253.4,947),(1250.5,944.5)],
[(1244.5,950),(1248,951),(1250,954),(1250,957.5),(1248.5,962)],
[(1243,954),(1244.6,958),(1244.2,961.7),(1243,965)]]
I=lambda x,y:(x,y)
G=[(1,'_261',1299,960,I),(2,'_262',1192,1109,lambda x,y:(-y,-x)),(3,'_263',1043.4,1280,I),(4,'_264',819,1312,I),
(5,'_265',627,1184,lambda x,y:(x,-y)),(6,'_266',552,1035,lambda x,y:(-y,x)),(7,'_267',680,811,lambda x,y:(y,x)),
(8,'_268',829,704,lambda x,y:(-x,-y)),(9,'_269',968,885,lambda x,y:(-y,-x))]
for c,g,gx,gy,f in G:
    for i,l in enumerate(lips,1):
        q=[]
        for x,y in l:
            a,b=f(x-1299,y-960); q.append((gx+a,gy+b))
        s=LineString(q).intersection(floor.buffer(-1))
        if s.geom_type!='LineString': s=max(s.geoms,key=lambda k:k.length)
        assert s.length>4,(g,i,s.length)
        grp='chamber-%d'%c if c else 'entrance-tunnel'
        add(grp,'<path id="step-%s-%d" data-layer="stairs" class="rm-s-stair" d="M%s"/>'%(g[1:],i,' L'.join(n(x)+','+n(y) for x,y in s.coords)))
# cage towers
T={1:[(1347,940),(1404,987)],2:[(1140,1029),(1212,1051)],3:[(1076,1221),(1148,1253)],4:[(908,1324),(867,1396)],5:[(675,1196),(660,1253)],
6:[(468,1093),(493,1140)],7:[(643,844),(596,869)],8:[(781,724),(796,667)],9:[(1020,795),(948,837)],10:[(824,975),(824,1105),(759,1040),(889,1040)]}
for c,l in T.items():
    for i,(x,y) in enumerate(l,1):
        add('chamber-%d'%c,'<rect id="cage-tower-%d-%d" data-layer="landmarks" class="rm-f-paper rm-s-building" x="%d" y="%d" width="6" height="6"/>'%(c,i,x-3,y-3))
# drops: chamber the head lies in, point on the ledge, angle
K=.35
for c,x,y,a in [(1,1411.5,1018.5,210),(2,1218.5,997.0,120),(3,1155.5,1189.5,140),(4,931.5,1317.5,135),(5,738.5,1276.5,225),(6,546.5,1147.5,225),(7,621.0,922.5,320),(8,717.0,730.5,315),(9,941.5,772.5,45),(10,867.5,997.5,140)]:
    add('chamber-%d'%c,'<use id="drop-%d" data-layer="decorations" href="#rm-one-way" x="%s" y="%s" width="%s" height="%s" transform="rotate(%d %s %s)"/>'%(c,round(x-44*K,2),round(y-21*K,2),round(112*K,1),round(40*K,1),a,n(x),n(y)))
s=open('decor.svg').read()
for g,l in out.items():
    s,k=re.subn(r'(<g id="%s"[^>]*>\n)'%g,lambda m:m.group(1)+'\n'.join(l)+'\n',s); assert k==1
open('out/decor.svg','w').write(s)
