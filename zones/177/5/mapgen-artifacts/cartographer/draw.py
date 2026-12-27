import re
# A: the round of a hall, radius 55 px, from the point before on to (x,y); clockwise on the map
def d(p):
    s='M%d,%d'%p[0]
    for q in p[1:]: s+=(' L%d,%d'%q) if len(q)==2 else ' A55,55 0 0 %d %d,%d'%(q[2],q[0],q[1])
    return s
A=lambda x,y:(x,y,1)
# a cell, in from the west: straight cross, the way in 12 px wide
C=[(-24,-6),(-17,-6),(-17,-9),(-9,-9),(-9,-18),(9,-18),(9,-9),(18,-9)]
C=C+[(x,-y) for x,y in C[::-1]]
east=lambda cx,cy:[(cx+x,cy+y) for x,y in C]
south=lambda cx,cy:[(cx-y,cy+x) for x,y in C]
so=[(882,832),(882,774),(904,752),(1016,752),(1038,774),(1038,832)]
si=[(1010,832),(1010,798),(999,783),(921,783),(910,798),(910,832)]
main=[(1038,832),(1038,920),(1012,941),A(1015,960),A(1000,998),(1012,1010),(1124,1010),(1138,996),(1138,949),
 A(1097,896),A(1152,841),A(1207,896),A(1166,949)]+east(1190,992)+east(1190,1056)+[(1166,1124),(1180,1138),(1227,1138),
 A(1280,1097),A(1335,1152),A(1280,1207),A(1227,1166)]+south(1056,1190)+south(992,1190)+[(918,1166),(882,1130),(882,1000),(908,979),
 A(905,960),A(960,905),A(997,919),(1010,908),(1010,832)]
isl=[(910,1012),(923,1001),(960,1015,0),(980,1011,0),(999,1038),(1124,1038),(1138,1052),(1138,1124),(1124,1138),(924,1138),(910,1124)]
# compose makes eight straight pieces of each arc: arcs of 45 degrees at most stay round
import math
def fine(p):
    o=[p[0]]
    for q in p[1:]:
        if len(q)==3:
            cx,cy=min([(960,960),(1152,896),(1280,1152)],key=lambda c:abs(math.dist(c,q[:2])-55))
            t0,t1=[math.degrees(math.atan2(y-cy,x-cx)) for x,y in (o[-1][:2],q[:2])]
            t=(t1-t0)%360 if q[2] else -((t0-t1)%360)
            n=math.ceil(abs(t)/46)
            for k in range(1,n):
                w=math.radians(t0+t*k/n);o.append((round(cx+55*math.cos(w)),round(cy+55*math.sin(w)),q[2]))
        o.append(q)
    return o
main=fine(main);isl=fine(isl)
W='rm-s-wall_built';F='rm-f-floor_built'
P=lambda i,c,l,dd,x='':f'<path id="{i}" class="{c}" data-layer="{l}" {x}d="{dd}"/>\n'
g='<g id="stairway" data-name="Stairway">\n'
g+=P('floor-1',F,'floor-L0',d(so+si)+' Z')+P('floor-2',F,'context','M882,832 L910,832 L910,868 L882,868 Z')
g+=P('wall-t80a06',W,'walls',d(so))+P('wall-tb6e3f',W,'walls',d(si))+'</g>\n<g id="halls" data-name="Halls and cells">\n'
g+=P('floor-3',F,'floor-L0',d(main)+' Z '+d(isl)+' Z','fill-rule="evenodd" ')
g+=P('wall-t9dba5',W,'walls',d(main))
g+=P('wall-tc102a',W,'walls',d(isl)+' Z')
# the short walls beside the two hall gates, 18 px open
for i,l in enumerate(['M1138,960 L1143,960','M1161,960 L1166,960','M1216,1138 L1216,1143','M1216,1161 L1216,1166']): g+=P('wall-%d'%(1+i),W,'walls',l)
g+='</g>\n'
s=re.sub(r'<g id=.*</g>\n','',open('drawing.svg').read(),flags=re.S)
open('out/drawing.svg','w').write(s.replace('</svg>',g+'</svg>'))
