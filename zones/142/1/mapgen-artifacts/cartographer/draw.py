import json,re
R=[(int(x),int(y)) for x,y in json.load(open('scratch/ring.json'))][:-1]
def rep(a,b,new):
    i,j=R.index(a),R.index(b); assert i<j
    # keep the list length so later indexes hold: repeat the last point, D drops repeats
    k=j-i+1; assert len(new)<=k,(a,len(new),k); R[i:j+1]=new+[new[-1]]*(k-len(new))
rep((1159,949),(1158,958),[(1161,950),(1174,942),(1172,949),(1163,953),(1158,958)])
rep((971,1027),(967,1033),[(973,1027),(971,1034),(972,1046),(967,1034)])
rep((1304,1001),(1305,998),[(1304,1002),(1297,1005),(1290,1003),(1305,998)])
rep((827,1181),(825,1158),[(827,1181),(825,1178),(831,1175),(837,1178),(842,1174),(838,1167),(831,1164),(824,1166),(818,1171),(811,1172),(810,1168),(825,1158)])
W=(560,1204);M=(1040,980);N=(1426,684)
s=lambda a,b:R[a:b+1]
D=lambda ps,z=False:'M'+' L'.join(f'{x},{y}' for i,(x,y) in enumerate(ps) if not i or ps[i-1]!=ps[i])+(' Z' if z else '')
area=lambda p:sum(p[i-1][0]*p[i][1]-p[i][0]*p[i-1][1] for i in range(len(p)))
rock=[(780,1132),(786,1128),(791,1128),(794,1133),(793,1141),(787,1153),(776,1148),(780,1141)]
ridge=[(947,1138),(946,1131),(953,1123),(955,1115),(964,1112),(968,1107),(968,1096),(979,1097),(972,1112),(965,1125),(957,1127),(951,1138)]
pool=[(744,1136),(748,1133),(753,1132),(758,1129),(768,1127),(776,1132),(776,1138),(770,1144),(772,1150),(780,1155),(788,1159),(792,1166),(791,1174),(787,1176),(781,1176),(777,1171),(770,1172),(765,1177),(757,1174),(750,1172),(747,1164),(751,1156),(750,1151),(746,1146)]
p1=[(650,1237),(652,1234),(656,1235),(657,1239),(654,1241),(650,1241)]
p2=[(686,1228),(692,1232),(692,1237),(689,1237)]
sq=lambda x,y:[(x-1,y-1),(x+2,y-1),(x+2,y+2),(x-1,y+2)]
p3=sq(1005,1133);p4=sq(1140,915);p5=sq(1268,1005)
F={'west-cave':(s(1,41)+s(455,479)+[W],[p1,p2]),
 'pool-cave':(s(41,76)+s(416,455),[rock,pool]),
 'middle-cave':(s(76,114)+s(382,416),[ridge,p3]),
 'small-cave':(s(114,142)+s(355,382),[]),
 'great-cave':(s(142,195)+s(277,327)+[M]+s(334,355),[p4,p5]),
 'north-east-cave':(s(195,239)+[N]+s(247,277),[])}
C={'west-cave':[R[1],R[0],R[482],R[481],R[480],W],
 'great-cave':[R[327],R[328],R[331],R[332],R[333],M],
 'north-east-cave':[N,R[240],R[241],(1392,698),(1392,711),R[247]]}
L={'west-cave':[('wall-tb6669',s(1,28),0),('wall-t89de2',s(28,57),0),('wall-1',p1,1),('wall-2',p2,1)],
 'pool-cave':[('wall-3',s(57,67),0),('wall-t54618',rock,1)],
 'middle-cave':[('wall-t331c8',s(67,114),0),('wall-t93346',ridge,1),('wall-4',p3,1)],
 'small-cave':[('wall-t1ed08',s(348,479)+[W],0)],
 'great-cave':[('wall-ta391b',s(114,159),0),('wall-t61ce6',s(159,173),0),('wall-t167a8',s(306,327),0),('wall-5',[M]+s(334,348),0),('wall-6',p4,1),('wall-7',p5,1),
   ('ledge-t0e864',[(1197,950),(1212,943),(1219,940),(1227,939)],0)],
 'north-east-cave':[('wall-t6ecb7',s(173,239)+[N],0),('wall-8',s(247,306),0)]}
o=[];n=c=0
for a,(ring,holes) in F.items():
    o.append(f'<g id="{a}" data-name="{a.replace("-"," ").capitalize()}">')
    n+=1
    d=D(ring,1)
    for h in holes: d+=' '+D(h if area(h)*area(ring)<0 else h[::-1],1)
    o.append(f'<path id="floor-{n}" class="rm-f-floor_field" data-layer="floor-L0" d="{d}"/>')
    if a in C:
        c+=1;o.append(f'<path id="floor-{c+6}" class="rm-f-floor_field" data-layer="context" d="{D(C[a],1)}"/>')
    for i,p,z in L[a]: o.append(f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{D(p,z)}"/>')
    o.append('</g>')
t=open('drawing.svg').read()
open('out/drawing.svg','w').write(t.replace('</svg>','\n'.join(o)+'\n</svg>'))
