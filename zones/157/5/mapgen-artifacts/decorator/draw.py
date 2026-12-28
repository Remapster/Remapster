import math,re
def seg(a,b,cls='rm-s-stair'):
    return f'M{a[0]:.0f},{a[1]:.0f} L{b[0]:.0f},{b[1]:.0f}'
G={k:[] for k in('tower-floor','west-chambers','east-chambers','spiral-stairs','south-stairs')}
# water: the closed walls of the three arms
G['west-chambers']+=['<path id="water-arm-nw" data-layer="water" class="rm-f-water" d="M859,1045 L855,1051 L859,1061 L869,1065 L875,1061 L918,1031 L917,1017 L903,1003 L889,1002 Z"/>',
'<path id="water-arm-sw" data-layer="water" class="rm-f-water" d="M805,1131 L809,1125 L805,1115 L795,1111 L789,1115 L746,1145 L747,1159 L761,1173 L775,1174 Z"/>']
G['east-chambers']+=['<path id="water-arm-se" data-layer="water" class="rm-f-water" d="M1243,1131 L1239,1125 L1243,1115 L1253,1111 L1259,1115 L1302,1145 L1301,1159 L1287,1173 L1273,1174 Z"/>']
# outer wall of the tower, one quarter mirrored about (1024,1024)
q=[(-438,237,0),(-438,-237,343),(-377,-313,58),(-338,-338,45),(-313,-377,45),(-237,-438,58),(237,-438,343),(313,-377,58),(338,-338,45),(377,-313,45),(438,-237,58),(438,237,343),(377,313,58),(338,338,45),(313,377,45),(237,438,58),(-237,438,343),(-313,377,58),(-338,338,45),(-377,313,45),(-438,237,58)]
d=f'M{1024+q[0][0]},{1024+q[0][1]}'+''.join(f' A{r},{r} 0 0 1 {1024+x},{1024+y}' for x,y,r in q[1:])+' Z'
G['tower-floor'].append(f'<path id="tower-outer-wall" data-layer="decorations" data-unreached="1" class="rm-s-decoration" d="{d}"/>')
# spiral
t=[((1205,851),(1214,890)),((1211,850),(1220,890)),((1216,851),(1225,889))]
for a in range(76,-64,-9):
    c,s=math.cos(math.radians(a)),math.sin(math.radians(a))
    i=(1217+19*c,832+19*s)
    def hit(cx,r):
        dx=1217-cx; b=dx*c; return -b+math.sqrt(b*b-dx*dx+r*r)
    k=hit(1214,58) if 832+58*s>845 else hit(1216,55)
    o=(1217+k*c,832+k*s)
    t.append((i,o))
for n,(a,b) in enumerate(t,1): G['spiral-stairs'].append(f'<path id="stair-spiral-{n}" data-layer="stairs" class="rm-s-stair" d="{seg(a,b)}"/>')
P=[((881,1216),(911,1216)),((881,1236),(911,1236)),((877,1262),(913.4,1252)),((897,1291),(918,1260)),((918,1298),(922,1264)),((928,1296.6),(928,1264.7)),((960,1295),(960,1269.5))]
mid=lambda p:((p[0][0]+p[1][0])/2,(p[0][1]+p[1][1])/2)
L=[0]
for a,b in zip(P,P[1:]): L.append(L[-1]+math.dist(mid(a),mid(b)))
n=round(L[-1]/5.5); w=[]
for k in range(n+1):
    s=L[-1]*k/n; j=min(max(i for i in range(len(P)) if L[i]<=s+1e-9),len(P)-2)
    u=(s-L[j])/(L[j+1]-L[j]); f=lambda e:tuple(P[j][e][m]+u*(P[j+1][e][m]-P[j][e][m]) for m in(0,1))
    w.append((f(0),f(1)))
for side in('west','east'):
    for k,(a,b) in enumerate(w,1):
        if side=='east': a,b=(2048-a[0],a[1]),(2048-b[0],b[1])
        G['south-stairs'].append(f'<path id="stair-{side}-{k}" data-layer="stairs" class="rm-s-stair" d="{seg(a,b)}"/>')
for k,y in enumerate(range(1262,1215,-5),1):
    G['south-stairs'].append(f'<path id="stair-north-{k}" data-layer="stairs" class="rm-s-stair" d="M1007,{y} L1041,{y}"/>')
s=open('decor.svg').read()
for g,e in G.items():
    s,c=re.subn(rf'(<g id="{g}"[^>]*>)\n',lambda m:m[1]+'\n'+''.join('  '+x+'\n' for x in e),s); assert c==1
open('out/decor.svg','w').write(s)
