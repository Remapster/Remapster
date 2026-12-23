import subprocess,re
p='out/decor.svg'; s=open(p).read()
B='rm-s-building';F='rm-f-building rm-s-building'
mx=lambda pts:[(2304-x,y) for x,y in pts]
d=lambda pts,z='':'M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if z else '')
G={}
def add(area,id,layer,cls,dd): G.setdefault(area,[]).append(f'<path id="{id}" data-layer="{layer}" class="{cls}" d="{dd}"/>')
def tree(area,id,x,y): G.setdefault(area,[]).append(f'<use id="{id}" data-layer="decorations" href="#rm-tree" x="{x-22}" y="{y-50}" width="44" height="52"/>')
L='landmarks';D='decorations';dc='rm-s-decoration'
dia=lambda x,y,r:[(x,y-r),(x+r,y),(x,y+r),(x-r,y)]
sq=lambda x,y,r:[(x-r,y-r),(x+r,y-r),(x+r,y+r),(x-r,y+r)]
for i,(x,y,f) in enumerate([(921,1088,dia),(947,1114,dia),(1063,1126,sq),(1241,1126,sq),(1357,1114,dia),(1383,1088,dia)],1):
    add('victory-square',f'stall-{i}',L,F,d(f(x,y,13 if f is dia else 11),1))
a=[(1127,1037),(1062,1037),(1062,1060),(1034,1088),(1024,1088)];b=[(1018,1094),(1036,1112),(1102,1112),(1127,1087),(1127,1062)]
for n,m in(('w',lambda q:q),('e',mx)):
    add('victory-square',f'lawn-{n}-top',L,dc,d(m(a))); add('victory-square',f'lawn-{n}-foot',L,dc,d(m(b)))
tree('victory-square','tree-square-w',1078,1108);tree('victory-square','tree-square-e',1226,1108)
add('lion-square','fountain',L,B,d(dia(1536,806,16),1));add('lion-square','fountain-inner',L,'rm-s-detail',d(dia(1536,806,6),1))
add('stable-square','stables',L,'rm-f-building','M1096,1420 L1096,1392 L1106,1392 L1106,1384 L1145,1384 L1145,1394 L1161,1394 L1161,1406 L1187,1406 L1187,1420 Z')
add('stable-square','stables-inner',L,'rm-s-detail','M1110,1384 L1110,1420')
add('stable-square','stables-back',L,B,'M1147,1420 L1189,1420')
add('stable-square','stable-garden',L,dc,'M1253,1354 L1179,1354 L1163,1370 L1163,1392')
tree('stable-square','tree-stable-garden',1222,1412)
gl=[(769,1148),(784,1163),(822,1163),(897,1238),(897,1277),(913,1292)]
p1=[(790,1237),(800,1227),(808,1235),(798,1245)];p2=[(816,1263),(827,1252),(835,1260),(825,1271)]
for g,m,k in(('westgate',lambda q:q,'w'),('eastgate',mx,'e')):
    add(g,f'lawn-gate-{k}',L,dc,d(m(gl)));add(g,f'gate-{k}-pillar-n',L,B,d(m(p1)));add(g,f'gate-{k}-pillar-s',L,B,d(m(p2)))
    for i,q in enumerate([(816,1161),(918,1272)],1): 
        x,y=m([q])[0]; tree(g,f'tree-gate-{k}{i}',x,y)
add('manor','manor-path-n',L,dc,'M291,765 L320,765 L333,756 L358,756');add('manor','manor-path-s',L,dc,'M291,784 L320,784 L333,793 L358,793')
tree('manor','tree-manor-n',300,748);tree('manor','tree-manor-s',322,850)
add('pikemans-way','planter-pikeman-w',D,dc,'M448,793 L474,793 L500,819 L500,844');add('pikemans-way','planter-pikeman-e',D,dc,'M576,947 L614,986')
tree('garden','tree-garden-1',616,930)
add('tanners-guild','tanners-porch',L,'rm-f-building','M549,995 L564,1013 L559,1019 L544,998 Z')
for g,v in G.items():
    s=re.sub(rf'(<g id="{g}" [^>]*>\n).*?(</g>)',lambda m:m[1]+'\n'.join(v)+'\n'+m[2],s,flags=re.S)
open(p,'w').write(s)
