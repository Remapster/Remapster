import re
P="858,1152 858,1190 918,1190 918,1238 858,1238 858,1258 982,1258 982,1318 1002,1318 1002,1194 1050,1194 1050,1254 1110,1254 1110,1264 1130,1264 1130,1194 1254,1194 1254,1174 1130,1174 1130,1062 1168,1062 1168,1072 1200,1072 1200,1040 1168,1040 1168,1050 1130,1050 1130,1040 1110,1040 1110,1110 1062,1110 1062,1072 1072,1072 1072,1040 1040,1040 1040,1072 1050,1072 1050,1110 986,1110 986,1130 1110,1130 1110,1242 1062,1242 1062,1194 1072,1194 1072,1174 982,1174 982,1238 938,1238 938,1168 918,1168 918,1178 870,1178 870,1152".split()
i=P.index
def d(a,b): return "M"+" L".join(P[i(a):i(b)+1])
# (id kept from a traced piece, from, to)
W=[("tbff70","858,1152","870,1152")]
o=['<g id="tunnels" data-name="Tunnels">',
 f'<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" d="M{" L".join(P)} Z"/>',
 '<path id="floor-2" class="rm-f-floor_built" data-layer="context" d="M858,1152 L858,1112 L870,1112 L870,1152 Z"/>']
for n,a,b in W: o.append(f'<path id="wall-{n}" class="rm-s-wall_built" data-layer="walls" d="{d(a,b)}"/>')
o+=['</g>','<g id="cross-walls" data-name="Cross walls">']
X=[]
for y,s in((1096,'E'),(1144,'W'),(1160,'E'),(1208,'W')): X.append((1110,y,1130,y,s))
for y,s in((1224,'E'),(1272,'W')): X.append((982,y,1002,y,s))
X+=[(904,1238,904,1258,'E'),(952,1238,952,1258,'W')]
n=1
for x0,y0,x1,y1,s in X:
  L,R=(9,3) if s=='W' else (3,9)
  v=x0==x1
  for a,b in((0,L),(20,20-R)):
    A,B=((x0,y0+a),(x0,y0+b)) if v else ((x0+a,y0),(x0+b,y0))
    o.append(f'<path id="wall-{n}" class="rm-s-wall_built" data-layer="walls" d="M{A[0]},{A[1]} L{B[0]},{B[1]}"/>'); n+=1
o.append('</g>')
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>','\n'.join(o)+'\n</svg>'))
