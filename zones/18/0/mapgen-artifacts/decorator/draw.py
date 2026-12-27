import math,re
def ring(r,n,cx=1088,cy=1152): return [(round(cx+r*math.sin(2*math.pi*i/n)),round(cy-r*math.cos(2*math.pi*i/n))) for i in range(n)]
S=lambda p:' '.join(f'{x},{y}' for x,y in p)
o,m,c=ring(60,16),ring(42,16),ring(24,8)
g={k:[] for k in('north-west','north-east','west','south','south-east','spire-of-dem')}
d=f'M{" L".join(f"{x},{y}" for x,y in o)} Z M{" L".join(f"{x},{y}" for x,y in m)} Z '
d+=' '.join(f'M{o[i][0]},{o[i][1]} L{m[i][0]},{m[i][1]}' for i in range(1,16,2))
g['spire-of-dem']+=[f'<polygon id="spire-base" data-layer="landmarks" class="rm-f-paper" points="{S(o)}"/>',
 f'<path id="spire-rings" data-layer="landmarks" class="rm-s-building" d="{d}"/>',
 f'<polygon id="spire-core" data-layer="landmarks" class="rm-s-building" points="{S(c)}"/>']
R={'north-west':[(992,576),(864,832),(544,832)],'west':[(928,960),(480,1024),(608,1408),(928,1216)],
 'south':[(864,1728),(864,1472),(1120,1408)],'south-east':[(1248,1536)]}
A={'north-west':[(800,384)],'west':[(608,1088)],'south':[(1056,1600)],'north-east':[(1632,704)],'south-east':[(1312,1216)]}
for k,v in R.items():
  for i,(x,y) in enumerate(v,1):
    q=''.join(f' M{x+5*a},{y+5*b} L{x+9*a},{y+9*b}' for a,b in((-1,-1),(1,-1),(1,1),(-1,1)))
    g[k].append(f'<path id="platform-{k}-{i}" data-layer="decorations" class="rm-s-decoration" d="M{x-5},{y-5} H{x+5} V{y+5} H{x-5} Z{q}"/>')
for k,v in A.items():
  for x,y in v:
    q=''.join(f' M{x+4*a},{y+4*b} L{x+7*a},{y+7*b}' for a,b in((-1,-1),(1,-1),(1,1),(-1,1)))
    g[k].append(f'<path id="round-platform-{k}" data-layer="decorations" class="rm-s-decoration" d="M{x-6},{y} A6,6 0 1 1 {x+6},{y} A6,6 0 1 1 {x-6},{y} Z{q}"/>')
t=open('decor.svg').read()
for k,v in g.items():
  t=re.sub(rf'(<g id="{k}"[^>]*>\n)',lambda z:z[1]+'\n'.join(v)+'\n',t)
open('out/decor.svg','w').write(t)
