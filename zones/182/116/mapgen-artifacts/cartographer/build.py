import math,re
def arc(cx,cy,r,a0,a1,n=8):
    return [(round(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n))),round(cy+r*math.sin(math.radians(a0+(a1-a0)*i/n)))) for i in range(n+1)]
# clockwise round the floor; every piece starts where the last one ends
P=[ # id, class, area, points
('wall-t96390','b','north-west-court',[(535,1009),(535,868)]+arc(612,868,77,180,270)[1:]+[(689,791)]),
('wall-te9313','b','middle-court',[(689,791),(1015,791)]),
('ledge-t14d64','n','middle-court',[(1015,791),(1022,795),(1028,804),(1028,817),(1034,830),(1041,835),(1054,834),(1073,842)]),
('wall-tda840','b','middle-court',[(1073,842),(1073,868)]+arc(1124,868,51,180,90,4)[1:]),
('wall-t588d7','b','middle-court',arc(1124,996,77,-90,0)+[(1201,1015)]),
('ledge-t49da7','n','middle-court',[(1201,1015),(1198,1022),(1191,1028),(1188,1034),(1180,1042),(1175,1058),(1166,1063),(1162,1070),(1151,1073)]),
('wall-t8eebc','b','middle-court',[(1151,1073)]+arc(1124,1124,51,270,180,4)+[(1073,1175),(1303,1175)]),
('wall-tc7daf','b','east-court',[(1303,1175),(1303,966),(1315,967),(1319,975),(1329,979)]),
('wall-t4bb1b','b','east-court',[(1329,979),(1329,1047)]+arc(1380,1124,77,-90,90,16)+[(1303,1201)]),
('wall-te5adb','b','middle-court',[(1303,1201),(945,1201)]),
('wall-td4579','b','south-stair',[(945,1201),(945,1306)]),
('wall-td393b','b','south-stair',[(945,1306),(931,1306),(919,1296),(919,1201)]),
('wall-t54597','b','middle-court',[(919,1201),(919,1124)]+arc(868,1124,51,0,-90,4)[1:]),
('wall-t10740','b','middle-court',arc(868,996,77,90,270,16)),
('wall-tb65c6','b','middle-court',arc(868,868,51,90,0,4)+[(919,817),(689,817)]),
('wall-t19ecc','b','north-west-court',[(689,817)]+arc(612,868,77,0,90)+[(561,945),(561,1012)]),
('wall-t650a2','b','north-west-court',[(561,1012),(548,1012),(541,1014),(535,1009)]),
]
for a,b in zip(P,P[1:]+P[:1]): assert a[3][-1]==b[3][0],(a[0],b[0])
d=lambda p,z=0:'M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if z else '')
S={i:p for i,_,_,p in P}
def j(*ids):
    o=[]
    for i in ids: o+=[q for q in S[i] if not o or q!=o[-1]]
    return o
sq=lambda cx,cy:[(cx-5,cy-5),(cx+5,cy-5),(cx+5,cy+5),(cx-5,cy+5)]
pond=[(970,958),(1022,958),(1034,970),(1034,1022),(1022,1034),(970,1034),(958,1022),(958,970)]
pil={'north-west-court':[('wall-t81126',612,868)],'east-court':[('wall-t10869',1380,1124)],
'middle-court':[('wall-t6ff3d',996,868),('wall-t76134',1124,996),('wall-t95e6a',996,1124),('wall-t27c01',868,996)]}
F={'north-west-court':j('wall-t19ecc','wall-t650a2','wall-t96390'),
'middle-court':j('wall-te9313','ledge-t14d64','wall-tda840','wall-t588d7','ledge-t49da7','wall-t8eebc','wall-te5adb','wall-t54597','wall-t10740','wall-tb65c6'),
'east-court':j('wall-tc7daf','wall-t4bb1b'),'south-stair':j('wall-td4579','wall-td393b')}
earth=[('floor-5',S['ledge-t14d64']+[(1066,852),(1052,848),(1032,855),(1010,854),(1014,838),(1007,818),(1007,804)]),
('floor-6',S['ledge-t49da7']+[(1138,1068),(1131,1050),(1134,1030),(1140,1022),(1136,1012),(1146,1005),(1162,1003),(1178,1007),(1190,1006)])]
o=''
for a,n in [('north-west-court','North-west court'),('middle-court','Middle court'),('east-court','East court'),('south-stair','South stair')]:
    h=[sq(x,y) for _,x,y in pil.get(a,[])]+([pond] if a=='middle-court' else [])
    o+=f'<g id="{a}" data-name="{n}">\n<path id="floor-{dict(zip(F,range(1,5)))[a]}" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="{" ".join([d(F[a],1)]+[d(q,1) for q in h])}"/>\n'
    if a=='middle-court':
        for i,p in earth:o+=f'<path id="{i}" class="rm-f-floor_field" data-layer="floor-L0" d="{d(p,1)}"/>\n'
    for i,c,g,p in P:
        if g==a:o+=f'<path id="{i}" class="{"rm-s-wall_built" if c=="b" else "rm-s-wall"}" data-layer="walls" d="{d(p)}"/>\n'
    for i,x,y in pil.get(a,[]):o+=f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{d(sq(x,y),1)}"/>\n'
    if a=='middle-court':o+=f'<path id="wall-1" class="rm-s-wall_built" data-layer="walls" d="{d(pond,1)}"/>\n'
    o+='</g>\n'
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>',o+'</svg>'))
