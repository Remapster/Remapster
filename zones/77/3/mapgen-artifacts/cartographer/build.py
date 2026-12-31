import re
from shapely.geometry import box, LineString, Polygon
from shapely.ops import unary_union, linemerge
H=[(864,544),(704,704),(864,704),(1024,704),(864,864),(1024,864),(1184,864),(1024,1024),(1184,1024),(1344,1024),
   (864,1184),(1024,1184),(1184,1184),(704,1344),(864,1344),(1024,1344),(864,1504)]
# corner corridors: which way the two legs run
C={(704,544):(1,1),(1024,544):(-1,1),(704,864):(1,-1),(1344,864):(-1,1),(704,1184):(1,1),(1344,1184):(-1,-1),(704,1504):(1,-1),(1024,1504):(-1,-1)}
WALLED={(864,624),(864,784),(864,1264),(864,1424),(1024,944),(1024,1104),(1184,944),(1184,1104)}
B={}
for c in H: B[c]=box(c[0]-72,c[1]-72,c[0]+72,c[1]+72)
for (x,y),(a,b) in C.items():
    leg=lambda x0,y0,x1,y1: box(min(x0,x1),min(y0,y1),max(x0,x1),max(y0,y1))
    B[(x,y)]=leg(x-30*a,y-30*b,x+72*a,y+30*b).union(leg(x-30*a,y-30*b,x+30*a,y+72*b))
con=[]
def has(c,dx,dy):
    return c in H or (C[c][0]==dx if dx else C[c][1]==dy)
for c in B:
    for dx,dy in((1,0),(0,1)):
        n=(c[0]+160*dx,c[1]+160*dy); m=(c[0]+80*dx,c[1]+80*dy)
        if n in B and m not in WALLED and has(c,dx,dy) and has(n,-dx,-dy):
            con.append(m); B[c]=B[c].union(box(m[0]-8,m[1]-8,m[0]+(0 if dx else 8),m[1]+(0 if dy else 8)))
            B[n]=B[n].union(box(m[0]-(0 if dx else 8),m[1]-(0 if dy else 8),m[0]+8,m[1]+8))
B[(1024,1024)]=B[(1024,1024)].union(box(944,1016,952,1032))
print(len(con),'ways',con)
allf=unary_union(list(B.values())); print(allf.geom_type)
tr=[]
for m in re.finditer(r'<path id="(wall-t\w+)"[^>]* d="([^"]*)"',open('walls.svg').read()):
    tr.append((m[1],[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',m[2])]))
used=set()
def d(g): 
    p=[(round(x),round(y)) for x,y in g.coords]
    cl=p[0]==p[-1]
    if cl:p=p[:-1]
    q=[p[i] for i in range(len(p)) if not((cl or 0<i<len(p)-1) and (p[i][0]==p[i-1][0]==p[(i+1)%len(p)][0] or p[i][1]==p[i-1][1]==p[(i+1)%len(p)][1]))]
    return 'M'+' L'.join(f'{x},{y}' for x,y in q)+(' Z' if cl else '')
def tid(g):
    best=max(((LineString(p).intersection(g.buffer(4)).length,i) for i,p in tr if i not in used),default=(0,''))
    if best[0]>20: used.add(best[1]); return best[1]
    return 'auto'
out=[]; n=0
for c in sorted(B,key=lambda c:(c[1],c[0])):
    k='ABCDEFGHIJKLMNO'
    cell=f"{k[int(c[0]*15//2048)]}-{int(c[1]*15//2048)+1}"
    kind='hall' if c in H else 'corner'
    L=[f'<path id="auto" class="rm-f-floor_built" data-layer="floor-L0" d="{d(B[c].exterior)}"/>']
    b=B[c].exterior.intersection(allf.boundary)
    b=linemerge(b) if b.geom_type!='LineString' else b
    for g in getattr(b,'geoms',[b]): L.append(f'<path id="{tid(g)}" class="rm-s-wall_built" data-layer="walls" d="{d(g)}"/>')
    # partitions, on the pillar grid
    segs={}
    if c in H:
        s=lambda v,o:min((-72,-36,0,36,72),key=lambda t:abs(o+t-v))+o
        for i,p in tr:
            l=LineString(p)
            if len(p)==2 and l.length in(25,28) and abs(p[0][0]-c[0])<72 and abs(p[0][1]-c[1])<72:
                q=tuple(sorted((s(x,c[0]),s(y,c[1])) for x,y in p)); segs[q]=i
        if segs:
            n+=len(segs); print(cell,c,[[(x-c[0],y-c[1]) for x,y in q] for q in sorted(segs)])
            m=linemerge([LineString(q) for q in segs])
            for g in getattr(m,'geoms',[m]):
                i=next(i for q,i in segs.items() if g.buffer(1).contains(LineString(q)))
                L.append(f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{d(g)}"/>')
    if c==(704,1344): L.append('<path id="auto" class="rm-s-wall_built" data-layer="walls" d="M784,1336 L784,1352"/>')
    out.append(f'<g id="{kind}-{cell.lower()}" data-name="{kind.capitalize()} {cell}">\n'+'\n'.join(L)+'\n</g>')
print(n,'partition panels')
s='\n'.join(out); f=w=0
def num(m):
    global f,w
    if 'floor' in s[m.start():m.start()+60]: f+=1; return f'id="floor-{f}"'
    w+=1; return f'id="wall-{w}"'
s2=re.sub('id="auto"',num,s)
ids=re.findall(r'id="([^"]+)"',s2); assert len(ids)==len(set(ids)),[i for i in ids if ids.count(i)>1]
t=open('drawing.svg').read()
open('out/drawing.svg','w').write(t.replace('</svg>',s2+'\n</svg>'))
