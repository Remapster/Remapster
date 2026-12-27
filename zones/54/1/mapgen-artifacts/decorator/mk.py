L=[]
def st(i,segs): L.append('wrecks|<path id="stairs.%s" data-layer="stairs" class="rm-s-stair" d="%s"/>'%(i,' '.join('M%d,%d L%d,%d'%s for s in segs)))
def fl(x,y,X,Y,dx,dy): return [(x+k*dx,y+k*dy,X+k*dx,Y+k*dy) for k in range(3)]
st('north-wreck-1',fl(933,728,937,724,3,3)); st('north-wreck-2',fl(953,751,959,745,3,3)); st('north-wreck-3',fl(944,759,950,753,3,3))
st('middle-wreck-1',fl(1048,1221,1048,1227,4,0)); st('middle-wreck-2',fl(1048,1231,1048,1238,4,0))
st('south-wreck-1',fl(1077,1284,1081,1288,-3,3)); st('south-wreck-2',fl(1045,1295,1051,1301,-3,3)); st('south-wreck-3',fl(1054,1304,1060,1310,-3,3))
for i,(x,y) in enumerate([(1256,610),(1299,608),(1312,621),(1246,654),(1269,671),(1310,664)],1):
    L.append('east-caves|<circle id="cave-pillar.%d" data-layer="landmarks" class="rm-f-paper rm-s-decoration" cx="%d" cy="%d" r="3.5"/>'%(i,x,y))
open('scratch/extra.txt','w').write('\n'.join(L))
