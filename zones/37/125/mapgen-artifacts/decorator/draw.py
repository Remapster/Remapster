import math,re
P={
'north-hall':[(1004,454),(1044,454),(966,493),(966,531),(1082,493),(1082,531),(1004,570),(1044,570)],
'north-west-corner-hall':[(769,785),(721,833)],'north-east-corner-hall':[(1279,785),(1327,833)],
'south-west-corner-hall':[(769,1199),(721,1151)],'south-east-corner-hall':[(1279,1199),(1327,1151)],
'west-hall':[(717,973),(717,1011)],'east-hall':[(1331,973),(1331,1011)],
'great-hall':[(x,y) for y in(968,1016) for x in(899,957,995,1053,1091,1149)],
'west-square-hall':[(905,1170),(951,1170),(905,1198),(951,1198)],
'east-square-hall':[(1097,1170),(1143,1170),(1097,1198),(1143,1198)]}
out={}
for g,l in P.items():
  out[g]=[f'  <circle id="{g}-pillar-{i+1}" data-layer="landmarks" class="rm-f-paper rm-s-decoration" cx="{x}" cy="{y}" r="4.5"/>' for i,(x,y) in enumerate(l)]
for g,cx in(('west-portal',928),('east-portal',1120)):
  L=[]
  for n,(a,e) in enumerate(((0,34),(120,31),(240,31))):
    t=math.radians(a);p=[]
    for x,r in((-4,18),(-4,24),(-2,28),(-2,e),(2,e),(2,28),(4,24),(4,18)):
      p.append(f'{cx+x*math.cos(t)-r*math.sin(t):.0f},{1586+x*math.sin(t)+r*math.cos(t):.0f}')
    L.append(f'  <path id="{g}-strut-{n+1}" data-layer="landmarks" class="rm-f-paper rm-s-decoration" d="M{" L".join(p)} Z"/>')
  L.append(f'  <circle id="{g}-ring" data-layer="landmarks" class="rm-s-decoration" cx="{cx}" cy="1587" r="13"/>')
  out[g]=L
s=open('decor.svg').read()
for g,l in out.items():
  s,n=re.subn(rf'(<g id="{g}"[^>]*>\n)',lambda m:m[1]+'\n'.join(l)+'\n',s);assert n==1
open('out/decor.svg','w').write(s)
