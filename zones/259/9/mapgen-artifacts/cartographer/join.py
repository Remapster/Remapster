# ends the outer walls 16 px from the middle of the way and joins them there, at the 15 crossings
import re
NS=[(704,832),(832,960),(960,960),(1216,960),(1216,1088),(832,1216),(1088,1216),(1216,1216),(960,1344)]
EW=[(768,768),(1024,768),(1280,768),(896,1280),(1024,1280),(1280,1280)]
f='out/drawing.svg'; s=open(f).read()
i=s.index('<g id="waterway-walls"'); head,tail=s[:i],s[i:]
W={m[0]:[tuple(map(int,p.split(','))) for p in re.sub('[ML]','',m[1]).split()] for m in re.findall(r'<path id="([^"]+)"[^>]* d="([^"]+)"',tail)}
def end(p):
    r=[(k,e) for k,v in W.items() for e in (0,-1) if v[e]==p]
    assert len(r)==1,(p,r); return r[0]
n=0; jobs=[]
for L,ns in ((NS,1),(EW,0)):
    for x,y in L:
        for q in (-1,1):
            pts=[((x+q*9,y+t),(x+q*16,y+t)) if ns else ((x+t,y+q*9),(x+t,y+q*16)) for t in (-8,8)]
            es=[end(a) for a,_ in pts]
            jobs.append((es,[b for _,b in pts]))
add=[]
for es,b in jobs:
    for (k,e),p in zip(es,b): W[k][e]=p
    # the short line goes on the line drawn by hand, a traced one stays as traced
    j=1 if es[0][0].startswith('wall-t') else 0
    add.append((*es[j],b[1-j]))
    print(es,b,'join on',es[j][0])
for k,e,p in add:
    if e==0: W[k].insert(0,p)
    else: W[k].append(p)
for k,v in W.items():
    d='M'+' L'.join(f'{a},{b}' for a,b in v)
    tail,c=re.subn(r'(<path id="%s"[^>]* d=")[^"]+'%re.escape(k),lambda m:m[1]+d,tail); assert c==1
open(f,'w').write(head+tail)
