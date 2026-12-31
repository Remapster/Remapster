import re
Q=[(0,77),(15,75),(29,71),(43,64),(54,54),(64,43),(71,29),(75,15),(77,0)]
def arc(cx,cy,sx,sy,rev=False):   # from (cx,cy+sy*77) to (cx+sx*77,cy); rev swaps
    p=[(cx+sx*a,cy+sy*b) for a,b in Q]
    return p[::-1] if rev else p
def j(*parts):
    o=[]
    for p in parts:
        for q in p:
            if not o or o[-1]!=q: o.append(q)
    return o
B='rm-s-wall_built'; N='rm-s-wall'
north=j([(1134,777),(1134,765),(1124,751),(952,751)],arc(952,828,-1,-1),arc(952,828,-1,1,True),[(1259,905)])
ewest1=[(1259,905),(1259,1044)]
crackN=[(1259,1044),(1272,1043),(1278,1033),(1291,1032),(1298,1021),(1330,1017),(1349,1012),(1362,1006),(1375,993),(1370,1008),(1357,1021),(1342,1027),(1306,1035),(1297,1035),(1286,1044),(1285,1053),(1268,1054),(1259,1058)]
rot=lambda P:[(2672-x,2168-y) for x,y in P]
crackS=rot(crackN)
ewest2=[(1259,1058),(1259,1263)]
southN=j([(1259,1263),(901,1263)],arc(824,1212,1,-1,True),[(811,1135),(773,1097)])
westE=[(773,1097),(773,1033),(1003,1033)]
conflux=j([(1003,1033)],arc(1080,1084,-1,1,True),arc(1080,1084,1,1),arc(1080,1084,1,-1,True))
westN=[(1080,1007),(523,1007),(514,1021),(514,1033),(619,1033),(619,1241),(632,1239),(645,1229),(645,1161),(709,1161)]
southS=j([(709,1161),(747,1199)],arc(824,1212,-1,1,True),[(1387,1289)])
esouth=[(1387,1289),(1387,1385),(1398,1393),(1413,1394),(1413,1124)]
eeast=[(1413,1110),(1413,930)]
corner=[(1413,930),(1410,918),(1404,914),(1400,905),(1387,902),(1374,892),(1362,883),(1355,879)]
northE=[(1355,879),(1029,879),(1029,777),(1134,777)]
floor=j(north,ewest1,crackN,ewest2,southN,westE,conflux,westN,southS,esouth,crackS,eeast,corner,northE)[:-1]
d=lambda P,z=False:'M'+' L'.join('%d,%d'%p for p in P)+(' Z' if z else '')
sq=lambda x,y:[(x-5,y-5),(x+5,y-5),(x+5,y+5),(x-5,y+5)]
pil={'a191d':(1336,956),'d28af':(1336,1212),'7aeb9':(696,1084)}
def w(i,c,P,z=False,x=''): return f'<path id="{i}" class="{c}" data-layer="walls"{x} d="{d(P,z)}"/>'
def f(i,c,ds): return f'<path id="{i}" class="{c}" data-layer="floor-L0" fill-rule="evenodd" d="{ds}"/>'
F='rm-f-floor_field'
nebed=corner[::-1]+[(1400,940),(1380,949),(1362,944),(1348,942),(1343,929),(1348,912),(1346,892)]
beds=[('floor-3',[(1259,963),(1272,966),(1278,980),(1276,999),(1265,1007),(1259,1006)]),
('floor-4',[(1344,1069),(1358,1071),(1367,1084),(1361,1096),(1349,1102),(1337,1092)]),
('floor-5',[(1375,1168),(1387,1175),(1390,1190),(1396,1198),(1388,1219),(1377,1224),(1360,1212),(1352,1198),(1362,1184)])]
P=' data-pit="1"'
G=[('halls','Halls',[f('floor-1','rm-f-floor_built',' '.join([d(floor,True)]+[d(sq(*p),True) for p in pil.values()]))]),
('north-hall','North Hall',[w('wall-t2d490',B,north),w('wall-tee5c8',B,northE)]),
('east-hall','East Hall',[f('floor-2',F,d(nebed,True))]+[w('wall-t776b3',B,[(1259,905),(1259,1263)]),w('wall-t7fbba',B,esouth[:-1]+[(1413,930)]),w('wall-t4823b',N,corner),
 w('wall-t502aa',N,crackN,True,P),w('wall-t4a0ef',N,crackS,True,P),w('wall-ta191d',B,sq(*pil['a191d']),True),w('wall-td28af',B,sq(*pil['d28af']),True)]),
('south-hall','South Hall',[w('wall-te771d',B,southN),w('wall-tcdbaf',B,southS)]),
('west-hall','West Hall',[w('wall-t9e39a',B,westE),w('wall-t2d1ae',B,westN),w('wall-t7aeb9',B,sq(*pil['7aeb9']),True)]),
('conflux-hall','Conflux Hall',[w('wall-t1ec66',B,conflux)])]
s=open('drawing.svg').read()
s=s.replace('</svg>',''.join(f'<g id="{i}" data-name="{n}">\n'+'\n'.join(e)+'\n</g>\n' for i,n,e in G)+'</svg>')
open('out/drawing.svg','w').write(s)
