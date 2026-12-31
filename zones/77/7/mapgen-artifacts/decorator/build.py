import re
P='out/decor.svg'
s=open(P).read()
G={}
def add(g,x): G.setdefault(g,[]).append(x)
def pillar(g,i,x,y,r): add(g,f'<circle id="{i}" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="{x}" cy="{y}" r="{r}"/>')
def pool(g,x,y):
    add(g,f'<circle id="pool-{g[8:]}" data-layer="landmarks" class="rm-f-pond rm-s-water_edge" cx="{x}" cy="{y}" r="24"/>')
for c,y in (('d6',768),('d10',1280)):
    g='chamber-'+c
    add(g,f'<path id="pool-base-{c}" data-layer="landmarks" class="rm-s-decoration" d="M474,{y-38} L550,{y-38} L550,{y+38} L474,{y+38} Z"/>')
    pool(g,512,y)
    for n,(dx,dy) in enumerate(((-29,-29),(29,-29),(29,29),(-29,29)),1): pillar(g,f'pillar-{c}-{n}',512+dx,y+dy,4)
g='chamber-h8'
add(g,'<path id="pool-base-h8" data-layer="landmarks" class="rm-s-decoration" d="M986,986 L1062,986 L1062,1008 L1076,1008 L1076,1040 L1062,1040 L1062,1062 L986,1062 Z"/>')
pool(g,1024,1024)
for n,(x,y) in enumerate(((992,992),(1056,992),(1056,1056),(992,1056)),1): pillar(g,f'pillar-h8-{n}',x,y,9)
for c,x,y in (('f4',768,512),('f12',768,1536),('j4',1280,512),('j12',1280,1536)):
    g='chamber-'+c
    add(g,f'<circle id="pillar-base-{c}" data-layer="landmarks" class="rm-s-decoration" cx="{x}" cy="{y}" r="25"/>')
    pillar(g,f'pillar-{c}',x,y,9)
for n,(x,y) in enumerate(((1478,966),(1594,966),(1594,1082),(1478,1082)),1): pillar('chamber-l8',f'pillar-l8-{n}',x,y,8)
f6=((739,710),(797,710),(710,739),(710,797)); j6=((1251,710),(1309,710),(1338,739),(1338,797)); l6=((1478,739),(1478,797),(1507,826),(1565,826))
m=lambda ps:[(x,2048-y) for x,y in ps]
h4=((966,483),(1082,483),(966,541),(1082,541))
C={'h4':h4,'h12':m(h4),'j8':((1222,995),(1338,995),(1222,1053),(1338,1053)),'f6':f6,'f10':m(f6),'j6':j6,'j10':m(j6),'l6':l6,'l10':m(l6)}
for c,x0,y in (('h4',985,512),('h12',985,1536),('j8',1241,1024)):
    d=' '.join(f'M{x0+6*i},{y-23} L{x0+6*i},{y+23}' for i in range(14))
    for i in range(14):
        x=x0+6*i
        add('corridor-'+c,f'<path id="stair-{c}-{i+1}" data-layer="stairs" class="rm-s-stair" d="M{x},{y-23} L{x},{y+23}"/>')
for c,ps in C.items():
    for n,(x,y) in enumerate(ps,1): pillar('corridor-'+c,f'pillar-{c}-{n}',x,y,6)
for g,xs in G.items():
    s,n=re.subn(rf'(<g id="{g}"[^>]*>\n).*?(</g>)',lambda k:k[1]+'\n'.join(xs)+'\n'+k[2],s,flags=re.S); assert n==1,g
open(P,'w').write(s)
