import math,re
p='out/decor.svg'; s=open(p).read()
hexes=[]
for k in range(4):
  for dx,dy in((-25,-61),(-8,-65),(-13,-47)):
    for _ in range(k): dx,dy=-dy,dx
    pts=[(1457+dx+8.5*math.cos(math.radians(17+60*i+90*k)),1028+dy+8.5*math.sin(math.radians(17+60*i+90*k))) for i in range(6)]
    hexes.append('M'+' L'.join('%d,%d'%(round(x),round(y)) for x,y in pts)+' Z')
g='''<g id="arena" data-name="Qu'Bia Arena">
<path id="platform-steps" data-layer="stairs" class="rm-s-stair" d="M1346,998 L1296,998 L1296,1058 L1346,1058 M1321,998 L1321,1058"/>
<path id="platform-edge" data-layer="stairs" class="rm-s-stair" d="M1427,917 L1488,917 L1539,946 L1568,998 L1568,1058 L1539,1110 L1488,1139 L1427,1139 L1376,1110 L1346,1058 L1346,998 L1376,946 Z"/>
<circle id="platform-ring" data-layer="landmarks" class="rm-s-detail" cx="1457" cy="1028" r="82"/>
<path id="platform-hexagons" data-layer="landmarks" class="rm-s-detail" d="%s"/>
</g>'''%' '.join(hexes)
s,n=re.subn(r'<g id="entrance-hall".*?</g>',lambda m:g,s,flags=re.S); assert n==1
open(p,'w').write(s)
