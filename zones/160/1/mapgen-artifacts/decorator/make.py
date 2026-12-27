import re
p='out/decor.svg'; s=open(p).read()
P=[(-12,-38),(12,-38),(38,-12),(38,12),(12,38),(-12,38),(-38,12),(-38,-12)]
def ring(n,cx,cy):
    r=''.join(f'<circle id="hut-{n}-pillar-{i+1}" data-layer="decorations" class="rm-f-paper rm-s-decoration" cx="{cx+x}" cy="{cy+y}" r="5"/>\n' for i,(x,y) in enumerate(P))
    return r+f'<circle id="lantern-pillar-{n}" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="{cx}" cy="{cy}" r="7"/>\n'
def stones(n,l):
    return ''.join(f'<rect id="stones-{n}-{i+1}" data-layer="landmarks" class="rm-f-paper rm-s-decoration" x="{x}" y="{y}" width="{w}" height="{h}"/>\n' for i,(x,y,w,h) in enumerate(l))
shore="M797,1288 L790,1302 L777,1310 L770,1319 L770,1331 L775,1338 L772,1346 L764,1349 L746,1348 L738,1352 L731,1363 L720,1368"
back=" L719,1364 L691,1362 L682,1357 L680,1346 L682,1338 L712,1331 L722,1314 L732,1302 L744,1294 L762,1290 L774,1283 L788,1283 Z"
g={
'west-tunnels':ring('north',576,640),
'round-hut-south':ring('south',1216,1664),
'north-hall':stones('north',[(895,766,14,15),(886,774,9,10),(878,760,8,8),(911,768,7,7),(909,747,9,9)]),
'great-hall':stones('great',[(1127,1111,14,14),(1119,1100,8,15),(1121,1076,8,8),(1154,1110,9,9)]),
'pond':f'<path id="water.pond" data-layer="water" class="rm-f-pond" d="{shore}{back}"/>\n<path id="water.pond.shore" data-layer="water" class="rm-s-water_edge" d="{shore}"/>\n',
'tunnel-to-cloister':'<use id="drop.cloister" data-layer="decorations" href="#rm-one-way" x="1216" y="1085" width="112" height="40" transform="rotate(162 1260 1106)"/>\n'}
for k,v in g.items():
    s,n=re.subn(rf'(<g id="{k}"[^>]*>\n).*?(</g>)',lambda m:m[1]+v+m[2],s,flags=re.S); assert n==1,k
open(p,'w').write(s)
