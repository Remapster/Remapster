import re
g={k:[] for k in("north-way","hold","aft-cabins","engine")}
F='rm-f-paper';S='rm-s-decoration'
def add(a,s):g[a].append(s)
def shape(a,i,d,cls=F+' '+S,l='decorations',x=''):add(a,f'<path id="{i}" data-layer="{l}" class="{cls}"{x} d="{d}"/>')
# crates: (id, x0,y0,x1,y1, cols, rows)
def stack(i,cells):
    d=''.join(f'M{a},{b} H{c} V{e} H{a} Z ' for a,b,c,e in cells).strip()
    shape('hold',f'crates.{i}',d)
    shape('hold',f'crates.{i}.braces',' '.join(f'M{a},{e} L{c},{b}' for a,b,c,e in cells),S)
def grid(xs,ys):return [(a,b,c,e) for b,e in zip(ys,ys[1:]) for a,c in zip(xs,xs[1:])]
stack('north-west',grid([857,886,915],[878,907,936,966]))
stack('west',grid([857,886,915],[982,1012,1042])+grid([857,881,905],[1042,1067]))
stack('south-west',grid([857,881,905],[1084,1109,1134])+[(833,1134,861,1163),(861,1134,886,1159)])
stack('north-east',grid([1135,1164,1193],[878,907,936])+[(1139,936,1164,961),(1164,936,1193,966)])
shape('hold','rack.north','M1138,985 H1193 V1067 H1138 Z')
shape('hold','rack.south','M1138,1088 H1193 V1131 H1217 V1170 H1138 Z')
for n,(xs,ys) in {'north':((1152,1179),(999,1026,1053)),'south':((1152,1179),(1102,1129,1156))}.items():
    c=[(x,y) for x in xs for y in ys]+([(1203,1156)] if n=='south' else [])
    for k,(x,y) in enumerate(c,1):add('hold',f'<circle id="barrel.{n}.{k}" data-layer="decorations" class="{S}" cx="{x}" cy="{y}" r="10"/>')
def post(a,i,x,y):add(a,f'<circle id="{i}" data-layer="landmarks" class="{F} rm-s-building" cx="{x}" cy="{y}" r="10"/>')
post('hold','post.north',1025,1026);post('hold','post.south',1025,1127)
post('aft-cabins','post.west',954,1541);post('aft-cabins','post.east',1095,1541)
shape('aft-cabins','counter.west','M951,1351 L970,1335 H974 V1445 H970 L951,1429 Z')
shape('aft-cabins','counter.east','M1099,1351 L1080,1335 H1076 V1445 H1080 L1099,1429 Z')
for n,xs in(('west',range(913,980,5)),('east',range(1137,1070,-5))):
    for k,x in enumerate(xs,1):add('aft-cabins',f'<path id="stair.{n}.{k}" data-layer="stairs" class="rm-s-stair" d="M{x},1562 V1628"/>')
U=' data-unreached="1"'
shape('engine','rope.west','M865,1635 H902',S);shape('engine','rope.east','M1147,1635 H1184',S)
shape('engine','engine.pipes','M976,1641 H1015 V1651 H976 Z M976,1662 H1015 V1672 H976 Z M1035,1641 H1074 V1651 H1035 Z M1035,1662 H1074 V1672 H1035 Z',x=U)
shape('engine','engine.shaft','M1015,1635 H1035 V1668 L1042,1694 H1060 L1064,1703 H986 L990,1694 H1008 L1015,1668 Z',F+' rm-s-building','landmarks',U)
for k,(x,y) in enumerate([(936,1688),(956,1686),(1094,1686),(1114,1688)],1):add('engine',f'<circle id="engine.pipe.{k}" data-layer="decorations" class="{F} {S}"{U} cx="{x}" cy="{y}" r="7"/>')
t=open('decor.svg').read()
for a,v in g.items():t=re.sub(rf'(<g id="{a}"[^>]*>\n)(</g>)',lambda m:m[1]+''.join(s+'\n' for s in v)+m[2],t)
open('out/decor.svg','w').write(t)
