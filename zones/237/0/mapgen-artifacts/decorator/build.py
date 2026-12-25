import re
p='out/decor.svg'; s=open(p).read()
# start each time from the empty groups
s=re.sub(r'(<g id="([^"]+)" data-name="[^"]*">)\n.*?</g>',r'\1\n</g>',s,flags=re.S)
B='class="rm-f-building rm-s-building" data-layer="landmarks"'
P='class="rm-f-paper rm-s-building" data-layer="landmarks"'
L='class="rm-s-building" data-layer="landmarks"'
T='class="rm-s-stair" data-layer="stairs"'
g={}
def a(k,x): g.setdefault(k,[]).append(x)
a('main-hall',f'<path id="hull" {L} d="M1011,922 C1010,904 1002,893 986,893 L726,893 A132,130 0 0 0 594,1023 A132,130 0 0 0 726,1153 L986,1153 C1002,1153 1010,1144 1011,1126"/>')
wall=re.search(r'id="wall-t5a8da"[^>]* d="([^"]+)"',open('drawing.svg').read()).group(1)
a('furnace-gallery',f'<path id="furnace" {P} d="{wall}"/>')
a('furnace-gallery',f'<path id="furnace-ring" {L} d="M673,1024 C673,1008 696,993 713,993 C732,993 744,1007 744,1024 C744,1041 732,1055 713,1055 C696,1055 673,1040 673,1024 Z"/>')
a('furnace-gallery',f'<rect id="furnace-core" {L} x="706" y="1017" width="14" height="14"/>')
for n,y in(('north',976),('south',1053)):
  a('main-hall',f'<path id="lift-{n}" class="rm-s-decoration" data-layer="decorations" d="M836,{y} L836,{y+19} M855,{y} L855,{y+19}"/>')
for n,y0,y1 in(('n',973,998),('s',1050,1075)):
  for i,x in enumerate(range(973,999,5)): a('upper-walkways',f'<path id="stair-{n}{i}" {T} d="M{x},{y0} L{x},{y1}"/>')
D='deck'
for n,x,y in(('windurst',1101,921),('jeuno',1203,921),('sandoria',1101,1127),('aide',1203,1127)):
  a(D,f'<circle id="house-{n}" {B} cx="{x}" cy="{y}" r="42"/>')
  yy=966 if y<1000 else 1082
  a(D,f'<path id="stair-{n}" {T} d="M{x-13},{yy} L{x+13},{yy}"/>')
a(D,f'<circle id="house-president" {B} cx="1344" cy="1024" r="87"/>')
for i,x in enumerate((1241,1246,1251,1256)): a(D,f'<path id="stair-president{i}" {T} d="M{x},1006 L{x},1042"/>')
for n,a0,a1 in(('n',910,933),('s',1115,1138)):
  for i,x in enumerate(range(1321,1343,5)): a(D,f'<path id="stair-deck-{n}{i}" {T} d="M{x},{a0} L{x},{a1}"/>')
  a(D,f'<path id="parapet-{n}" {L} d="M1320,{a0} L1342,{a0} M1320,{a1} L1342,{a1}"/>')
a(D,f'<circle id="cannonry-north" {B} cx="1452" cy="909" r="31"/>')
a(D,f'<circle id="cannonry-south" {B} cx="1452" cy="1139" r="31"/>')
a(D,f'<path id="gunports-north" {L} d="M1467,882 L1474,874 M1479,894 L1487,887"/>')
a(D,f'<path id="gunports-south" {L} d="M1467,1166 L1474,1174 M1479,1154 L1487,1161"/>')
a(D,f'<path id="cannon" {P} d="M1011,1011 L1062,1011 L1062,1015 L1120,1015 C1127,1016 1131,1020 1133,1024 C1131,1029 1127,1033 1120,1034 L1062,1034 L1062,1037 L1011,1037 Z"/>')
a(D,f'<path id="cannon-line" {L} d="M1062,1015 L1062,1034"/>')
for k,v in g.items(): s=re.sub(rf'(<g id="{k}" [^>]*>\n)',lambda m:m.group(1)+'\n'.join(v)+'\n',s)
open(p,'w').write(s)
