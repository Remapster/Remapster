import re
from shapely.geometry import Polygon, LineString, box
from shapely.ops import unary_union, linemerge
exec(open('scratch/links.py').read().split('here=')[0])
CH=[(944,y) for y in(544,704,864,1184,1344,1504)]+[(x,y) for x in(784,1104,1264) for y in(864,1184)]+[(x,1024) for x in(624,784,1264,1424)]
ST=[(x,y) for x in(784,1104) for y in(704,1344)]
CO={(784,544):'ES',(1104,544):'WS',(784,1504):'EN',(1104,1504):'WN',(624,864):'ES',(1424,864):'WS',(624,1184):'EN',(1424,1184):'WN'}
NO={((784,704),(944,704)),((944,704),(1104,704)),((784,1344),(944,1344)),((944,1344),(1104,1344)),((784,864),(944,864)),((784,1184),(944,1184)),((944,704),(944,864)),((944,1184),(944,1344))}
PART={(944,544):'N',(944,1504):'S',(1104,864):'S',(1104,1184):'N',(624,1024):'W',(784,1024):'E',(1264,1024):'W',(1424,1024):'E'} # open side, where the middle wall starts
D={'N':(0,-1),'S':(0,1),'E':(1,0),'W':(-1,0)}
pieces={}
for x,y in CH: pieces[x,y]=box(x-72,y-72,x+72,y+72)
for x,y in ST: pieces[x,y]=box(x-30,y-74,x+30,y+74)
for (x,y),o in CO.items():
    e=1 if o[0]=='E' else -1; s=1 if o[1]=='S' else -1
    b=lambda x0,y0,x1,y1: box(*(min(x+e*x0,x+e*x1),min(y+s*y0,y+s*y1),max(x+e*x0,x+e*x1),max(y+s*y0,y+s*y1)))
    pieces[x,y]=unary_union([b(-30,-30,74,30),b(-30,-30,30,74)])
def half(p,d): return 72 if p in CH else 74
base=dict(pieces)
for p in sorted(base):
    for d in((160,0),(0,160)):
        q=(p[0]+d[0],p[1]+d[1])
        if q not in base or (p,q) in NO: continue
        (x,y),(u,v)=p,q; h,k=half(p,d),half(q,d)
        m=(x+h+u-k)//2 if d[0] else (y+h+v-k)//2 # the two areas meet halfway, so no line ends at a corner
        pieces[p]=pieces[p].union(box(x+h,y-8,m,y+8) if d[0] else box(x-8,y+h,x+8,m))
        pieces[q]=pieces[q].union(box(m,y-8,u-k,y+8) if d[0] else box(x-8,m,x+8,v-k))
# niches at doorways that never open
for x,y,s in((944,864,'S'),(944,1184,'N'),(944,704,'W'),(944,704,'E'),(944,1344,'W'),(944,1344,'E')):
    dx,dy=D[s]; a=(x+dx*72,y+dy*72); b=(x+dx*79,y+dy*79)
    pieces[x,y]=pieces[x,y].union(box(min(a[0],b[0])-8*abs(dy),min(a[1],b[1])-8*abs(dx),max(a[0],b[0])+8*abs(dy),max(a[1],b[1])+8*abs(dx)))
edge=unary_union(list(pieces.values())).boundary
used=set()
def ident(l):
    s=[(t.intersection(l.buffer(5)).length,i) for i,t in T if i not in used]
    n,i=max(s)
    if n<10: return 'auto'
    used.add(i); return i
def tidy(l):
    c=[tuple(map(round,p)) for p in l.simplify(0).coords]
    if c[0]==c[-1] and len(c)>3:
        k=next(i for i in range(len(c)-1) if (c[i][0]!=c[i-1 if i else -2][0]) and (c[i][1]!=c[i+1][1]) or (c[i][1]!=c[i-1 if i else -2][1]) and (c[i][0]!=c[i+1][0]))
        c=c[k:-1]+c[:k+1]
    return c
s=open('drawing.svg').read(); head=s[:s.index('</defs>')+7]; out=[]; n=0
for p in sorted(pieces,key=lambda p:(p[1],p[0])):
    x,y=p; kind='Chamber' if p in CH else 'Stairs' if p in ST else 'Corner'
    cell='ABCDEFGHIJKLMNO'[(x-64)//128]+'-'+str((y-64)//128+1)
    n+=1
    L=[f'<g id="{kind.lower()}-{cell.lower()}" data-name="{kind} {cell}">',
       f'<polygon id="floor-{n}" class="rm-f-floor_built" data-layer="floor-L0" points="'+' '.join(f'{a},{b}' for a,b in tidy(pieces[p].exterior)[:-1])+'"/>']
    w=edge.intersection(pieces[p].boundary)
    w=linemerge([g for g in w.geoms if g.length>0]) if hasattr(w,'geoms') else w
    ls=list(getattr(w,'geoms',[w]))
    if p in PART:
        dx,dy=D[PART[p]]; px,py=-dy,dx
        at=lambda a,b:(x+dx*a+px*b,y+dy*a+py*b)
        ls+=[LineString([at(36,-36),at(-36,-36),at(-36,36),at(36,36)]),LineString([at(72,0),at(0,0)])]
    for l in ls:
        i=ident(l)
        if i=='auto': n+=1; i=f'wall-{n}'
        L.append(f'<polyline id="{i}" class="rm-s-wall_built" data-layer="walls" points="'+' '.join(f'{a},{b}' for a,b in tidy(l))+'"/>')
    out+=L+['</g>']
open('out/drawing.svg','w').write(head+'\n'+'\n'.join(out)+'\n</svg>\n')
print(len(pieces),'areas')
