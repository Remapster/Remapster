import re,json
s=open('scratch/decor0.svg').read()
G={'ruins':[],'east-hall':[],'north-hall':[],'south-hall':[]}
def stair(id,cx,cy,g='ruins'):
    d=' '.join(f'M{cx+k},{cy-11} L{cx+k},{cy+11}' for k in(-10,-5,0,5,10))
    G[g].append(f'<path id="{id}" data-layer="stairs" class="rm-s-stair" d="{d}"/>')
for i,(x,y) in enumerate([(896,896),(896,1280),(960,1024),(960,1152),(1152,960),(1152,1216)],1): stair(f'stairs-{i}',x,y)
stair('stairs-7',1152,1088,'east-hall')
def plat(id,x,y,g='ruins'):
    G[g].append(f'<path id="{id}" data-layer="landmarks" class="rm-f-paper rm-s-decoration" d="M{x-10},{y-10} L{x+10},{y-10} L{x+10},{y+10} L{x-10},{y+10} Z"/>')
    G[g].append(f'<circle id="{id}-disc" data-layer="landmarks" class="rm-s-decoration" cx="{x}" cy="{y}" r="6"/>')
for n,x,y in[('west',832,1088),('nw',896,1024),('sw',896,1152),('ne',1024,1024),('se',1024,1152)]: plat('platform-'+n,x,y)
plat('platform-east',1348,1088,'east-hall')
def base(id,x,y,r,g): G[g].append(f'<circle id="{id}" data-layer="landmarks" class="rm-f-paper rm-s-decoration" cx="{x}" cy="{y}" r="{r}"/>')
base('pillar-nw',832,960,7,'ruins'); base('pillar-sw',832,1216,7,'ruins')
for i,(x,y) in enumerate([(1262,1070),(1298,1070),(1262,1106),(1298,1106)],1): base(f'pillar-east-{i}',x,y,6,'east-hall')
def tri(id,f,sw): G['ruins'].append(f'<path id="{id}" data-layer="landmarks" class="rm-f-paper rm-s-decoration" d="M1100,{f(1211)} L1100,{f(1221)} A6,6 0 0 {sw} 1094,{f(1227)} L1083,{f(1227)} A6,6 0 0 {sw} 1079,{f(1217)} L1090,{f(1207)} A6,6 0 0 {sw} 1100,{f(1211)} Z"/>')
tri('pillars-south',lambda y:y,1); tri('pillars-north',lambda y:2176-y,0)
def arrow(g,x,y,r):
    t=f' transform="rotate({r} {x} {y})"' if r else ''
    G[g].append(f'<use id="one-way-{g[:-5]}" data-layer="decorations" href="#rm-one-way" x="{x-44}" y="{y-21}" width="112" height="40"{t}/>')
arrow('north-hall',999,786,-90); arrow('south-hall',921,1390,90); arrow('east-hall',1326,1051,0)
for g,l in G.items(): s=re.sub(rf'(<g id="{g}"[^>]*>\n)',lambda m:m[1]+'\n'.join(l)+'\n',s)
open('out/decor.svg','w').write(s)
