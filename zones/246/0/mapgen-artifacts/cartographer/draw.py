import re
from shapely.geometry import Polygon, box
src=open('drawing.svg').read()
head=src[:src.index('</defs>')+7]
areas={}; order=[]; n={'wall':0,'floor':0}
def area(i,name): areas[i]=(name,[]); order.append(i)
def pts(p): return 'M'+' L'.join('%d,%d'%(round(x),round(y)) for x,y in p)
def nid(k): n[k]+=1; return f'{k}-{n[k]}'
def floor(a,polys,layer='floor-L0',sub=None):
    if not isinstance(polys[0],list): polys=[polys]
    d=' '.join(pts(p)+' Z' for p in polys)
    s=f' data-sub-area="{sub}"' if sub else ''
    areas[a][1].append((0,f'<path id="{nid("floor")}" data-layer="{layer}" class="rm-f-floor_built" fill-rule="evenodd"{s} d="{d}"/>'))
def wall(a,p,i=None,layer='walls',closed=False):
    areas[a][1].append((1,f'<path id="{i or nid("wall")}" data-layer="{layer}" class="rm-s-wall_built" d="{pts(p)}{" Z" if closed else ""}"/>'))
def room(a,sub,p,name=None):
    areas[a][1].append((1,f'<path id="{nid("floor")}" data-layer="interiors" class="rm-s-detail" data-sub-area="{sub}" d="{pts(p)}"/>'))
def ring(poly): return [[(x,y) for x,y in r.coords][:-1] for r in [poly.exterior,*poly.interiors]]

for i,nm in [('harbor-bridge','Harbor Bridge'),('lower-street','Street under Harbor Bridge'),('west-plaza','West plaza and crossing'),
  ('residential-bridge','Bridge to the Residential Area'),('qufim-corridor','Way to Qufim Island'),('lower-jeuno-corridor','Way to Lower Jeuno'),
  ('dock-sandoria','Dock, San d\'Oria'),('dock-kazham','Dock, Kazham'),('dock-bastok','Dock, Bastok'),('dock-windurst','Dock, Windurst'),
  ('agency-sandoria','Air Travel Agency, San d\'Oria'),('agency-kazham','Air Travel Agency, Kazham'),('agency-bastok','Air Travel Agency, Bastok'),('agency-windurst','Air Travel Agency, Windurst')]:
    area(i,nm)
for r in (468,469,470,471,472,473,495,496,497,498): area(f'room-{r}',f'Room {r}')

my=lambda p:[(x,2048-y) for x,y in p]
R=lambda p:[(2196-x,2048-y) for x,y in p]
# ---- Harbor Bridge
A='harbor-bridge'
stairN=[(1123,992),(1046,992),(1041,995),(1040,999),(1042,1003),(1046,1006),(1123,1006)]
deck=Polygon([(1032,1006),(1135,1006),(1135,998),(1163,998),(1163,1042),(1060,1042),(1060,1050),(1032,1050)])
wellN=Polygon([(1123,992),(1046,992),(1046,1006),(1123,1006)]); wellS=Polygon(R(list(wellN.exterior.coords)))
street=Polygon([(829,986),(1357,986),(1357,1000),(1366,1000),(1366,1014),(1392,1014),(1392,1034),(1366,1034),(1366,1048),(1357,1048),(1357,1062),
  (829,1062),(829,1036),(812,1036),(812,1012),(829,1012)])
floor(A,ring(street.difference(deck).difference(wellN).difference(wellS)))
floor(A,ring(deck),'floor-L1')
floor(A,[(829,1062),(949,1062),(949,1087),(938,1087),(938,1072),(829,1072)])
floor(A,[(1042,1062),(1153,1062),(1153,1072),(1042,1072)])
floor(A,[(1246,1062),(1392,1062),(1392,1072),(1258,1072),(1258,1087),(1246,1087)])
# past the zone line: the gatehouse and the bridge
floor(A,[(1357,986),(1520,986),(1520,1072),(1392,1072),(1392,1062),(1357,1062),(1357,1048),(1366,1048),(1366,1034),(1392,1034),(1392,1014),(1366,1014),(1366,1000),(1357,1000)],'context')
wall(A,[(829,1012),(829,986),(949,986)],'wall-t30d61'); wall(A,[(966,986),(1229,986)],'wall-te0ce0'); wall(A,[(1246,986),(1357,986)],'wall-t32fdd')
wall(A,[(829,1062),(949,1062)],'wall-td4cc5'); wall(A,[(966,1062),(1229,1062)]); wall(A,[(1246,1062),(1357,1062)],'wall-tb18d9')
wall(A,[(829,1036),(829,1072),(938,1072),(938,1087),(949,1087)],'wall-td129d')
wall(A,[(1042,1072),(1153,1072)],'wall-t28955')
wall(A,[(1392,1072),(1258,1072),(1258,1087),(1246,1087)],'wall-tbe23d')
k=[(812,1012),(839,1012),(839,1003),(867,1003),(867,986)]
wall(A,k,'wall-teb528'); wall(A,my(k),'wall-tb500d')
g=[(1357,986),(1453,986),(1453,1000),(1445,1000),(1445,1014),(1366,1014),(1366,1000),(1357,1000)]
wall(A,g,'wall-t6db77',closed=True); wall(A,my(g),'wall-t78dcc',closed=True)
wall(A,stairN,'wall-tcc3ba'); wall(A,R(stairN),'wall-ta436a')
# ---- street under the bridge
A='lower-street'
floor(A,ring(deck.union(wellN).union(wellS)))
for p,i in [([(1032,1017),(1032,1006),(1046,1006)],'wall-t7a57c'),([(1123,1006),(1135,1006),(1135,998),(1163,998),(1163,1005)],'wall-t6621c'),
  ([(1032,1050),(1060,1050),(1060,1042),(1073,1042)],'wall-t09d55'),([(1150,1042),(1163,1042)],'wall-t4fc5b')]: wall(A,p,i,'walls-hidden')
room('room-469',469,[(1032,1033),(1032,1017),(991,1017),(991,1057),(1032,1057),(1032,1041)])
room('room-468',468,[(1163,1007),(1163,1005),(1177,1005),(1177,998),(1248,998),(1248,1050),(1163,1050),(1163,1015)])
# ---- west
A='west-plaza'
floor(A,[(710,998),(763,998),(774,986),(797,986),(812,1000),(812,1048),(797,1062),(774,1062),(763,1050),(710,1050)] and
  [[(710,998),(763,998),(774,986),(797,986),(812,1000),(812,1048),(797,1062),(774,1062),(763,1050),(710,1050)],
   [(782,1011),(790,1011),(794,1015),(794,1033),(790,1037),(782,1037)]])
o=[(763,1012),(763,998),(774,986),(797,986),(812,1000),(812,1012)]
wall(A,o,'wall-t72417'); wall(A,my(o),'wall-t25411')
c=[(745,998),(763,998)]; wall(A,c,'wall-t28fc4'); wall(A,my(c),'wall-t0375b')
c=[(726,998),(710,998),(710,1012)]; wall(A,c,'wall-tf679f'); wall(A,my(c),'wall-t917d4')
wall(A,[(782,1011),(790,1011),(794,1015),(794,1033),(790,1037),(782,1037)],closed=True)
A='residential-bridge'
floor(A,[(584,1006),(659,1006),(659,1012),(710,1012),(710,1036),(659,1036),(659,1042),(584,1042)])
c=[(584,1006),(659,1006),(659,1012),(710,1012)]; wall(A,c,'wall-t69149'); wall(A,my(c),'wall-tdbf2e')
A='qufim-corridor'
L=[(726,998),(725,960),(720,926),(714,900),(707,878),(690,836),(678,812),(654,773)]
Rr=[(669,761),(686,788),(701,815),(714,843),(724,870),(733,898),(739,927),(744,960),(745,998)]
pl=[(697,717),(704,711),(707,702)]; pr=[(720,706),(715,714),(704,726)]
floor(A,L+[(636,749),(691,709)]+pl+pr+[(709,732)]+Rr)
wall(A,L+[(636,749),(691,709)]+pl,'wall-t3d63b'); wall(A,pr+[(709,732)]+Rr,'wall-t56a0b')
floor(A,[(707,702),(709,694),(710,672),(723,672),(722,694),(720,706)],'context')
A='lower-jeuno-corridor'
floor(A,[(726,1050),(745,1050),(745,1068),(742,1098),(724,1096),(726,1070)])
wall(A,[(726,1050),(726,1070),(724,1096)]); wall(A,[(745,1050),(745,1068),(742,1098)])
floor(A,[(724,1096),(742,1098),(738,1126),(729,1160),(711,1156),(719,1126)],'context')
# ---- docks (walkway side west; the south ones turned round)
id_=lambda p:p; E=lambda p:[(x+205,y) for x,y in p]; S=lambda p:[(1990-x,2048-y) for x,y in p]; SE=lambda p:E(S(p))
mx=lambda p:[(2195-x,y) for x,y in p]
west=[(918,525),(918,720),(919,732),(923,744),(928,755),(935,765),(944,774),(954,781),(965,786),(976,789),(989,790)]
east=[(1001,790),(1014,789),(1026,786),(1037,781),(1047,774),(1055,765),(1063,755),(1068,744),(1071,732),(1072,720),(1072,525)]
inn=[(918,594),(934,594),(934,629),(947,636),(947,663),(934,669),(934,720),(938,739),(942,747),(947,755),(954,761),(962,767),(970,771),(979,773),(1003,773),(1003,790)]
D=[('sandoria',id_,id_,(470,495),('wall-te8cab','wall-t368d0','wall-t2fc5a','wall-t43ace','wall-t3e117','wall-t6c739')),
   ('kazham',E,mx,(498,473),('wall-t8ea99','wall-t55cb6','wall-tf924a','wall-t8c8e4','wall-t14d02','wall-tb6489')),
   ('bastok',S,my,(496,471),('wall-t784d6','wall-t534ee','wall-tbb1fd'.replace('bb1fd','527f0') if 0 else 'wall-t527f0','wall-tf569c','wall-ta6c71','wall-t0aef7')),
   ('windurst',SE,lambda p:my(mx(p)),(472,497),('wall-tf9e1f','wall-t49610','wall-tbb1fd','wall-tcbf88','wall-t2fc4b','wall-t01bc1'))]
hall={'sandoria':('wall-tdb06c','wall-t7412d','wall-tf2675','wall-t5b203'),'kazham':('wall-t003c4','wall-tcbcd1','wall-tf6dae','wall-ted9b9'),
      'bastok':('wall-t8f629','wall-tee941','wall-tcd874','wall-t6274d'),'windurst':('wall-tdf68a','wall-ta167f','wall-tb2fef','wall-t91dfd')}
for nm,d,t,(ra,rb),ids in D:
    A='dock-'+nm
    U=Polygon(d([(899,525),(899,810),(1091,810),(1091,525)]+east[::-1]+west[::-1]))
    bar=Polygon(t([(963,780),(1028,780),(1028,810),(963,810)]))
    rim=bar.intersection(U); q=U.difference(bar)
    for g in getattr(q,'geoms',[q]): floor(A,ring(g))
    floor(A,ring(rim),'floor-L1')
    floor(A,d(west[:0]+inn+[(989,790)]+[p for p in west[::-1] if p[1]>594 and p!=(989,790)]))
    # quay: outer edge, ends, and the edge over the pit, open above the ramp
    mid=[(995,810)]
    wall(A,d([west[0],(899,525),(899,810),(995,810)]),ids[0]); wall(A,d([(995,810),(1091,810),(1091,525),(1072,525)]),ids[1])
    wall(A,d(west),ids[2]); wall(A,d(east),ids[3])
    wall(A,d(inn[:4]),ids[4]); wall(A,d(inn[4:]+[(1001,790)]),ids[5])
    # terminal: corridor, rooms, hall, stairs
    A='agency-'+nm
    floor(A,t([(989,790),(1001,790),(1001,801),(1028,801),(1028,819),(1025,819),(1025,839),(1017,839),(1017,819),(974,819),(974,839),(966,839),(966,819),(963,819),(963,801),(989,801)]))
    wall(A,t([(989,790),(989,801),(963,801),(963,810)]),layer='walls-hidden'); wall(A,t([(1001,790),(1001,801),(1028,801),(1028,810)]),layer='walls-hidden')
    wall(A,t([(963,810),(963,819),(966,819),(966,839)])); wall(A,t([(974,839),(974,819),(1017,819),(1017,839)])); wall(A,t([(1025,839),(1025,819),(1028,819),(1028,810)]))
    floor(f'room-{ra}',t([(945,839),(995,839),(995,902),(945,902)]),sub=ra)
    floor(f'room-{rb}',t([(995,839),(1045,839),(1045,902),(995,902)]),sub=rb)
    wall(f'room-{ra}',t([(966,839),(945,839),(945,902),(966,902)])); wall(f'room-{rb}',t([(1025,839),(1045,839),(1045,902),(1025,902)]))
    wall(f'room-{ra}',t([(974,839),(1017,839)])); wall(f'room-{ra}',t([(974,902),(1017,902)])); wall(f'room-{ra}',t([(995,839),(995,902)]))
    a,b,cc,dd=hall[nm]
    floor(A,t([(949,902),(1042,902),(1042,986),(949,986)]))
    wall(A,t([(949,902),(949,986)]),a); wall(A,t([(1042,902),(1042,986)]),b)
    wall(A,t([(970,942),(1042,942)]),cc); wall(A,t([(949,961),(1008,961)]),dd)
out=[head]
for i in order:
    nm,el=areas[i]; out.append(f'<g id="{i}" data-name="{nm}">'); out+= [e for _,e in sorted(el,key=lambda z:z[0])]; out.append('</g>')
open('out/drawing.svg','w').write('\n'.join(out)+'\n</svg>\n')
