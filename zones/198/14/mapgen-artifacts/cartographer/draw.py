import sys
JA=int(sys.argv[1]);JB=2624-JA
import re
W=[(1541,1307),(1540,1302),(1544,1293),(1550,1290),(1553,1292),(1555,1291),(1554,1285),(1559,1282),(1564,1282),(1566,1287),
(1570,1287),(1572,1282),(1577,1282),(1582,1285),(1580,1290),(1582,1292),(1586,1290),(1592,1292),(1596,1300),(1592,1303),(1592,1306),(1598,1306),(1599,1312)]
m=lambda p:[(x,2624-y) for x,y in reversed(p)]
ch=W+m(W[:-1])
an=[(1514,1303),(1514,1302),(1536,1302),(1536,1306),(1541,1306)]
as_=[(1541,1318),(1536,1318),(1536,1322),(1514,1322),(1514,1321)]
tn=[(1472,1303),(1476,1303),(1481,1305),(1488,1305),(1493,1307),(1497,1306),(1501,1304),(1510,1303)]
ts=[(1472,1321),(1476,1321),(1480,1319),(1488,1320),(1494,1321),(1502,1319),(1510,1321)]
cn=[(1433,1290),(1438,1295),(1446,1300),(1455,1302),(1463,1304),(1472,1303)]
cs=[(1472,1321),(1465,1323),(1456,1322),(1448,1320),(1442,1315),(1436,1311),(1424,1306)]
d=lambda p,z='':'M'+' L'.join(f'{x},{y}' for x,y in p)+z
def P(i,l,c,p,z=''): return f'<path id="{i}" class="{c}" data-layer="{l}" d="{d(p,z)}"/>\n'
B,F='rm-s-wall_built','rm-s-wall'
s='<g id="west-passage" data-name="West passage">\n'
s+=P('auto','context','rm-f-floor_field',cn+cs,' Z')
s+=P('auto','floor-L0','rm-f-floor_field',tn+ts[::-1],' Z')
s+=P('wall-tb7925','walls',F,tn+[(1514,1303)])+P('wall-t31b44','walls',F,ts+[(1514,1321)])
s+='</g>\n<g id="chamber" data-name="Round chamber">\n'
s+=P('auto','floor-L0','rm-f-floor_built',[(1510,1303)]+an+ch+as_+[(1510,1321)],' Z')
s+=P('wall-t6181a','walls',B,ch)+P('auto','walls',B,[(1514,JA)]+an[1:])+P('auto','walls',B,as_[:-1]+[(1514,JB)])
s+='</g>\n'
n=[0]
def num(_):
    n[0]+=1; return 'id="%s-%d"'%('floor' if n[0]<4 else 'wall',n[0])
s=re.sub('id="auto"',num,s)
f='out/drawing.svg';t=open(f).read()
t=re.sub(r'</defs>.*</svg>',lambda _:'</defs>\n'+s+'</svg>',t,flags=re.S)
open(f,'w').write(t)
