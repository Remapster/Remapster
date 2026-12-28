# right halves, mirrored on x = 1025
R=[(1061,305),(1097,322),(1155,375),(1202,441),(1230,500),(1262,509),(1285,532),(1294,565),(1294,973),(1274,1064),(1254,1128),(1230,1160)]
FL=(1230,1332)
S=[(1230,1536),(1219,1595),(1197,1642),(1166,1682),(1127,1710),(1079,1728)]
ARC=[(1064,1156),(1093,1171),(1115,1197),(1127,1230)]
CAB=[(1061,1157),(1061,1178),(1081,1188),(1101,1205),(1112,1230),(1112,1349),(1214,1349),(1214,1537),(1206,1588),(1188,1630),(1155,1674),(1127,1695),(1076,1713)]
m=lambda ps:[(2050-x,y) for x,y in reversed(ps)]
d=lambda ps,z=True:'M'+' L'.join(f'{x},{y}' for x,y in ps)+(' Z' if z else '')
top=[(1025,1152)]
hull=[(1025,298)]+R+S+m(S)+m(R)
main=[(1025,298)]+R+[FL,(1127,1332)]+ARC[::-1]+top+m(ARC)+[(923,1332),(820,1332)]+m(R)
upper=top+ARC+[(1127,1332),FL]+S+m(S)+[(820,1332),(923,1332)]+m(ARC)
well=[(1076,1432),(1076,1563),(1127,1563),(1127,1626),(923,1626),(923,1563),(974,1563),(974,1432)]
cabfl=CAB+m(CAB)
# wheelhouse outline: north part and south part, open at _644 and _645 (y 1399-1471)
north=[(923,1399)]+m(ARC)+top+ARC+[(1127,1399)]
south=[(1127,1471),(1127,1537),(1076,1588),(974,1588),(923,1537),(923,1471)]
f='rm-f-floor_built'; w='rm-s-wall_built'
P=lambda i,c,l,dd,x='':f'<path id="{i}" class="{c}" data-layer="{l}"{x} d="{dd}"/>'
g=[('main-deck','Main Deck',[P('floor-1',f,'floor-L0',d(main)),P('wall-ta691b',w,'walls',d(hull))]),
('cabin','Cabin',[P('floor-2',f,'floor-L0',d(cabfl)),
 P('floor-4',f,'context',d([(923,1563),(974,1563),(974,1626),(923,1626)])),
 P('floor-5',f,'context',d([(1076,1563),(1127,1563),(1127,1626),(1076,1626)])),
 P('wall-t2baad',w,'walls-hidden',d(CAB+m(CAB),False)),P('wall-t2e6bb',w,'walls-hidden',d(well,False))]),
('upper-deck','Upper Deck',[P('floor-3',f,'floor-L1',d(upper))]),
('wheelhouse','Wheelhouse',[P('floor-6','rm-s-room','interiors',d(north,False)+' '+d(south,False))])]
s=open('drawing.svg').read()
b=''.join(f'<g id="{i}" data-name="{n}">\n'+'\n'.join(e)+'\n</g>\n' for i,n,e in g)
open('out/drawing.svg','w').write(s.replace('</svg>',b+'</svg>'))
