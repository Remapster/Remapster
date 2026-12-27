import re
p='out/decor.svg'; t=open(p).read()
d=re.search(r'id="floor-1".*? d="([^"]+)"',open('drawing.svg').read()).group(1)
subs=[s.strip() for s in d.split('Z')]
def hole(start): 
    m=[s for s in subs if s.startswith('M'+start)]; assert len(m)==1,start; return m[0]+' Z'
def water(i,d): return f'<path id="water.{i}" data-layer="water" class="rm-f-pond" d="{d}"/>'
def arrow(i,x,y,a): return f'<use id="drop.{i}" data-layer="decorations" href="#rm-one-way" x="{x-44}" y="{y-21}" width="112" height="40" transform="rotate({a} {x} {y})"/>'
west=[water('west-north','M840,1012 L840,1008 L835,1003 L829,1003 L825,1007 L823,1015 L812,1019 L811,1026 L815,1034 L826,1044 L826,1048 L831,1047 L837,1049 L838,1042 L847,1037 L849,1033 L848,1030 L846,1029 L846,1026 L840,1021 L839,1012 Z'),
 water('west-bridge-west',hole('834,1070')),water('west-bridge-east',hole('849,1085')),
 water('west-south',hole('811,1152')),water('west-south-bridge',hole('916,1149')),water('west-east',hole('956,1172')),
 arrow('west-south-bank',888,1191,-6),arrow('west-east-bank',910,1118,185),
 arrow('west-west-bank',794,1097,280)]
h=hole('1210,954'); old='L1233,965 L1239,969 L1240,975 L1234,980 L1227,977 L1227,968 L1226,969 L1222,979'
assert old in h
ne=[water('north-east',h.replace(old,'L1233,965 L1227,968 L1227,974 L1224,974 L1222,979')),
 arrow('north-east-east-bank',1246,910,-112),arrow('north-east-west-bank',1185,948,60)]
st=['<path id="stairs.storehouse-%s" data-layer="stairs" class="rm-s-stair" d="%s"/>'%(n,' '.join(f'M{x},1057 L{x},1063' for x in xs)) for n,xs in(('west',(718,722,726)),('east',(746,750,754)))]
for g,e in(('storehouse',st),('west-hall',west),('north-east-hall',ne)):
    t=re.sub(rf'(<g id="{g}"[^>]*>)\n.*?</g>',lambda m:m[1]+'\n'+'\n'.join(e)+'\n</g>',t,flags=re.S)
open(p,'w').write(t)
