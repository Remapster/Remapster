import re
m=lambda pts:[(2040-x,y) for x,y in pts]
P=lambda pts,z=False:'M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if z else '')
hall=[(1004,964),(1004,957),(998,957),(998,919),(1006,919),(1006,908),(1000,908),(1000,743)]
hallall=hall+m(hall)[::-1]
brk=[(879,964),(887,975),(897,990)]
par=[(897,990),(917,990),(918,1003),(921,1013),(931,1013),(927,1026),(931,1032),(940,1044),(952,1053),(959,1057),(971,1051),(973,1063),(979,1065),(1007,1065)]
stair=[(1007,1065),(1007,1271)]
wn=[(1007,1271),(799,1271)]
wend=[(799,1271),(801,1284),(808,1288),(811,1297)]
wside=[(811,1297),(879,1297),(879,1373)]
wsand=[(879,1373),(882,1386),(889,1390),(892,1399),(905,1402),(917,1412),(925,1416),(930,1422),(937,1425)]
ws=[(937,1425),(1007,1425),(1007,1505)]
send=[(1007,1505),(1020,1503),(1023,1497),(1033,1493)]
es=[(1033,1493),(1033,1425),(1110,1425)]
esand=[(1110,1425),(1113,1418),(1118,1406),(1116,1395),(1122,1386),(1135,1380),(1148,1380),(1157,1374),(1161,1367)]
eside=[(1161,1367),(1161,1297),(1241,1297)]
eend=[(1241,1297),(1241,1285),(1233,1282),(1229,1271)]
en=[(1229,1271),(1033,1271)]
wedge=[(937,1425),(942,1421),(946,1412),(944,1399),(947,1385),(949,1374),(945,1363),(940,1358),(931,1361),(920,1356),(912,1355),(905,1361),(892,1364)]
eedge=[(1157,1361),(1148,1358),(1137,1360),(1115,1364),(1106,1362),(1097,1361),(1098,1367),(1103,1373),(1100,1380),(1101,1386),(1097,1394),(1099,1406),(1101,1413)]
sq=lambda x,y:[(x,y),(x+10,y),(x+10,y+10),(x,y+10)]
# the east side of the stairway stands at 1033, as x = 2040 - 1007
def path(i,layer,cls,d): return f'<path id="{i}" data-layer="{layer}" class="{cls}" d="{d}"/>'
B='rm-s-wall_built';N='rm-s-wall'
def join(*ls):
  o=[]
  for l in ls:
    for p in l:
      if not o or o[-1]!=p:o.append(p)
  if o[0]==o[-1]:o.pop()
  return o
p1,p2,p3,p4=sq(970,1004),sq(1060,1004),sq(951,1343),sq(1079,1343)
terr=join([(1004,964)],brk,par,m(par)[::-1],m(brk)[::-1],[(1036,964)])
court=join(wn,wend,wside,wsand,ws,send,es,esand,eside,eend,en)
F='floor-L0';FB='rm-f-floor_built';FF='rm-f-floor_field'
A={
'north-hall|North Hall':[path('floor-1',F,FB,P(hallall,1)),path('wall-td1417','walls',B,P(hallall))],
'terrace|Terrace':[path('floor-2',F,FB,' '.join((P(terr,1),P(p1,1),P(p2,1)))),
 path('wall-t52f89','walls',B,P([(879,964),(1004,964)])),path('wall-t3313e','walls',B,P([(1036,964),(1161,964)])),
 path('wall-t012f4','walls',B,P(brk)),path('wall-t8f399','walls',B,P(m(brk))),
 path('wall-ta8e14','walls',B,P(par)),path('wall-tee402','walls',B,P(m(par))),
 path('wall-t33b0c','walls',B,P(p1,1)),path('wall-t862dd','walls',B,P(p2,1))],
'stairway|Stairway':[path('floor-3',F,FB,P(stair+m(stair)[::-1],1)),path('wall-t8eca6','walls',B,P(stair)),path('wall-tf35d5','walls',B,P(m(stair)))],
'lower-court|Lower Court':[path('floor-4',F,FB,' '.join((P(court,1),P(p3,1),P(p4,1)))),
 path('floor-5',F,FF,P(join(wsand,wedge),1)),path('floor-6',F,FF,P(join(esand,eedge),1)),
 path('wall-tf0add','walls',B,P(wn)),path('wall-te4fc0','walls',B,P(wend)),path('wall-t6a27f','walls',B,P(wside)),
 path('wall-t71522','walls',N,P(wsand)),path('wall-t56962','walls',B,P(ws)),path('wall-t01f39','walls',B,P(send)),
 path('wall-t4057c','walls',B,P(es)),path('wall-te4b5c','walls',N,P(esand)),path('wall-t5f245','walls',B,P(eside)),
 path('wall-tca261','walls',B,P(eend)),path('wall-t12230','walls',B,P(en)),
 path('wall-tcb5e3','walls',B,P(p3,1)),path('wall-taecc1','walls',B,P(p4,1))]}
s=open('drawing.svg').read()
head=s[:s.index('</defs>')+7]
b=''.join(f'\n<g id="{k.split("|")[0]}" data-name="{k.split("|")[1]}">\n'+'\n'.join(v)+'\n</g>' for k,v in A.items())
open('out/drawing.svg','w').write(head+b+'\n</svg>\n')
