import re
W=open('walls.svg').read()
rim=re.search(r'id="wall-t8b0e8".*? d="([^"]+)"',W).group(1)
P=[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',rim)]
# rim from the sill's east end round the south to its west end
i=P.index((1068,1130)); R=P[i:]+[(980,1130)]
m=lambda q:[(2048-x,y) for x,y in q]
d=lambda q,z='':'M'+' L'.join('%d,%d'%p for p in q)+z
# west side, from the corridor's north end down to the foot of the stairs
cor=[(1008,384),(1008,1057),(1004,1057),(1004,1086),(992,1086),(992,1114),(980,1114)]
par=[(980,1114),(980,1147),(983,1159),(988,1168),(1000,1177)]
stair=[(1000,1177),(1000,1284)]
corner=[(949,1138),(934,1131),(955,1086),(961,1086),(964,1114),(980,1114)]
plat=[(1010,1510),(1010,1540),(1000,1551),(991,1566),(991,1592),(1000,1604),(1015,1611)]
plat=plat+m(plat)[::-1]
n=[(972,1226),(966,1232),(959,1234),(952,1232),(947,1226),(945,1219),(947,1212),(952,1207),(959,1205),(966,1207),(972,1212),(974,1219)]
def ring(cy):return [(x-7,y-1219+cy) for x,y in n]
s1,s2=ring(1342),ring(1464)
pil=[('wall-t2147a',n),('wall-tfc7c2',m(n)),('wall-tf13f3',s1),('wall-tde5df',m(s1)),('wall-td3323',s2),('wall-t5f556',m(s2))]
out=cor+[(980,1130)]
floor=d(R+out[::-1]+m(out),' Z')+' '+' '.join(d(q,' Z') for _,q in pil)
def w(i,q,z=''):return f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{d(q,z)}"/>'
g=lambda i,n,b:f'<g id="{i}" data-name="{n}">\n'+'\n'.join(b)+'\n</g>'
A=[f'<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="{floor}"/>',
 w('wall-t8b0e8',R)]+[w(a,q,' Z') for a,q in pil]+[w('wall-t83cc2',plat)]
N=[w('wall-t6ac8e',cor[::-1]+m(cor)),
 w('wall-t004cc',par),w('wall-t51049',m(par)),w('wall-t32ef4',stair),w('wall-t72c37',m(stair)),
 w('wall-ta7640',corner),w('wall-tfdf5a',m(corner))]
s=open('drawing.svg').read()
s=s[:s.rindex('</svg>')]+g('arena','Arena',A)+'\n'+g('north-way','North way',N)+'\n</svg>\n'
open('out/drawing.svg','w').write(s)
