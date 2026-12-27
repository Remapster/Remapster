import re
from shapely.geometry import Polygon
from shapely.ops import unary_union
s=open('drawing.svg').read()
def d(i): return re.search(r'id="%s"[^>]* d="([^"]+)"'%i,s).group(1)
def pts(t): return [tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',t)]
def ext(i): return Polygon(pts(d(i).split('Z')[0])).buffer(0)
def P(t): return Polygon(pts(t))
stacks=[P("1071,952 1081,962 1085,962 1094,961 1105,955 1100,942 1092,938 1082,939 1074,945"),
 P("1002,1213 1011,1220 1016,1221 1026,1219 1035,1212 1035,1207 1029,1199 1020,1196 1011,1199 1005,1206"),
 P("1071,1218 1073,1235 1077,1240 1083,1242 1099,1238 1108,1218 1107,1220 1098,1216 1088,1214 1078,1216"),
 P("1109,1111 1099,1110 1096,1112 1093,1118 1095,1127 1101,1131 1108,1128 1111,1120")]
land=unary_union([ext('floor-%d'%i) for i in (21,48,1,34,40,45,54)]+[x.buffer(0) for x in stacks])
gs=list(land.geoms); print(len(gs),[len(g.interiors) for g in gs],[g.area for g in gs])
def ring(c): 
    c=list(c)[:-1]; return 'M'+' L'.join('%d,%d'%(round(x),round(y)) for x,y in c)+' Z'
sea='M0,0 L2048,0 L2048,2048 L0,2048 Z '+' '.join(ring(g.exterior.coords) for g in gs if g.area>20)
inlet=d('wall-7')
def tread(a,b,c,e,n,name):
    o=[]
    for k in range(n):
        t=k/(n-1); l=lambda p,q:(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t)
        p,q=l(a,c),l(b,e); o.append('<path id="stair.%s-%d" data-layer="stairs" class="rm-s-stair" d="M%.1f,%.1f L%.1f,%.1f"/>'%(name,k+1,*p,*q))
    return '\n'.join(o)
ship=[tread((1189,1045),(1193,1054),(1198,1041),(1202,1050),3,'west-north'),
 tread((1194,1056),(1198,1064),(1203,1052),(1207,1060),3,'west-south'),
 tread((1224.6,1042.5),(1228.2,1049.5),(1231.8,1039.2),(1235.4,1046.2),3,'east'),
 '<path id="bowsprit" data-layer="landmarks" class="rm-s-detail" d="M1164,1066 L1142,1077"/>']
W='<path id="%s" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="%s"/>'
add={'south-island':[W%('water.sea',sea),W%('water.inlet',inlet),
 '<use id="drop.upper-cave" data-layer="decorations" href="#rm-one-way" x="822" y="1077" width="112" height="40" transform="rotate(-84 866 1098)"/>'],'ship':ship}
o=open("scratch/base.svg").read()
for g,l in add.items(): o=re.sub(r'(<g id="%s"[^>]*>\n)'%g,lambda m:m.group(1)+'\n'.join(l)+'\n',o)
open('out/decor.svg','w').write(o)
