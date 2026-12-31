import re
P='out/drawing.svg'
NS=[(800,960),(928,960),(1056,960),(1184,960),(928,1088),(800,1216),(1184,1216),(1056,1344)]
WE=[(736,768),(992,896),(864,1152),(992,1152),(736,1280),(1120,1280)]
move={}  # old end -> (new end, far corner or None)
for i,(x,y) in enumerate(NS+WE):
    for s in (-1,1):
        for t in (-1,1):
            if i<len(NS): old,new,far=(x+9*s,y+8*t),(x+16*s,y+8*t),(x+16*s,y-8*t)
            else: old,new,far=(x+8*t,y+9*s),(x+8*t,y+16*s),(x-8*t,y+16*s)
            move[old]=(new, far if t<0 else None)
used=[]
out=[]
for line in open(P,encoding='utf-8').read().split('\n'):
    m=re.search(r' d="([^"]*)"',line)
    if m and 'data-layer="walls"' in line and 'Z' not in m[1]:
        pts=[tuple(map(int,p)) for p in re.findall(r'(-?\d+),(-?\d+)',m[1])]
        assert m[1].count('M')==1
        old=list(pts)
        if pts[0] in move:
            n,f=move[pts[0]]; used.append(pts[0]); pts=([f] if f else [])+[n]+pts[1:]
        if pts[-1] in move:
            n,f=move[pts[-1]]; used.append(pts[-1]); pts=pts[:-1]+[n]+([f] if f else [])
        if pts!=old:
            line=line.replace(m[0],' d="M'+' L'.join('%d,%d'%p for p in pts)+'"')
    out.append(line)
print(len(used),len(set(used)),'of',len(move),'missing',sorted(set(move)-set(used)))
assert sorted(used)==sorted(move)
open(P,'w',encoding='utf-8').write('\n'.join(out))
