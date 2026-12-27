import re
src=open('walls.svg').read()
T={}
for i,d in re.findall(r'<path id="(wall-t\w+)"[^>]* d="([^"]+)"',src):
    T[i[5:]]=[tuple(map(int,p.split(','))) for p in re.findall(r'-?\d+,-?\d+',d)]
for k,v in T.items(): print(k,v[0],v[-1])
def cut(l,a,b,new):   # replace a..b (inclusive) by new
    i,j=l.index(a),l.index(b); assert i<=j,(a,b); return l[:i]+new+l[j+1:]
D=lambda l,z='':'M'+' L'.join('%d,%d'%p for p in l)+z
nw=T['t0cfc4']; sw=T['t46c61']; west=T['t14e36'][::-1]; south=T['t504f0']; east=T['ta4d09']
mid=T['tdaeec']; pool=T['t701b9']; ne=T['tc0d52']; north=T['t7e293']
# west dead end closed; pond chamber north side closed
sw=sw+[(760,988),(755,994)]
west=west[west.index((755,994)):]
pool=pool[:-1]+[(872,977),(861,977),(852,981)]
ne=ne[:ne.index((845,988))+1]+[(852,981)]
# round hall corner: open at the passage
i=ne.index((1054,732)); neA=ne[:i]+[(1053,732)]; neB=[(1059,739)]+ne[ne.index((1059,747)):]
north=cut(north,(886,669),(888,676),[(884,671),(888,677)])
# the shrine: the chamber's wall ends on the tower's front
k=west.index((872,1256)); west=west[:k+1]+[(869,1259),(865,1265)]
tower=[(865,1265),(870,1270),(873,1275),(874,1280),(873,1285),(870,1290),(865,1296)]
south=[(865,1296),(870,1301)]+south
sN=[(869,1259),(877,1264),(882,1270),(884,1274),(914,1274)]
sS=[(870,1301),(878,1296),(882,1291),(884,1286),(914,1286)]
# the end chamber: wall round the pond, bank inside
a,b=south.index((1065,1323)),south.index((1047,1292))
bank=[(1065,1323),(1060,1321),(1057,1316),(1057,1310),(1059,1304),(1055,1297),(1053,1289)]
outer=[(1065,1323),(1074,1318),(1079,1311),(1077,1306),(1072,1300),(1071,1294),(1062,1292),(1053,1289)]
sWall=south[:a]+outer+south[b:]; sFloor=south[:a]+bank+south[b:]
# floor: one outline through all, the shrine's stair and platform apart
sk=sN[:4]+[(910,1274),(910,1286)]+sS[:4][::-1]
outline=nw+sw+west[1:west.index((869,1259))]+sk+sFloor[2:]+east+mid+pool+(ne[::-1][1:0] if 0 else (neB[::-1][1:]+neA[::-1]))+north
def dedupe(l):
    o=[]
    for p in l:
        if not o or o[-1]!=p:o.append(p)
    return o
outline=dedupe(outline)
W=lambda i,l,c='rm-s-wall',z='',layer='walls',x='':f'<path id="{i}" class="{c}" data-layer="{layer}"{x} d="{D(l,z)}"/>'
F=lambda i,l,c='rm-f-floor_field',layer='floor-L0':f'<path id="{i}" class="{c}" data-layer="{layer}" d="{D(l,"Z")}"/>'
holes=[T['t4fa43'],T['te505a'],T['t6429d']]
import math
cols=[(953,1218),(981,1265),(954,1280),(957,1310),(977,1346)]
O=[(5,2),(2,5),(-2,5),(-5,2),(-5,-2),(-2,-5),(2,-5),(5,-2)]
C=[[(x+u,y+v) for u,v in O] for x,y in cols]
fl=D(outline,'Z')+' '+' '.join(D(h,'Z') for h in holes+C)
g=[]
G=lambda i,n,els:g.append(f'<g id="{i}" data-name="{n}">\n'+'\n'.join(els)+'\n</g>')
G('tunnels','Tunnels',[
 f'<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="{fl}"/>',
 W('wall-t0cfc4',nw),W('wall-t46c61',sw),W('wall-ta4d09',east),W('wall-tdaeec',mid),W('wall-t701b9',pool),
 W('wall-tc0d52',neB),W('wall-1',neA),W('wall-t7e293',north),
 W('wall-t4fa43',holes[0],z='Z'),W('wall-te505a',holes[1],z='Z'),W('wall-t6429d',holes[2],z='Z'),
 W('ledge-1',[(1042,1109),(1049,1112),(1054,1117),(1060,1122),(1061,1127),(1061,1133)]),
 W('ledge-t1541d',[(1386,1041),(1385,1049),(1378,1056),(1371,1062),(1366,1062)]),
 W('ledge-2',[(921,657),(924,664),(930,671),(933,679)]),
 W('ledge-t7a2a1',[(1042,738),(1048,740),(1051,744),(1059,747)]),
 W('ledge-3',[(1109,1171),(1111,1178),(1112,1186)]),
 W('ledge-4',[(1304,1054),(1303,1061),(1300,1068)]),
])
G('great-chamber','Great chamber',[
 F('floor-2',tower+[(870,1301),(878,1296),(882,1291),(884,1286),(914,1286),(914,1274),(884,1274),(882,1270),(877,1264),(869,1259)],'rm-f-floor_built','floor-L1'),
 W('wall-t14e36',west),W('wall-t504f0',sWall),
 W('ledge-t504f0',bank,'rm-s-water_edge'),
 W('ledge-5',[(902,1246),(905,1252),(910,1257),(916,1258),(920,1263),(930,1266),(937,1262),(941,1256),(946,1249),(947,1242),(945,1236),(941,1232)]),
 W('ledge-6',[(913,1297),(918,1293),(928,1293),(934,1298),(941,1302),(946,1309),(945,1317),(938,1326),(935,1332),(931,1336),(925,1337)]),
 W('wall-2',tower,'rm-s-wall_built'),
 W('ledge-t7b87b',sN,'rm-s-wall_built'),W('ledge-t7243c',sS,'rm-s-wall_built')]+
 [W(f'wall-{3+i}',c,'rm-s-wall','Z') for i,c in enumerate(C)])
X=lambda i,l:F('floor-%d'%(int(i[8:])+2),l,layer='context')
G('ways-out','Exits and passages',[
 X('context-1',[nw[-1],sw[0],(624,808),(608,805),(608,793),(624,795)]),
 X('context-2',[nw[0],north[-1],(938,764),(950,764),(968,766),(968,753),(950,751),(932,752),(924,758)]),
 X('context-3',[mid[-1],pool[0],(922,950),(927,942),(936,939),(954,940),(973,943),(973,955),(954,952),(940,953)]),
 X('context-4',[east[-1],mid[0],(1242,944),(1241,926),(1253,926),(1254,944)]),
 X('context-5',[ne[0],north[0],(975,668),(984,662),(995,657),(998,668),(984,674),(974,679)]),
 X('context-6',[(1053,732),(1054,716),(1057,700),(1070,700),(1069,716),(1070,729),(1064,736),(1059,739)]),
 X('context-7',[east[0],(1417,1050),(1430,1050),(1443,1043),(1446,1057),(1437,1061),(1426,1067),south[-1]]),
])
s=open('drawing.svg').read()
g=[x.replace('id="floor-3"','id="floor-3" data-covered="no"') for x in g]
open('out/drawing.svg','w').write(s[:s.index('</defs>')+7]+'\n'+'\n'.join(g)+'\n</svg>\n')
