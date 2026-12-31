import re
P='out/drawing.svg'; s=open(P).read()
NS=[(960,736),(1344,864),(832,992),(832,1120),(960,1120),(1088,1120)]
WE=[(896,800),(896,928),(1152,928),(1280,928),(640,1056),(768,1056),(1152,1056),(1280,1056),(1024,1312),(1152,1312)]
# wall end on the walkway's edge -> (new end, far end of the line across or None)
ends={}
for vert,L in((1,NS),(0,WE)):
    for x,y in L:
        for side in(-1,1):
            f=(lambda a,b:(x+a,y+b)) if vert else (lambda a,b:(x+b,y+a))
            a,b=f(16*side,-8),f(16*side,8)
            ends[f(9*side,-8)]=(a,b); ends[f(9*side,8)]=(b,None)
used=set()
def fix(m):
    if 'id="wall-' not in m[0]: return m[0]
    d=re.search(r' d="M([^"]*)"',m[0]); p=[tuple(map(int,q.split(','))) for q in d[1].split(' L')]
    for i in(0,-1):
        e=p[i]
        if e in ends:
            assert e not in used; used.add(e); n,far=ends[e]; p[i]=n
            if far: p.insert(0,far) if i==0 else p.append(far)
    return m[0].replace(d[0],' d="M'+' L'.join('%d,%d'%q for q in p)+'"')
s=re.sub(r'<path [^>]*/>',fix,s)
assert used==set(ends),set(ends)-used
def r(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
r('L1121,1193 L1280,1193 L1280,1175 L1121,1175','L1121,1193 L1248,1193 L1248,1175 L1121,1175')
r('L1121,1193 L1280,1193"/>','L1121,1193 L1248,1193"/>')
r('d="M1280,1175 L1121','d="M1248,1175 L1121')
s=re.sub(r'<path id="floor-32"[^>]*/>\n','',s)
i=s.index('<path id="wall-19"')
s=s[:i]+'<path id="wall-22" class="rm-s-wall_built" data-layer="walls" d="M1248,1175 L1248,1193"/>\n'+s[i:]
open(P,'w').write(s); print(len(used),'ends moved')
