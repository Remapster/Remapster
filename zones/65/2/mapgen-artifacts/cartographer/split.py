# split floor-1 where the climb passes from shade to shade; the walls get the same corner points
import re
f='out/drawing.svg'; t=open(f).read()
def get(i): return re.search(rf'id="{i}" [^>]*? d="([^"]*)"',t)[1]
def pts(s): return [tuple(map(int,p.split(','))) for p in re.findall(r'-?\d+,-?\d+',s)]
P=lambda r,z='':'M'+' L'.join(f'{x},{y}' for x,y in r)+z
rings=[pts(s) for s in get('floor-1').split('Z') if s.strip()]; o=rings[0]; w=pts(get('wall-1'))
def cross(axis,c,lo,hi):
    u,v=(0,1) if axis=='x' else (1,0); out=[]
    for i,a in enumerate(o):
        b=o[(i+1)%len(o)]
        if min(a[u],b[u])<=c<max(a[u],b[u]):
            q=a[v]+(b[v]-a[v])*(c-a[u])/(b[u]-a[u])
            if lo<q<hi: p=(c,round(q)) if u==0 else (round(q),c); out.append((p,a,b))
    assert len(out)==2,out
    for p,a,b in out:
        for r in (o,w):
            if p in r: continue
            for i in range(len(r)):
                if (r[i],r[(i+1)%len(r)])==(a,b): r.insert(i+1,p); break
            else: raise SystemExit((p,a,b))
    return [p for p,_,_ in out]
cuts=[cross('x',1230,655,690),cross('y',783,1230,1262),cross('x',1224,786,816)]
print(cuts)
pieces=[]; rest=o
def cut(r,p,q):
    i,j=sorted((r.index(p),r.index(q))); return r[i:j+1], r[j:]+r[:i+1]
def has(r,p): return p in r
# walk south from the north end
a,b=cut(o,*cuts[0]); north,rest=(a,b) if has(a,(1152,730)) else (b,a)
a,b=cut(rest,*cuts[1]); climb,rest=(a,b) if has(a,cuts[0][0]) else (b,a)
a,b=cut(rest,*cuts[2]); foot,rest=(a,b) if has(a,cuts[1][0]) else (b,a)
print(len(north),len(climb),len(foot),len(rest))
t=re.sub(r'(id="floor-1" [^>]*? d=")[^"]*"',lambda m:m[1]+' '.join(P(r,' Z') for r in [rest]+rings[1:])+'"',t)
t=re.sub(r'(id="wall-1" [^>]*? d=")[^"]*"',lambda m:m[1]+P(w)+'"',t)
new=''.join(f'\n<path id="floor-{n}" class="rm-f-floor_field" data-layer="floor-L0" d="{P(r," Z")}"/>' for n,r in ((3,north),(4,climb),(5,foot)))
t=re.sub(r'(<path id="floor-1"[^>]*/>)',lambda m:m[1]+new,t)
# door _1t0: west jamb as long as the others
t=t.replace('1177,704','1176,704')
open(f,'w').write(t)
