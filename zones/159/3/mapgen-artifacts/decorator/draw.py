import re
from shapely.geometry import LineString, Polygon
p='out/decor.svg'; s=open(p).read()
def grp(g,body):
    global s
    pat=re.compile(r'(<g id="%s"[^>]*>\n)(.*?)(</g>)'%g,re.S)
    assert pat.search(s); s=pat.sub(lambda m:m[1]+body+m[3],s,count=1)
def ln(i,x0,y0,x1,y1): return f'<path id="{i}" class="rm-s-stair" data-layer="stairs" d="M{x0},{y0} L{x1},{y1}"/>\n'
def V(pre,xs,y0,y1): return ''.join(ln(f'{pre}-v{k+1}',x,y0,x,y1) for k,x in enumerate(xs))
def H(pre,ys,x0,x1): return ''.join(ln(f'{pre}-h{k+1}',x0,y,x1,y) for k,y in enumerate(ys))
from math import cos,sin,radians
def fan(pre,c,angs,wall,r0=6):
    w=LineString(wall); o=''
    for k,a in enumerate(angs):
        d=(cos(radians(a)),sin(radians(a)))
        q=LineString([c,(c[0]+60*d[0],c[1]+60*d[1])]).intersection(w)
        r=((q.x-c[0])**2+(q.y-c[1])**2)**.5
        o+=ln(f'{pre}-f{k+1}',*[round(v) for v in (c[0]+r0*d[0],c[1]+r0*d[1],c[0]+r*d[0],c[1]+r*d[1])])
    return o
A=[0,18,36,54,72,90]
# entrance flight: along x, round the corner, down
grp('entrance',V('stair-entrance',range(844,880,5),883,909)
 +fan('stair-entrance',(883,909),[-a for a in A][::-1],[(883,883),(893,883),(901,885),(907,891),(909,899),(909,909)])
 +H('stair-entrance',range(913,949,5),883,909))
grp('junction',V('stair-north',range(1076,1040,-5),883,909)
 +fan('stair-north',(1037,909),[-90-a for a in A],[(1037,883),(1027,883),(1019,885),(1013,891),(1011,899),(1011,909)])
 +H('stair-north',range(913,949,5),1011,1037)
 +H('stair-south',range(1100,1136,5),1011,1037)
 +fan('stair-south',(1037,1139),[180-a for a in A],[(1011,1139),(1011,1149),(1013,1157),(1019,1163),(1027,1165),(1037,1165)])
 +V('stair-south',range(1041,1077,5),1139,1165))
arrow='<use id="one-way.broken-edge" data-layer="decorations" href="#rm-one-way" x="1342" y="875" width="112" height="40" transform="rotate(180 1386 896)"/>\n'
grp('broken-corridor',V('stair-broken',range(1430,1455,4),883,909)+arrow)
grp('cave',H('stair-cave',range(1100,1136,5),1523,1549)
 +fan('stair-cave',(1549,1139),[180-a for a in A],[(1523,1139),(1523,1150),(1526,1158),(1530,1162),(1537,1165),(1549,1165)])
 +V('stair-cave',(1553,1557),1139,1165))
wall='M1107,1005 L1107,1037 L1109,1051 L1114,1060 L1122,1069 L1131,1076 L1141,1079 L1152,1080 L1163,1079 L1173,1076 L1182,1069 L1190,1060 L1195,1051 L1197,1037 L1197,1005 L1184,1005 L1179,1001 L1177,1000'
walk=[(1177,1041),(1173,1049),(1166,1056),(1158,1061),(1152,1062),(1146,1061),(1138,1056),(1131,1049),(1127,1041)]
w=' '.join(f'L{x},{y}' for x,y in walk)
grp('garden',f'<path id="water.garden-pond" class="rm-f-pond" data-layer="water" d="{wall} {w} L1127,1000 L1125,1001 L1120,1005 Z"/>\n'
 f'<path id="water.garden-pond-edge" class="rm-s-water_edge" data-layer="water" d="M1177,1000 {w} L1127,1000"/>\n')
open(p,'w').write(s)
