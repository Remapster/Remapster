import math
a=math.radians(54);ux,uy=math.cos(a),math.sin(a)
def P(s,t): return (round(692+s*ux+t*uy),round(592+s*uy-t*ux))
C=-0.4;w=61;p=36.4
piers=[(-15.5,16),(192.7,223.9),(401.2,432),(608.7,640)]
def side(k):
    f=lambda s,t:P(s,C+k*t); r=[]
    for a,b in piers: r+=[f(a,w),f(a,p),f(b,p),f(b,w)]
    return r+[f(817.6,w),f(817.6,p),f(847.7,p)]
W,E=side(-1),side(1)
w_end=[(1157,1338),(1119,1424),(1134,1448)]
pw=[(1134,1448),(1181,1450),(1199,1457),(1204,1467),(1202,1477),(1185,1488),(1138,1502)]
rs=[(1138,1502),(1130,1528),(1192,1612),(1287,1654),(1391,1643),(1405,1616)]
ps=[(1405,1616),(1383,1578),(1380,1556),(1386,1547),(1396,1544),(1415,1555),(1449,1588)]
re=[(1449,1588),(1475,1582),(1517,1488),(1507,1382),(1446,1298),(1416,1298)]
pn=[(1416,1298),(1392,1337),(1375,1350),(1365,1350),(1357,1342),(1356,1321),(1369,1277)]
rn=[(1369,1277),(1350,1255),(1255,1265)]
west=W+w_end; east=[rn[-1]]+E[::-1]
ring=west+pw[1:]+rs[1:]+ps[1:]+re[1:]+pn[1:]+rn[1:]+east[1:]
ring=ring[1:-1]
d=lambda q:"M"+" L".join("%d,%d"%x for x in q)
wall=lambda i,q:f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{d(q)}"/>\n'
cx=[W[0],W[1],E[1],E[0],P(-100,C+w),P(-100,C-w)]
g='<g id="corridor" data-name="Corridor">\n'
g+=f'<path id="floor-2" class="rm-f-floor_built" data-layer="context" d="{d(cx)} Z"/>\n'
g+=wall("wall-tecac8",west)+wall("wall-td2e04",east)+'</g>\n<g id="arena" data-name="Arena">\n'
g+=f'<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" d="{d(ring)} Z"/>\n'
for i,q in(("wall-t73264",pw),("wall-1",rs),("wall-t4ebd1",ps),("wall-t23afc",re),("wall-tb167e",pn),("wall-t99e0a",rn)): g+=wall(i,q)
s=open("out/drawing.svg").read()
head=s[:s.index("</defs>")+7]
open("out/drawing.svg","w").write(head+"\n"+g+"</g>\n</svg>\n")
