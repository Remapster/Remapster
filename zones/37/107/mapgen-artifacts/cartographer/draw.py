import math,re
S=lambda P:' '.join('%d,%d'%p for p in P)
D=lambda P,z='':'M'+' L'.join('%d,%d'%p for p in P)+z
north=[(768,956),(768,908),(800,876),(848,876),(854,875),(859,871),(863,866),(864,860),(864,732),(848,716),(848,668),(880,636),(928,636),(944,652)]
north+= [(2048-x,y) for x,y in reversed(north)]
sw=[(768,956),(768,1036),(784,1052),(816,1052),(822,1053),(827,1057),(831,1062),(832,1068),(832,1120)]
se=[(1728-x,y) for x,y in sw if y>1000]; se=[(960,1004)]+se   # inner side of the west corridor
half=[(832,1120),(850,1120),(850,1144),(827,1144),(827,1249),(811,1249),(796,1276),(819,1291),(812,1303),(789,1288),(773,1316),(796,1355),(819,1342),(825,1353),(802,1366),(825,1406),(858,1406),(858,1379)]
ch=half+[(1728-x,y) for x,y in reversed(half)]
mid=[(960,1004),(960,988),(961,982),(965,977),(970,973),(976,972)]
mid+= [(2048-x,y) for x,y in reversed(mid)]
E=lambda P:[(x+320,y) for x,y in P]
floor=north+[(2048-x,y) for x,y in sw][1:]+[(2048-x,y) for x,y in ch][1:]+[(2048-x,y) for x,y in reversed(se)][1:]+mid[::-1][1:]+se[1:]+ch[::-1][1:]+sw[::-1][1:]
cx,cy,r=864,1324,31.5
def arc(a0,a1,n): return [(round(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n))),round(cy+r*math.sin(math.radians(a0+(a1-a0)*i/n)))) for i in range(n+1)]
A=arc(-122.7,-417.3,16)   # west, south, east round the platform
pit=[(847,1263)]+A+[(881,1263),(899,1276),(924,1316),(887,1379),(841,1379),(804,1316),(829,1276)]
area=lambda P:sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(P,P[1:]+P[:1]))
hole=lambda P:P if area(P)*area(floor)<0 else P[::-1]
walk=[(847,1247)]+[(847,1263)]+A+[(881,1263),(881,1247)]
W='class="rm-s-wall_built" data-layer="walls"'
def p(i,d,x=''): return f'<path id="{i}" {W} {x}d="{d}"/>'
out=['<g id="arena" data-name="Arena">',
 f'<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" d="{D(floor,"Z")} {D(hole(pit),"Z")} {D(hole(E(pit)),"Z")}"/>',
 p('wall-t4da48',D(north)),p('wall-t7aedf',D(sw)),p('wall-ta77b7',D(se)),p('wall-tb89ab',D(mid)),
 p('wall-t774d8',D([(2048-x,y) for x,y in se])),p('wall-t13c66',D([(2048-x,y) for x,y in sw])),
 p('ledge-t4da48',D([(768,956),(882,956)])),p('ledge-1',D([(1280,956),(1166,956)])),
 p('ledge-tb89ab',D([(960,1004),(840,1004)])),p('ledge-2',D([(1088,1004),(1208,1004)])),'</g>']
for k,n,name,f,t in((1,'west-chamber','West chamber',lambda P:P,'wall-t96f8b'),(2,'east-chamber','East chamber',E,'wall-tbc3e5')):
  out+=[f'<g id="{n}" data-name="{name}">',
   f'<path id="floor-{k+1}" class="rm-f-floor_built" data-layer="floor-L1" d="{D(f(walk),"Z")}"/>',
   p(t,D(f(ch))),p(f'wall-{3*k-2}',D(f(pit),'Z'),'data-pit="1" '),
   p(f'wall-{3*k-1}',D(f([(847,1208),(847,1263)]))),p(f'wall-{3*k}',D(f([(881,1208),(881,1263)]))),'</g>']
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>','\n'.join(out)+'\n</svg>'))
