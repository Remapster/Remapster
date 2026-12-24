# writes out/drawing.svg from the seed's head; north-west shapes are mirrored for their twins
import re
seed=open('drawing.svg').read(); head=seed[:seed.index('</defs>')+7]
areas={}; order=[]; n={'floor':0,'wall':0}
def area(k,name): areas[k]=[name,[]]; order.append(k)
def put(a,layer,cls,pts,kind,close=False,id=None,extra=''):
    if id is None: n[kind]+=1; id=f'{kind}-{n[kind]}'
    if isinstance(pts[0][0],tuple): rings=pts
    else: rings=[pts]
    d=' '.join('M'+' L'.join(f'{x},{y}' for x,y in r)+(' Z' if close else '') for r in rings)
    if len(rings)>1: extra+=' fill-rule="evenodd"'
    areas[a][1].append(f'<path id="{id}" class="{cls}" data-layer="{layer}"{extra} d="{d}"/>')
def floor(a,l,p,**k): put(a,l,'rm-f-floor_built',p,'floor',True,**k)
def wall(a,p,id=None,hid=False,close=False,un=False):
    put(a,'walls-hidden' if hid else 'walls','rm-s-wall_built',p,'wall',close,id,' data-unreached="1"' if un else '')
T={'nw':lambda p:[(x,y) for x,y in p],'ne':lambda p:[(2195-x,y) for x,y in p],
   'sw':lambda p:[(x,2048-y) for x,y in p],'se':lambda p:[(2195-x,2048-y) for x,y in p]}
# ---- street
area('harbor-bridge','Harbor Bridge')
B='harbor-bridge'
NP=[(1046,992),(1123,992),(1123,1006),(1046,1006),(1042,1002),(1042,995)]           # pit of the north stairs
SP=[(1072,1042),(1149,1042),(1153,1046),(1153,1052),(1149,1055),(1072,1055)]
st=[(813,1013),(839,1013),(839,1003),(829,1003),(829,985),(1357,985),(1357,1002),(1365,1002),(1365,1014),(1392,1014),
    (1392,1034),(1365,1034),(1365,1046),(1357,1046),(1357,1062),(829,1062),(829,1045),(839,1045),(839,1035),(813,1035)]
floor(B,'floor-L0',st)
floor(B,'floor-L0',[(829,1062),(949,1062),(949,1072),(829,1072)])
floor(B,'floor-L0',[(1042,1062),(1153,1062),(1153,1072),(1042,1072)])
floor(B,'floor-L0',[(1246,1062),(1444,1062),(1444,1072),(1246,1072)])
floor(B,'floor-L1',[[(988,985),(1277,985),(1277,1062),(988,1062)],NP,SP])
wall(B,[(949,985),(829,985),(829,1003)],'wall-t050e2')
wall(B,[(813,1013),(839,1013),(839,1003)],'wall-t14be7'); wall(B,[(829,1003),(866,1003),(866,985)],'wall-t3f7f0')
wall(B,[(813,1035),(839,1035),(839,1045)],'wall-t2b51e'); wall(B,[(829,1045),(866,1045),(866,1062)],'wall-t196ab')
wall(B,[(829,1045),(829,1072)],'wall-tc8b9d')
wall(B,[(829,1062),(949,1062)])
wall(B,[(966,985),(1229,985)],'wall-t83fbb'); wall(B,[(966,1062),(1229,1062)],'wall-tccdf7')
wall(B,[(1246,985),(1357,985)],'wall-tb543b'); wall(B,[(1246,1062),(1357,1062)],'wall-ta6b6f')
wall(B,[(1357,985),(1357,1002),(1365,1002),(1365,1014),(1392,1014)],'wall-t90926')
wall(B,[(1357,1062),(1357,1046),(1365,1046),(1365,1034),(1392,1034)],'wall-t33428')
wall(B,[(829,1072),(949,1072)],'wall-t567e2',un=True); wall(B,[(1042,1072),(1153,1072)],'wall-t3aae2',un=True)
wall(B,[(1246,1072),(1452,1072)],'wall-tbfffe',un=True)
wall(B,[(1123,992),(1046,992),(1042,995),(1042,1002),(1046,1006),(1123,1006)],'wall-t86250')
wall(B,[(1072,1055),(1149,1055),(1153,1052),(1153,1046),(1149,1042),(1072,1042)],'wall-t93156')
floor(B,'context',[(1392,1014),(1444,1014),(1444,1002),(1452,1002),(1452,985),(1520,985),(1520,1072),(1452,1072),(1452,1046),(1444,1046),(1444,1034),(1392,1034)])
# ---- passage under the bridge, the two shops
wall(B,[(1452,1062),(1520,1062)],'wall-29')
area('underpass','Passage under Harbor Bridge'); U='underpass'
floor(U,'floor-L0',[(1032,1006),(1136,1006),(1136,998),(1163,998),(1163,1042),(1060,1042),(1060,1050),(1032,1050)])
wall(U,[(1042,1006),(1032,1006),(1032,1017)],'wall-ta5cac',hid=True)
wall(U,[(1123,1006),(1136,1006),(1136,998),(1163,998),(1163,1005)],'wall-t71ce6',hid=True)
wall(U,[(1032,1050),(1060,1050),(1060,1042),(1072,1042)],'wall-ta7204',hid=True)
wall(U,[(1153,1042),(1163,1042)],'wall-te5b45',hid=True)
area('room-468','Chocobo Stables'); area('room-469','Duty-Free Shop')
def room(a,p): put(a,'interiors','rm-s-room_below',p,'floor',False,None,f' data-sub-area="{a[5:]}"')
room('room-468',[(1163,1007),(1163,1005),(1177,1005),(1177,990),(1274,990),(1274,1002),(1248,1002),(1248,1050),(1163,1050),(1163,1015)])
room('room-469',[(1032,1033),(1032,1017),(991,1017),(991,1057),(1032,1057),(1032,1041)])
# ---- agencies: rooms, hall, stairs down
rooms={'nw':(470,495),'ne':(498,473),'sw':(496,471),'se':(472,497)}
nm={'nw':'North-west','ne':'North-east','sw':'South-west','se':'South-east'}
ids={'nw':dict(w='wall-t300a8',e='wall-t82c3f',s='wall-tadc00',n='wall-te788f',n2='wall-te699a',c='wall-t60eec',h='wall-t11ba9',hl='wall-t724a2',hr='wall-tcc9a6'),
 'ne':dict(w='wall-t3608b',e='wall-t21687',s='wall-tf0e63',n='wall-tdc128',n2='wall-t4be4b',c='wall-t28300',h='wall-t3ae9d',hl='wall-ta41c9',hr='wall-t271b1'),
 'sw':dict(w='wall-tcfa86',e='wall-t65c86',s='wall-te6dfd',n='wall-tb076f',n2='wall-tc750a',c='wall-t926c6',h='wall-te01f6',hl='wall-t2283b',hr='wall-t89751'),
 'se':dict(w='wall-t62369',e='wall-tde2cc',s='wall-tceefe',n='wall-t619f3',n2='wall-te1676',c='wall-tdc231',h='wall-tbf57a',hl='wall-tfcff5',hr='wall-tb0f0a')}
for q,t in T.items():
    H=f'agency-{q}'; area(H,f'{nm[q]} agency hall'); i=ids[q]
    floor(H,'floor-L0',t([(949,902),(1042,902),(1042,986),(949,986)]))
    wall(H,t([(949,902),(949,986)]),i['w']); wall(H,t([(1042,902),(1042,986)]),i['e'])
    wall(H,t([(970,942),(1042,942)]),i['s']); wall(H,t([(949,961),(1008,961)]),i['c'])
    for r,x0,x1 in zip(rooms[q],(945,995),(995,1045)):
        a=f'room-{r}'; area(a,f'Terminal room {r}')
        floor(a,'floor-L0',t([(x0,839),(x1,839),(x1,902),(x0,902)]))
    a,b=(f'room-{r}' for r in rooms[q])
    wall(a,t([(966,839),(945,839),(945,902),(966,902)]),i['n'])
    wall(b,t([(1024,839),(1045,839),(1045,902),(1024,902)]),i['n2'])
    wall(a,t([(973,839),(1017,839)])); wall(a,t([(973,902),(1017,902)])); wall(a,t([(995,839),(995,902)]))
    W=f'dock-way-{q}'; area(W,f'{nm[q]} way to the dock')
    floor(W,'floor-L0',t([(989,790),(1001,790),(1001,800),(1027,800),(1027,819),(1024,819),(1024,839),(1017,839),(1017,819),(973,819),(973,839),(966,839),(966,819),(963,819),(963,800),(989,800)]))
    wall(W,t([(973,839),(973,819),(1017,819),(1017,839)]),i['h'])
    wall(W,t([(966,839),(966,819),(963,819),(963,810)]),i['hl']); wall(W,t([(1024,839),(1024,819),(1027,819),(1027,810)]),i['hr'])
    wall(W,t([(963,810),(963,800),(989,800),(989,792)]),hid=True); wall(W,t([(1027,810),(1027,800),(1001,800),(1001,792)]),hid=True)
# ---- docks: San d'Oria is the pattern; Kazham moved east, Windurst turned, Bastok turned and moved
D={'dock-sandoria':("San d'Oria dock",lambda p:p),'dock-kazham':('Kazham dock',lambda p:[(x+205,y) for x,y in p]),
   'dock-windurst':('Windurst dock',lambda p:[(2195-x,2048-y) for x,y in p]),'dock-bastok':('Bastok dock',lambda p:[(1990-x,2048-y) for x,y in p])}
did={'dock-sandoria':('wall-t70cee','wall-t2bd3c','wall-t83153','wall-td28d2'),'dock-kazham':('wall-tbf307','wall-tf22b1','wall-td0610','wall-tad759'),
     'dock-windurst':('wall-t1a7f1','wall-t388b7','wall-tecc42','wall-tdca86'),'dock-bastok':('wall-t7d1b7','wall-t5cd27','wall-tf1ed6','wall-t3bb4d')}
innerL=[(918,594),(918,726),(923,744),(930,759),(941,772),(955,782),(971,789),(989,792)]
innerR=[(1001,792),(1003,790),(1016,789),(1031,784),(1045,776),(1057,763),(1066,749),(1071,732),(1072,718),(1072,524)]
water=[(934,594),(934,629),(947,636),(947,663),(934,669),(934,720),(938,739),(946,754),(960,766),(977,773),(1003,773),(1003,790)]
for a,(name,t) in D.items():
    area(a,name); o,l,r,w=did[a]
    floor(a,'floor-L0',t(innerL+[(1001,792),(1003,790)]+water[:-1][::-1]))
    floor(a,'floor-L1',t([(899,524),(918,524)]+innerL+innerR+[(1091,524),(1091,810),(899,810)]))
    wall(a,t([(918,524),(899,524),(899,810),(1091,810),(1091,524),(1072,524)]),o,un=True)
    wall(a,t([(918,524)]+innerL),l); wall(a,t(innerR),r)
    wall(a,t(innerL[:1]+water[:3]),w); wall(a,t(water[3:]))
# ---- the tower, the ways west, north and south
area('tower','Clock tower'); V='tower'
floor(V,'floor-L0',[(711,999),(763,999),(774,986),(797,986),(813,999),(813,1049),(797,1062),(774,1062),(763,1049),(711,1049)][:0] or
 [[(711,999),(764,999),(775,986),(797,986),(813,999),(813,1049),(797,1062),(775,1062),(764,1049),(711,1049)],[(781,1012),(790,1012),(793,1015),(793,1033),(790,1036),(781,1036)]])
wall(V,[(726,999),(711,999),(711,1012)],'wall-t636d6'); wall(V,[(746,999),(764,999)],'wall-tc414b'); wall(V,[(764,1012),(764,999),(775,986),(797,986),(813,999),(813,1013)],'wall-tc5db8')
wall(V,[(726,1049),(711,1049),(711,1036)],'wall-tc6b19'); wall(V,[(746,1049),(764,1049)],'wall-tcfab3'); wall(V,[(764,1036),(764,1049),(775,1062),(797,1062),(813,1049),(813,1035)],'wall-tf0da0')
wall(V,[(781,1012),(790,1012),(793,1015),(793,1033),(790,1036),(781,1036)],close=True)
area('residential-way','Way to the Residential Area'); R='residential-way'
floor(R,'floor-L0',[(584,1006),(659,1006),(659,1012),(711,1012),(711,1036),(659,1036),(659,1042),(584,1042)])
wall(R,[(584,1006),(659,1006),(659,1012),(711,1012)],'wall-td7304'); wall(R,[(584,1042),(659,1042),(659,1036),(711,1036)],'wall-t35501')
NL=[(726,999),(725,962),(720,926),(707,878),(690,836),(678,812),(654,773)]; NR=[(746,999),(744,960),(739,927),(733,898),(724,870),(712,839),(689,794),(669,763)]
area('qufim-way','Way to Qufim Island'); Q='qufim-way'
floor(Q,'floor-L0',NL+[(650,773),(633,749),(692,707),(698,716),(705,710),(708,701),(720,705),(716,713),(704,725),(709,733)]+NR[::-1])
wall(Q,NL+[(650,773),(633,749),(692,707),(698,716),(705,710),(708,701)],'wall-tb5ad6'); wall(Q,NR+[(709,733),(704,725),(716,713),(720,705)],'wall-t4206c')
floor(Q,'context',[(708,701),(719,669),(731,673),(720,705)])
area('jeuno-way','Way to Lower Jeuno'); J='jeuno-way'
L=[(726,1049),(725,1086),(724,1094)]; K=[(746,1049),(744,1088),(743,1097)]
floor(J,'floor-L0',L+K[::-1]); wall(J,L); wall(J,K)
floor(J,'context',[(724,1094),(720,1122),(708,1167),(726,1172),(733,1150),(739,1121),(743,1097)])
out=[head]
for k in order: out+= [f'<g id="{k}" data-name="{areas[k][0]}">']+areas[k][1]+['</g>']
open('out/drawing.svg','w').write('\n'.join(out)+'\n</svg>\n')
