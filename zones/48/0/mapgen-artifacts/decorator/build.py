import re
W='rm-f-water_city'; B='rm-s-building'; G='rm-s-building rm-f-building'; D='rm-s-decoration'; T='rm-s-detail'
A={}
def p(area,id,layer,cls,d): A.setdefault(area,[]).append(f'<path id="{id}" data-layer="{layer}" class="{cls}" d="{d}"/>')
def r(area,id,layer,cls,x0,y0,x1,y1): p(area,id,layer,cls,f"M{x0},{y0} L{x1},{y0} L{x1},{y1} L{x0},{y1} Z")
N='north-gate';S='west-gate'
n=[(941,736),(954,736),(954,755),(1011,755),(1011,877),(971,877),(971,858),(992,858),(992,774),(938,774),(938,749),(941,749)]
m=[(883,864),(864,845),(928,845),(928,858),(949,858),(949,877),(909,877),(909,864)]
pd=lambda q:'M'+' L'.join(f'{x},{y}' for x,y in q)+' Z'
fl=lambda q:[(y,x) for x,y in q]
p(N,'water.moat-north-east','water',W,pd(n)); p(N,'water.moat-north-bastion','water',W,pd(m))
p(S,'water.moat-west-south','water',W,pd(fl(n))); p(S,'water.moat-west-bastion','water',W,pd(fl(m)))
for i,q in enumerate(([(838,736),(838,721),(851,721),(851,730)],[(890,730),(890,721),(902,721),(902,736)])):
  p(N,f'gate-tower-north-{i+1}','landmarks',B,pd(q)[:-2]); p(S,f'gate-tower-west-{i+1}','landmarks',B,pd(fl(q))[:-2])
p(N,'drawbridge-north','decorations',T,'M949,858 L971,858 M949,871 L971,871'); p(S,'drawbridge-west','decorations',T,'M858,949 L858,971 M871,949 L871,971')
r('bastion','bastion-tower','landmarks',G,877,877,902,902)
F='flameserpent-square'
r(F,'channel-flame-north','landmarks',W,1205,629,1227,680); r(F,'channel-flame-west','landmarks',W,1141,693,1192,715)
r(F,'fountain-flame-basin','landmarks',T,1192,680,1241,729)
for i,(x,y) in enumerate(((1195,683),(1227,683),(1195,715),(1227,715))): r(F,f'fountain-flame-pool-{i+1}','landmarks',T,x,y,x+11,y+11)
r(F,'fountain-flame','landmarks',B,1208,696,1225,713)
for i,(x,y) in enumerate(((1187,674),(1246,674),(1187,733),(1246,733),(1293,669),(1293,739))): r(F,f'post-flame-{i+1}','landmarks','rm-f-ink',x-4,y-4,x+4,y+4)
H='hall-of-binding'
p(H,'hall-gate-north','landmarks',D,'M1293,683 L1312,683'); p(H,'hall-gate-south','landmarks',D,'M1293,725 L1312,725')
U='ulthalam-parade'
r(U,'stall-parade-1','landmarks',B,1252,902,1268,915); r(U,'stall-parade-2','landmarks',B,1320,902,1336,915); r(U,'stall-parade-3','landmarks',B,1252,1007,1268,1020)
p(U,'stall-parade-4','landmarks',B,'M1331,1000 L1341,1010 L1331,1020 L1321,1010 Z')
p(U,'victory-tower-north','landmarks',B,'M1453,922 L1473,922 L1473,934 L1453,934'); p(U,'victory-tower-south','landmarks',B,'M1453,986 L1473,986 L1473,998 L1453,998')
p(U,'victory-wall-north','landmarks',B,'M1453,864 L1453,838'); p(U,'victory-wall-south','landmarks',B,'M1453,1056 L1453,1085')
p(U,'victory-step','decorations',T,'M1453,946 L1443,946 L1443,974 L1453,974')
C='chocobo-alley'
p(C,'house-alley-north','landmarks',G,'M934,1171 L973,1171 L973,1184 L964,1184 L964,1201 L934,1201 Z')
p(C,'house-alley-south','landmarks',G,'M956,1231 L986,1231 L986,1261 L947,1261 L947,1248 L956,1248 Z')
r(C,'house-alley-south-dome','landmarks',T,961,1240,972,1251)
g='galeserpent-square'
p(g,'house-gale','landmarks',G,'M1229,1192 L1261,1192 L1261,1229 L1248,1229 L1248,1220 L1229,1220 Z')
r(g,'house-gale-dome','landmarks',T,1239,1203,1251,1215); r(g,'stall-gale','landmarks',B,1141,1176,1153,1191)
s='springserpent-square'
r(s,'channel-spring-west','landmarks',W,885,1461,911,1483); r(s,'channel-spring-south','landmarks',W,949,1521,971,1547)
p(s,'fountain-spring-rim','landmarks',T,'M934,1457 L934,1446 L986,1446 L986,1498 L976,1498')
r(s,'awning-spring-west','landmarks',G,911,1457,941,1487); r(s,'awning-spring-south','landmarks',G,945,1493,976,1521); r(s,'awning-spring','landmarks',G,941,1452,979,1493)
t=open('decor.svg').read()
for a,l in A.items():
  t,k=re.subn(rf'(<g id="{a}"[^>]*>\n)',lambda m:m[1]+'\n'.join(l)+'\n',t); assert k==1,a
open('out/decor.svg','w').write(t)
